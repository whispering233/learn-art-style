# 任务卡片清单

- 本文件只由主会话维护。
- 后续新批次任务卡按 `AGENTS.md` 规则从 `T01` 起编号；每张卡完成并验证通过后立即删除，并修复其余卡片的依赖引用，不保留已完成卡片。

### T04 站点精简与文档页 SVG 展示
- **目标**：站点调整为画廊首页 `site/index.html` + 研究总览 `site/research/00-overview.html` + 100 篇风格研究阅读页（共 102 个 HTML）；删除独立首页、调研方法页与外部参考页；站点页面不展示来源视频/时间码/视频原句列；风格阅读页元信息新增 SVG 链接并直接渲染对应 SVG。
- **改动范围**：`site/**`、`scripts/build_site.py`、`scripts/validate.py`；不改 `docs/**`、`README.md`、`AGENTS.md`、`CHANGELOG.md`、`.github/**`。
- **依赖**：无
- **验收**：
  1. `python scripts/build_site.py --check` 通过；`python scripts/validate.py` 全量及 `--docs-only`、`--range 001-010` 通过；站点恰有 102 个 HTML，`site/gallery/`、`site/research/10-research-method.html`、`site/research/20-reference-projects.html` 不存在。
  2. 站点导航只有「画廊 / 研究总览」；所有 102 页含共享样式、作者声明、`meta author`，且不含 `参考视频来源`、`视频起始时间码`、`BV1iV1jzqEM5` 或 B站来源链接；研究总览不含视频相关列/说明；画廊首页数据路径为 `svg/NNN-slug.svg` 与 `research/styles/NNN-slug.html`。
  3. 风格阅读页元信息含 SVG 链接且不含视频起始时间码，元信息下方含 `<figure class="doc-svg">` 渲染对应 SVG（带链接与 img），底部提供返回画廊 `../../index.html`、查看 SVG、返回研究总览；375px/1280px 无横向溢出。
- **回滚**：`git revert <sha>`；无数据迁移。
- **参考**：`docs/design/40-site-spec.md`、`docs/design/30-gallery-spec.md`、`docs/design/test.md`、`docs/ui/DESIGN.md`
