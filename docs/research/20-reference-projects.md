# 外部参考项目与组件调研

> 调研时间：2026-12-25。核实口径：本轮实际读到正文/官方片段的 URL 记为【已核实】；仅搜索摘要或访问失败记为【未核实】。本机 GitHub 主站与 raw 域名解析到 127.0.0.1，GitHub 仓库内容通过 jsDelivr 镜像读取（部分仓库另经 `gh api` 核对元数据）。

## 1. 结论摘要

- 最贴近本项目形态的是 `guoyunfeifeifei/style-atlas`：结构化数据 + 单页离线检索 + 逐条详情；但其仓库没有正式 LICENSE，文本/图片/JSON 不直接搬运，只借鉴字段与交互结构。
- 最值得借鉴证据规范的是 `YanKaFei/art-aesthetic-vault-2.0`：来源—观察—提示词—证据等级—限制显式化；其多许可图片与自定义 L0–L6 不照搬。
- `@genart-dev/styles` 提供 MIT 许可下清晰的数据模型与分层配方；规模仅 30 个运动，不引入 npm 包。
- 本项目面向离线静态站点，运行时不需要 Rough.js、SVG.js、Excalidraw；站点页面与画廊用原生 HTML/CSS/SVG + 少量内联 JS，Markdown 在构建期渲染。
- 权威来源组合建议：Tate（术语，已核实）、The Met Open Access（CC0 数据与图像入口，已核实关键条款）；WikiArt/Britannica/MoMA 本轮访问失败，只作发现线索。
- 合规路径：所有 SVG 与站点页面原创；研究文档做原创转述并短引来源；不复制任何外部图片、词条文本或提示词。

## 2. 主要参考项目

### 2.1 `guoyunfeifeifei/style-atlas`

