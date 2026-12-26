# 验证与测试说明

## 验证层级

1. **自动校验（100% 覆盖）**：`python scripts/validate.py` 检查全部交付物的强制项，任何一项失败即阻断提交/合并；增量修改可用 `--range NNN-MMM`（只检查指定编号区间）或 `--docs-only`（只检查研究文档）。全量验证同时检查 `site/` 生成物与 Markdown 源一致（调用 `scripts/build_site.py --check` 或等价逻辑）。
2. **独立复核（批量新增/修改时）**：
   - 2 个 `reviewer` 各负责 5 个风格，检查研究文档结构/事实表述/引用格式与 SVG 源码；每人工具调用上限 **25 次**、超时 20 分钟。站点页面交互与 SVG 渲染由主会话检查。
   - 1 个 `evidence-auditor` 抽 **2 个风格 × 2 条主张 = 4 条主张**，最多 8 次检索；核对【已核实】来源是否支持正文表述，输出 supported / contradicted / unclear。
   - 站点改造/批量模板改动时，另派 1 个 `reviewer` 只读复核站点生成脚本、校验脚本与生成页面（工具调用上限 25 次）。
3. **主会话复核**：
   - 查看自动校验输出、构建检查与独立复核报告；失败项退回修复。
   - 抽样打开 10 张 SVG 检查 1280×720 实际渲染与风格可辨度；抽查 10 篇文档阅读页的正文、目录与来源。
   - 在真实浏览器中以 375px 与 1280px 检查首页、画廊、文档页无横向溢出、无遮挡、可键盘操作。
4. **站点验收**：见 `40-site-spec.md` 与 `30-gallery-spec.md` 的验收条目；主会话需验证 `file://` 离线打开与 GitHub Pages 线上地址。

## 自动校验项（`scripts/validate.py`）

### 文件与命名

- `docs/research/00-overview.md` 存在，含 100 行索引表；索引中 100 个 `NNN-slug` 唯一、连续 `001–100`。
- 每个风格对应：`docs/research/styles/NNN-slug.md` 与 `site/svg/NNN-slug.svg` 存在；`docs/research/styles/` 无多余未登记 Markdown；`site/svg/` 无多余未登记 SVG。
- 顶部研究 Markdown：`docs/research/00-overview.md`、`10-research-method.md`、`20-reference-projects.md` 存在。
- 站点文件：`site/index.html`、`site/gallery/index.html`、`site/css/site.css`、3 篇顶部研究 HTML、100 篇风格 HTML 均存在；无多余未登记的生成 HTML。
- 公开页面与资产只位于 `site/`；`docs/ui/prototype/` 目录不存在；`docs/ui/DESIGN.md` 保留为视觉规范文档。
- `references/art-styles/` 下 100 张原图存在（本地全量校验要求）；GitHub Actions 等 CI 环境（`GITHUB_ACTIONS=true`）因原图不入库而跳过原图存在性检查；两种环境都校验 `.gitignore` 忽略 `references/art-styles/`、`git check-ignore` 命中与 `git ls-files` 未跟踪任何原图。

### 研究文档

- Front matter 字段齐全且与索引一致（index/code/name_zh/name_en/slug/category/video_timecode/reference_image）。
- 12 个二级标题 `## 1. …` 至 `## 12. …` 全且顺序正确。
- 第 1–11 节汉字数（Unicode `U+4E00–U+9FFF`，含表格单元格中文，不含 front matter 与第 12 节）在 1800–3300 之间。
- 第 11 节含 6 层提示词表与简洁/详细/负向提示词及依据声明。
- 第 12 节来源列表 ≥5 条，含 URL、访问日期与 `类型：博物馆|学术|百科|机构|一般`；权威类型（博物馆/学术/百科/机构）≥2 条；`【已核实】` 至少 2 条；`sources_count`/`authoritative_sources_count`/`verified_sources_count` 与正文一致；不含明显占位符（如 TODO、待补）。
- 来源 URL 中无 `example.com` 等占位域名。

### SVG

- 位于 `site/svg/NNN-slug.svg`，标准 XML 解析成功；根 `svg` 的 `viewBox="0 0 1280 720"`；含 `<title>` 与 `<desc>`。
- 无 `<text`、`<tspan`、`<image`、`<foreignObject`、`<script`、`http(s)://`、`data:image`、外部 `href`/`xlink:href`；无 `@import`。
- 文件 ≤300 KB；含至少 8 个绘图元素（路径/形状/组等，排除 defs）且不是单一色块。

### 站点页面与作者声明

- 105 个站点 HTML（首页 1 + 画廊 1 + 研究文档 103）均含 `<html lang="zh-CN">`、`<title>`、`meta description`、`<meta name="author" content="deepseek-v4.1-flash-1214">` 与共享样式 `<link rel="stylesheet" href="...site.css">`（相对路径且目标存在）。
- 所有页面页脚含「本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。」；首页显眼区域同样包含该声明。
- 无外部资源引用：无外链 `<script src>`、外链 `<link href="http(s)://...">`、外链 `<img>`、`fetch(`、`@import`；正文中的外部 URL 仅作为文字或普通 `<a href>` 允许。
- 所有站内 `href`/`src` 相对路径解析后指向存在文件；页面不引用不存在的 `.md` 文件。
- 风格文档阅读页包含编号与中英文名、元信息、目录链接、上一篇/下一篇（边界不越界）、返回画廊、查看 SVG、返回研究总览；顶部研究文档阅读页包含目录与导航。
- 首页包含入口链接（画廊、研究总览、调研方法、外部参考）与分类统计；不生成 `docs/design/` 页面。

### 画廊

- 内联 JSON 含 100 条记录，字段为 `index`/`code`/`name_zh`/`name_en`/`slug`/`category`/`svg`/`doc`，与 `00-overview.md` 一致。
- `svg` 路径为 `../svg/NNN-slug.svg`，`doc` 路径为 `../research/styles/NNN-slug.html`，均存在；不含 `preview`/`prototype` 字段。
- 含搜索框、分类筛选、`aria-live` 计数；每张卡片只使用 SVG 缩略图与两个链接。

### 构建漂移

- 全量校验时运行 `python scripts/build_site.py --check`（或直接比较生成结果），生成页面与当前 Markdown/索引/模板完全一致；否则列出差异并失败。

## 独立复核输出格式要求

`reviewer` 最终回复必须给出一张表：风格编号 | 文档 | SVG | 问题与证据；以及对本批的结论 `PASS` / `FAIL (n issues)`。禁止只说“看起来不错”。

`evidence-auditor` 输出：被抽主张、所依据 URL、判断（supported/contradicted/unclear）、一句话依据。

## 人工目视要点

- SVG：主体是否完整、风格是否可辨、是否存在可见文字/栅格化痕迹/过小细节。
- 站点页面：首页与文档页排版是否清晰、导航/目录/上下篇是否可达、移动端表格是否可横向滚动、作者声明是否可见。
- 画廊：卡片是否只展示 SVG 且缩略图无变形；搜索/分类/空态/键盘操作是否正常。
- 文档：第 4、5 节是否真正对应本地原图与风格语法；第 11 节提示词是否具体可执行；第 12 节来源是否可信。
