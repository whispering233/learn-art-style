#!/usr/bin/env python3
import argparse
import contextlib
import difflib
import html
import os
import re
import sys
from collections import Counter

import mistune
from mistune.renderers.html import HTMLRenderer

AUTHOR = "deepseek-v4.1-flash-1214"
AUTHOR_STATEMENT = f"本项目由 {AUTHOR} 调研分析与绘制。"
SITE_NAME = "艺术风格图鉴"

STYLE_ROW_RE = re.compile(
    r"^\|\s*(\d{3})\s*\|\s*\[([^\]]+)\]\(styles/(\d{3})-([a-z0-9-]+)\.md\)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(\d{2}:\d{2})\s*\|\s*(.*?)\s*\|\s*$"
)
VIDEO_TIMECODE_TOKEN = r"(?:对应视频时间码|视频起始时间码|视频时间码|视频时间|时间码)\s*\d{1,2}[:：]\d{2}"

FORBIDDEN_TEXT = (
    "参考视频来源",
    "视频起始时间码",
    "视频起始",
    "视频时间码",
    "视频时间",
    "视频原句",
    "视频句",
    "视频说",
    "视频主持形象",
    "视频索引",
    "视频参考",
    "参考视频",
    "来源视频",
    "原句",
    "BV1iV1jzqEM5",
    "bilibili.com",
    "参考原图",
    "参考原图精读",
    "视频参考原图",
    "原图精读",
    "参考图",
    "原图",
    "references/art-styles",
    ".webp",
    "docs/research",
    "docs/design",
    "docs/ui",
    "docs/docs-map",
    "site/svg",
    "site/research",
    "scripts/build_site.py",
    "scripts/validate.py",
    "scripts/build_package.py",
    ".github/",
    "AGENTS.md",
    "source_check",
    "researcher",
    "不入库",
    "不嵌入",
    "不提交",
    "本地分析",
    "本地观察",
    "产物中引用",
    "不在产物",
    "校验脚本",
    "shell 工具",
)

GALLERY_SCRIPT = """(function () {
  var searchInput = document.getElementById('gallery-search');
  var grid = document.getElementById('gallery-grid');
  var countOutput = document.getElementById('result-count');
  var emptyState = document.getElementById('empty-state');
  var clearButton = document.getElementById('clear-filters');
  var emptyClearButton = document.getElementById('empty-clear');
  var chipButtons = Array.from(document.querySelectorAll('.chip'));
  if (!searchInput || !grid) {
    return;
  }
  var cards = Array.from(grid.querySelectorAll('.card'));
  var total = cards.length;
  var activeCategory = '';

  function cardMatches(card, query) {
    if (activeCategory && card.getAttribute('data-category') !== activeCategory) {
      return false;
    }
    if (!query) {
      return true;
    }
    return (card.getAttribute('data-search') || '').toLowerCase().indexOf(query) !== -1;
  }

  function applyFilters() {
    var query = searchInput.value.trim().toLowerCase();
    var visible = 0;
    cards.forEach(function (card) {
      if (cardMatches(card, query)) {
        card.hidden = false;
        visible += 1;
      } else {
        card.hidden = true;
      }
    });
    if (countOutput) {
      countOutput.textContent = '显示 ' + visible + ' / ' + total;
    }
    if (emptyState) {
      emptyState.hidden = visible !== 0;
    }
  }

  function setCategory(category) {
    activeCategory = category;
    chipButtons.forEach(function (chip) {
      var pressed = (chip.getAttribute('data-category') || '') === category;
      chip.setAttribute('aria-pressed', pressed ? 'true' : 'false');
    });
  }

  function clearAll() {
    searchInput.value = '';
    setCategory('');
    applyFilters();
  }

  searchInput.addEventListener('input', applyFilters);
  if (clearButton) {
    clearButton.addEventListener('click', clearAll);
  }
  if (emptyClearButton) {
    emptyClearButton.addEventListener('click', function () {
      clearAll();
      searchInput.focus();
    });
  }
  chipButtons.forEach(function (chip) {
    chip.addEventListener('click', function () {
      setCategory(chip.getAttribute('data-category') || '');
      applyFilters();
    });
  });
  document.addEventListener('keydown', function (event) {
    var target = event.target;
    var tag = target && target.tagName ? target.tagName.toLowerCase() : '';
    var editing = tag === 'input' || tag === 'textarea' || (target && target.isContentEditable);
    if (event.key === '/' && !editing) {
      event.preventDefault();
      searchInput.focus();
      searchInput.select();
    } else if (event.key === 'Escape') {
      if (searchInput.value !== '' || activeCategory !== '') {
        event.preventDefault();
        clearAll();
      }
    }
  });
  applyFilters();
})();
"""


