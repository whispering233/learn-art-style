#!/usr/bin/env python3
import argparse
import contextlib
import json
import os
import re
import subprocess
import sys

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
ALLOWED_URL_PREFIXES = (
    "http://www.w3.org/2000/svg",
    "http://www.w3.org/1999/xlink",
    "http://www.w3.org/1999/xhtml",
)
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
FORBIDDEN_HTML_TAG_RE = re.compile(
    r"<\s*(img|canvas|iframe|video|audio|object|embed)\b", re.IGNORECASE
)
URL_RE = re.compile(r"https?://[^\s\"'<>)]+")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")
STYLE_ROW_RE = re.compile(
    r"^\|\s*(\d{3})\s*\|\s*\[([^\]]+)\]\(styles/(\d{3})-([a-z0-9-]+)\.md\)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(\d{2}:\d{2})\s*\|\s*(.*?)\s*\|\s*$"
)


def safe_read_text(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError):
        return None


def safe_read_bytes(path, size):
    try:
        with open(path, "rb") as fh:
            return fh.read(size)
    except OSError:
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


def url_errors(text, rel):
    errs = []
    for u in URL_RE.findall(text):
        cleaned = u.rstrip(".,;]）)")
        if cleaned.startswith(ALLOWED_URL_PREFIXES):
            continue
        errs.append(f"{rel}: 含外部 URL {cleaned[:80]}")
    return errs


def check_png(path, rel):
    errors = []
    if not os.path.isfile(path):
        return [f"缺少 preview.png: {rel}"]
    head = safe_read_bytes(path, 24)
    if head is None or len(head) < 24:
        return [f"{rel}: 无法读取 PNG"]
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return [f"{rel}: 不是合法 PNG"]
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != (1280, 720):
        errors.append(f"{rel}: 尺寸应为 1280×720，实际 {width}×{height}")
    size = safe_size(path)
    if size < 8000:
        errors.append(f"{rel}: 文件过小（{size} B），疑似空白/纯色")
    try:
        from PIL import Image, ImageStat

        im = Image.open(path).convert("L")
        stat = ImageStat.Stat(im.resize((64, 36)))
        if stat.stddev and stat.stddev[0] < 3.0:
            errors.append(f"{rel}: 灰度标准差过低（{stat.stddev[0]:.2f}），疑似纯色/空白")
    except ImportError:
        pass
    except Exception as exc:
        errors.append(f"{rel}: 读取 PNG 像素失败: {exc}")
    return errors


