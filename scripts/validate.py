#!/usr/bin/env python3
import argparse
import contextlib
import html
import json
import os
import re
import subprocess
import sys
from collections import Counter

from defusedxml import ElementTree as ET

SECTION_TITLES = [
    "概览与定位",
    "历史脉络与时代语境",
    "关键人物、团体与代表作品",
    "视觉语法拆解",
    "参考原图精读",
    "技法、媒介与制作流程",
    "变体、分支与相邻风格",
    "跨文化比较与影响",
    "常见误区与识别要点",
    "学习与创作要点",
    "AI 绘图提示词分层",
    "参考资料与证据核验",
]
FM_KEYS = [
    "index",
    "code",
    "name_zh",
    "name_en",
    "slug",
    "category",
    "video_timecode",
    "reference_image",
    "sources_count",
    "authoritative_sources_count",
    "verified_sources_count",
]
PROMPT_LABELS = [
    "主体与母题",
    "构图与空间",
    "媒介、笔触与材质",
    "色彩与光影",
    "氛围与情绪",
    "负向词与避开项",
    "简洁正向提示词",
    "详细正向提示词",
    "负向提示词",
    "依据声明",
]
AUTH_TYPES = ("博物馆", "学术", "百科", "机构")
AUTHOR = "deepseek-v4.1-flash-1214"
AUTHOR_STATEMENT = f"本项目由 {AUTHOR} 调研分析与绘制。"
FORBIDDEN_SVG_TAGS = {
    "text",
    "tspan",
    "textPath",
    "image",
    "foreignObject",
    "script",
    "video",
    "audio",
    "iframe",
}
STYLE_PAGE_LINK_RE = re.compile(r"^styles/\d{3}-[a-z0-9-]+\.html$")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
STYLE_ROW_RE = re.compile(
    r"^\|\s*(\d{3})\s*\|\s*\[([^\]]+)\]\(styles/(\d{3})-([a-z0-9-]+)\.md\)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(\d{2}:\d{2})\s*\|\s*(.*?)\s*\|\s*$"
)
FORBIDDEN_PAGE_TEXT = (
    "参考视频来源",
    "视频起始时间码",
    "视频时间码",
    "视频原句",
    "视频句",
    "视频说",
    "视频主持形象",
    "原句",
    "BV1iV1jzqEM5",
    "bilibili.com",
)
OBSOLETE_SITE_TARGETS = (
    "gallery/index.html",
    "10-research-method.html",
    "20-reference-projects.html",
)


def safe_read_text(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError):
        return None


def safe_list_dir(path):
    try:
        return os.listdir(path)
    except OSError:
        return []


def safe_size(path):
    try:
        return os.path.getsize(path)
    except OSError:
        return 0


def to_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def attr_value(tag, name):
    match = re.search(
        rf'(?:^|\s){re.escape(name)}\s*=\s*(?:"([^"]*)"|\'([^\']*)\')',
        tag,
        re.IGNORECASE,
    )
    if not match:
        return None
    return match.group(1) if match.group(1) is not None else match.group(2)


def strip_comments(text):
    return re.sub(r"<!--[\s\S]*?-->", "", text)


def extract_link_values(text):
    pattern = re.compile(
        r'(?<![-\w])(?:href|src)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')',
        re.IGNORECASE,
    )
    values = []
    for match in pattern.finditer(text):
        raw = match.group(1) if match.group(1) is not None else match.group(2)
        values.append(html.unescape(raw))
    return values


def is_within(path, root):
    try:
        path_abs = os.path.abspath(path)
        root_abs = os.path.abspath(root)
        return os.path.commonpath(
            [os.path.normcase(path_abs), os.path.normcase(root_abs)]
        ) == os.path.normcase(root_abs)
    except ValueError:
        return False


def parse_overview(root):
    path = os.path.join(root, "docs", "research", "00-overview.md")
    errors = []
    rows = []
    text = safe_read_text(path)
    if text is None:
        return [], [f"缺少或无法读取索引文件: {path}"]
    for line in text.splitlines():
        m = STYLE_ROW_RE.match(line)
        if not m:
            continue
        code, name_zh, code2, slug, name_en, category, timecode, desc = m.groups()
        if code != code2:
            errors.append(f"索引行编号不一致: {line}")
            continue
        rows.append(
            {
                "index": to_int(code),
                "code": code,
                "name_zh": name_zh,
                "name_en": name_en,
                "slug": slug,
                "category": category,
                "video_timecode": timecode,
                "video_desc_zh": desc,
                "reference_image": f"references/art-styles/{code}.webp",
            }
        )
    if len(rows) != 100:
        errors.append(f"索引应有 100 行，实际 {len(rows)} 行")
    seen = [r["code"] for r in rows]
    if seen != [f"{i:03d}" for i in range(1, 101)]:
        errors.append("索引编号应为 001–100 连续且不重复")
    slugs = [r["slug"] for r in rows]
    if len(set(slugs)) != len(slugs):
        errors.append("索引中存在重复 slug")
    return rows, errors