class BuildError(Exception):
    pass


def esc(value):
    return html.escape(str(value), quote=True)


def safe_read_text(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError):
        return None


def to_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def parse_overview(root):
    path = os.path.join(root, "docs", "research", "00-overview.md")
    text = safe_read_text(path)
    if text is None:
        raise BuildError(f"无法读取索引文件: {path}")
    rows = []
    for line in text.splitlines():
        m = STYLE_ROW_RE.match(line)
        if not m:
            continue
        code, name_zh, code2, slug, name_en, category, _timecode, _video_desc = m.groups()
        if code != code2:
            raise BuildError(f"索引行编号不一致: {line}")
        rows.append(
            {
                "index": to_int(code),
                "code": code,
                "name_zh": name_zh,
                "name_en": name_en,
                "slug": slug,
                "category": category,
            }
        )
    if len(rows) != 100:
        raise BuildError(f"索引应有 100 行，实际 {len(rows)} 行")
    if [r["code"] for r in rows] != [f"{i:03d}" for i in range(1, 101)]:
        raise BuildError("索引编号应为 001–100 连续且不重复")
    slugs = [r["slug"] for r in rows]
    if len(set(slugs)) != len(slugs):
        raise BuildError("索引中存在重复 slug")
    return rows


def split_front_matter(text):
    text = text.lstrip("\ufeff")
    if not text.startswith("---"):
        return None, text
    lines = text.split("\n")
    if lines[0].strip() != "---":
        return None, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, text
    fm = {}
    for line in lines[1:end]:
        if ":" in line:
            key, value = line.split(":", 1)
            fm[key.strip()] = value.strip().strip('"').strip("'")
    return fm, "\n".join(lines[end + 1 :])


def plain_text(fragment):
    stripped = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(stripped)).strip()


def rewrite_md_link(url):
    if not url or url.startswith(("#", "/", "//")):
        return url
    if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url):
        return url
    path, hash_sep, fragment = url.partition("#")
    path_only, query_sep, query = path.partition("?")
    if path_only.lower().endswith(".md"):
        path_only = path_only[:-3] + ".html"
    query_part = query_sep + query if query_sep else ""
    fragment_part = hash_sep + fragment if hash_sep else ""
    return path_only + query_part + fragment_part


def render_table_cell(renderer, text, align=None, head=False):
    tag = "th" if head else "td"
    cls = f' class="align-{align}"' if align else ""
    return f"<{tag}{cls}>{text}</{tag}>\n"


class SiteRenderer(HTMLRenderer):
    def __init__(self):
        super().__init__(escape=True)
        self.headings = []
        self._heading_counter = 0

    def heading(self, text, level, **attrs):
        if level in (2, 3):
            self._heading_counter += 1
            heading_id = f"sec-{self._heading_counter}"
            self.headings.append(
                {"id": heading_id, "level": level, "text": plain_text(text)}
            )
            return f'<h{level} id="{heading_id}">{text}</h{level}>\n'
        return super().heading(text, level, **attrs)

    def link(self, text, url, title=None):
        return super().link(text, rewrite_md_link(url), title)

    def table(self, text):
        return (
            '<div class="table-scroll" tabindex="0" role="region" aria-label="表格，可横向滚动">\n'
            "<table>\n"
            + text
            + "</table>\n</div>\n"
        )