def check_html(root, row):
    errors = []
    base = os.path.join(root, "docs", "ui", "prototype", "lowfi", f"{row['code']}-{row['slug']}")
    html_path = os.path.join(base, "index.html")
    png_path = os.path.join(base, "preview.png")
    rel = os.path.relpath(html_path, root)
    if not os.path.isfile(html_path):
        return [f"缺少 HTML 原型: {rel}"]
    text = safe_read_text(html_path)
    if text is None:
        return [f"{rel}: 无法读取 HTML 原型"]
    label = f"{row['code']} · {row['name_zh']} / {row['name_en']}"
    if label not in text:
        errors.append(f"{rel}: 缺少精确标签文本「{label}」")
    if not re.search(r"<html[^>]*lang=[\"']zh-CN[\"']", text, re.IGNORECASE):
        errors.append(f"{rel}: 缺少 <html lang=\"zh-CN\">")
    if not re.search(r"<title>[^<]*" + re.escape(row["code"]) + r"[^<]*</title>", text):
        errors.append(f"{rel}: <title> 缺少编号 {row['code']}")
    if not re.search(r"<meta[^>]*name=[\"']description[\"']", text, re.IGNORECASE):
        errors.append(f"{rel}: 缺少 meta description")
    if "role=\"img\"" not in text and "role='img'" not in text:
        errors.append(f"{rel}: 缺少 role=\"img\"")
    if "aria-label" not in text:
        errors.append(f"{rel}: 缺少 aria-label")
    m = FORBIDDEN_HTML_TAG_RE.search(text)
    if m:
        errors.append(f"{rel}: 含禁止标签 <{m.group(1)}>")
    if re.search(r"<\s*link\b", text, re.IGNORECASE):
        errors.append(f"{rel}: 禁止 <link> 外链/样式引用")
    if re.search(r"<\s*script[^>]*\bsrc\s*=", text, re.IGNORECASE):
        errors.append(f"{rel}: 禁止外部 <script src>")
    if re.search(r"data\s*:\s*image", text, re.IGNORECASE):
        errors.append(f"{rel}: 禁止位图 data URI")
    if "@import" in text:
        errors.append(f"{rel}: 禁止 @import")
    for pat, name in (
        (r"@keyframes", "@keyframes"),
        (r"(?<![-\w])animation\s*:", "animation"),
        (r"(?<![-\w])transition\s*:", "transition"),
    ):
        if re.search(pat, text, re.IGNORECASE):
            errors.append(f"{rel}: 禁止动画相关样式 {name}")
    has_box = (
        re.search(r"width\s*:\s*1280px", text)
        and re.search(r"height\s*:\s*720px", text)
    )
    if not (
        has_box
        or 'viewBox="0 0 1280 720"' in text
        or "viewBox='0 0 1280 720'" in text
    ):
        errors.append(f"{rel}: 缺少 1280×720 画板声明（width:1280px/height:720px 或 viewBox）")
    errors.extend(url_errors(text, rel))
    errors.extend(check_png(png_path, os.path.relpath(png_path, root)))
    return errors


def local_name(tag):
    return tag.split("}")[-1] if "}" in tag else tag


def check_svg(root, row):
    errors = []
    path = os.path.join(root, "docs", "ui", "prototype", "svg", f"{row['code']}-{row['slug']}.svg")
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
    for el in root_el.iter():
        name = local_name(el.tag)
        if name == "title" and title is None:
            title = (el.text or "").strip()
        if name == "desc" and desc is None:
            desc = (el.text or "").strip()
        if name in FORBIDDEN_SVG_TAGS:
            errors.append(f"{rel}: 禁止元素 <{name}>")
        if name in ("path", "rect", "circle", "ellipse", "polygon", "polyline", "line"):
            drawing += 1
        for k, v in el.attrib.items():
            ak = local_name(k)
            if ak == "href" and not v.strip().startswith("#"):
                errors.append(f"{rel}: href 只允许内部引用 #id，实际 {v[:60]}")
            if re.search(r"https?://|data:image", v):
                errors.append(f"{rel}: 属性 {ak} 含外链/位图数据")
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