def split_front_matter(text):
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return None, text
    parts = text.split("\n")
    if parts[0].strip() != "---":
        return None, text
    end = None
    for i in range(1, len(parts)):
        if parts[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, text
    fm = {}
    for line in parts[1:end]:
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm, "\n".join(parts[end + 1 :])


def check_doc(root, row):
    errors = []
    path = os.path.join(root, "docs", "research", "styles", f"{row['code']}-{row['slug']}.md")
    if not os.path.isfile(path):
        return [f"缺少研究文档: {path}"]
    rel = os.path.relpath(path, root)
    text = safe_read_text(path)
    if text is None:
        return [f"{rel}: 无法读取研究文档"]
    fm, body = split_front_matter(text)
    if fm is None:
        return [f"{rel}: 缺少或非法 YAML front matter"]
    for k in FM_KEYS:
        if k not in fm:
            errors.append(f"{rel}: front matter 缺字段 {k}")
    if all(k in fm for k in FM_KEYS):
        checks = [
            ("index", str(row["index"])),
            ("code", row["code"]),
            ("name_zh", row["name_zh"]),
            ("name_en", row["name_en"]),
            ("slug", row["slug"]),
            ("category", row["category"]),
            ("video_timecode", row["video_timecode"]),
            ("reference_image", row["reference_image"]),
        ]
        for k, expected in checks:
            if fm.get(k) != expected:
                errors.append(f"{rel}: front matter {k}={fm.get(k)!r} 与索引 {expected!r} 不一致")
        for k in ("sources_count", "authoritative_sources_count", "verified_sources_count"):
            if not str(fm.get(k, "")).isdigit():
                errors.append(f"{rel}: front matter {k} 应为整数")
    heading_re = re.compile(r"^##\s+(\d+)\.\s*(.*?)\s*$", re.MULTILINE)
    found = [(to_int(n), title.strip()) for n, title in heading_re.findall(body)]
    expected = [(i + 1, t) for i, t in enumerate(SECTION_TITLES)]
    if found != expected:
        errors.append(f"{rel}: 二级标题必须为固定 12 节且顺序/标题一致；实际={found}")
    all_h2 = re.findall(r"^##\s+.*$", body, re.MULTILINE)
    if len(all_h2) != 12:
        errors.append(f"{rel}: 二级标题数量应为 12，实际 {len(all_h2)}")
    sec_split = re.split(r"^##\s+\d+\.\s+.*$", body, flags=re.MULTILINE)
    sections = sec_split[1:] if len(sec_split) >= 13 else []
    if len(sections) == 12:
        s1_11 = "\n".join(sections[:11])
        count = len(CJK_RE.findall(s1_11))
        if not (1800 <= count <= 3300):
            errors.append(f"{rel}: 第1-11节汉字数 {count} 不在 1800–3300")
        s11 = sections[10]
        for label in PROMPT_LABELS:
            if label not in s11:
                errors.append(f"{rel}: 第11节缺少提示词要素「{label}」")
        if not ("English" in s11 or "英文" in s11):
            errors.append(f"{rel}: 第11节缺少英文提示词内容")
        if "模板化" not in s11 and "依据" not in s11:
            errors.append(f"{rel}: 第11节缺少依据声明")
        s12 = sections[11]
        if "矛盾与缺口" not in s12:
            errors.append(f"{rel}: 第12节缺少「矛盾与缺口」")
        source_lines = [
            ln.strip()
            for ln in s12.splitlines()
            if ln.strip().startswith("- [") and re.match(r"^- \[\d+\]", ln.strip())
        ]
        if len(source_lines) < 5:
            errors.append(f"{rel}: 第12节来源列表应 ≥5 条，实际 {len(source_lines)}")
        auth = verified = 0
        for ln in source_lines:
            if not re.search(r"https?://\S+", ln):
                errors.append(f"{rel}: 来源行缺少 URL: {ln[:60]}")
            if not re.search(r"访问日期：\d{4}-\d{2}-\d{2}", ln):
                errors.append(f"{rel}: 来源行缺少 访问日期：YYYY-MM-DD: {ln[:60]}")
            m = re.search(r"类型：(博物馆|学术|百科|机构|一般)", ln)
            if not m:
                errors.append(f"{rel}: 来源行缺少 类型：博物馆|学术|百科|机构|一般: {ln[:60]}")
            elif m.group(1) in AUTH_TYPES:
                auth += 1
            if "【已核实】" in ln:
                verified += 1
            elif "【未核实】" not in ln:
                errors.append(f"{rel}: 来源行缺少【已核实】/【未核实】: {ln[:60]}")
            if "支持：" not in ln:
                errors.append(f"{rel}: 来源行缺少 支持：: {ln[:60]}")
            for bad in ("example.com", "placeholder", "localhost", "127.0.0.1"):
                if bad in ln.lower():
                    errors.append(f"{rel}: 来源行含占位/本机域名 {bad}: {ln[:60]}")
        if auth < 2:
            errors.append(f"{rel}: 权威类型来源应 ≥2，实际 {auth}")
        if verified < 2:
            errors.append(f"{rel}: 【已核实】来源应 ≥2，实际 {verified}")
        if str(fm.get("sources_count", "")) != str(len(source_lines)):
            errors.append(
                f"{rel}: sources_count={fm.get('sources_count')} 与来源行数 {len(source_lines)} 不一致"
            )
        if str(fm.get("authoritative_sources_count", "")) != str(auth):
            errors.append(
                f"{rel}: authoritative_sources_count={fm.get('authoritative_sources_count')} 与权威来源数 {auth} 不一致"
            )
        if str(fm.get("verified_sources_count", "")) != str(verified):
            errors.append(
                f"{rel}: verified_sources_count={fm.get('verified_sources_count')} 与已核实数 {verified} 不一致"
            )
    for marker in ("TODO", "TBD", "待补", "placeholder.py"):
        if marker in text:
            errors.append(f"{rel}: 含占位标记 {marker}")
    return errors


def local_name(tag):
    return tag.split("}")[-1] if "}" in tag else tag


def check_svg(root, row):
    errors = []
    path = os.path.join(root, "site", "svg", f"{row['code']}-{row['slug']}.svg")
    rel = os.path.relpath(path, root)
    if not os.path.isfile(path):
        return [f"缺少 SVG: {rel}"]
    size = safe_size(path)
    if size > 300 * 1024:
        errors.append(f"{rel}: 超过 300 KB（{size} B）")
    raw = safe_read_text(path)
    if raw is None:
        return [f"{rel}: 无法读取 SVG"]
    try:
        root_el = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"{rel}: XML 解析失败: {exc}"]
    if local_name(root_el.tag) != "svg":
        errors.append(f"{rel}: 根元素不是 svg")
    vb = root_el.attrib.get("viewBox", "")
    if re.sub(r"\s+", " ", vb.strip()) != "0 0 1280 720":
        errors.append(f"{rel}: viewBox 应为 \"0 0 1280 720\"，实际 {vb!r}")
    title = desc = None
    drawing = 0
    drawing_tags = {"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"}

    def count_drawing(el, in_defs=False):
        name = local_name(el.tag)
        in_defs = in_defs or name == "defs"
        total = 0 if in_defs else int(name in drawing_tags)
        for child in list(el):
            total += count_drawing(child, in_defs)
        return total

    for el in root_el.iter():
        name = local_name(el.tag)
        if name == "title" and title is None:
            title = (el.text or "").strip()
        if name == "desc" and desc is None:
            desc = (el.text or "").strip()
        if name in FORBIDDEN_SVG_TAGS:
            errors.append(f"{rel}: 禁止元素 <{name}>")
        for k, v in el.attrib.items():
            ak = local_name(k)
            if ak == "href" and not v.strip().startswith("#"):
                errors.append(f"{rel}: href 只允许内部引用 #id，实际 {v[:60]}")
            if re.search(r"https?://|data:image", v):
                errors.append(f"{rel}: 属性 {ak} 含外链/位图数据")
    drawing = count_drawing(root_el)
    if not title:
        errors.append(f"{rel}: 缺少 <title>")
    elif row["code"] not in title or row["name_zh"] not in title:
        errors.append(f"{rel}: <title> 应含编号与中文名，实际 {title!r}")
    if not desc:
        errors.append(f"{rel}: 缺少 <desc>")
    if drawing < 8:
        errors.append(f"{rel}: 绘图元素过少（{drawing} < 8）")
    stripped = re.sub(r'xmlns(:\w+)?="http://www\.w3\.org/[^"]+"', "", raw)
    if re.search(r"https?://", stripped):
        errors.append(f"{rel}: 含外部 URL")
    if re.search(r"data\s*:\s*image", stripped, re.IGNORECASE):
        errors.append(f"{rel}: 含 data:image 位图")
    if "@import" in raw:
        errors.append(f"{rel}: 禁止 @import")
    return errors