def render_markdown(markdown_text):
    renderer = SiteRenderer()
    md = mistune.create_markdown(renderer=renderer, plugins=["table"], escape=True)
    if md is None:
        raise BuildError("无法初始化 Markdown 渲染器")
    renderer_api = getattr(md, "renderer", None)
    if renderer_api is None:
        raise BuildError("无法初始化 Markdown 渲染器")
    renderer_api.register("table_cell", render_table_cell)
    body_html = md(markdown_text)
    return body_html, renderer.headings


def strip_leading_h1(body):
    return re.sub(r"^\s*#\s+[^\n]*(?:\n+|$)", "", body, count=1)


def strip_video_timecode_info(markdown_text):
    text = re.sub(r"（\s*\d{1,2}:\d{2}\s*）", "", markdown_text)
    text = re.sub(r"视频在\s*\d{1,2}:\d{2}\s*", "视频", text)
    text = re.sub(r"[，,；;]\s*" + VIDEO_TIMECODE_TOKEN, "", text)
    text = re.sub(VIDEO_TIMECODE_TOKEN + r"[，,]\s*", "", text)
    text = re.sub(VIDEO_TIMECODE_TOKEN + r"。?", "", text)
    text = re.sub(r"([，,；;])。", "。", text)
    text = re.sub(r"。。+", "。", text)
    return text


def neutralize_video_attributions(markdown_text):
    replacements = (
        ("视频原句", "提示语"),
        ("视频句", "提示语"),
        ("视频说法", "提示语说法"),
        ("视频说", "提示语"),
        ("视频以", "提示语以"),
        ("视频为便于识别", "索引提示为便于识别"),
        ("视频主持形象", "额外动漫角色"),
        ("视频索引", "索引"),
        ("原句", "提示语"),
    )
    text = markdown_text
    for old, new in replacements:
        text = text.replace(old, new)
    return text


def neutralize_reference_terms(markdown_text):
    text = markdown_text.replace("参考原图精读", "视觉示例细读")
    text = text.replace("视频参考原图", "视觉示例")
    text = text.replace("原图精读", "视觉示例细读")
    text = text.replace("参考原图", "视觉示例")
    text = text.replace("参考图", "视觉示例")
    text = re.sub(r"references/art-styles(?:/[A-Za-z0-9._-]+)?", "视觉示例", text)
    text = re.sub(r"[A-Za-z0-9._/-]*\.webp", "视觉示例", text)
    text = text.replace("原图", "视觉示例")
    return text


def md_cell(value):
    return str(value).replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def category_stats(rows):
    counts = Counter(row["category"] for row in rows)
    first_seen = list(dict.fromkeys(row["category"] for row in rows))
    ordered = sorted(counts.items(), key=lambda item: (-item[1], first_seen.index(item[0])))
    return ordered


def site_paths(prefix):
    return {
        "home": prefix + "index.html",
        "gallery": prefix + "index.html",
        "overview": prefix + "research/00-overview.html",
        "css": prefix + "css/site.css",
    }


def render_header(paths, current):
    def nav_item(key, label):
        cur = ' aria-current="page"' if current == key else ""
        return f'<li><a href="{paths[key]}"{cur}>{label}</a></li>'

    return (
        '<header class="site-header">\n'
        '  <div class="wrap site-header__inner">\n'
        f'    <a class="site-brand" href="{paths["home"]}">{SITE_NAME}</a>\n'
        '    <nav class="site-nav" aria-label="站点导航">\n'
        "      <ul>\n"
        f"        {nav_item('gallery', '画廊')}\n"
        f"        {nav_item('overview', '研究总览')}\n"
        "      </ul>\n"
        "    </nav>\n"
        "  </div>\n"
        "</header>"
    )


def render_footer():
    return (
        '<footer class="site-footer">\n'
        '  <div class="wrap site-footer__inner">\n'
        f'    <p class="site-footer__statement">{esc(AUTHOR_STATEMENT)}</p>\n'
        "  </div>\n"
        "</footer>"
    )


