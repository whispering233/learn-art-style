#!/usr/bin/env python3
import argparse
import contextlib
import difflib
import html
import json
import os
import re
import sys
from collections import Counter

import mistune
from mistune.renderers.html import HTMLRenderer

AUTHOR = "deepseek-v4.1-flash-1214"
AUTHOR_STATEMENT = f"本项目由 {AUTHOR} 调研分析与绘制。"
VIDEO_URL = "https://www.bilibili.com/video/BV1iV1jzqEM5/"
VIDEO_LINK_TEXT = "《100种艺术风格 × AI娘》（B站 BV1iV1jzqEM5）"
SITE_NAME = "艺术风格图鉴"

STYLE_ROW_RE = re.compile(
    r"^\|\s*(\d{3})\s*\|\s*\[([^\]]+)\]\(styles/(\d{3})-([a-z0-9-]+)\.md\)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(\d{2}:\d{2})\s*\|\s*(.*?)\s*\|\s*$"
)

TOP_DOCS = [
    {
        "src": "00-overview.md",
        "out": "00-overview.html",
        "description": "100 种艺术风格总览与唯一索引：编号、中英文名、分类、视频起始时间码与对应研究文档。",
        "fallback_title": "100 种艺术风格总览与索引",
        "current": "overview",
    },
    {
        "src": "10-research-method.md",
        "out": "10-research-method.html",
        "description": "调研方法、问题分类与证据规则：事实核查记录、来源门槛、调研方法与执行调度说明。",
        "fallback_title": "调研方法、问题分类与外部参考",
        "current": None,
    },
    {
        "src": "20-reference-projects.md",
        "out": "20-reference-projects.html",
        "description": "外部参考项目与组件调研：style-atlas、art-aesthetic-vault、@genart-dev/styles 等采用与不采用清单及许可提醒。",
        "fallback_title": "外部参考项目与组件调研",
        "current": None,
    },
]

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
        code, name_zh, code2, slug, name_en, category, timecode, video_desc = m.groups()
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
                "video_timecode": timecode,
                "video_desc_zh": video_desc,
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
    md.renderer.register("table_cell", render_table_cell)
    body_html = md(markdown_text)
    return body_html, renderer.headings


def strip_leading_h1(body):
    return re.sub(r"^\s*#\s+[^\n]*(?:\n+|$)", "", body, count=1)


def extract_leading_h1(body, fallback_title):
    m = re.match(r"^\s*#\s+([^\n]+)(?:\n+|$)", body)
    if not m:
        return fallback_title, body.lstrip("\n")
    return plain_text(m.group(1)), body[m.end() :]


def category_stats(rows):
    counts = Counter(row["category"] for row in rows)
    first_seen = list(dict.fromkeys(row["category"] for row in rows))
    ordered = sorted(counts.items(), key=lambda item: (-item[1], first_seen.index(item[0])))
    return ordered


def site_paths(prefix):
    return {
        "home": prefix + "index.html",
        "gallery": prefix + "gallery/index.html",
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
        f"        {nav_item('home', '首页')}\n"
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
        '    <p class="site-footer__source">参考视频来源：'
        f'<a href="{VIDEO_URL}" target="_blank" rel="noopener noreferrer">{esc(VIDEO_LINK_TEXT)}</a></p>\n'
        "  </div>\n"
        "</footer>"
    )


def render_page(title, description, prefix, current, main_html, scripts=""):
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