def expected_site_pages(rows):
    pages = [
        "index.html",
        "research/00-overview.html",
    ]
    pages.extend(f"research/styles/{row['code']}-{row['slug']}.html" for row in rows)
    return pages


def check_site_page(root, rel):
    errors = []
    path = os.path.join(root, "site", *rel.split("/"))
    if not os.path.isfile(path):
        return [f"缺少站点页面: site/{rel}"]
    text = safe_read_text(path)
    if text is None:
        return [f"site/{rel}: 无法读取站点页面"]
    label = f"site/{rel}"
    if not re.search(r'<html\b[^>]*\blang\s*=\s*["\']zh-CN["\']', text, re.IGNORECASE):
        errors.append(f'{label}: 缺少 <html lang="zh-CN">')
    title_match = re.search(r"<title\b[^>]*>([\s\S]*?)</title>", text, re.IGNORECASE)
    if not title_match or not title_match.group(1).strip():
        errors.append(f"{label}: 缺少非空 <title>")
    description = ""
    author = None
    for tag in re.findall(r"<meta\b[^>]*>", text, re.IGNORECASE):
        name = (attr_value(tag, "name") or "").strip().lower()
        content = (attr_value(tag, "content") or "").strip()
        if name == "description":
            description = content
        elif name == "author":
            author = content
    if not description:
        errors.append(f"{label}: 缺少非空 meta description")
    if author != AUTHOR:
        errors.append(f'{label}: meta author 应为 "{AUTHOR}"，实际 {author!r}')
    base_dir = os.path.dirname(path)
    expected_css = os.path.normpath(os.path.join(root, "site", "css", "site.css"))
    css_count = 0
    for tag in re.findall(r"<link\b[^>]*>", text, re.IGNORECASE):
        rel_attr = (attr_value(tag, "rel") or "").strip().lower().split()
        if "stylesheet" not in rel_attr:
            continue
        css_count += 1
        href = (attr_value(tag, "href") or "").strip()
        if not href:
            errors.append(f"{label}: 共享样式 link 缺少 href")
            continue
        if re.match(r"^[a-z][a-z0-9+.-]*:", href, re.IGNORECASE) or href.startswith("//") or href.startswith("/"):
            errors.append(f"{label}: 共享样式 href 必须为相对路径，实际 {href!r}")
            continue
        if not href.endswith("site.css"):
            errors.append(f"{label}: 共享样式 href 应指向 site.css，实际 {href!r}")
            continue
        resolved = os.path.normpath(os.path.join(base_dir, href))
        if resolved != expected_css:
            errors.append(f"{label}: 共享样式 href 应解析到 site/css/site.css，实际 {href!r}")
        elif not os.path.isfile(resolved):
            errors.append(f"{label}: 共享样式文件不存在: {href}")
    if css_count == 0:
        errors.append(f'{label}: 缺少共享样式 <link rel="stylesheet" href="...site.css">')
    required_statements = 2 if rel == "index.html" else 1
    statement_count = text.count(AUTHOR_STATEMENT)
    if statement_count < required_statements:
        errors.append(
            f"{label}: 作者声明应至少出现 {required_statements} 次，实际 {statement_count} 次"
        )
    for forbidden in FORBIDDEN_PAGE_TEXT:
        if forbidden in text:
            errors.append(f"{label}: 含禁止的来源视频信息「{forbidden}」")
    for obsolete in OBSOLETE_SITE_TARGETS:
        if obsolete in text:
            errors.append(f"{label}: 含已移除的旧站内页面引用「{obsolete}」")
    nav_match = re.search(
        r'<nav\b[^>]*class=["\'][^"\']*\bsite-nav\b[^"\']*["\'][^>]*>([\s\S]*?)</nav>',
        text,
        re.IGNORECASE,
    )
    if not nav_match:
        errors.append(f"{label}: 缺少站点导航 .site-nav")
    else:
        nav_html = nav_match.group(1)
        nav_anchors = re.findall(r"<a\b[^>]*>([\s\S]*?)</a>", nav_html, re.IGNORECASE)
        nav_labels = [
            re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", inner))).strip()
            for inner in nav_anchors
        ]
        if len(nav_anchors) != 2 or set(nav_labels) != {"画廊", "研究总览"}:
            errors.append(
                f"{label}: 站点导航应恰为「画廊」「研究总览」两项，实际 {nav_labels!r}"
            )
        for banned in ("首页", "调研方法", "外部参考"):
            if banned in nav_html:
                errors.append(f"{label}: 站点导航不得含「{banned}」")
    external_patterns = [
        (r"<script\b[^>]*\bsrc\s*=", "禁止 <script src>"),
        (r"\btype\s*=\s*[\"']module[\"']", '禁止 type="module"'),
        (r"\bfetch\s*\(", "禁止运行时 fetch()"),
        (r"@import\b", "禁止 @import"),
        (r"<img\b[^>]*\bsrc\s*=\s*[\"']?(?:https?:)?//", "禁止外链图片 <img src>"),
        (r"<link\b[^>]*\bhref\s*=\s*[\"']?(?:https?:)?//", "禁止外链 <link href>"),
        (r"url\s*\(\s*[\"']?https?://", "禁止 CSS 外部资源 url(http...)"),
        (r"url\s*\(\s*[\"']?//", "禁止 CSS 协议相对外部资源 url(//...)"),
        (r"<iframe\b[^>]*\bsrc\s*=", "禁止 <iframe src>"),
        (r"<object\b[^>]*\bdata\s*=", "禁止 <object data>"),
        (r"\bnew\s+Image\s*\(", "禁止动态创建 Image 资源"),
        (r"\bimport\s*\(\s*[\"'](?:https?:)?//", "禁止动态 import 外部模块"),
    ]
    for pattern, message in external_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            errors.append(f"{label}: {message}")
    site_dir = os.path.join(root, "site")
    seen_links = set()
    for raw_value in extract_link_values(strip_comments(text)):
        raw = raw_value.strip()
        if raw in seen_links:
            continue
        seen_links.add(raw)
        if not raw or raw.startswith("#"):
            continue
        lower = raw.lower()
        if lower.startswith(("http://", "https://", "mailto:", "javascript:")):
            continue
        if raw.startswith("//"):
            errors.append(f"{label}: 站内资源不得使用协议相对路径 {raw[:80]!r}")
            continue
        if raw.startswith("/"):
            errors.append(f"{label}: 站内链接必须使用相对路径，不得以 / 开头: {raw[:80]!r}")
            continue
        path_part = raw.split("#", 1)[0].split("?", 1)[0]
        if not path_part:
            continue
        low_path = path_part.lower()
        if low_path.endswith(".md"):
            errors.append(f"{label}: 不得链接未发布的 .md 文件: {raw[:80]!r}")
            continue
        if any(bad in low_path for bad in ("docs/ui/prototype", "lowfi", "preview.png")):
            errors.append(f"{label}: 含旧原型资源路径: {raw[:80]!r}")
            continue
        resolved = os.path.normpath(os.path.join(base_dir, path_part))
        if not is_within(resolved, site_dir):
            errors.append(f"{label}: 链接解析到 site/ 之外: {raw[:80]!r}")
            continue
        if not os.path.isfile(resolved):
            errors.append(f"{label}: 站内链接目标不存在: {raw[:80]!r}")
    return errors


