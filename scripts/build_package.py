#!/usr/bin/env python3
import argparse
import contextlib
import html
import io
import os
import posixpath
import re
import shutil
import sys
import zipfile

import build_site

PACKAGE_NAME = "art-style-collection"
ZIP_TIMESTAMP = (2000, 1, 1, 0, 0, 0)
FORBIDDEN_TEXT = build_site.FORBIDDEN_TEXT

README_BODY = """艺术风格图鉴 · 使用说明

本资料包为离线可用的静态资源，无需联网即可阅读。

一、浏览站点
用浏览器直接打开本包根目录的 index.html，即可进入画廊首页，可按关键词搜索、按分类筛选，并查看 100 种艺术风格。点击卡片可打开对应的 SVG 示例或研究文档阅读页；研究总览也可通过页面顶部导航进入。

二、可编辑的 Markdown 文档
markdown/ 目录收录 100 篇风格研究文档（NNN-slug.md），正文与阅读页一致，可用任意文本编辑器或 Markdown 编辑器打开、编辑与二次整理。

三、原创 SVG 示例
svg/ 目录收录 100 张与各风格对应的原创 SVG 矢量示例（NNN-slug.svg），可直接用浏览器打开查看，也可在矢量绘图软件中继续编辑；每张示例画幅均为 1280×720。

感谢支持，祝创作顺利。
"""
TAG_RE = re.compile(r"<([a-zA-Z][\w:-]*)\b([^>]*)>", re.S)
ATTR_RE = re.compile(
    r'(?<![-\w])(href|src)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')',
    re.IGNORECASE,
)
MARKDOWN_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
REF_LINK_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.MULTILINE)


class PackageError(Exception):
    pass


def safe_read_bytes(path):
    try:
        with open(path, "rb") as fh:
            return fh.read()
    except OSError:
        return None


def strip_comments(text):
    return re.sub(r"<!--[\s\S]*?-->", "", text)


def flatten_md_target(target):
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
        return target
    fragment = ""
    if "#" in target:
        target, fragment_part = target.split("#", 1)
        fragment = "#" + fragment_part
    query = ""
    if "?" in target:
        target, query_part = target.split("?", 1)
        query = "?" + query_part
    if not target.lower().endswith(".md"):
        return target + query + fragment
    return posixpath.basename(target) + query + fragment


def flatten_md_links(text):
    def replace_inline(match):
        return "](" + flatten_md_target(match.group(1)) + ")"

    def replace_ref(match):
        return match.group(1) + flatten_md_target(match.group(2))

    text = MARKDOWN_LINK_RE.sub(replace_inline, text)
    return re.sub(r"^(\s*)\[([^\]]+)\]:\s*(\S+)(.*)$", lambda m: m.group(1) + "[" + m.group(2) + "]: " + flatten_md_target(m.group(3)) + m.group(4), text, flags=re.MULTILINE)


def build_readme():
    return build_site.AUTHOR_STATEMENT + "\n\n" + README_BODY


def render_package_markdown(root, row):
    src = os.path.join(
        root, "docs", "research", "styles", f'{row["code"]}-{row["slug"]}.md'
    )
    text = build_site.safe_read_text(src)
    if text is None:
        raise PackageError(f"无法读取研究文档: {src}")
    front_matter, body = build_site.split_front_matter(text)
    if front_matter is None:
        raise PackageError(f"缺少或非法 YAML front matter: {src}")
    body = build_site.strip_leading_h1(body)
    body = flatten_md_links(body.lstrip("\n").rstrip("\n"))
    title = f'# {row["code"]} {row["name_zh"]}'
    return title + "\n\n" + body + "\n"


def build_contents(root):
    rows = build_site.parse_overview(root)
    pages = build_site.build_pages(root)
    contents = {"README.txt": build_readme().encode("utf-8")}
    for rel, page_html in pages.items():
        contents[rel] = page_html.encode("utf-8")
    css_path = os.path.join(root, "site", "css", "site.css")
    css = safe_read_bytes(css_path)
    if css is None:
        raise PackageError(f"无法读取共享样式: {css_path}")
    contents["css/site.css"] = css
    for row in rows:
        name = f'{row["code"]}-{row["slug"]}'
        svg_path = os.path.join(root, "site", "svg", f"{name}.svg")
        svg = safe_read_bytes(svg_path)
        if svg is None:
            raise PackageError(f"无法读取 SVG: {svg_path}")
        contents[f"svg/{name}.svg"] = svg
        contents[f"markdown/{name}.md"] = render_package_markdown(root, row).encode(
            "utf-8"
        )
    return contents


def expected_paths(rows):
    paths = {
        "README.txt",
        "index.html",
        "research/00-overview.html",
        "css/site.css",
    }
    for row in rows:
        name = f'{row["code"]}-{row["slug"]}'
        paths.add(f"research/styles/{name}.html")
        paths.add(f"svg/{name}.svg")
        paths.add(f"markdown/{name}.md")
    return paths


