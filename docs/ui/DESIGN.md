# 汇总画廊视觉规范

> 纸本图鉴的中性展陈底：暖纸色、墨色文字、深青强调，让 100 个风格缩略图自己说话。

**Theme:** 浅色单一主题（不跟随系统深色）；离线 `file://` 可读。

## 视觉方向

- 画廊是“目录/展陈”，不是作品本身：背景与控件保持低饱和中性，缩略图占据最大面积。
- 关键词：纸本、索引、博物馆图录、克制、清晰；不用玻璃拟态、霓虹、渐变按钮。
- 记忆点：顶部“100 种艺术风格”标题 + 实时计数；卡片同时露出低保真原型与 SVG 示例两枚 16:9 缩略图。

## Colors

| Name | Value | Token | Role |
| :--- | :--- | :--- | :--- |
| Paper | `#f6f3ec` | `--color-bg` | 页面底 |
| Surface | `#fffdf9` | `--color-surface` | 卡片、工具条底 |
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
- **最大宽度**：1360px；页面内边距 32px（桌面）/ 16px（移动端）。
- **圆角**：卡片 10px、按钮/输入 8px、标签 999px。
- **网格**：≥1024px 三列；640–1023px 两列；<640px 单列；列间距 20px（桌面）/ 14px（移动端）。
- **触控目标**：按钮、链接、筛选项最小高度 44px；焦点环 3px `--color-focus` + 2px offset。
- **边框**：卡片 1px `--color-line`；hover 时描边变 `--color-accent`。

## Components

### Header（页头）

左对齐；标题「100 种艺术风格 · 调研与低保真原型图鉴」用 display；下方一行 meta 说明“100 篇研究文档 · 100 个 HTML 原型 · 100 张 SVG 示例 · 来源：B站 BV1iV1jzqEM5”；底部 1px 分割线。不做吸顶。

### Toolbar（搜索与筛选）

Surface 卡片，粘性吸顶（`position: sticky; top: 0`，带底部细线）。第一行：搜索框（占宽，左侧放大镜内联 SVG，右侧“清除”按钮）＋结果计数 `aria-live="polite"`。第二行：横向可滚动的分类筛选 chips（全部 + 9 类）；选中态 Deep Teal 底白字；未选中 Surface 底描边；支持键盘左右移动与 Enter/Space。

### Style Card（风格卡片）

- 顶部：两个并排或上下叠放的 16:9 缩略图：主图 `preview.png`（低保真原型），副图 `svg/...svg`（SVG 示例），各占卡片宽 50%（≥640px）或上下（移动端）；缩略图背景浅灰，`object-fit: cover`，带细描边与圆角 6px。
- 信息区：第一行等宽编号 `001` + 中文名（card-title）；第二行英文名（meta，斜体衬线可选）；第三行分类标签 + 三个文字链接（原型 / SVG / 研究）。
- 整卡不做整块点击（避免误触）；各链接可独立聚焦，链接 hover 出现下划线。
- 卡片使用 `<article>`；缩略图为 `<img loading="lazy" decoding="async">`。

### Empty State（空态）

无匹配结果时显示居中提示「没有匹配的风格，试试其他关键词或切换分类」与“清除筛选”按钮。

## Motion

- 只使用 ≤150ms 的颜色/描边/透明度过渡；不自动播放动画；`prefers-reduced-motion: reduce` 时关闭过渡。
- 不使用视差、滚动驱动动画、渐变扫光。

## Accessibility

- `lang="zh-CN"`；标题层级 `h1 → h2（若分组）→ h3（卡片名）`；单一 `h1`。
- 搜索框有可见 `<label>` 或 `aria-label` 与占位文字；快捷键 `/` 聚焦，`Esc` 清空。
- 结果计数 `aria-live="polite"`；图片有明确 `alt`；链接有可读文本（避免“点击这里”）。
- 颜色不作为唯一选中标识（选中 chip 同时有底色与边框/字重变化）。