def extract_table_cells(text):
    tables = []
    for table_html in re.findall(
        r"<table\b[^>]*>[\s\S]*?</table>", text, re.IGNORECASE
    ):
        parsed_rows = []
        for row_html in re.findall(
            r"<tr\b[^>]*>([\s\S]*?)</tr>", table_html, re.IGNORECASE
        ):
            cells = [
                re.sub(
                    r"\s+",
                    " ",
                    html.unescape(re.sub(r"<[^>]+>", "", cell)),
                ).strip()
                for cell in re.findall(
                    r"<t[hd]\b[^>]*>([\s\S]*?)</t[hd]>", row_html, re.IGNORECASE
                )
            ]
            parsed_rows.append(cells)
        tables.append(parsed_rows)
    return tables


def check_overview(root, rows):
    errors = []
    path = os.path.join(root, "site", "research", "00-overview.html")
    label = "site/research/00-overview.html"
    if not os.path.isfile(path):
        return [f"缺少研究总览: {label}"]
    text = safe_read_text(path)
    if text is None:
        return [f"{label}: 无法读取研究总览"]
    if "100 种艺术风格总览与索引" not in text:
        errors.append(f"{label}: 缺少标题「100 种艺术风格总览与索引」")
    if not re.search(
        r"<h1\b[^>]*>[\s\S]*?100 种艺术风格总览与索引[\s\S]*?</h1>",
        text,
        re.IGNORECASE,
    ):
        errors.append(f"{label}: 缺少 <h1> 标题「100 种艺术风格总览与索引」")
    if "视频" in text:
        errors.append(f"{label}: 不得包含「视频」字样")
    for banned in ("10-research-method.html", "20-reference-projects.html"):
        if banned in text:
            errors.append(f"{label}: 不得引用已移除页面 {banned}")
    if 'class="toc"' not in text and "class='toc'" not in text:
        errors.append(f"{label}: 缺少目录 .toc")
    if "doc-actions" not in text:
        errors.append(f"{label}: 缺少底部操作入口 .doc-actions")
    hrefs = [value.strip() for value in extract_link_values(strip_comments(text))]
    style_links = []
    svg_links = []
    md_links = []
    for href in hrefs:
        if re.match(r"^[a-z][a-z0-9+.-]*:", href, re.IGNORECASE):
            continue
        path_part = href.split("#", 1)[0].split("?", 1)[0]
        if STYLE_PAGE_LINK_RE.match(path_part):
            style_links.append(path_part)
        if re.match(r"^\.\./svg/\d{3}-[a-z0-9-]+\.svg$", path_part):
            svg_links.append(path_part)
        if path_part.lower().endswith(".md"):
            md_links.append(path_part)
    expected_styles = [f"styles/{row['code']}-{row['slug']}.html" for row in rows]
    expected_svgs = [f"../svg/{row['code']}-{row['slug']}.svg" for row in rows]
    if len(style_links) != 100 or set(style_links) != set(expected_styles):
        missing = sorted(set(expected_styles) - set(style_links))
        extra = sorted(set(style_links) - set(expected_styles))
        errors.append(
            f"{label}: 风格阅读页链接应覆盖 100 个（缺少 {missing[:3]}，多余 {extra[:3]}）"
        )
    if len(svg_links) != 100 or set(svg_links) != set(expected_svgs):
        missing = sorted(set(expected_svgs) - set(svg_links))
        extra = sorted(set(svg_links) - set(expected_svgs))
        errors.append(
            f"{label}: SVG 链接应覆盖 100 个（缺少 {missing[:3]}，多余 {extra[:3]}）"
        )
    if md_links:
        errors.append(f"{label}: 含本地 .md 链接: {', '.join(md_links[:3])}")
    if "../index.html" not in hrefs:
        errors.append(f"{label}: 缺少返回画廊链接 ../index.html")
    else:
        target = os.path.normpath(os.path.join(os.path.dirname(path), "../index.html"))
        if not os.path.isfile(target):
            errors.append(f"{label}: 返回画廊链接目标不存在: ../index.html")
    expected_categories = Counter(row["category"] for row in rows)
    category_table = None
    for table in extract_table_cells(text):
        if table and table[0] == ["类别", "数量"]:
            category_table = table
            break
    if category_table is None:
        errors.append(f"{label}: 缺少分类统计表（类别 | 数量）")
    else:
        category_map = {}
        total_value = None
        for cells in category_table[1:]:
            if len(cells) != 2:
                continue
            name, count = cells
            if name == "合计":
                total_value = count
            else:
                category_map[name] = count
        expected_map = {name: str(count) for name, count in expected_categories.items()}
        if category_map != expected_map:
            errors.append(f"{label}: 分类统计数量与索引不一致")
        if total_value != str(len(rows)):
            errors.append(
                f"{label}: 分类统计合计应为 {len(rows)}，实际 {total_value!r}"
            )
    return errors


