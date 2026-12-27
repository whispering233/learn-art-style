# learn-art-style 项目规则

本文件只放仓库内协作约束；项目定位、目录与规范入口见 `docs/docs-map.md`。

## 项目状态

- 当前版本 `v0.2.0`，变更记录见 `CHANGELOG.md`。
- 已交付 100 篇风格深度研究文档、3 篇顶部研究文档（总览、调研方法、外部参考；其中调研方法与外部参考仅在仓库内部保留）、100 张 SVG 图片示例与 `site/` 静态网站（画廊首页 `site/index.html`、研究总览 `site/research/00-overview.html`、100 篇风格阅读页，共 102 个 HTML）。
- 项目为纯静态内容站点：无后端、无数据库、无运行时第三方依赖；产物必须离线可用。构建期使用 Python `mistune` 生成站点 HTML，校验使用 Python 标准库与 `defusedxml`。
- 售卖包由 `scripts/build_package.py` 生成到 `dist/art-style-collection/` 与 zip（`dist/` 忽略，不提交）；包内仅含买家可见内容，不含工程脚手架、设计/内部文档与来源记录。

## 事实源与边界

- 风格唯一索引：`docs/research/00-overview.md`（编号 `001–100`，与视频顺序及本地原图 `001.webp–100.webp` 一一对应）。
- 参考原图只作本地分析：存放在 `references/art-styles/`，被 `.gitignore` 忽略；禁止提交、禁止在站点页面/SVG/画廊中引用或内嵌。
- SVG 与站点视觉全部原创；禁止使用第三方图片、Logo、受版权保护角色或素材；不复制参考原图的角色造型。
- 站点 HTML 以研究 Markdown 与索引为源，由 `scripts/build_site.py` 生成并提交；不得手工修改生成的 HTML；画廊数据与索引以 `docs/research/00-overview.md` 为唯一来源；修改索引、文档或 SVG 后必须重新生成站点并校验。
- 站点不发布内部调研方法与外部参考页面；研究文档与站点页面不出现来源视频、视频时间码、来源视频引述、参考原图、本地路径与内部工程/流程用语，索引线索统一写成「提示语」等中性表述（研究主题本身的视频媒介讨论保留）；来源说明只保留在 `README.md`、`docs/research/00-overview.md` 与 `10-research-method.md` 等内部文档中。

## 产物与命名

| 产物 | 路径 |
| :--- | :--- |
| 风格研究文档 | `docs/research/styles/NNN-slug.md` |
| 顶部研究文档 | `docs/research/{00-overview,10-research-method,20-reference-projects}.md` |
| 研究总览 | `site/research/00-overview.html` |
| 风格研究阅读页 | `site/research/styles/NNN-slug.html` |
| SVG 示例 | `site/svg/NNN-slug.svg` |
| 站点首页（画廊） | `site/index.html` |
| 站点共享样式 | `site/css/site.css` |
| 站点生成脚本 | `scripts/build_site.py`（`--check` 检查生成物漂移） |
| 交付物校验脚本 | `scripts/validate.py` |
| 售卖包（忽略） | `dist/art-style-collection/`、`dist/art-style-collection.zip` |
| 售卖包生成脚本 | `scripts/build_package.py`（`--check` 检查包与源一致且合规） |
| 发布工作流 | `.github/workflows/pages.yml` |
| 参考原图（忽略） | `references/art-styles/NNN.webp` |

- `NNN` 为三位零填充编号；`slug` 只取 `docs/research/00-overview.md` 中的值，不得自行改名。
- 代码与文档中的 `NNN-slug` 目录名、文件名必须完全一致。
- 公开页面与资产只位于 `site/`；`docs/ui/DESIGN.md` 保留为视觉规范文档。

## 文档规则

