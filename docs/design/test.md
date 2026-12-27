# 验证与测试说明

## 验证层级

1. **自动校验（100% 覆盖）**：`python scripts/validate.py` 检查全部交付物的强制项，任何一项失败即阻断提交/合并；增量修改可用 `--range NNN-MMM`（只检查指定编号区间）或 `--docs-only`（只检查研究文档）。全量验证同时检查 `site/` 生成物与 Markdown/索引/模板源一致（调用 `scripts/build_site.py --check` 或等价逻辑）。
2. **独立复核（批量新增/修改时）**：
   - 2 个 `reviewer` 各负责 5 个风格，检查研究文档结构/事实表述/引用格式与 SVG 源码；每人工具调用上限 **25 次**、超时 20 分钟。站点页面交互与 SVG 渲染由主会话检查。
   - 1 个 `evidence-auditor` 抽 **2 个风格 × 2 条主张 = 4 条主张**，最多 8 次检索；核对【已核实】来源是否支持正文表述，输出 supported / contradicted / unclear。
   - 站点改造/批量模板改动时，另派 1 个 `reviewer` 只读复核站点生成脚本、校验脚本与生成页面（工具调用上限 25 次）。
3. **主会话复核**：
   - 查看自动校验输出、构建检查与独立复核报告；失败项退回修复。
   - 抽样打开 10 张 SVG 检查 1280×720 实际渲染与风格可辨度；抽查 10 篇文档阅读页的正文、目录、SVG 展示与来源。
   - 在真实浏览器中以 375px 与 1280px 检查画廊首页、研究总览、文档页无横向溢出、无遮挡、可键盘操作。
4. **站点与售卖包验收**：站点见 `40-site-spec.md` 与 `30-gallery-spec.md`，售卖包见 `50-sale-package.md`；主会话需验证 `file://` 离线打开与 GitHub Pages 线上地址，并解压 `dist/art-style-collection.zip` 验证包内目录与页面。

## 自动校验项（`scripts/validate.py`）

### 文件与命名

- `docs/research/00-overview.md` 存在，含 100 行索引表；索引中 100 个 `NNN-slug` 唯一、连续 `001–100`。
- 每个风格对应：`docs/research/styles/NNN-slug.md` 与 `site/svg/NNN-slug.svg` 存在；`docs/research/styles/` 无多余未登记 Markdown；`site/svg/` 无多余未登记 SVG。
- 顶部研究 Markdown：`docs/research/00-overview.md`、`10-research-method.md`、`20-reference-projects.md` 存在（后两篇为内部文档，不生成站点页面）。
- 站点文件：`site/index.html`、`site/research/00-overview.html`、`site/css/site.css`、100 篇风格 HTML 均存在；共 102 个站点 HTML，无多余未登记页面；`site/gallery/`、`site/research/10-research-method.html`、`site/research/20-reference-projects.html` 不存在。
- 公开页面与资产只位于 `site/`；`docs/ui/prototype/` 目录不存在；`docs/ui/DESIGN.md` 保留为视觉规范文档。
- `references/art-styles/` 下 100 张原图存在（本地全量校验要求）；GitHub Actions 等 CI 环境（`GITHUB_ACTIONS=true`）因原图不入库而跳过原图存在性检查；两种环境都校验 `.gitignore` 忽略 `references/art-styles/`、`dist/`、`.worktree/`，`git check-ignore` 命中与 `git ls-files` 未跟踪任何原图。

### 研究文档

- Front matter 字段齐全且与索引一致（index/code/name_zh/name_en/slug/category/sources_count/authoritative_sources_count/verified_sources_count），不含 `video_timecode` 与 `reference_image`。
- 12 个二级标题 `## 1. …` 至 `## 12. …` 全且顺序正确，第 5 节标题为「视觉示例细读」。
- 研究文档不包含对外内容禁词（完整清单见 `50-sale-package.md`：来源视频词、参考原图与本地路径词、内部路径与流程词）。
- 第 1–11 节汉字数（Unicode `U+4E00–U+9FFF`，含表格单元格中文，不含 front matter 与第 12 节）在 1800–3300 之间。
- 第 11 节含 6 层提示词表与简洁/详细/负向提示词及依据声明。
- 第 12 节来源列表 ≥5 条，含 URL、访问日期与 `类型：博物馆|学术|百科|机构|一般`；权威类型（博物馆/学术/百科/机构）≥2 条；`【已核实】` 至少 2 条；`sources_count`/`authoritative_sources_count`/`verified_sources_count` 与正文一致；不含明显占位符（如 TODO、待补）。
- 来源 URL 中无 `example.com` 等占位域名。

### SVG

- 位于 `site/svg/NNN-slug.svg`，标准 XML 解析成功；根 `svg` 的 `viewBox="0 0 1280 720"`；含 `<title>` 与 `<desc>`。
- 无 `<text`、`<tspan`、`<image`、`<foreignObject`、`<script`、`http(s)://`、`data:image`、外部 `href`/`xlink:href`；无 `@import`。
- 文件 ≤300 KB；含至少 8 个绘图元素（路径/形状/组等，排除 defs）且不是单一色块。