def check_style_page(root, row, rows):
    errors = []
    code = row["code"]
    slug = row["slug"]
    rel = f"research/styles/{code}-{slug}.html"
    path = os.path.join(root, "site", *rel.split("/"))
    text = safe_read_text(path)
    if text is None:
        return errors
    label = f"site/{rel}"
    expected_svg = f"../../svg/{code}-{slug}.svg"
    title_match = re.search(r"<title\b[^>]*>([\s\S]*?)</title>", text, re.IGNORECASE)
    title = html.unescape(title_match.group(1)).strip() if title_match else ""
    if code not in title or row["name_zh"] not in title:
        errors.append(
            f"{label}: <title> 应含编号 {code} 与中文名「{row['name_zh']}」，实际 {title!r}"
        )
    for field in ("name_en", "category"):
        if row[field] not in text:
            errors.append(f"{label}: 缺少元信息 {field}={row[field]!r}")
    if 'class="doc-meta"' not in text and "class='doc-meta'" not in text:
        errors.append(f"{label}: 缺少元信息容器 .doc-meta")
    meta_match = re.search(
        r'<div\b[^>]*class=["\'][^"\']*\bdoc-meta\b[^"\']*["\'][^>]*>([\s\S]*?)</header>',
        text,
        re.IGNORECASE,
    )
    if not meta_match:
        errors.append(f"{label}: 无法定位元信息 .doc-meta 区块")
    else:
        meta_html = meta_match.group(1)
        if "视频起始时间码" in meta_html:
            errors.append(f"{label}: 元信息不得含 视频起始时间码")
        meta_links = [value.strip() for value in extract_link_values(meta_html)]
        if expected_svg not in meta_links:
            errors.append(f"{label}: 元信息缺少 SVG 链接 {expected_svg}")
    figure_match = re.search(
        r'<figure\b[^>]*class=["\'][^"\']*\bdoc-svg\b[^"\']*["\'][^>]*>([\s\S]*?)</figure>',
        text,
        re.IGNORECASE,
    )
    if not figure_match:
        errors.append(f'{label}: 缺少 <figure class="doc-svg">')
    else:
        figure_html = figure_match.group(1)
        img_tags = re.findall(r"<img\b[^>]*>", figure_html, re.IGNORECASE)
        if not img_tags:
            errors.append(f"{label}: SVG 示例 figure 内缺少 <img>")
        else:
            img_srcs = [(attr_value(tag, "src") or "").strip() for tag in img_tags]
            if expected_svg not in img_srcs:
                errors.append(
                    f"{label}: SVG 示例 img src 应为 {expected_svg}，实际 {img_srcs!r}"
                )
        figure_links = [value.strip() for value in extract_link_values(figure_html)]
        if expected_svg not in figure_links:
            errors.append(f"{label}: SVG 示例 figure 内缺少指向 {expected_svg} 的链接")
    if 'id="sec-' not in text and "id='sec-" not in text:
        errors.append(f'{label}: 缺少 h2/h3 锚点 id="sec-…"')
    if 'href="#sec-' not in text and "href='#sec-" not in text:
        errors.append(f'{label}: 缺少目录锚点链接 href="#sec-…"')
    id_set = set(re.findall(r'\bid=["\'](sec-\d+)["\']', text))
    for target in re.findall(r'href=["\']#(sec-\d+)["\']', text):
        if target not in id_set:
            errors.append(f"{label}: 目录锚点 #{target} 无对应标题 id")
    position = row["index"] - 1
    prev_row = rows[position - 1] if position > 0 and position - 1 < len(rows) else None
    next_row = rows[position + 1] if 0 <= position + 1 < len(rows) else None
    prev_href = f"{prev_row['code']}-{prev_row['slug']}.html" if prev_row else None
    next_href = f"{next_row['code']}-{next_row['slug']}.html" if next_row else None
    pager_match = re.search(
        r'<nav\b[^>]*class=["\'][^"\']*doc-pager[^"\']*["\'][^>]*>([\s\S]*?)</nav>',
        text,
        re.IGNORECASE,
    )
    pager_html = pager_match.group(1) if pager_match else ""
    pager_anchors = re.findall(r"<a\b[^>]*>", pager_html, re.IGNORECASE)
    prev_links = []
    next_links = []
    for anchor in pager_anchors:
        class_attr = attr_value(anchor, "class") or ""
        href = (attr_value(anchor, "href") or "").strip()
        if "doc-pager__prev" in class_attr:
            prev_links.append(href)
        if "doc-pager__next" in class_attr:
            next_links.append(href)
    if prev_href is None:
        if prev_links or "doc-pager__prev" in text:
            errors.append(f"{label}: 首篇不应渲染上一篇链接")
    elif prev_links != [prev_href]:
        errors.append(f"{label}: 上一篇链接应为 {prev_href!r}，实际 {prev_links!r}")
    if next_href is None:
        if next_links or "doc-pager__next" in text:
            errors.append(f"{label}: 末篇不应渲染下一篇链接")
    elif next_links != [next_href]:
        errors.append(f"{label}: 下一篇链接应为 {next_href!r}，实际 {next_links!r}")
    allowed_pager = {href for href in (prev_href, next_href) if href}
    for anchor in pager_anchors:
        href = (attr_value(anchor, "href") or "").strip()
        if href not in allowed_pager:
            errors.append(f"{label}: 上下篇导航出现越界或异常链接 {href!r}")
    hrefs = {value.strip() for value in extract_link_values(strip_comments(text))}
    for expected_link in (
        "../../index.html",
        expected_svg,
        "../00-overview.html",
    ):
        if expected_link not in hrefs:
            errors.append(f"{label}: 缺少链接 {expected_link}")
            continue
        target = os.path.normpath(os.path.join(os.path.dirname(path), expected_link))
        if not os.path.isfile(target):
            errors.append(f"{label}: 链接目标不存在: {expected_link}")
    for forbidden_link in (
        "../../gallery/index.html",
        "10-research-method.html",
        "20-reference-projects.html",
    ):
        if forbidden_link in text:
            errors.append(f"{label}: 含已移除页面链接 {forbidden_link}")
    return errors


