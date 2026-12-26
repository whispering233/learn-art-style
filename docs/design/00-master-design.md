# 总体设计

## 定位

`learn-art-style` 是一个以 100 种艺术风格为对象的研究与视觉演示静态网站：以 B 站视频《100种艺术风格 × AI娘》（BV1iV1jzqEM5）的 100 张参考图与画面标签为索引，为每种风格交付一篇深度研究文档与一张独立 SVG 图片示例，并提供可在线访问、也可离线打开的静态网站。

站点产物位于 `site/`：读者直接双击 `site/index.html` 即可离线浏览，无需构建、联网、后端或数据库；线上通过 GitHub Pages 发布。

## 唯一事实源

| 内容 | 唯一事实源 |
| :--- | :--- |
| 100 种风格索引（编号、中英文名、slug、分类、视频时间码、视频原句） | `docs/research/00-overview.md` |
| 每种风格的调研内容 | `docs/research/styles/NNN-slug.md` |
| 研究总览、调研方法与外部参考 | `docs/research/00-overview.md`、`10-research-method.md`、`20-reference-projects.md` |
| 参考原图（本地、不提交） | `references/art-styles/NNN.webp` |

站点 HTML 由 `scripts/build_site.py` 从研究 Markdown 与索引生成并输出到 `site/`；视觉样式以 `site/css/site.css`（规范见 `docs/ui/DESIGN.md`）为准；SVG 示例位于 `site/svg/NNN-slug.svg`。

## 交付物

| 交付物 | 数量 | 说明 |
| :--- | :--- | :--- |
| 深度风格研究文档 | 100 | 12 节，正文 2000–3000 汉字（校验容差 1800–3300），≥5 来源（≥2 权威），见 `10-style-doc-spec.md` |
| 顶部研究文档（总览/方法/外部参考） | 3 | 100 行风格索引与统计、需求分类与方法、外部参考与许可核查 |
| SVG 图片示例 | 100 | `site/svg/NNN-slug.svg`，`viewBox="0 0 1280 720"` 纯矢量，无可见文字，见 `20-prototype-spec.md` |
| 静态网站首页 | 1 | `site/index.html`，站点入口与总览导航，见 `40-site-spec.md` |
| 汇总画廊 | 1 | `site/gallery/index.html`，单 SVG 卡片、搜索与分类筛选，见 `30-gallery-spec.md` |
| 研究文档阅读页 | 103 | `site/research/**/*.html`，由 Markdown 生成，见 `40-site-spec.md` |
| 站点共享样式 | 1 | `site/css/site.css`，全局 tokens 与页面样式 |

## 风格体系

100 种风格按视频顺序编号 `001–100`，每种取一个主类别用于检索与画廊筛选；类别只作导航，不是学术分类定论。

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
5. **质量优先于铺量**：批量维护按每批 10 个风格独立验收，未通过不合并。

## 范围与非目标

### 范围内

- 100 种风格的研究文档、100 张 SVG 示例、静态网站首页、画廊与文档阅读页。
- 调研方法、外部参考与组件核查记录。
- 风格英文名与 slug 的标准化、来源标注、站点构建与验证工具。

### 非目标

- 不构建生产级 Web 应用、后端服务、数据库或用户系统。
- 不做 100 张商业级精细插画；SVG 用于说明风格视觉语法。
- 不搬运或重新分发第三方图片、词条文本、提示词或数据集。
- 不处理视频剪辑、字幕重制或音频内容。
- 不发布内部设计规范文档（`docs/design/`）为站点页面。

## 总体验收

- 交付物数量：风格研究文档 100、顶部研究文档 3、SVG 100、站点首页 1、画廊 1、文档阅读页 103、共享样式 1。
- 命名与索引：文件路径 `NNN-slug` 与 `docs/research/00-overview.md` 完全一致；SVG 位于 `site/svg/`，文档页位于 `site/research/styles/`。
- 规格符合：`10-style-doc-spec.md`、`20-prototype-spec.md`、`30-gallery-spec.md`、`40-site-spec.md` 的强制项全部通过。
- 离线与合规：画廊与站点无外部网络资源；`site/` 可在 `file://` 下浏览；仓库不跟踪 `references/art-styles/`；站点与 SVG 无外部素材。
- 作者声明：首页、全站页脚与 README 显示「本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。」。
- 验证方式与验收项见 `test.md`；构建产物漂移由 `scripts/build_site.py --check` 检查。

## 文档地图

| 想知道 | 看 |
| :--- | :--- |
| 100 种风格清单与分类 | `docs/research/00-overview.md` |
| 需求分类、调研方法与外部参考 | `docs/research/10-research-method.md`、`docs/research/20-reference-projects.md` |
| 研究文档模板 | `docs/design/10-style-doc-spec.md` |
| SVG 与画廊规范 | `docs/design/20-prototype-spec.md`、`docs/design/30-gallery-spec.md` |
| 静态网站规范 | `docs/design/40-site-spec.md` |
| 技术架构、构建与验证 | `docs/design/architecture.md`、`docs/design/build.md`、`docs/design/test.md` |
| 站点视觉规范 | `docs/ui/DESIGN.md` |
| 任务卡与维护约定 | `docs/design/tasks.md` |
