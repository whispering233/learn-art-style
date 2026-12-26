# 站点视觉规范

> 纸本图鉴的中性展陈底：暖纸色、墨色文字、深青强调，让 100 张 SVG 与 100 篇研究文档内容自己说话。所有 tokens 与组件样式集中定义在 `site/css/site.css`，由画廊首页、研究总览与风格阅读页共用。

**Theme:** 浅色单一主题（不跟随系统深色）；离线 `file://` 可读；系统字体栈，不加载 Web Font。

## 视觉方向

- 站点是“目录/展陈/阅读容器”，不是作品本身：背景与控件保持低饱和中性，SVG 与正文占据主要面积。
- 关键词：纸本、索引、博物馆图录、克制、清晰；不用玻璃拟态、霓虹、渐变按钮。
- 记忆点：顶部“100 种艺术风格”标题 + 实时计数；画廊卡片以单个 16:9 SVG 缩略图为视觉主体；文档页以纸面正文 + 侧栏目录 + SVG 示例呈现。
- 站点只有两个顶层页面：画廊首页与研究总览；首页直接是画廊页，不设置额外的着陆/入口卡片页。

## Colors

| Name | Value | Token | Role |
| :--- | :--- | :--- | :--- |
| Paper | `#f6f3ec` | `--color-bg` | 页面底 |
| Surface | `#fffdf9` | `--color-surface` | 卡片、工具条、文档纸面底 |
| Ink | `#1f1d1a` | `--color-ink` | 标题与正文 |
| Muted | `#5d5950` | `--color-muted` | 次要信息、说明 |
| Line | `#dcd5c8` | `--color-line` | 卡片描边、分割线 |
| Deep Teal | `#2f5661` | `--color-accent` | 链接、选中分类、强调 |
| Deep Teal Ink | `#ffffff` | `--color-accent-ink` | 强调底上的文字 |
| Focus | `#a2431c` | `--color-focus` | 键盘焦点环 |
| Tag | `#ece6da` | `--color-tag-bg` | 分类标签底 |
| Input | `#ffffff` | `--color-input-bg` | 搜索框底 |
| Notice | `#8a4b17` | `--color-notice` | 空态/提示文字 |

对比度约定：Ink on Paper ≈ 14:1；Muted on Paper ≈ 6.4:1；Surface 上 Deep Teal ≈ 8.3:1；白色 on Deep Teal ≈ 8.3:1；Notice on Paper ≈ 6.6:1。均满足 WCAG 2.1 AA 正文要求。

## Typography

- **标题字体栈**：`"Songti SC", "SimSun", "Noto Serif CJK SC", serif`（系统衬线；不加载 Web Font）。
- **界面/正文字体栈**：`"Microsoft YaHei", "Noto Sans CJK SC", "PingFang SC", "Hiragino Sans GB", sans-serif`。
- **数字与编号**：`ui-monospace, "Cascadia Mono", "Consolas", monospace`。
- 中文正文行高 1.65，段落间距约 0.9–1.1em；不额外引入 `heti`/`han.css` 整包。

| Role | Family | Weight | Size | Line Height | Token |
| :--- | :--- | :--- | :--- | :--- | :--- |
| display | Serif | 700 | 32px（移动端 26px） | 1.25 | `--text-display` |
| heading | Serif | 700 | 20px | 1.35 | `--text-heading` |
| card-title | Serif | 700 | 18px | 1.35 | `--text-card-title` |
| body | Sans | 400 | 15px | 1.65 | `--text-body` |
| meta | Sans | 400 | 12.5px | 1.5 | `--text-meta` |
| code / index | Mono | 600 | 12.5px | 1.4 | `--text-code` |

## Spacing & Layout

- **Base unit**：4px；间距阶梯 `--space-1` 4px、`--space-2` 8px、`--space-3` 12px、`--space-4` 16px、`--space-6` 24px、`--space-8` 32px、`--space-12` 48px。
- **最大宽度**：列表与画廊 1360px；文档正文阅读列约 820px，桌面布局为目录侧栏 + 正文双列（≥1024px），移动端单列；页面内边距 32px（桌面）/ 16px（移动端）。
- **圆角**：卡片 10px、按钮/输入 8px、标签 999px、正文配图 6px。
- **网格**：≥1024px 三列；640–1023px 两列；<640px 单列；列间距 20px（桌面）/ 14px（移动端）。
- **触控目标**：按钮、链接、筛选项最小高度 44px；焦点环 3px `--color-focus` + 2px offset。
- **边框**：卡片 1px `--color-line`；hover 时描边变 `--color-accent`。

