# 文档地图

本文件只做索引，不放内容。

## 这是什么

`learn-art-style` 是以 100 种艺术风格为对象的调研与视觉演示静态网站：100 篇深度研究文档 + 100 张 SVG 图片示例 + 1 个静态网站（画廊首页、研究总览与 100 篇风格阅读页）。定位与范围见 `design/00-master-design.md`。

## 从哪进

| 想知道 | 看 |
| :--- | :--- |
| 项目是什么、交付什么、验收标准 | `design/00-master-design.md` |
| 100 种风格清单、编号、slug、分类 | `research/00-overview.md` |
| 需求分类、调研方法、证据规则、局限（仓库内部文档，不发布到站点） | `research/10-research-method.md` |
| 外部参考项目与组件核查（仓库内部文档，不发布到站点） | `research/20-reference-projects.md` |
| 每篇研究文档写什么、12 节模板 | `design/10-style-doc-spec.md` |
| SVG 规格与禁止项 | `design/20-prototype-spec.md` |
| 画廊规格 | `design/30-gallery-spec.md` |
| 静态网站结构、页面模板、构建与发布 | `design/40-site-spec.md` |
| 售卖包结构、净化规则与验收 | `design/50-sale-package.md` |
| 技术架构与选型 | `design/architecture.md` |
| 怎么生成站点、浏览、校验 | `design/build.md`、`design/test.md` |
| 站点视觉规范 | `ui/DESIGN.md` |
| 任务卡清单（当前为空）与维护约定 | `design/tasks.md` |

## 调研文档（`docs/research/`）

| 文档 | 内容 |
| :--- | :--- |
| [00-overview.md](research/00-overview.md) | 100 种风格唯一索引、分类统计、来源映射与转录说明（仓库内部） |
| [10-research-method.md](research/10-research-method.md) | 需求复述与分类、优先级、调研方法、证据分级、风险 |
| [20-reference-projects.md](research/20-reference-projects.md) | GitHub/网络参考项目、可复用组件核查与许可提醒 |
| `styles/NNN-slug.md` | 100 篇深度研究文档（见 00-overview 表） |

## 设计文档（`docs/design/`）

| 文档 | 内容 |
| :--- | :--- |
| [00-master-design.md](design/00-master-design.md) | 定位、交付物、风格体系、原则、范围与验收 |
| [10-style-doc-spec.md](design/10-style-doc-spec.md) | 研究文档 front matter、12 节模板、字数、提示词与来源规则 |
| [20-prototype-spec.md](design/20-prototype-spec.md) | SVG 图片示例的规格与禁止项 |
| [30-gallery-spec.md](design/30-gallery-spec.md) | 画廊的数据、结构、交互、可访问性与验收 |
| [40-site-spec.md](design/40-site-spec.md) | 静态网站目录（画廊首页 + 研究总览 + 100 篇风格阅读页）、生成规则、页面模板、作者声明与发布 |
| [50-sale-package.md](design/50-sale-package.md) | 售卖包输出目录、净化规则、生成与验收 |
| [architecture.md](design/architecture.md) | 技术栈、目录职责、数据流、约束与风险 |
| [build.md](design/build.md) | 环境、浏览方式、站点生成、校验与发布 |
| [test.md](design/test.md) | 自动校验项、独立复核限量、人工复核要点 |
| [tasks.md](design/tasks.md) | 任务卡清单（当前为空）与维护约定 |

## 站点与 UI（`site/`、`docs/ui/`）

| 路径 | 内容 |
| :--- | :--- |
| [DESIGN.md](ui/DESIGN.md) | 站点视觉规范：颜色、字体、间距、组件、动效、可访问性 |
| `site/index.html` | 画廊首页（站点入口，构建生成） |
| `site/research/00-overview.html` | 研究总览（构建生成） |
| `site/research/styles/NNN-slug.html` | 100 篇风格研究阅读页（构建生成） |
| `site/css/site.css` | 站点唯一共享样式与 tokens |
| `site/svg/NNN-slug.svg` | 100 张 SVG 图片示例 |
| `dist/art-style-collection/` | 售卖包（生成物，忽略，不提交） |

## 未建立的分支

- `docs/api/`、`docs/db/`：本项目无后端、无数据库，不建立。
- `docs/design/config.md`：无运行时配置，不建立。