def check_site(root, rows):
    errors = []
    for rel in expected_site_pages(rows):
        errors.extend(check_site_page(root, rel))
    errors.extend(check_overview(root, rows))
    for row in rows:
        errors.extend(check_style_page(root, row, rows))
    errors.extend(check_site_css(root))
    return errors


def check_site_css(root):
    errors = []
    path = os.path.join(root, "site", "css", "site.css")
    rel = "site/css/site.css"
    if not os.path.isfile(path):
        return [f"缺少共享样式: {rel}"]
    text = safe_read_text(path)
    if text is None:
        return [f"{rel}: 无法读取共享样式"]
    if not text.strip():
        return [f"{rel}: 共享样式为空"]
    clean = re.sub(r"/\*[\s\S]*?\*/", "", text)
    if "@import" in clean.lower():
        errors.append(f"{rel}: 禁止 @import")
    if re.search(r"url\s*\(\s*[\"']?https?://", clean, re.IGNORECASE) or re.search(
        r"url\s*\(\s*[\"']?//", clean, re.IGNORECASE
    ):
        errors.append(f"{rel}: 禁止外部 url() 资源")
    if re.search(r"https?://", clean, re.IGNORECASE):
        errors.append(f"{rel}: 不应含 http(s):// 外链")
    return errors