### 站点页面与页面结构

- 102 个站点 HTML（画廊首页 1 + 研究总览 1 + 风格阅读页 100）均含 `<html lang="zh-CN">`、`<title>`、`meta description` 与共享样式 `<link rel="stylesheet" href="...site.css">`（相对路径且目标存在）。
- 所有页面不出现模型名称、作者声明或相关页脚声明，均不含 `<meta name="author">`；`site/index.html` 不显示画廊作者说明。
- 所有页面均不包含对外内容禁词（完整清单见 `50-sale-package.md`：来源视频词、参考原图与本地路径词、内部路径与流程词、模型名称与作者声明），也不包含 `styles-data`。研究正文中关于视频媒介本身的一般讨论（如 VHS、短视频、沙动画、录像艺术）允许保留。
- 统一页头导航只有「画廊」（`index.html`）与「研究总览」（`research/00-overview.html`），无「首页」/「调研方法」/「外部参考」导航项；不存在指向 `gallery/index.html`、`10-research-method.html`、`20-reference-projects.html` 的站内链接。
- 无外部资源引用：无外链 `<script src>`、外链 `<link href="http(s)://...">`、外链 `<img>`、`fetch(`、`@import`；正文中的外部 URL 仅作为文字或普通 `<a href>` 允许。
- 所有站内 `href`/`src` 相对路径解析后指向存在文件；页面不引用不存在的 `.md` 文件。
- 风格文档阅读页包含编号与中英文名、分类、来源数量元信息；不含“视频起始时间码”；元信息内含 SVG 链接，且下方含 `<figure class="doc-svg">` 渲染对应 `../../svg/NNN-slug.svg`（带链接与 `img`）；含目录链接、上一篇/下一篇（边界不越界）、返回画廊（`../../index.html`）、查看 SVG、返回研究总览（`../00-overview.html`）。
- 研究总览页含分类统计与 100 行风格索引（链接到 `styles/NNN-slug.html` 与 `../svg/NNN-slug.svg`），不包含 `视频`、视频原句/时间码列、来源转录说明或内部产物路径规则；不生成 `docs/design/` 页面。

### 画廊

- `site/index.html` 含 100 张卡片 DOM，编号、中英文名、slug、分类与 `00-overview.md` 一致；不包含 `styles-data` 内联 JSON。
- 卡片 `data-category`、`data-search` 与链接 `svg/NNN-slug.svg`、`research/styles/NNN-slug.html` 均指向存在文件；不含 `preview`/`prototype` 字段。
- 含搜索框、分类筛选、`aria-live` 计数；每张卡片只使用 SVG 缩略图与两个链接；无 `gallery-source` 或来源视频链接。

### 售卖包

- `python scripts/build_package.py --check` 校验：`dist/art-style-collection/` 与 zip 内容一致，目录清单仅含 `50-sale-package.md` 规定的文件（README.txt、index.html、研究总览、100 阅读页、共享样式、100 SVG、100 Markdown）。
- 售卖包中不存在工程/设计/脚本/来源记录文件，也不存在对外内容禁词、模型/作者说明与 `styles-data`；Markdown 无 YAML front matter 且文首为一级标题；HTML 链接均指向包内存在的文件；`README.txt` 含打开方式与 `markdown/`、`svg/` 用途。
- `validate.py` 仅在本地存在 `dist/art-style-collection/` 时检查售卖包合规与漂移；CI（`GITHUB_ACTIONS=true`）或 `dist/` 缺失时跳过，本地验收仍须运行 `build_package.py --check`。

### 构建漂移

- 全量校验时运行 `python scripts/build_site.py --check`（或直接比较生成结果），生成页面与当前 Markdown/索引/模板完全一致；否则列出差异并失败。
- 售卖包漂移由 `python scripts/build_package.py --check` 检查。

## 独立复核输出格式要求

`reviewer` 最终回复必须给出一张表：风格编号 | 文档 | SVG | 问题与证据；以及对本批的结论 `PASS` / `FAIL (n issues)`。禁止只说“看起来不错”。

`evidence-auditor` 输出：被抽主张、所依据 URL、判断（supported/contradicted/unclear）、一句话依据。

## 人工目视要点

- SVG：主体是否完整、风格是否可辨、是否存在可见文字/栅格化痕迹/过小细节。
- 站点页面：画廊首页、研究总览、文档页排版是否清晰；导航仅画廊/研究总览；文档页 SVG 示例是否正常显示；目录/上下篇/移动端表格是否可用；是否不出现模型/作者说明；是否出现任何视频来源/时间码信息。
- 画廊：卡片是否只展示 SVG 且缩略图无变形；搜索/分类/空态/键盘操作是否正常。
- 文档：第 4 节是否对应风格语法、第 5 节是否对应随包交付的 SVG 视觉示例；第 11 节提示词是否具体可执行；第 12 节来源是否可信。
- 售卖包：解压 `dist/art-style-collection.zip`，用 `file://` 打开包内 `index.html`、研究总览与抽样阅读页，确认无外部请求、无工程/来源信息泄露。
