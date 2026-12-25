# Changelog

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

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