def check_gallery(root, rows):
    errors = []
    path = os.path.join(root, "site", "index.html")
    rel = "site/index.html"
    if not os.path.isfile(path):
        return [f"缺少画廊: {rel}"]
    text = safe_read_text(path)
    if text is None:
        return [f"{rel}: 无法读取画廊"]
    script_match = re.search(
        r'(<script\b[^>]*\bid=["\']styles-data["\'][^>]*>)([\s\S]*?)</script>',
        text,
        re.IGNORECASE,
    )
    if not script_match:
        return [f'{rel}: 缺少 <script type="application/json" id="styles-data"> 内联 JSON']
    if (attr_value(script_match.group(1), "type") or "").strip().lower() != "application/json":
        errors.append(f'{rel}: styles-data 脚本缺少 type="application/json"')
    try:
        data = json.loads(script_match.group(2))
    except json.JSONDecodeError as exc:
        return errors + [f"{rel}: styles-data JSON 解析失败: {exc}"]
    if not isinstance(data, list) or len(data) != 100:
        errors.append(
            f"{rel}: styles-data 应为 100 条，实际 {len(data) if isinstance(data, list) else type(data)}"
        )
        return errors
    if not all(isinstance(item, dict) for item in data):
        errors.append(f"{rel}: styles-data 每条记录必须为对象")
        return errors
    expected_fields = {
        "index",
        "code",
        "name_zh",
        "name_en",
        "slug",
        "category",
        "svg",
        "doc",
    }
    base_dir = os.path.dirname(path)
    for item in data:
        if set(item.keys()) != expected_fields:
            errors.append(
                f"{rel}: 记录 {item.get('code', '?')} 字段集合应为 {sorted(expected_fields)}，实际 {sorted(item.keys())}"
            )
        if "preview" in item or "prototype" in item:
            errors.append(f"{rel}: 记录 {item.get('code', '?')} 不得含 preview/prototype 字段")
    sorted_data = sorted(data, key=lambda item: to_int(item.get("index")))
    for row, item in zip(rows, sorted_data):
        for key in ("index", "code", "name_zh", "name_en", "slug", "category"):
            if item.get(key) != row[key]:
                errors.append(
                    f"{rel}: 第 {row['code']} 条字段 {key}={item.get(key)!r} 与索引不一致"
                )
        expected_svg = f"svg/{row['code']}-{row['slug']}.svg"
        expected_doc = f"research/styles/{row['code']}-{row['slug']}.html"
        if item.get("svg") != expected_svg:
            errors.append(
                f"{rel}: 第 {row['code']} 条 svg 应为 {expected_svg!r}，实际 {item.get('svg')!r}"
            )
        elif not os.path.isfile(os.path.normpath(os.path.join(base_dir, expected_svg))):
            errors.append(f"{rel}: 第 {row['code']} 条 svg 文件不存在: {expected_svg}")
        if item.get("doc") != expected_doc:
            errors.append(
                f"{rel}: 第 {row['code']} 条 doc 应为 {expected_doc!r}，实际 {item.get('doc')!r}"
            )
        elif not os.path.isfile(os.path.normpath(os.path.join(base_dir, expected_doc))):
            errors.append(f"{rel}: 第 {row['code']} 条 doc 文件不存在: {expected_doc}")
    inputs = re.findall(r"<input\b[^>]*>", text, re.IGNORECASE)
    has_search = any(
        (attr_value(tag, "type") or "").strip().lower() == "search"
        or (attr_value(tag, "id") or "").strip().lower() == "search"
        for tag in inputs
    )
    if not has_search:
        errors.append(f'{rel}: 缺少搜索输入框（type="search" 或 id="search"）')
    if "aria-live" not in text:
        errors.append(f"{rel}: 缺少 aria-live 结果计数")
    category_values = {
        (attr_value(tag, "data-category") or "")
        for tag in re.findall(r"<button\b[^>]*>", text, re.IGNORECASE)
        if attr_value(tag, "data-category") is not None
    }
    expected_categories = {""} | {row["category"] for row in rows}
    missing_categories = sorted(expected_categories - category_values)
    if missing_categories:
        errors.append(f"{rel}: 分类筛选缺少类别按钮: {missing_categories}")
    no_comments = strip_comments(text)
    card_matches = list(
        re.finditer(
            r'(<article\b[^>]*\bclass=["\'][^"\']*\bcard\b[^"\']*["\'][^>]*>)([\s\S]*?)</article>',
            no_comments,
            re.IGNORECASE,
        )
    )
    if len(card_matches) != 100:
        errors.append(
            f'{rel}: 静态卡片应为 100 张 <article class="card">，实际 {len(card_matches)} 张'
        )
    if len(card_matches) == 100:
        for row, card_match in zip(rows, card_matches):
            tag = card_match.group(1)
            body = card_match.group(2)
            card_label = f"{rel}: 卡片 {row['code']}"
            expected_svg = f"svg/{row['code']}-{row['slug']}.svg"
            expected_doc = f"research/styles/{row['code']}-{row['slug']}.html"
            if (attr_value(tag, "data-category") or "") != row["category"]:
                errors.append(
                    f"{card_label}: data-category 应为 {row['category']!r}，实际 {attr_value(tag, 'data-category')!r}"
                )
            img_tags = re.findall(r"<img\b[^>]*>", body, re.IGNORECASE)
            if len(img_tags) != 1:
                errors.append(f"{card_label}: 卡片应恰有 1 个 <img>，实际 {len(img_tags)} 个")
            else:
                src = (attr_value(img_tags[0], "src") or "").strip()
                if src != expected_svg:
                    errors.append(f"{card_label}: 缩略图 src 应为 {expected_svg!r}，实际 {src!r}")
                elif not os.path.isfile(os.path.normpath(os.path.join(base_dir, src))):
                    errors.append(f"{card_label}: 缩略图文件不存在: {src}")
            card_hrefs = [
                html.unescape(value).strip()
                for value in re.findall(
                    r'<a\b[^>]*\bhref\s*=\s*(?:"([^"]*)"|\'([^\']*)\')',
                    body,
                    re.IGNORECASE,
                )
                for value in value
                if value
            ]
            if len(card_hrefs) != 2:
                errors.append(f"{card_label}: 卡片应恰有 2 个链接，实际 {len(card_hrefs)} 个")
            if expected_svg not in card_hrefs:
                errors.append(f"{card_label}: 缺少 SVG 链接 {expected_svg}")
            if expected_doc not in card_hrefs:
                errors.append(f"{card_label}: 缺少研究文档链接 {expected_doc}")
            if re.search(r"preview|prototype|lowfi|\.png", body, re.IGNORECASE):
                errors.append(f"{card_label}: 卡片含旧原型/preview 资源")
    for forbidden in (
        "参考视频来源",
        "视频起始时间码",
        "视频时间码",
        "BV1iV1jzqEM5",
        "bilibili.com",
        "gallery-source",
    ):
        if forbidden in text:
            errors.append(f"{rel}: 不得包含 {forbidden!r}")
    for bad in ("lowfi", "preview.png", "docs/ui/prototype"):
        if bad in text.lower():
            errors.append(f"{rel}: 含旧原型资源路径 {bad}")
    return errors


def check_reference_images(root, full):
    errors = []
    ignore_path = os.path.join(root, ".gitignore")
    ignore_text = safe_read_text(ignore_path)
    if ignore_text is None:
        errors.append("缺少 .gitignore")
    else:
        lines = [ln.strip() for ln in ignore_text.splitlines()]
        if "references/art-styles/" not in lines:
            errors.append(".gitignore 未忽略 references/art-styles/")
    ref_dir = os.path.join(root, "references", "art-styles")
    github_actions = os.environ.get("GITHUB_ACTIONS", "").strip().lower() in ("true", "1")
    if full:
        if not os.path.isdir(ref_dir):
            if not github_actions:
                errors.append("缺少本地参考原图目录 references/art-styles/")
        else:
            expected = [f"{i:03d}.webp" for i in range(1, 101)]
            actual = sorted(
                f for f in safe_list_dir(ref_dir) if os.path.isfile(os.path.join(ref_dir, f))
            )
            if actual != expected:
                errors.append(
                    f"references/art-styles/ 应有 100 个 001.webp–100.webp，实际 {len(actual)} 个"
                )
    if os.path.exists(os.path.join(root, ".git")):
        try:
            tracked = subprocess.run(
                ["git", "ls-files", "references/art-styles"],
                cwd=root,
                capture_output=True,
                text=True,
                check=True,
            ).stdout.strip()
            if tracked:
                errors.append("参考原图被 git 跟踪: " + tracked.splitlines()[0])
            ignored = subprocess.run(
                ["git", "check-ignore", "references/art-styles/001.webp"],
                cwd=root,
                capture_output=True,
                text=True,
            )
            if ignored.returncode != 0:
                errors.append("git check-ignore 未命中 references/art-styles/001.webp")
        except (OSError, subprocess.CalledProcessError) as exc:
            errors.append(f"git 检查失败: {exc}")
    return errors