def check_gallery(root, rows):
    errors = []
    path = os.path.join(root, "docs", "ui", "prototype", "index.html")
    rel = os.path.relpath(path, root)
    if not os.path.isfile(path):
        return [f"缺少画廊: {rel}"]
    text = safe_read_text(path)
    if text is None:
        return [f"{rel}: 无法读取画廊"]
    m = re.search(
        r"<script[^>]*id=[\"']styles-data[\"'][^>]*>([\s\S]*?)</script>", text
    )
    if not m:
        return [f"{rel}: 缺少 <script id=\"styles-data\"> 内联 JSON"]
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError as exc:
        return [f"{rel}: styles-data JSON 解析失败: {exc}"]
    if not isinstance(data, list) or len(data) != 100:
        errors.append(
            f"{rel}: styles-data 应为 100 条，实际 {len(data) if isinstance(data, list) else type(data)}"
        )
        return errors
    base_dir = os.path.dirname(path)
    for row, item in zip(rows, sorted(data, key=lambda x: to_int(x.get("index"))), strict=True):
        for k in ("index", "code", "name_zh", "name_en", "slug", "category"):
            if item.get(k) != row[k]:
                errors.append(f"{rel}: 第 {row['code']} 条字段 {k}={item.get(k)!r} 与索引不一致")
        for k, expected in (
            ("preview", f"lowfi/{row['code']}-{row['slug']}/preview.png"),
            ("svg", f"svg/{row['code']}-{row['slug']}.svg"),
            ("prototype", f"lowfi/{row['code']}-{row['slug']}/index.html"),
            ("doc", f"../../research/styles/{row['code']}-{row['slug']}.md"),
        ):
            p = item.get(k)
            resolved = os.path.normpath(os.path.join(base_dir, p)) if isinstance(p, str) else ""
            if p != expected:
                errors.append(f"{rel}: 第 {row['code']} 条 {k} 路径应为 {expected}，实际 {p!r}")
            elif not os.path.isfile(resolved):
                errors.append(f"{rel}: 第 {row['code']} 条 {k} 文件不存在: {p}")
    if not re.search(
        r"<input[^>]*type=[\"']search[\"']|<input[^>]*id=[\"']search", text, re.IGNORECASE
    ):
        errors.append(f"{rel}: 缺少搜索输入框")
    if "aria-live" not in text:
        errors.append(f"{rel}: 缺少 aria-live 结果计数")
    if re.search(r"<\s*script[^>]*\bsrc\s*=", text, re.IGNORECASE):
        errors.append(f"{rel}: 禁止外部脚本")
    if re.search(r"<\s*link[^>]*href=[\"']https?://", text, re.IGNORECASE):
        errors.append(f"{rel}: 禁止外链样式/字体")
    if re.search(r"<\s*img[^>]*src=[\"']https?://", text, re.IGNORECASE):
        errors.append(f"{rel}: 禁止外链图片")
    if "fetch(" in text:
        errors.append(f"{rel}: 禁止运行时 fetch()")
    for u in URL_RE.findall(text):
        cleaned = u.rstrip(".,;]）)")
        if cleaned.startswith(ALLOWED_URL_PREFIXES):
            continue
        if "bilibili.com/video/BV1iV1jzqEM5" in cleaned:
            continue
        if re.search(r"src\s*=\s*[\"']?" + re.escape(cleaned), text):
            errors.append(f"{rel}: 含外部资源 URL {cleaned[:80]}")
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
    if full:
        if not os.path.isdir(ref_dir):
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
    if os.path.isdir(os.path.join(root, ".git")):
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
    expected_slugs = [f"{r['code']}-{r['slug']}" for r in rows]
    styles_dir = os.path.join(root, "docs", "research", "styles")
    if os.path.isdir(styles_dir):
        actual = sorted(f[:-3] for f in safe_list_dir(styles_dir) if f.endswith(".md"))
        if actual != expected_slugs:
            errors.append(f"docs/research/styles/ 文件与索引不一致（{len(actual)} vs 100）")
    lowfi_dir = os.path.join(root, "docs", "ui", "prototype", "lowfi")
    if os.path.isdir(lowfi_dir):
        actual = sorted(
            d for d in safe_list_dir(lowfi_dir) if os.path.isdir(os.path.join(lowfi_dir, d))
        )
        if actual != expected_slugs:
            errors.append(f"docs/ui/prototype/lowfi/ 目录与索引不一致（{len(actual)} vs 100）")
    svg_dir = os.path.join(root, "docs", "ui", "prototype", "svg")
    if os.path.isdir(svg_dir):
        actual = sorted(f[:-4] for f in safe_list_dir(svg_dir) if f.endswith(".svg"))
        if actual != expected_slugs:
            errors.append(f"docs/ui/prototype/svg/ 文件与索引不一致（{len(actual)} vs 100）")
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
    for row in targets:
        errors.extend(check_doc(root, row))
        if not args.docs_only:
            errors.extend(check_html(root, row))
            errors.extend(check_svg(root, row))
    if args.docs_only:
        pass
    elif not args.rng:
        errors.extend(check_gallery(root, rows))
        errors.extend(check_reference_images(root, True))
        errors.extend(check_extra_files(root, rows))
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
