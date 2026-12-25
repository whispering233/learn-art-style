# 文档地图

本文件只做索引，不放内容。

## 这是什么

`learn-art-style` 是以 100 种艺术风格为对象的调研与视觉演示内容库：100 篇深度研究文档 + 100 个低保真 HTML 视觉原型 + 100 张 SVG 图片示例 + 1 个离线汇总画廊。定位与范围见 `design/00-master-design.md`。

## 从哪进

| 想知道 | 看 |
| :--- | :--- |
| 项目是什么、交付什么、验收标准 | `design/00-master-design.md` |
| 100 种风格清单、编号、slug、分类 | `research/00-overview.md` |
| 需求分类、调研方法、证据规则、局限 | `research/10-research-method.md` |
| 外部参考项目与组件核查 | `research/20-reference-projects.md` |
| 每篇研究文档写什么、12 节模板 | `design/10-style-doc-spec.md` |
| HTML 原型与 SVG 的规格 | `design/20-prototype-spec.md` |
| 汇总画廊规格 | `design/30-gallery-spec.md` |
| 技术架构与选型 | `design/architecture.md` |
| 怎么预览、渲染预览图、校验 | `design/build.md`、`design/test.md` |
| 画廊视觉规范 | `ui/DESIGN.md` |
| 任务卡清单（当前为空）与维护约定 | `design/tasks.md` |

## 调研文档（`docs/research/`）

| 文档 | 内容 |
| :--- | :--- |
| [00-overview.md](research/00-overview.md) | 100 种风格唯一索引、分类统计、视频/原图映射与转录说明 |
| [10-research-method.md](research/10-research-method.md) | 需求复述与分类、优先级、调研方法、证据分级、风险 |
| [20-reference-projects.md](research/20-reference-projects.md) | GitHub/网络参考项目、可复用组件核查与许可提醒 |
| `styles/NNN-slug.md` | 100 篇深度研究文档（见 00-overview 表） |

## 设计文档（`docs/design/`）

| 文档 | 内容 |
| :--- | :--- |
| [00-master-design.md](design/00-master-design.md) | 定位、交付物、风格体系、原则、范围与验收 |
| [10-style-doc-spec.md](design/10-style-doc-spec.md) | 研究文档 front matter、12 节模板、字数、提示词与来源规则 |
| [20-prototype-spec.md](design/20-prototype-spec.md) | HTML 原型、`preview.png` 与 SVG 的规格与禁止项 |
| [30-gallery-spec.md](design/30-gallery-spec.md) | 离线画廊的数据、结构、交互、可访问性与验收 |
| [architecture.md](design/architecture.md) | 技术栈、目录职责、数据流、约束与风险 |
| [build.md](design/build.md) | 环境、浏览方式、预览渲染、校验与参考原图读图 |
| [test.md](design/test.md) | 自动校验项、独立复核限量、人工复核要点 |
| [tasks.md](design/tasks.md) | 任务卡清单（当前为空）与维护约定 |

## UI 文档（`docs/ui/`）

| 文档 | 内容 |
| :--- | :--- |
| [DESIGN.md](ui/DESIGN.md) | 画廊视觉规范：颜色、字体、间距、组件、动效、可访问性 |
| `prototype/index.html` | 100 种风格离线汇总画廊 |
| `prototype/lowfi/NNN-slug/` | 100 个 HTML 低保真原型 + `preview.png` |
| `prototype/svg/NNN-slug.svg` | 100 张 SVG 图片示例 |

## 未建立的分支

- `docs/api/`、`docs/db/`：本项目无后端、无数据库，不建立。
- `docs/design/config.md`：无运行时配置，不建立。
