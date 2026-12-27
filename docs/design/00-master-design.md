# 总体设计

## 定位

`learn-art-style` 是一个以 100 种艺术风格为对象的研究与视觉演示静态网站：为每种风格交付一篇深度研究文档与一张独立 SVG 图片示例，并提供可在线访问、也可离线打开的静态网站。

站点只有两个顶层页面：**画廊页**（`site/index.html`，站点入口）与**研究总览**（`site/research/00-overview.html`）；100 篇风格研究的阅读页从研究总览进入。站点产物位于 `site/`：读者直接双击 `site/index.html` 即可离线浏览，无需构建、联网、后端或数据库；线上通过 GitHub Pages 发布。

## 唯一事实源

| 内容 | 唯一事实源 |
| :--- | :--- |
| 100 种风格索引（编号、中英文名、slug、分类） | `docs/research/00-overview.md` |
| 每种风格的调研内容 | `docs/research/styles/NNN-slug.md` |
| 研究总览 | `docs/research/00-overview.md` |
| 内部调研方法、外部参考记录 | `docs/research/10-research-method.md`、`20-reference-projects.md`（仅仓库内部保留，不生成站点页面） |
| 参考原图（本地、不提交） | `references/art-styles/NNN.webp` |

站点 HTML 由 `scripts/build_site.py` 从研究 Markdown 与索引生成并输出到 `site/`；视觉样式以 `site/css/site.css`（规范见 `docs/ui/DESIGN.md`）为准；SVG 示例位于 `site/svg/NNN-slug.svg`。研究文档与站点页面不出现来源视频、参考原图、本地路径与内部流程用语；来源说明仅保留在 `README.md` 等内部文档中。

售卖包由 `scripts/build_package.py` 生成到 `dist/art-style-collection/`（不提交），面向买家交付离线 HTML 站点、100 张 SVG、100 篇清洗版 Markdown 与 `README.txt`，规范见 `50-sale-package.md`。

## 交付物

| 交付物 | 数量 | 说明 |
| :--- | :--- | :--- |
| 深度风格研究文档 | 100 | 12 节，正文 2000–3000 汉字（校验容差 1800–3300），≥5 来源（≥2 权威），见 `10-style-doc-spec.md` |
| 研究总览 | 1 | `site/research/00-overview.html`，分类统计与 100 种风格索引，见 `40-site-spec.md` |
| 内部调研文档 | 2 | `docs/research/10-research-method.md`、`20-reference-projects.md`，不生成站点页面 |
| SVG 图片示例 | 100 | `site/svg/NNN-slug.svg`，`viewBox="0 0 1280 720"` 纯矢量，无可见文字，见 `20-prototype-spec.md` |
| 画廊首页 | 1 | `site/index.html`，直接展示 100 张 SVG 卡片、搜索与分类筛选，见 `30-gallery-spec.md` |
| 风格研究阅读页 | 100 | `site/research/styles/NNN-slug.html`，由 Markdown 生成，见 `40-site-spec.md` |
| 站点共享样式 | 1 | `site/css/site.css`，全局 tokens 与页面样式 |
| 售卖包 | 1 | `dist/art-style-collection/` + zip（不提交），HTML 站点 + 100 SVG + 100 清洗版 Markdown + README.txt，见 `50-sale-package.md` |

站点共 102 个 HTML 页面（画廊首页 1 + 研究总览 1 + 风格研究阅读页 100）。

## 风格体系

100 种风格编号 `001–100`，每种取一个主类别用于检索与画廊筛选；类别只作导航，不是学术分类定论。

| 类别 | 数量 |
| :--- | ---: |
| 绘画与纯艺术 | 34 |
| 网络美学与亚文化 | 17 |
| 版画、插画与漫画 | 10 |
| 工艺与装饰 | 9 |
| 摄影与电影 | 8 |
| 数字艺术与游戏美术 | 6 |
| 动画 | 6 |
| 建筑、工业与空间设计 | 5 |
| 平面设计与字体 | 5 |

## 设计原则

