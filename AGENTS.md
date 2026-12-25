# learn-art-style 项目规则

本文件只放仓库内协作约束；项目定位、目录与规范入口见 `docs/docs-map.md`。

## 项目状态

- 当前版本 `v0.1.0`，变更记录见 `CHANGELOG.md`。
- 已交付 100 种风格的深度研究文档、HTML 低保真原型、SVG 图片示例与离线汇总画廊。
- 项目为纯静态内容库：无后端、无数据库、无运行时第三方依赖；产物必须离线可用。

## 事实源与边界

- 风格唯一索引：`docs/research/00-overview.md`（编号 `001–100`，与视频顺序及本地原图 `001.webp–100.webp` 一一对应）。
- 参考原图只作本地分析：存放在 `references/art-styles/`，被 `.gitignore` 忽略；禁止提交、禁止在 HTML/SVG/画廊中引用或内嵌。
- 原型与 SVG 示例全部原创；禁止使用第三方图片、Logo、受版权保护角色或素材；不复制参考原图的角色造型。
- 画廊数据以 `docs/research/00-overview.md` 为唯一来源；修改索引、原型或 SVG 后必须同步画廊并重新校验。

## 产物与命名

| 产物 | 路径 |
| :--- | :--- |
| 研究文档 | `docs/research/styles/NNN-slug.md` |
| HTML 低保真原型 | `docs/ui/prototype/lowfi/NNN-slug/index.html`（旁附 `preview.png`） |
| SVG 示例 | `docs/ui/prototype/svg/NNN-slug.svg` |
| 汇总画廊 | `docs/ui/prototype/index.html` |
| 交付物校验脚本 | `scripts/validate.py` |
| 参考原图（忽略） | `references/art-styles/NNN.webp` |

- `NNN` 为三位零填充编号；`slug` 只取 `docs/research/00-overview.md` 中的值，不得自行改名。
- 代码与文档中的 `NNN-slug` 目录名、文件名必须完全一致。

## 文档规则

- 每篇研究文档固定 12 节，正文 2000–3000 汉字（校验容差 1800–3300），至少 5 个来源（≥2 个权威来源），逐条标注【已核实】/【未核实】并写访问日期。规范见 `docs/design/10-style-doc-spec.md`。
- 禁止编造艺术家、作品、年代、来源或 URL；无法核实就写【未核实】。
- 设计文档不记录历史决策选项（不写“Qn=x”）；不复制实现代码；`docs/design/` 单文件不超过 300 行。
- 数据模型、API 文档不适用本项目，不建立 `docs/db/`、`docs/api/`。
- 注释只允许必要的工具注释，不写解释性注释。

## 视觉产物规则

- HTML 原型与 SVG 规格见 `docs/design/20-prototype-spec.md`，画廊规格见 `docs/design/30-gallery-spec.md`。
- HTML 原型固定 1280×720 画板、单文件自包含；SVG 纯矢量、无可见文字、无位图与外链。
- 每个 HTML 原型必须用 Chrome headless 渲染 `preview.png`（1280×720）并自检。
- 画廊为单文件离线页面，数据内联，不发起网络请求。

## 验证与变更

- 任何改动后运行 `python scripts/validate.py`；局部自查可用 `--range NNN-MMM` 或 `--docs-only`；提交前必须全量通过。
- 修改索引、文档、原型、SVG 或画廊后，保持 `docs/docs-map.md`、相关设计文档与 `CHANGELOG.md` 同步。
- 不删除或覆盖用户改动；不添加 Contributor；不擅自 bump 版本；发布时更新 `CHANGELOG.md` 并打 tag。
- 批量维护任务可使用子代理：单次同时运行不超过 8 个（`globalConcurrencyLimit: 8`），每次 fan-out 不超过 10 个子任务。
- 角色分工：调研用 `researcher`（可联网、写文档）；制作原型/SVG 用 `worker`（可运行脚本、渲染、改文件）；独立验证用 `reviewer` / `evidence-auditor`（只读）。
- 独立验证限量：每批 2 个 `reviewer` 各负责 5 个风格、各 ≤25 次工具调用；`evidence-auditor` 每批抽 2 个风格 × 2 条主张、≤8 次检索。
- 任务卡见 `docs/design/tasks.md`，只由主会话维护；任务卡在临时 worktree/branch 中执行、验证后合并清理；完成即删除卡片并修复依赖引用；每卡一次 commit，首行 `TNN 任务卡标题`。