def render_page(meta, prefix, current, main_html, scripts=""):
    title, description = meta
    paths = site_paths(prefix)
    script_block = f"{scripts}" if scripts else ""
    return (
        "<!doctype html>\n"
        '<html lang="zh-CN">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{esc(title)}</title>\n"
        f'<meta name="description" content="{esc(description)}">\n'
        f'<meta name="author" content="{AUTHOR}">\n'
        f'<link rel="stylesheet" href="{paths["css"]}">\n'
        "</head>\n"
        "<body>\n"
        f"{render_header(paths, current)}\n"
        f"{main_html}\n"
        f"{render_footer()}\n"
        f"{script_block}"
        "</body>\n"
        "</html>\n"
    )


def render_toc(headings, include_h3):
    items = [
        h for h in headings if h["level"] == 2 or (include_h3 and h["level"] == 3)
    ]
    if not items:
        return ""
    lis = []
    for h in items:
        lis.append(
            f'        <li class="toc__item toc__item--level-{h["level"]}">'
            f'<a href="#{h["id"]}">{esc(h["text"])}</a></li>'
        )
    return (
        '<details class="toc" open>\n'
        '  <summary class="toc__summary">目录</summary>\n'
        '  <nav class="toc__nav" aria-label="本文目录">\n'
        '    <ol class="toc__list">\n'
        + "\n".join(lis)
        + "\n    </ol>\n"
        "  </nav>\n"
        "</details>"
    )


def render_overview(rows):
    categories = category_stats(rows)
    lines = [
        "本页是 100 种风格的索引：编号、中文名、英文名、分类，以及对应的研究文档与 SVG 示例。",
        "",
        "## 分类统计",
        "",
        "| 类别 | 数量 |",
        "| :--- | ---: |",
    ]
    for name, count in categories:
        lines.append(f"| {md_cell(name)} | {count} |")
    lines.append("| **合计** | **100** |")
    lines.append("")
    lines.append("分类仅作检索与画廊筛选，不是学术分类定论。")
    lines.append("")
    lines.append("## 100 种风格索引")
    lines.append("")
    lines.append("| 编号 | 中文名（研究文档） | English | 分类 | SVG 示例 |")
    lines.append("| :--- | :--- | :--- | :--- | :---: |")
    for row in rows:
        code = row["code"]
        slug = row["slug"]
        lines.append(
            f'| {code} | [{md_cell(row["name_zh"])}](styles/{code}-{slug}.html)'
            f' | {md_cell(row["name_en"])} | {md_cell(row["category"])}'
            f' | [查看 SVG](../svg/{code}-{slug}.svg) |'
        )
    body = "\n".join(lines) + "\n"
    body_html, headings = render_markdown(body)
    toc_html = render_toc(headings, include_h3=True)
    main_html = (
        '<main class="wrap" id="main">\n'
        '  <div class="doc-layout">\n'
        '    <aside class="doc-sidebar" aria-label="文档目录">\n'
        f"{toc_html}\n"
        "    </aside>\n"
        '    <article class="doc">\n'
        '      <header class="doc__header">\n'
        '        <p class="doc__eyebrow">研究文档</p>\n'
        '        <h1 class="doc__title">100 种艺术风格总览与索引</h1>\n'
        "      </header>\n"
        f'      <div class="prose">\n{body_html}      </div>\n'
        '      <nav class="doc-actions" aria-label="站点导航">\n'
        '        <a href="../index.html">返回画廊</a>\n'
        "      </nav>\n"
        "    </article>\n"
        "  </div>\n"
        "</main>"
    )
    return render_page(
        (
            "100 种艺术风格总览与索引 · 100 种艺术风格",
            "100 种艺术风格总览与唯一索引：编号、中英文名、分类、研究文档与 SVG 示例链接。",
        ),
        prefix="../",
        current="overview",
        main_html=main_html,
    )