def check_manifest(contents, rows):
    errors = []
    expected = expected_paths(rows)
    actual = set(contents)
    for rel in sorted(expected - actual):
        errors.append(f"售卖包缺少文件: {rel}")
    for rel in sorted(actual - expected):
        errors.append(f"售卖包含多余文件: {rel}")
    return errors


def check_forbidden(contents):
    errors = []
    forbidden = FORBIDDEN_TEXT + ("styles-data",)
    for rel in sorted(contents):
        text = contents[rel].decode("utf-8", errors="replace")
        for word in forbidden:
            if word in text:
                errors.append(f"包内文件 {rel}: 含对外内容禁词「{word}」")
    return errors


def check_readme(contents):
    errors = []
    text = contents.get("README.txt", b"").decode("utf-8", errors="replace")
    if not text.startswith(build_site.AUTHOR_STATEMENT):
        errors.append("包内文件 README.txt: 顶部缺少作者声明")
    for needle in ("index.html", "markdown/", "svg/"):
        if needle not in text:
            errors.append(f"包内文件 README.txt: 缺少说明 {needle}")
    return errors


def check_html(contents, rel):
    errors = []
    text = contents[rel].decode("utf-8", errors="replace")
    label = f"包内页面 {rel}"
    author_meta = f'<meta name="author" content="{build_site.AUTHOR}">'
    if author_meta not in text:
        errors.append(f"{label}: 缺少 meta author")
    if build_site.AUTHOR_STATEMENT not in text:
        errors.append(f"{label}: 缺少作者声明")
    if re.search(r"<script\b[^>]*\bsrc\s*=", text, re.IGNORECASE):
        errors.append(f"{label}: 禁止 <script src>")
    if re.search(r"\bfetch\s*\(", text):
        errors.append(f"{label}: 禁止运行时 fetch()")
    for tag_match in TAG_RE.finditer(strip_comments(text)):
        tag_name = tag_match.group(1).lower()
        attrs = tag_match.group(2)
        for attr_match in ATTR_RE.finditer(attrs):
            attr_name = attr_match.group(1).lower()
            raw = html.unescape(
                attr_match.group(2)
                if attr_match.group(2) is not None
                else attr_match.group(3)
            ).strip()
            if not raw or raw.startswith("#"):
                continue
            is_external = bool(re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw)) or raw.startswith("//")
            if is_external:
                if attr_name == "href" and tag_name == "a":
                    continue
                errors.append(f"{label}: 禁止外部资源引用: {raw[:80]!r}")
                continue
            if raw.startswith("/"):
                errors.append(f"{label}: 站内链接必须为相对路径: {raw[:80]!r}")
                continue
            path_part = raw.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            resolved = posixpath.normpath(
                posixpath.join(posixpath.dirname(rel), path_part)
            )
            if resolved == ".." or resolved.startswith("../"):
                errors.append(f"{label}: 链接指向包外: {raw[:80]!r}")
                continue
            if resolved not in contents:
                errors.append(f"{label}: 链接目标不在包内: {raw[:80]!r}")
    return errors


def check_markdown(contents, rel):
    errors = []
    text = contents[rel].decode("utf-8", errors="replace")
    label = f"包内文档 {rel}"
    stripped = text.lstrip("\ufeff")
    if stripped.startswith("---"):
        errors.append(f"{label}: 不得包含 YAML front matter")
    if not text.startswith("# "):
        errors.append(f"{label}: 文首必须为一级标题 `# `")
    targets = MARKDOWN_LINK_RE.findall(text) + REF_LINK_RE.findall(text)
    for raw_value in targets:
        target = raw_value.strip()
        if not target or target.startswith("#"):
            continue
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
            continue
        path_part = target.split("#", 1)[0].split("?", 1)[0]
        if not path_part:
            continue
        resolved = posixpath.normpath(
            posixpath.join(posixpath.dirname(rel), path_part)
        )
        if resolved not in contents:
            errors.append(f"{label}: 相对链接指向不存在的文件: {target[:80]!r}")
    return errors


def validate_contents(contents, rows):
    errors = check_manifest(contents, rows)
    errors.extend(check_forbidden(contents))
    errors.extend(check_readme(contents))
    for rel in sorted(contents):
        if rel.endswith(".html"):
            errors.extend(check_html(contents, rel))
        elif rel.endswith(".md"):
            errors.extend(check_markdown(contents, rel))
    return errors


def make_zip_bytes(contents):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in sorted(contents):
            info = zipfile.ZipInfo(
                f"{PACKAGE_NAME}/{rel}", date_time=ZIP_TIMESTAMP
            )
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 0
            info.external_attr = 0o644 << 16
            zf.writestr(info, contents[rel])
    return buffer.getvalue()


