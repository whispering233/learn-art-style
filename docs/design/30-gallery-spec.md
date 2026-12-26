# 画廊规范

## 定位

`site/gallery/index.html` 是站点内的 100 种风格画廊：集中展示编号、中英文名、分类与 SVG 缩略图，并提供搜索、分类筛选与跳转。页面由 `scripts/build_site.py` 从索引生成，与站点其余页面共用 `site/css/site.css`；离线可用、无外部资源。

## 数据

- 数据唯一来源为 `docs/research/00-overview.md` 的 100 行索引（编号、`name_zh`、`name_en`、`slug`、`category`、`video_timecode`）。
- 画廊内嵌一份 JSON 数据（`<script type="application/json" id="styles-data">`），包含 100 条记录：`index`、`code`、`name_zh`、`name_en`、`slug`、`category`，以及相对路径 `svg`、`doc`；JSON 用于筛选匹配与自动校验，卡片 DOM 由构建期静态写入 HTML，不依赖 JS 生成内容。
- `svg` 为 `../svg/NNN-slug.svg`，`doc` 为 `../research/styles/NNN-slug.html`；两项均必须指向已提交的站点文件。
- 禁止运行时 `fetch()` 读取数据文件；禁止外链字体、CDN、统计脚本；不手工修改生成的画廊 HTML。

## 页面结构

1. **站点页头与页脚**：沿用 `40-site-spec.md` 的统一导航（首页 / 画廊 / 研究总览）与作者声明页脚；画廊标题为「100 种艺术风格 · 画廊」，说明为“100 篇研究文档 · 100 张 SVG 示例”，附参考视频来源注记。
2. **工具条**：搜索框（占位提示“搜索编号、中文名、英文名、分类”）＋分类筛选（全部 + 9 个类别，单选/可清除）；显示当前结果数量“显示 X / 100”。
3. **卡片网格**：每张卡片包含：
   - SVG 缩略图 `<img src="../svg/NNN-slug.svg" loading="lazy" decoding="async" width="1280" height="720" alt="NNN 中文名 SVG 示例">`，作为唯一视觉缩略图占满卡片宽度（16:9）。
   - 编号与中文名、英文名、分类标签。
   - 两个链接：打开 SVG（`../svg/NNN-slug.svg`）、阅读研究文档（`../research/styles/NNN-slug.html`）。
4. **空态**：无匹配结果时显示“没有匹配的风格，试试其他关键词或切换分类”与“清除筛选”按钮。

## 交互与可访问性

- 搜索实时过滤（输入时即时更新，不区分大小写）；匹配范围：编号、`name_zh`、`name_en`、`category`、`slug`。
- 分类筛选与搜索可叠加；点击“全部”或清除按钮回到全部。
- 结果数量实时更新并通过 `aria-live="polite"` 播报（防抖即可）。
- 键盘可用：Tab 顺序合理；搜索框可聚焦；`/` 快捷键聚焦搜索框（输入框外时）；`Esc` 清空搜索与分类。
- 所有图片有 `alt`；链接有可读名称；焦点可见；颜色对比达到 WCAG 2.1 AA 正文标准。
- 响应式：≥ 1024px 为 3 列网格，640–1023px 为 2 列，< 640px 为 1 列；375px 宽度无横向溢出。
- 不修改浏览器历史；URL 不持久化筛选状态；刷新后默认展示全部。

## 视觉规范

- 画廊自身视觉克制，不抢 SVG 缩略图：浅色底、单一强调色、清晰分区；颜色、字体、间距、卡片、按钮等按 `docs/ui/DESIGN.md` 由 `site/css/site.css` 统一定义。
- 字体只用系统字体栈，不加载 Web Font。
- 不使用第三方图标库；需要的图标用内联 SVG 或纯文本。

## 性能与体积

- 画廊 HTML 单页（不含共享 CSS 与 SVG 资源）目标 ≤ 120 KB。
- 100 张 SVG 使用 `loading="lazy"` 与 `decoding="async"`，首屏只加载可见卡片图片。
- 无 `http://`/`https://` 资源请求；离线用 `file://` 直接打开 `site/gallery/index.html` 可完整工作。

## 验收

1. 100 张卡片全部渲染，编号、名称、分类与索引一致；无缺失资源（断链数为 0）。
2. 搜索与分类筛选结果正确：任选 3 个关键词（编号、中文名、英文名）与 2 个分类验证过滤数量与预期一致。
3. 375px 与 1280px 宽度下无横向溢出、无遮挡、可操作。
4. 断网/离线打开 `file://.../site/gallery/index.html`，控制台无网络请求错误。
5. 页面内链（SVG、研究文档 HTML）均指向存在文件，页脚含作者声明。