def render_gallery_card(row):
    code = esc(row["code"])
    name_zh = esc(row["name_zh"])
    name_en = esc(row["name_en"])
    category = esc(row["category"])
    svg_path = f'svg/{row["code"]}-{row["slug"]}.svg'
    doc_path = f'research/styles/{row["code"]}-{row["slug"]}.html'
    search_fields = [row["code"], row["name_zh"], row["name_en"], row["category"], row["slug"]]
    search_text = esc(" ".join(search_fields).lower())
    return (
        f'    <article class="card" data-category="{category}" data-search="{search_text}">\n'
        '      <div class="card__thumb">\n'
        f'        <img src="{svg_path}" loading="lazy" decoding="async" '
        f'width="1280" height="720" alt="{code} {name_zh} SVG 示例">\n'
        "      </div>\n"
        '      <div class="card__body">\n'
        f'        <h2 class="card__title"><span class="card__code">{code}</span> '
        f'<span class="card__zh">{name_zh}</span></h2>\n'
        f'        <p class="card__en" lang="en">{name_en}</p>\n'
        f'        <p class="card__meta"><span class="tag">{category}</span></p>\n'
        '        <ul class="card__links">\n'
        f'          <li><a href="{svg_path}">打开 SVG</a></li>\n'
        f'          <li><a href="{doc_path}">阅读研究文档</a></li>\n'
        "        </ul>\n"
        "      </div>\n"
        "    </article>"
    )


def render_gallery(rows):
    categories = category_stats(rows)
    cards_html = "\n".join(render_gallery_card(row) for row in rows)
    chips = ['      <button type="button" class="chip" data-category="" aria-pressed="true">全部</button>']
    for name, _count in categories:
        chips.append(
            f'      <button type="button" class="chip" data-category="{esc(name)}" aria-pressed="false">{esc(name)}</button>'
        )
    chips_html = "\n".join(chips)
    main_html = (
        '<main class="wrap gallery" id="main">\n'
        '  <header class="gallery-head">\n'
        '    <h1 class="gallery-title">100 种艺术风格 · 调研与 SVG 图鉴</h1>\n'
        '    <p class="gallery-lede">100 篇研究文档 · 100 张 SVG 示例</p>\n'
        f'    <p class="gallery-author">{esc(AUTHOR_STATEMENT)}</p>\n'
        "  </header>\n"
        '  <div class="toolbar">\n'
        '    <div class="toolbar__row">\n'
        '      <div class="search">\n'
        '        <label class="search__label" for="gallery-search">搜索</label>\n'
        '        <div class="search__control">\n'
        '          <svg class="search__icon" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
        '<circle cx="11" cy="11" r="6" fill="none" stroke="currentColor" stroke-width="2"></circle>'
        '<line x1="15.5" y1="15.5" x2="21" y2="21" stroke="currentColor" stroke-width="2" stroke-linecap="round"></line>'
        "</svg>\n"
        '          <input id="gallery-search" class="search__input" type="search" '
        'placeholder="搜索编号、中文名、英文名、分类" aria-label="搜索编号、中文名、英文名、分类" '
        'autocomplete="off" spellcheck="false">\n'
        "        </div>\n"
        '        <button type="button" class="button button--ghost" id="clear-filters">清除</button>\n'
        "      </div>\n"
        '      <p class="toolbar__count" id="result-count" role="status" aria-live="polite" aria-atomic="true">显示 100 / 100</p>\n'
        "    </div>\n"
        '    <div class="chips" role="group" aria-label="按分类筛选">\n'
        f"{chips_html}\n"
        "    </div>\n"
        "  </div>\n"
        '  <section class="gallery-grid" id="gallery-grid" aria-label="风格卡片">\n'
        f"{cards_html}\n"
        "  </section>\n"
        '  <div class="empty-state" id="empty-state" hidden>\n'
        "    <p>没有匹配的风格，试试其他关键词或切换分类</p>\n"
        '    <button type="button" class="button" id="empty-clear">清除筛选</button>\n'
        "  </div>\n"
        "</main>"
    )
    scripts = f"<script>\n{GALLERY_SCRIPT}</script>\n"
    return render_page(
        (
            "100 种艺术风格 · 调研与 SVG 图鉴",
            "100 种艺术风格调研与 SVG 图鉴：100 篇风格研究文档、100 张原创 SVG 示例、9 个类别，可离线浏览与分类检索。",
        ),
        prefix="",
        current="gallery",
        main_html=main_html,
        scripts=scripts,
    )