def check_zip_entries(zip_bytes, expected):
    errors = []
    try:
        with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
            names = zf.namelist()
            if len(names) != len(set(names)):
                errors.append("售卖包压缩包含重复条目")
            prefix = PACKAGE_NAME + "/"
            actual = {}
            for name in names:
                if not name.startswith(prefix):
                    errors.append(f"售卖包压缩包含非预期顶层路径: {name}")
                    continue
                rel = name[len(prefix) :]
                if rel.endswith("/"):
                    continue
                actual[rel] = zf.read(name)
    except (zipfile.BadZipFile, OSError) as exc:
        return [f"售卖包压缩包无法解析: {exc}"]
    for rel in sorted(set(expected) - set(actual)):
        errors.append(f"售卖包压缩包缺少条目: {rel}")
    for rel in sorted(set(actual) - set(expected)):
        errors.append(f"售卖包压缩包含多余条目: {rel}")
    for rel in sorted(set(expected) & set(actual)):
        if actual[rel] != expected[rel]:
            errors.append(f"售卖包压缩包条目与源不一致: {rel}")
    return errors


def check_package(root, expected):
    errors = []
    dist_dir = os.path.join(root, "dist")
    package_dir = os.path.join(dist_dir, PACKAGE_NAME)
    zip_path = os.path.join(dist_dir, PACKAGE_NAME + ".zip")
    if not os.path.isdir(package_dir):
        errors.append(f"缺少售卖包目录: dist/{PACKAGE_NAME}/")
    else:
        actual = {}
        for dirpath, dirnames, filenames in os.walk(package_dir):
            dirnames.sort()
            for filename in sorted(filenames):
                full = os.path.join(dirpath, filename)
                rel = os.path.relpath(full, package_dir).replace(os.sep, "/")
                data = safe_read_bytes(full)
                if data is None:
                    errors.append(f"无法读取售卖包文件: {rel}")
                    continue
                actual[rel] = data
        for rel in sorted(set(expected) - set(actual)):
            errors.append(f"售卖包目录缺少文件: {rel}")
        for rel in sorted(set(actual) - set(expected)):
            errors.append(f"售卖包目录含多余文件: {rel}")
        for rel in sorted(set(expected) & set(actual)):
            if actual[rel] != expected[rel]:
                errors.append(f"售卖包目录文件与源不一致: {rel}")
    if not os.path.isfile(zip_path):
        errors.append(f"缺少售卖包压缩包: dist/{PACKAGE_NAME}.zip")
    else:
        actual_zip = safe_read_bytes(zip_path)
        if actual_zip is None:
            errors.append(f"无法读取售卖包压缩包: dist/{PACKAGE_NAME}.zip")
        elif actual_zip != make_zip_bytes(expected):
            errors.append(
                f"售卖包压缩包与期望字节不一致: dist/{PACKAGE_NAME}.zip"
            )
            errors.extend(check_zip_entries(actual_zip, expected))
    return errors


def write_package(root, contents):
    dist_dir = os.path.join(root, "dist")
    package_dir = os.path.join(dist_dir, PACKAGE_NAME)
    zip_path = os.path.join(dist_dir, PACKAGE_NAME + ".zip")
    try:
        if os.path.isdir(package_dir):
            shutil.rmtree(package_dir)
        elif os.path.exists(package_dir):
            os.remove(package_dir)
        os.makedirs(package_dir, exist_ok=True)
        for rel in sorted(contents):
            target = os.path.join(package_dir, *rel.split("/"))
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "wb") as fh:
                fh.write(contents[rel])
        with open(zip_path, "wb") as fh:
            fh.write(make_zip_bytes(contents))
    except OSError as exc:
        raise PackageError(f"写入售卖包失败: {exc}") from exc


def print_problems(prefix, problems):
    print(f"{prefix}: {len(problems)} 个问题")
    for problem in problems[:200]:
        print(" -", problem)
    if len(problems) > 200:
        print(f" ... 其余 {len(problems) - 200} 条省略")


def main():
    reconfigure = getattr(sys.stdout, "reconfigure", None)
    if reconfigure is not None:
        with contextlib.suppress(AttributeError, OSError):
            reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="生成 learn-art-style 售卖包")
    parser.add_argument("--root", default=os.getcwd())
    parser.add_argument(
        "--check", action="store_true", help="检查售卖包与源一致且合规，不写文件"
    )
    args = parser.parse_args()
    root = os.path.abspath(args.root)
    try:
        rows = build_site.parse_overview(root)
        contents = build_contents(root)
        problems = validate_contents(contents, rows)
    except (PackageError, build_site.BuildError, OSError) as exc:
        print(f"FAIL: {exc}")
        return 1
    if problems:
        print_problems("FAIL", problems)
        return 1
    if args.check:
        differences = check_package(root, contents)
        if differences:
            print_problems("FAIL", differences)
            return 1
        print("PASS: 售卖包与源一致且合规")
        return 0
    try:
        write_package(root, contents)
    except PackageError as exc:
        print(f"FAIL: {exc}")
        return 1
    print(f"WROTE: 售卖包 {len(contents)} 个文件 + dist/{PACKAGE_NAME}.zip")
    return 0


if __name__ == "__main__":
    sys.exit(main())