def render_home(rows):
    categories = category_stats(rows)
    entries = [
        (
            "gallery/index.html",
            "画廊",
            "按编号、中英文名与分类检索 100 种风格，直达 SVG 示例与研究文档。",
        ),
        (
            "research/00-overview.html",
            "研究总览",
            "100 种艺术风格的唯一索引：编号、中英文名、分类、视频时间码与研究文档链接。",
        ),
        (
            "research/10-research-method.html",
            "调研方法",
            "问题分类、事实核查、证据规则、来源门槛与执行调度记录。",
        ),
        (
            "research/20-reference-projects.html",
            "外部参考",
            "外部参考项目与组件评估、采用与不采用清单及许可提醒。",
        ),
    ]
    entry_html = "\n".join(
        f'      <a class="entry-card" href="{href}">\n'
        f'        <span class="entry-card__title">{esc(title)}</span>\n'
        f'        <span class="entry-card__desc">{esc(desc)}</span>\n'
        "      </a>"
        for href, title, desc in entries
    )
    stat_items = [
        ("100", "种风格"),
        ("100", "篇风格研究"),
        ("100", "张 SVG"),
        ("9", "个类别"),
    ]
    stats_html = "\n".join(
        f'      <li class="stat"><span class="stat__num">{num}</span> '
        f'<span class="stat__label">{label}</span></li>'
        for num, label in stat_items
    )
    category_html = "\n".join(
        f'      <li><span class="category-name">{esc(name)}</span>'
        f'<span class="count">{count}</span></li>'
        for name, count in categories
    )
    main_html = (
        '<main class="wrap home" id="main">\n'
        '  <section class="home-hero" aria-labelledby="home-title">\n'
        '    <p class="hero__eyebrow">纸本图鉴 · 离线可读</p>\n'
        '    <h1 class="hero__title" id="home-title">100 种艺术风格 · 调研与 SVG 图鉴</h1>\n'
        '    <p class="hero__counts">100 种风格 / 100 篇风格研究 / 100 张 SVG / 9 个类别</p>\n'
        '    <p class="hero__lede">从 100 种艺术风格出发，提供 12 节深度研究文档与原创 SVG 视觉示例；'
        "可按分类检索、离线浏览，并沿索引逐篇阅读。</p>\n"
        f'    <p class="hero__author">{esc(AUTHOR_STATEMENT)}</p>\n'
        '    <p class="hero__meta">100 篇研究文档 · 100 张 SVG 示例 · 来源：B站 BV1iV1jzqEM5</p>\n'
        "  </section>\n"
        '  <section class="home-section" aria-labelledby="home-entries">\n'
        '    <h2 class="section-title" id="home-entries">开始浏览</h2>\n'
        '    <div class="entry-grid">\n'
        f"{entry_html}\n"
        "    </div>\n"
        "  </section>\n"
        '  <section class="home-section" aria-labelledby="home-stats">\n'
        '    <h2 class="section-title" id="home-stats">数量总览</h2>\n'
        '    <ul class="stats">\n'
        f"{stats_html}\n"
        "    </ul>\n"
        "  </section>\n"
        '  <section class="home-section" aria-labelledby="home-categories">\n'
        '    <h2 class="section-title" id="home-categories">分类统计</h2>\n'
        '    <ul class="category-list">\n'
        f"{category_html}\n"
        "    </ul>\n"
        "  </section>\n"
        "</main>"
    )
    return render_page(
        title="100 种艺术风格 · 调研与 SVG 图鉴",
        description="100 种艺术风格调研与 SVG 图鉴：100 篇风格研究文档、100 张原创 SVG 示例、9 个类别，可离线浏览与分类检索。",
        prefix="",
        current="home",
        main_html=main_html,
    )


def render_gallery_card(row):
    code = esc(row["code"])
    name_zh = esc(row["name_zh"])
    name_en = esc(row["name_en"])
    category = esc(row["category"])
    svg_path = f'../svg/{row["code"]}-{row["slug"]}.svg'
    doc_path = f'../research/styles/{row["code"]}-{row["slug"]}.html'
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
    records = []
    for row in rows:
        records.append(
            {
                "index": row["index"],
                "code": row["code"],
                "name_zh": row["name_zh"],
                "name_en": row["name_en"],
                "slug": row["slug"],
                "category": row["category"],
                "svg": f'../svg/{row["code"]}-{row["slug"]}.svg',
                "doc": f'../research/styles/{row["code"]}-{row["slug"]}.html',
            }
        )
    data_json = json.dumps(records, ensure_ascii=False, separators=(",", ":"))
    data_json = data_json.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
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
        '    <h1 class="gallery-title">100 种艺术风格 · 画廊</h1>\n'
        '    <p class="gallery-lede">100 篇研究文档 · 100 张 SVG 示例</p>\n'
        f'    <p class="gallery-source">参考视频来源：<a href="{VIDEO_URL}" target="_blank" rel="noopener noreferrer">{esc(VIDEO_LINK_TEXT)}</a></p>\n'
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
    scripts = (
        f'<script type="application/json" id="styles-data">{data_json}</script>\n'
        f"<script>\n{GALLERY_SCRIPT}</script>\n"
    )
    return render_page(
        title="100 种艺术风格 · 画廊",
        description="100 种艺术风格画廊：100 篇研究文档与 100 张 SVG 示例，支持按编号、中英文名与分类实时搜索筛选。",
        prefix="../",
        current="gallery",
        main_html=main_html,
        scripts=scripts,
    )