def render_style_doc(root, rows, position):
    row = rows[position]
    code = row["code"]
    slug = row["slug"]
    src_path = os.path.join(root, "docs", "research", "styles", f"{code}-{slug}.md")
    text = safe_read_text(src_path)
    if text is None:
        raise BuildError(f"无法读取研究文档: {src_path}")
    fm, body = split_front_matter(text)
    if fm is None:
        raise BuildError(f"缺少或非法 YAML front matter: {src_path}")
    for key in (
        "sources_count",
        "authoritative_sources_count",
        "verified_sources_count",
    ):
        if key not in fm or not str(fm[key]).isdigit():
            raise BuildError(f"front matter {key} 应为整数: {src_path}")
    meta = {
        "code": fm.get("code", row["code"]),
        "name_zh": fm.get("name_zh", row["name_zh"]),
        "name_en": fm.get("name_en", row["name_en"]),
        "category": fm.get("category", row["category"]),
        "sources_count": fm["sources_count"],
        "authoritative_sources_count": fm["authoritative_sources_count"],
        "verified_sources_count": fm["verified_sources_count"],
    }
    body_html, headings = render_markdown(
        neutralize_reference_terms(
            neutralize_video_attributions(
                strip_video_timecode_info(strip_leading_h1(body))
            )
        )
    )
    toc_html = render_toc(headings, include_h3=True)
    prev_row = rows[position - 1] if position > 0 else None
    next_row = rows[position + 1] if position < len(rows) - 1 else None
    pager_parts = []
    if prev_row:
        href = f"{prev_row['code']}-{prev_row['slug']}.html"
        label = f"{prev_row['code']} {prev_row['name_zh']}"
        pager_parts.append(
            f'      <a class="doc-pager__prev" href="{href}">'
            f'<span class="doc-pager__label">上一篇</span> <span>{esc(label)}</span></a>'
        )
    if next_row:
        href = f"{next_row['code']}-{next_row['slug']}.html"
        label = f"{next_row['code']} {next_row['name_zh']}"
        pager_parts.append(
            f'      <a class="doc-pager__next" href="{href}">'
            f'<span class="doc-pager__label">下一篇</span> <span>{esc(label)}</span></a>'
        )
    pager_html = ""
    if pager_parts:
        pager_html = (
            '      <nav class="doc-pager" aria-label="上一篇与下一篇">\n'
            + "\n".join(pager_parts)
            + "\n      </nav>\n"
        )
    main_html = (
        '<main class="wrap" id="main">\n'
        '  <div class="doc-layout">\n'
        '    <aside class="doc-sidebar" aria-label="文档目录">\n'
        f"{toc_html}\n"
        "    </aside>\n"
        '    <article class="doc">\n'
        '      <header class="doc__header">\n'
        '        <p class="doc__eyebrow">风格研究</p>\n'
        f'        <h1 class="doc__title">{esc(meta["code"])} {esc(meta["name_zh"])} '
        f'<span class="doc__title-en" lang="en">{esc(meta["name_en"])}</span></h1>\n'
        '        <div class="doc-meta">\n'
        '          <dl class="doc-meta__list">\n'
        f'            <div class="doc-meta__item"><dt>编号</dt><dd><span class="code">{esc(meta["code"])}</span></dd></div>\n'
        f'            <div class="doc-meta__item"><dt>中文名</dt><dd>{esc(meta["name_zh"])}</dd></div>\n'
        f'            <div class="doc-meta__item"><dt>英文名</dt><dd lang="en">{esc(meta["name_en"])}</dd></div>\n'
        f'            <div class="doc-meta__item"><dt>分类</dt><dd><span class="tag">{esc(meta["category"])}</span></dd></div>\n'
        f'            <div class="doc-meta__item"><dt>SVG 示例</dt><dd><a href="../../svg/{code}-{slug}.svg">查看 SVG</a></dd></div>\n'
        f'            <div class="doc-meta__item"><dt>来源数量</dt><dd>共 <span class="code">{esc(meta["sources_count"])}</span> 条'
        f'（权威 <span class="code">{esc(meta["authoritative_sources_count"])}</span> · '
        f'已核实 <span class="code">{esc(meta["verified_sources_count"])}</span>）</dd></div>\n'
        "          </dl>\n"
        "        </div>\n"
        "      </header>\n"
        '      <figure class="doc-svg">\n'
        f'        <a href="../../svg/{code}-{slug}.svg">\n'
        f'          <img src="../../svg/{code}-{slug}.svg" width="1280" height="720" '
        f'loading="lazy" decoding="async" alt="{esc(meta["code"])} {esc(meta["name_zh"])} SVG 示例">\n'
        "        </a>\n"
        f'        <figcaption>{esc(meta["code"])} {esc(meta["name_zh"])} · SVG 示例</figcaption>\n'
        "      </figure>\n"
        f'      <div class="prose">\n{body_html}      </div>\n'
        f"{pager_html}"
        '      <nav class="doc-actions" aria-label="相关入口">\n'
        '        <a href="../../index.html">返回画廊</a>\n'
        f'        <a href="../../svg/{code}-{slug}.svg">查看该风格 SVG</a>\n'
        '        <a href="../00-overview.html">返回研究总览</a>\n'
        "      </nav>\n"
        "    </article>\n"
        "  </div>\n"
        "</main>"
    )
    description = (
        f'{meta["code"]} {meta["name_zh"]}（{meta["name_en"]}），分类：{meta["category"]}。'
        "12 节深度研究：概览与定位、历史脉络、视觉语法拆解、技法、跨文化比较、"
        "常见误区、学习要点与 AI 绘图提示词。"
    )
    return render_page(
        (
            f'{meta["code"]} {meta["name_zh"]}（{meta["name_en"]}）· 100 种艺术风格',
            description,
        ),
        prefix="../../",
        current=None,
        main_html=main_html,
    )