def check_extra_files(root, rows):
    errors = []
    for name in ("00-overview.md", "10-research-method.md", "20-reference-projects.md"):
        if not os.path.isfile(os.path.join(root, "docs", "research", name)):
            errors.append(f"缺少顶部研究文档: docs/research/{name}")
    expected_slugs = [f"{row['code']}-{row['slug']}" for row in rows]
    styles_dir = os.path.join(root, "docs", "research", "styles")
    if not os.path.isdir(styles_dir):
        errors.append("缺少 docs/research/styles/ 目录")
    else:
        actual_md = sorted(f[:-3] for f in safe_list_dir(styles_dir) if f.endswith(".md"))
        if actual_md != expected_slugs:
            errors.append(
                f"docs/research/styles/ 研究文档与索引不一致（{len(actual_md)} vs 100）"
            )
    if not os.path.isfile(os.path.join(root, "docs", "ui", "DESIGN.md")):
        errors.append("缺少视觉规范文档: docs/ui/DESIGN.md")
    prototype_dir = os.path.join(root, "docs", "ui", "prototype")
    if os.path.exists(prototype_dir):
        errors.append("docs/ui/prototype/ 不应存在（低保真原型已移除）")
    site_root = os.path.join(root, "site")
    gallery_dir = os.path.join(site_root, "gallery")
    if os.path.exists(gallery_dir):
        errors.append("site/gallery/ 不应存在（画廊已提升为 site/index.html）")
    for gone in ("10-research-method.html", "20-reference-projects.html"):
        gone_path = os.path.join(site_root, "research", gone)
        if os.path.exists(gone_path):
            errors.append(f"site/research/{gone} 不应存在（内部文档不生成站点页面）")
    svg_dir = os.path.join(site_root, "svg")
    expected_svg_files = [f"{slug}.svg" for slug in expected_slugs]
    if not os.path.isdir(svg_dir):
        errors.append("缺少 site/svg/ 目录")
    else:
        actual_svg = sorted(safe_list_dir(svg_dir))
        if actual_svg != expected_svg_files:
            errors.append(
                f"site/svg/ 应只含索引对应的 100 个 SVG，实际 {len(actual_svg)} 项"
            )
    style_html_dir = os.path.join(site_root, "research", "styles")
    expected_html_files = [f"{slug}.html" for slug in expected_slugs]
    if not os.path.isdir(style_html_dir):
        errors.append("缺少 site/research/styles/ 目录")
    else:
        actual_html = sorted(safe_list_dir(style_html_dir))
        if actual_html != expected_html_files:
            errors.append(
                f"site/research/styles/ 应只含索引对应的 100 个 HTML，实际 {len(actual_html)} 个"
            )
    expected_pages = set(expected_site_pages(rows))
    if not os.path.isdir(site_root):
        errors.append("缺少 site/ 目录")
    else:
        actual_pages = set()
        for dirpath, dirnames, filenames in os.walk(site_root):
            dirnames.sort()
            for filename in sorted(filenames):
                if filename.lower().endswith(".html"):
                    rel = os.path.relpath(
                        os.path.join(dirpath, filename), site_root
                    ).replace(os.sep, "/")
                    actual_pages.add(rel)
        if actual_pages != expected_pages:
            extra = sorted(actual_pages - expected_pages)
            missing = sorted(expected_pages - actual_pages)
            details = []
            if extra:
                details.append(f"多余 {len(extra)} 个: {extra[:5]}")
            if missing:
                details.append(f"缺少 {len(missing)} 个: {missing[:5]}")
            errors.append(
                f"site/ 下全部 HTML 应为 102 个预期页面，实际 {len(actual_pages)} 个（{'；'.join(details)}）"
            )
    return errors


def check_build_drift(root):
    script = os.path.join(root, "scripts", "build_site.py")
    if not os.path.isfile(script):
        return [f"缺少站点构建脚本: {script}"]
    try:
        proc = subprocess.run(
            [sys.executable, script, "--root", root, "--check"],
            cwd=root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as exc:
        return [f"运行 build_site.py --check 失败: {exc}"]
    if proc.returncode == 0:
        return []
    errors = [f"站点生成物与源不一致（build_site.py --check 返回 {proc.returncode}）"]
    output = (proc.stdout or "") + (proc.stderr or "")
    lines = [line.rstrip() for line in output.splitlines() if line.strip()]
    if lines:
        for line in lines:
            errors.append(f"build_site.py --check: {line}")
    else:
        errors.append("build_site.py --check 无输出")
    return errors


def parse_range(value):
    m = re.fullmatch(r"(\d{3})-(\d{3})", value)
    if not m:
        raise argparse.ArgumentTypeError("格式应为 NNN-MMM，例如 001-010")
    a, b = to_int(m.group(1)), to_int(m.group(2))
    if not (1 <= a <= b <= 100):
        raise argparse.ArgumentTypeError("范围应在 001–100 内且起点≤终点")
    return a, b


def main():
    reconfigure = getattr(sys.stdout, "reconfigure", None)
    if reconfigure is not None:
        with contextlib.suppress(AttributeError, OSError):
            reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=os.getcwd())
    parser.add_argument("--range", dest="rng", type=parse_range)
    parser.add_argument("--docs-only", action="store_true")
    args = parser.parse_args()
    root = os.path.abspath(args.root)
    rows, errors = parse_overview(root)
    if args.rng:
        lo, hi = args.rng
        targets = [r for r in rows if lo <= r["index"] <= hi]
    else:
        targets = rows
    full_mode = not args.rng and not args.docs_only
    range_mode = bool(args.rng) and not args.docs_only
    for row in targets:
        errors.extend(check_doc(root, row))
        if not args.docs_only:
            errors.extend(check_svg(root, row))
            if range_mode:
                rel = f"research/styles/{row['code']}-{row['slug']}.html"
                errors.extend(check_site_page(root, rel))
                errors.extend(check_style_page(root, row, rows))
    if args.docs_only:
        pass
    elif full_mode:
        errors.extend(check_site(root, rows))
        errors.extend(check_gallery(root, rows))
        errors.extend(check_extra_files(root, rows))
        errors.extend(check_reference_images(root, True))
        errors.extend(check_build_drift(root))
    else:
        errors.extend(check_reference_images(root, False))
    if errors:
        print(f"FAIL: {len(errors)} 个问题")
        for e in errors[:200]:
            print(" -", e)
        if len(errors) > 200:
            print(f" ... 其余 {len(errors) - 200} 条省略")
        return 1
    scope = "全量" if not args.rng else f"{args.rng[0]:03d}-{args.rng[1]:03d}"
    print(f"PASS: {scope} 共 {len(targets)} 个风格校验通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