## Components

### Site Header（站点页头）

- 全站统一：左侧站点名/首页链接（指向 `index.html`），右侧导航仅两项「画廊」（指向首页）与「研究总览」；当前页面链接可用 `aria-current="page"` 与下划线标识。
- 画廊首页的标题区直接使用画廊标题「100 种艺术风格 · 调研与 SVG 图鉴」与说明“100 篇研究文档 · 100 张 SVG 示例”，下方展示作者声明；不额外设置首页 hero、入口卡片或统计区块。
- 页头与站点任何区域都不显示来源视频或参考视频链接。

### Toolbar（搜索与筛选）

- Surface 卡片，粘性吸顶（`position: sticky; top: 0`，带底部细线）。第一行：搜索框（占宽，左侧放大镜内联 SVG，右侧“清除”按钮）＋结果计数 `aria-live="polite"`。
- 第二行：横向可滚动的分类筛选 chips（全部 + 9 类）；选中态 Deep Teal 底白字；未选中 Surface 底描边；支持键盘操作与 Enter/Space。

### Style Card（风格卡片）

- 顶部：单个 16:9 SVG 缩略图 `svg/NNN-slug.svg` 占满卡片宽度；背景浅灰，`object-fit: cover`，带细描边与圆角 6px。
- 信息区：第一行等宽编号 `001` + 中文名（card-title）；第二行英文名（meta，斜体衬线可选）；第三行分类标签 + 两个文字链接（打开 SVG / 阅读研究文档）。
- 整卡不做整块点击（避免误触）；各链接可独立聚焦，链接 hover 出现下划线。
- 卡片使用 `<article>`；缩略图为 `<img loading="lazy" decoding="async" width="1280" height="720">`。

### Empty State（空态）

无匹配结果时显示居中提示「没有匹配的风格，试试其他关键词或切换分类」与“清除筛选”按钮。

### Overview Page（研究总览）

- 标题「100 种艺术风格总览与索引」；分类统计表与 100 行风格索引表；索引列只含编号、中文名（链接到风格阅读页）、英文名、分类、SVG 链接。
- 复用文档正文与目录样式；不展示来源视频、视频时间码/原句列或转录说明。

### Document Page（风格研究阅读页）

- 顶部为文档标题（h1）与元信息条：等宽编号、中文名、英文名、分类标签、SVG 示例链接、来源数量；**不显示视频起始时间码**。
- 元信息下方直接渲染对应 SVG 示例：`<figure class="doc-svg">` 内为指向 `../../svg/NNN-slug.svg` 的链接与 `<img>`（16:9，带细描边与圆角 6px），下方有简短图注；同时保留元信息中的 SVG 链接。
- 桌面（≥1024px）：左侧粘性目录（sticky），右侧正文阅读列；移动端：目录折叠为可展开区域，正文单列。
- 目录列出二级标题（12 节）及必要的三级标题；锚点与正文 `id` 对应；当前目录项仅用颜色/字重提示，不依赖单一颜色。
- 正文：衬线标题 + 无衬线正文；段落宽度约 36–44 汉字；表格横向可滚动且不撑破页面；列表、引用、行内代码有清晰层级；来源列表中的 URL 直接可读（可点击外链）。
- 文末导航：上一篇 / 下一篇（风格文档按 001–100 顺序）、返回画廊（`../../index.html`）、查看该风格 SVG、返回研究总览；按钮/链接满足触控高度，边界不越界。

### Site Footer（站点页脚）

- 全站统一，顶部 1px 分割线；只包含声明「本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。」。
- 不显示参考视频来源、B站链接或任何来源视频信息；作者声明以普通正文对比度展示，不隐藏、不做成装饰性小字。

## Motion

- 只使用 ≤150ms 的颜色/描边/透明度过渡；不自动播放动画；`prefers-reduced-motion: reduce` 时关闭过渡。
- 不使用视差、滚动驱动动画、渐变扫光。

## Accessibility

- `lang="zh-CN"`；标题层级 `h1 → h2 → h3`；单一 `h1`。
- 搜索框有可见 `<label>` 或 `aria-label` 与占位文字；快捷键 `/` 聚焦，`Esc` 清空。
- 结果计数 `aria-live="polite"`；图片有明确 `alt`；链接有可读文本（避免“点击这里”）。
- 颜色不作为唯一选中标识（选中 chip 同时有底色与边框/字重变化）；目录与正文锚点可键盘访问。
- 文档表格在窄屏可横向滚动，页面本身 375px 无横向溢出。