def build_pages(root):
    rows = parse_overview(root)
    pages = {}
    pages["index.html"] = render_gallery(rows)
    pages["research/00-overview.html"] = render_overview(rows)
    for position, row in enumerate(rows):
        pages[f'research/styles/{row["code"]}-{row["slug"]}.html'] = render_style_doc(
            root, rows, position
        )
    return pages


def print_diff(rel, existing, expected):
    diff = difflib.unified_diff(
        existing.splitlines(),
        expected.splitlines(),
        fromfile=f"site/{rel} (current)",
        tofile=f"site/{rel} (generated)",
        lineterm="",
    )
    shown = 0
    for line in diff:
        print("   ", line)
        shown += 1
        if shown >= 80:
            print("    ... 差异过长，省略其余部分")
            break


def main():
    reconfigure = getattr(sys.stdout, "reconfigure", None)
    if reconfigure is not None:
        with contextlib.suppress(AttributeError, OSError):
            reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="生成 learn-art-style 静态站点 HTML")
    parser.add_argument("--root", default=os.getcwd())
    parser.add_argument("--check", action="store_true", help="只检查生成物与源一致，不写文件")
    args = parser.parse_args()
    root = os.path.abspath(args.root)
    try:
        pages = build_pages(root)
    except BuildError as exc:
        print(f"FAIL: {exc}")
        return 1
    if args.check:
        problems = []
        for rel in sorted(pages):
            path = os.path.join(root, "site", rel)
            expected = pages[rel]
            if not os.path.isfile(path):
                problems.append(("missing", rel, None, expected))
                continue
            existing = safe_read_text(path)
            if existing is None:
                problems.append(("unreadable", rel, None, expected))
            elif existing != expected:
                problems.append(("diff", rel, existing, expected))
        if problems:
            print(f"FAIL: {len(problems)} 个生成文件缺失或不一致")
            for kind, rel, existing, expected in problems:
                if kind == "missing":
                    print(f" - 缺失: site/{rel}")
                elif kind == "unreadable":
                    print(f" - 无法读取: site/{rel}")
                else:
                    print(f" - 不一致: site/{rel}")
                    print_diff(rel, existing, expected)
            return 1
        print(f"PASS: {len(pages)} 个生成文件与源一致")
        return 0
    try:
        for rel in sorted(pages):
            path = os.path.join(root, "site", rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(pages[rel])
    except OSError as exc:
        print(f"FAIL: 写入站点失败: {exc}")
        return 1
    print(f"WROTE: {len(pages)} 个生成文件")
    return 0


if __name__ == "__main__":
    sys.exit(main())
