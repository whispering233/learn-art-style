# Changelog

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

## [v0.3.0] - 2026-12-27

### Highlights

- 新增可重复生成的售卖包：离线 HTML 站点 + 100 张原创 SVG + 100 篇清洗版 Markdown + 买家使用说明，可一键生成目录与压缩包。
- 100 篇风格研究文档与站点页面完成对外内容净化，第 5 节改为对随包 SVG 示例的细读。
- 站点页面、页面元数据与售卖包移除模型与作者说明，仅在 `README.md` 保留。

### Added

- 新增售卖包构建脚本 `scripts/build_package.py` 与规范 `docs/design/50-sale-package.md`：生成 `dist/art-style-collection/` 与压缩包，包含离线 HTML 站点、共享样式、100 张 SVG、100 篇清洗版 Markdown 与买家使用说明；构建产物不入库。

### Changed

- 100 篇风格研究文档与站点阅读页的第 5 节改为「视觉示例细读」，改为分析随包交付的对应 SVG 示例；其余章节中依赖来源画面观察的表述同步改写。
- 研究文档与站点页面移除来源视频、参考原图、本地路径与内部流程/工具用语；风格文档 front matter 移除来源视频时间码与参考原图字段；提示词依据声明与证据局限说明同步中性化。
- 画廊首页移除未使用的内联 `styles-data` JSON，筛选脚本直接读取卡片 DOM；移除已废弃的页脚与画廊作者样式。
- 站点页面、页面元数据与售卖包移除模型与作者说明，仅保留在 `README.md`；校验同步禁止页面与售卖包出现模型名称、作者声明或 `meta author`。
- 校验与构建规范同步新增禁词、路径检查与售卖包一致性检查；`.gitignore` 新增 `dist/` 与 `.worktree/` 忽略。

## [v0.2.0] - 2026-12-26

### Highlights

- 新增可直接离线浏览的静态网站：画廊首页、研究总览与 100 篇风格研究阅读页，并支持通过 GitHub Pages 在线发布。

### Added

- 静态网站产物 `site/`：画廊首页 `site/index.html`（同时作为站点入口）、研究总览 `site/research/00-overview.html`、100 篇风格研究阅读页 `site/research/styles/NNN-slug.html` 与共享样式 `site/css/site.css`。
- 全站作者声明：v0.2.0 期间站点每个生成页面页脚、画廊首页显眼区域与 `README.md` 顶部显示作者声明（内容见 `README.md`），页面包含 `meta author`。
- 站点生成脚本 `scripts/build_site.py`（支持 `--check` 防漂移）与 GitHub Actions Pages 发布工作流 `.github/workflows/pages.yml`。
- 校验脚本 `scripts/validate.py` 新增站点页面结构、站内链接、作者说明、无来源视频信息、画廊数据、SVG 位置与构建漂移校验。

### Changed

- 站点结构精简为画廊首页与研究总览两个顶层页面，移除独立着陆页、调研方法页与外部参考页；调研方法与外部参考文档仅作仓库内部资料保留。
- 汇总画廊直接作为站点首页 `site/index.html`，卡片仅展示 `site/svg/NNN-slug.svg` 缩略图并提供 SVG 与研究文档链接。
- SVG 示例迁移到 `site/svg/NNN-slug.svg`，继续作为唯一视觉示例交付物。
- 站点导航、页脚、画廊、研究总览与风格阅读页元信息不再展示来源视频、视频起始时间码、视频原句列或来源视频链接；来源说明仅保留在 `README.md`。
- 风格阅读页正文中的来源视频引述（视频原句/原句/视频说等）在站点渲染时改为中性提示语表述，研究内容中关于视频媒介的一般讨论保留。
- 风格研究阅读页元信息移除视频起始时间码，新增 SVG 示例链接并在元信息下方直接渲染对应 SVG 示例。
- `README.md`、`AGENTS.md` 与 `docs/research/` 文档同步当前产物路径与站点/构建说明。
- 校验脚本改为基于新站点结构与 SVG-only 规范，不再依赖 PIL/numpy。

### Removed

- 移除 100 个 1280×720 低保真 HTML 视觉原型与各自的 `preview.png` 交付物（含 `docs/ui/prototype/` 目录）。

## [v0.1.0] - 2026-12-26

### Highlights

- 首个版本：完成 100 种艺术风格的深度调研文档、低保真 HTML 视觉原型与 SVG 图片示例，并提供可离线浏览的汇总画廊。

### Added

- 100 篇 12 节深度研究文档（`docs/research/styles/`），每篇含参考原图精读、跨文化比较与分层 AI 绘图提示词，标注来源与证据核验。
- 100 个 1280×720 单文件 HTML 低保真视觉原型（`docs/ui/prototype/lowfi/`），各附 `preview.png`。
- 100 张独立 SVG 图片示例（`docs/ui/prototype/svg/`）。
- 离线汇总画廊 `docs/ui/prototype/index.html`：100 个风格卡片、搜索、分类筛选、原型 / SVG / 文档跳转。
- 100 种风格索引与转录说明（`docs/research/00-overview.md`）、调研方法与外部参考调研（`docs/research/10-research-method.md`、`20-reference-projects.md`）。
- 设计规范、视觉规范与验证说明（`docs/design/`、`docs/ui/DESIGN.md`）。
- 交付物自动校验脚本 `scripts/validate.py`（支持 `--range` 与 `--docs-only`）。
- 参考原图本地访问路径 `references/art-styles/`（已在 `.gitignore` 忽略，不纳入版本控制）。