- 规模（README 自报）：1827 个双语词条、1741 张参考图、10 个领域、133 个类别；`styles.json`/`styles.csv` 为数据，直接双击 `index.html` 离线检索、筛选、详情、复制提示词。
- 可借鉴字段：`en / zh / aliases / domain / category / era / origin / def / cues / refs / prompt / image`；`cues` 要求 5–7 个可操作视觉特征；收录标准强调“可命名的视觉后果”。
- 授权：仓库无根 `LICENSE`/`LICENSE.md`；docs 声称“生成的词条文本可自由用于研究与创作”，但图片逐图保留原作者授权；不能视为 MIT/CC 许可。
- 来源：[README（jsDelivr）](https://cdn.jsdelivr.net/gh/guoyunfeifeifei/style-atlas@main/README.md)【已核实】、[docs/README.md（jsDelivr）](https://cdn.jsdelivr.net/gh/guoyunfeifeifei/style-atlas@main/docs/README.md)【已核实】、[docs/coverage.md（jsDelivr）](https://cdn.jsdelivr.net/gh/guoyunfeifeifei/style-atlas@main/docs/coverage.md)【已核实】、LICENSE（404，不存在）【已核实】。
- **采用**：单页离线检索、数据驱动、`cues` 思路、覆盖/审计意识。
- **不采用**：其词条文本、提示词、JSON、图片；运行时多文件方案。

### 2.2 `YanKaFei/art-aesthetic-vault-2.0`

- 形态：Obsidian 知识库 + CLI/Agent skill；流程为“参考卡 → 逐图观察 → 多图矩阵 → 提示词 → 证据等级”。README 自报 203 参考、196 作品、80 张 L3 逐图深读、10 种语言、172 张提示词（85 IMAGE_DERIVED + 87 TEMPLATE_DERIVED）。
- 证据等级 L0–L6（收录/概览/单图/深度/比较/迁移/生成）是项目自定义工作流阶梯，不是通用科学证据分级；强调不把 L1 说成 L3、没做的也写出来。
- 许可：代码与文本 MIT；参考图逐卡授权（CC0、CC-BY、CC BY-SA、PD、CC BY-NC-SA、私人研究等），MIT 不覆盖图片。
- 来源：[README（jsDelivr）](https://cdn.jsdelivr.net/gh/YanKaFei/art-aesthetic-vault-2.0@main/README.md)【已核实】、[LICENSE（jsDelivr）](https://cdn.jsdelivr.net/gh/YanKaFei/art-aesthetic-vault-2.0@main/LICENSE)【已核实】。
- **采用**：来源/观察/提示词/限制绑定的证据链；“未核实/未读图”显式标注；提示词分层与 grounding 标注思想。
- **不采用**：照搬 L0–L6 标签；其多许可图片；Obsidian 目录结构。

### 2.3 `@genart-dev/styles`（npm）

- 0.1.0、MIT：30 个 art movements、14 位艺术家、12 种媒介、26 个风格配方；Movement 字段含 era/region/year/characteristics/related movements/tags；recipe 含 layer stack、suggestedPalette、agentGuidance。
- 来源：[npm registry 元数据](https://registry.npmjs.org/@genart-dev%2Fstyles)【已核实】。
- **采用**：稳定 ID + 关系字段 + 配方变体；分层提示词（风格/光线/色彩/构图/媒介/情绪/镜头 + 独立主体）的方法论参考。
- **不采用**：npm 依赖；其 30 运动规模不足以覆盖 100 种风格。

### 2.4 其他项目（仅方法论参考）

| 项目 | 核实状态 | 可借鉴点 | 限制 |
| :--- | :--- | :--- | :--- |
| VigoZhao/AI-Visual-Prompt-Cookbook | LICENSE 文件【已核实】MIT；README 细节【未核实】 | 每风格一份可机读 JSON 的形态 | 字段未核实，不复制文本 |
| bthnbdk/ai-art-style-prompts | LICENSE【已核实】CC BY 4.0（含 Aesthetics Wiki CC BY-SA 说明）；细节【未核实】 | 固定主体跨风格对照；test prompt + style block | 若复用需署名并相同方式共享；不复制 |
| wailii/style-atlas | 【未核实】仅搜索摘要 | 每风格一个参考页的展示形式 | 许可未识别，偏 UI 风格 |
| Anima-Style-Explorer | 【未核实】搜索摘要 | 画师风格检索 | 数据与许可未核实 |

## 3. 组件与工具评估

| 组件 | 事实 | 结论 |
| :--- | :--- | :--- |
| Rough.js | 官网自述 <9kB gzip；npm 4.6.6 MIT；手绘风 SVG/Canvas 图元 | 不作运行时依赖；如需草图抖动可在构建期使用后静态化 |
| SVG.js | 文档 3.2：MIT、无依赖；npm 3.2.12 解包约 2.24 MB | 不引入；原生 SVG + CSS 足够 |
| Excalidraw | npm 0.18.1 MIT，约 46.8 MB 解包，需 React；编辑器定位 | 仅可作作者手工草稿工具，不嵌入页面 |
| 原生 HTML/CSS/JS + 内联 SVG | 浏览器原生能力，零依赖 | **采用**：静态站点页面与画廊内联原生 JS |
| Chrome headless | 本机已安装，已验证 `--screenshot` 输出 1280×720 PNG | **仅作验证**：人工/主会话检查页面渲染与交互，不参与构建，不生成站点资源 |
| `mistune` | BSD-3-Clause；3.4.0；本机已安装 3.3.4；纯 Python，无外部运行时依赖；提供 table 插件与 HTML 转义 | **采用**：构建期 Markdown 渲染（`scripts/build_site.py`），不进入站点运行时 |
| `marked` | 18.4.4；MIT；可用于浏览器/Node；raw HTML 不转义 | 不采用：浏览器端渲染与离线约束；raw HTML 不转义 |
| `markdown-it` | 15.2.1；MIT；min UMD 约 105KB | 不采用：站点不需要浏览器端 Markdown 运行时代码 |
| `snarkdown` | 2.0.0；无表格支持 | 不采用：不支持研究文档中的表格 |
| `zero-md` | 3.1.9；ISC；依赖 HTTP/CDN，`file://` 不可用 | 不采用：违反离线与无外部资源要求 |
| `heti` | MIT；约 23.9KB | 仅参考中文排版思路，不整包引入 |
| `han.css` | MIT；约 61KB+字体 | 仅参考，不整包引入（字体与体积不符离线约束） |

## 4. 权威来源与许可提醒

- **[Tate Art Terms](https://www.tate.org.uk/art/art-terms/a)**【已核实】：英文术语与简短定义的快速交叉核验来源。
- **[The Met Open Access](https://www.metmuseum.org/hubs/open-access)**【已核实关键条款】：公版作品图像与基础数据 CC0；不代表全部馆藏图都可自由使用。
- **[The Met Heilbrunn Timeline](https://www.metmuseum.org/toah/about)**【未核实直连】、**[WikiArt](https://www.wikiart.org/en/paintings-by-style)**【未核实】、**[Britannica](https://www.britannica.com/explore/art-movements-styles)**【未核实】、**[MoMA glossary](https://www.moma.org/learn/moma_learning/glossary/)**【未核实】：仅作后续人工核验候选或发现线索，不作已核实依据。
- 许可边界：不复制 `style-atlas` 数据/文本/图片；不复制 `art-aesthetic-vault` 图片；不复制 WikiArt/商业参考站图片；外部图片只接受逐件可核验 CC0/PD（本轮 100 张参考原图是本地 AI 参考图，不用于再分发）。本报告为工程建议，不构成法律意见。

## 5. 对项目的直接落地

1. 风格索引字段参考 `style-atlas`（编号/中英文名/别名/分类/年代/视频原句/路径），但不照搬其数据。
2. 每篇研究文档固定来源—观察—提示词—限制链条，来源标【已核实】/【未核实】；不设自定义 L0–L6 等级。
3. 第 11 节提示词按 6 层 + 主体与负向词整理，声明为模板化整理。
4. `site/` 为纯静态站点：`scripts/build_site.py` 在构建期生成画廊首页 `site/index.html`、研究总览 `site/research/00-overview.html` 与 100 篇风格阅读页 `site/research/styles/*.html`；运行时不加载 Markdown 运行时或第三方库。
5. `site/css/site.css` 为全站唯一共享样式与视觉 tokens；`site/svg/NNN-slug.svg` 是唯一视觉示例，画廊卡片只使用 SVG 缩略图与相对路径离线链接。
6. `docs/design/architecture.md` 记录采用/不采用清单；所有产物原创，不搬运素材。