def render_top_doc(root, spec):
    src_path = os.path.join(root, "docs", "research", spec["src"])
    text = safe_read_text(src_path)
    if text is None:
        raise BuildError(f"无法读取研究文档: {src_path}")
    _fm, body = split_front_matter(text)
    title, body = extract_leading_h1(body, spec["fallback_title"])
    body_html, headings = render_markdown(body)
    toc_html = render_toc(headings, include_h3=True)
    nav_links = [
        ("../index.html", "首页"),
        ("../gallery/index.html", "画廊"),
        ("00-overview.html", "研究总览"),
        ("10-research-method.html", "调研方法"),
        ("20-reference-projects.html", "外部参考"),
    ]
    actions = "\n".join(
        f'      <a href="{href}"'
        + (' aria-current="page"' if href == spec["out"] else "")
        + f">{label}</a>"
        for href, label in nav_links
    )
    main_html = (
        '<main class="wrap" id="main">\n'
        '  <div class="doc-layout">\n'
        '    <aside class="doc-sidebar" aria-label="文档目录">\n'
        f"{toc_html}\n"
        "    </aside>\n"
        '    <article class="doc">\n'
        '      <header class="doc__header">\n'
        '        <p class="doc__eyebrow">研究文档</p>\n'
        f'        <h1 class="doc__title">{esc(title)}</h1>\n'
        "      </header>\n"
        f'      <div class="prose">\n{body_html}      </div>\n'
        '      <nav class="doc-actions" aria-label="站点与文档导航">\n'
        f"{actions}\n"
        "      </nav>\n"
        "    </article>\n"
        "  </div>\n"
        "</main>"
    )
    return render_page(
        title=f"{title} · 100 种艺术风格",
        description=spec["description"],
        prefix="../",
        current=spec["current"],
        main_html=main_html,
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
        "video_timecode": fm.get("video_timecode", row["video_timecode"]),
        "sources_count": fm["sources_count"],
        "authoritative_sources_count": fm["authoritative_sources_count"],
        "verified_sources_count": fm["verified_sources_count"],
    }
    body_html, headings = render_markdown(strip_leading_h1(body))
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
        f'            <div class="doc-meta__item"><dt>视频起始时间码</dt><dd><span class="code">{esc(meta["video_timecode"])}</span></dd></div>\n'
        f'            <div class="doc-meta__item"><dt>来源数量</dt><dd>共 <span class="code">{esc(meta["sources_count"])}</span> 条'
        f'（权威 <span class="code">{esc(meta["authoritative_sources_count"])}</span> · '
        f'已核实 <span class="code">{esc(meta["verified_sources_count"])}</span>）</dd></div>\n'
        "          </dl>\n"
        "        </div>\n"
        "      </header>\n"
        f'      <div class="prose">\n{body_html}      </div>\n'
        f"{pager_html}"
        '      <nav class="doc-actions" aria-label="相关入口">\n'
        '        <a href="../../gallery/index.html">返回画廊</a>\n'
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
        title=f'{meta["code"]} {meta["name_zh"]}（{meta["name_en"]}）· 100 种艺术风格',
        description=description,
        prefix="../../",
        current=None,
        main_html=main_html,
    )


def build_pages(root):
    rows = parse_overview(root)
    pages = {}
    pages["index.html"] = render_home(rows)
    pages["gallery/index.html"] = render_gallery(rows)
    for spec in TOP_DOCS:
        pages[f'research/{spec["out"]}'] = render_top_doc(root, spec)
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
    for rel in sorted(pages):
        path = os.path.join(root, "site", rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(pages[rel])
    print(f"WROTE: {len(pages)} 个生成文件")
    return 0


if __name__ == "__main__":
    sys.exit(main())