- 每篇研究文档固定 12 节，正文 2000–3000 汉字（校验容差 1800–3300），至少 5 个来源（≥2 个权威来源），逐条标注【已核实】/【未核实】并写访问日期。第 5 节标题为「视觉示例细读」，观察对象为随包交付的 SVG 示例；不写来源视频、参考原图与内部流程用语。规范见 `docs/design/10-style-doc-spec.md`。
- 禁止编造艺术家、作品、年代、来源或 URL；无法核实就写【未核实】。
- 设计文档不记录历史决策选项（不写“Qn=x”）；不复制实现代码；`docs/design/` 单文件不超过 300 行。
- 数据模型、API 文档不适用本项目，不建立 `docs/db/`、`docs/api/`。
- 注释只允许必要的工具注释，不写解释性注释。

## 视觉产物规则

- SVG 规格见 `docs/design/20-prototype-spec.md`；站点页面规范见 `docs/design/40-site-spec.md`，画廊规范见 `docs/design/30-gallery-spec.md`，视觉规范见 `docs/ui/DESIGN.md`。
- SVG 固定 `viewBox="0 0 1280 720"`，纯矢量、无可见文字、无位图与外链；是唯一视觉示例。
- 站点页面统一引用共享样式 `site/css/site.css`，使用相对路径与统一导航（画廊 / 研究总览）/页脚；不得引用外部脚本、字体、CDN、图片或外链资源；正文外部链接只作普通 `<a href>`。
- 风格阅读页元信息包含 SVG 链接，并在元信息下方直接渲染对应 SVG 示例；站点不设独立着陆页，画廊即首页。
- 站点页面不发起运行时 `fetch()`；画廊搜索/筛选使用内联原生 JS；生成页面不得含外部资源引用。
- 作者声明：全站每个生成页面页脚、首页显眼区域、售卖包 `README.txt` 顶部与 `README.md` 顶部显示精确文案「本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。」；所有站点页面 `<head>` 包含 `<meta name="author" content="deepseek-v4.1-flash-1214">`；不修改 100 张 SVG 的视觉内容与元数据。

## 验证与变更

- 任何改动后运行 `python scripts/validate.py`；局部自查可用 `--range NNN-MMM` 或 `--docs-only`；提交前必须全量通过；全量校验包含 `scripts/build_site.py --check` 漂移检查，本地生成售卖包后须 `python scripts/build_package.py --check` 通过（CI 不生成、不检查 `dist/`）。
- 售卖包规范见 `docs/design/50-sale-package.md`；对外研究文档与站点页面须通过禁词与路径检查。
- 修改研究 Markdown 或索引后运行 `python scripts/build_site.py` 重新生成并提交 `site/`；`site/css/site.css` 与 `site/svg/*.svg` 为手写资产。
- 修改索引、文档、SVG、站点或构建模板后，保持 `docs/docs-map.md`、相关设计文档与 `CHANGELOG.md` 同步。
- 不删除或覆盖用户改动；不添加 Contributor；不擅自 bump 版本；发布时更新 `CHANGELOG.md` 并打 tag。
- 批量维护任务可使用子代理：单次同时运行不超过 8 个（`globalConcurrencyLimit: 8`），每次 fan-out 不超过 10 个子任务。
- 角色分工：调研用 `researcher`（可联网、写文档）；制作 SVG、样式与站点相关实现用 `worker`（可运行脚本、渲染、改文件）；独立验证用 `reviewer` / `evidence-auditor`（只读）。
- 独立验证限量：每批 2 个 `reviewer` 各负责 5 个风格、各 ≤25 次工具调用；`evidence-auditor` 每批抽 2 个风格 × 2 条主张、≤8 次检索。
- 任务卡见 `docs/design/tasks.md`，只由主会话维护；任务卡在临时 worktree/branch 中执行、验证后合并清理；完成即删除卡片并修复依赖引用；每卡一次 commit，首行 `TNN 任务卡标题`。
- 发布：推送到 `main` 后由 `.github/workflows/pages.yml` 校验并发布 `site/` 到 GitHub Pages（`https://whispering233.github.io/learn-art-style/`）。