1. **原图只读**：参考原图仅用于文档分析与 SVG 设计的观察依据，不进入仓库、不进入页面、不进入矢量文件。
2. **原创视觉**：SVG 全部用代码原创绘制；不复制参考原图画面、第三方插画、Logo 或受版权保护角色。
3. **可核对**：研究文档的来源必须真实可访问并标注核实状态；未核实内容显式标注，不把推断写成事实。
4. **离线可用**：站点页面、画廊、SVG 不依赖 CDN、外部字体、网络接口或运行时构建；所有站内链接使用相对路径。
5. **站点独立呈现**：站点导航、画廊、研究总览与文档元信息只呈现风格研究与 SVG 内容，不展示来源视频、视频时间码或视频来源链接；来源说明保留在内部文档。
6. **对外内容净化**：研究文档、站点页面与售卖包不出现来源视频、参考原图、本地路径与内部工程/流程用语；售卖包不包含任何工程脚手架或内部文档。
7. **质量优先于铺量**：批量维护按每批 10 个风格独立验收，未通过不合并。

## 范围与非目标

### 范围内

- 100 种风格的研究文档、100 张 SVG 示例、静态网站画廊首页、研究总览与 100 篇风格阅读页。
- 仓库内部的调研方法与外部参考记录（不发布到站点、不进入售卖包）。
- 面向买家的售卖包（HTML 站点 + 100 SVG + 100 清洗版 Markdown + README.txt）。
- 风格英文名与 slug 的标准化、来源标注、站点构建与验证工具。

### 非目标

- 不构建生产级 Web 应用、后端服务、数据库或用户系统。
- 不做 100 张商业级精细插画；SVG 用于说明风格视觉语法。
- 不搬运或重新分发第三方图片、词条文本、提示词或数据集。
- 不发布内部设计规范文档（`docs/design/`）或内部调研文档为站点页面。
- 不在站点、研究文档或售卖包中展示来源视频、参考原图与内部工程/流程信息。

## 总体验收

- 交付物数量：风格研究文档 100、研究总览 1、内部调研文档 2、SVG 100、画廊首页 1、风格阅读页 100、共享样式 1；站点 HTML 共 102 页。
- 命名与索引：文件路径 `NNN-slug` 与 `docs/research/00-overview.md` 完全一致；SVG 位于 `site/svg/`，阅读页位于 `site/research/styles/`。
- 规格符合：`10-style-doc-spec.md`、`20-prototype-spec.md`、`30-gallery-spec.md`、`40-site-spec.md` 的强制项全部通过。
- 离线与合规：站点无外部网络资源；`site/` 可在 `file://` 下浏览；仓库不跟踪 `references/art-styles/`；站点与 SVG 无外部素材。
- 站点页面不含 `site/gallery/`、`10-research-method.html`、`20-reference-projects.html`；不出现来源视频引述、时间码、参考原图、本地路径或内部流程用语。
- 售卖包符合 `50-sale-package.md`：仅含 7 类买家可见文件、无禁止词与工程文件、zip 与目录一致。
- 模型与作者说明：仅保留在仓库 `README.md`；站点页面、页面元数据、页脚与售卖包不得出现模型名称、作者声明或 `meta author`。
- 验证方式与验收项见 `test.md`；构建产物漂移由 `scripts/build_site.py --check` 检查；售卖包由 `scripts/build_package.py --check` 检查。

## 文档地图

| 想知道 | 看 |
| :--- | :--- |
| 100 种风格清单与分类 | `docs/research/00-overview.md` |
| 调研方法与外部参考（仓库内部文档） | `docs/research/10-research-method.md`、`docs/research/20-reference-projects.md` |
| 研究文档模板 | `docs/design/10-style-doc-spec.md` |
| SVG 与画廊规范 | `docs/design/20-prototype-spec.md`、`docs/design/30-gallery-spec.md` |
| 静态网站规范 | `docs/design/40-site-spec.md` |
| 售卖包规范 | `docs/design/50-sale-package.md` |
| 技术架构、构建与验证 | `docs/design/architecture.md`、`docs/design/build.md`、`docs/design/test.md` |
| 站点视觉规范 | `docs/ui/DESIGN.md` |
| 任务卡清单（当前为空） | `docs/design/tasks.md` |
