# 任务卡片清单

- 本文件只由主会话维护。
- 后续新批次任务卡按 `AGENTS.md` 规则从 `T01` 起编号；每张卡完成并验证通过后立即删除，并修复其余卡片的依赖引用，不保留已完成卡片。

### T01 静态站点产物与构建脚本
- **目标**：`site/` 成为完整可离线的静态站点（首页、画廊、103 篇文档 HTML、100 张 SVG、共享样式），`scripts/build_site.py` 可重复生成并支持 `--check` 检查生成物漂移。
- **改动范围**：`site/**`、`docs/ui/prototype/**`（迁移 SVG 与删除旧原型/画廊）、`scripts/build_site.py`、`scripts/requirements.txt`；不改 `scripts/validate.py`、`docs/design/*`、`docs/research/**`、`README.md`、`AGENTS.md`、`CHANGELOG.md`。
- **依赖**：无
- **验收**：
  1. `python scripts/build_site.py --check` 通过；`site/index.html`、`site/gallery/index.html`、103 篇研究文档 HTML 与 `site/svg/NNN-slug.svg` × 100 存在，`docs/ui/prototype/` 不存在。
  2. `site/gallery/index.html` 内联 `styles-data` JSON 为 100 条且仅含 `svg`/`doc` 路径；105 个站点 HTML 页面均含共享样式、导航、作者声明「本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。」与 `meta author`，站内 `href`/`src` 相对链接全部存在且不指向 `.md` 或外部资源。
  3. 画廊保留搜索/分类筛选/结果计数，文档页包含目录、元信息、上下篇与返回画廊/查看 SVG/返回研究总览入口。
- **回滚**：`git revert <sha>`；无数据迁移。
- **参考**：`docs/design/40-site-spec.md`、`docs/design/30-gallery-spec.md`、`docs/design/20-prototype-spec.md`、`docs/ui/DESIGN.md`

### T02 校验脚本与文档同步
- **目标**：`python scripts/validate.py` 按新站点/仅 SVG 规范全量通过，研究索引/方法/参考、README、AGENTS 与 CHANGELOG 与新路径一致并包含作者声明。
- **改动范围**：`scripts/validate.py`、`docs/research/00-overview.md`、`docs/research/10-research-method.md`、`docs/research/20-reference-projects.md`、`README.md`、`AGENTS.md`、`CHANGELOG.md`、`site/research/00-overview.html`、`site/research/10-research-method.html`、`site/research/20-reference-projects.html`（由文档同步重新生成）；不改其他 `site/**`、`scripts/build_site.py`、`docs/design/*`。
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py` 全量输出 PASS；`python scripts/build_site.py --check` 通过。
  2. `python scripts/validate.py --docs-only` 与 `python scripts/validate.py --range 001-010` 通过。
  3. `README.md` 顶部含作者声明；`docs/research/` 三篇顶部文档与 `README.md`、`AGENTS.md` 不再将 `docs/ui/prototype/` 或低保真原型作为当前交付物；`CHANGELOG.md` 的 Unreleased 记录站点新增、文档渲染、SVG-only 调整与作者声明。
- **回滚**：`git revert <sha>`；无数据迁移。
- **参考**：`docs/design/40-site-spec.md`、`docs/design/test.md`、`docs/design/build.md`、`docs/design/00-master-design.md`

### T03 GitHub Pages 发布流水线
- **目标**：推送到 `main` 后通过 GitHub Actions 自动校验 `site/` 并发布到 GitHub Pages，线上地址可访问首页、画廊与文档页。
- **改动范围**：`.github/workflows/pages.yml`；不改 `site/**`、`scripts/**`、`docs/**`。
- **依赖**：T01（静态站点产物与构建脚本）、T02（校验脚本与文档同步）
- **验收**：
  1. workflow 配置 `push` main 与 `workflow_dispatch`、`pages: write`/`id-token: write` 权限、安装 `mistune==3.3.4` 与 `defusedxml==0.7.1`、运行 `python scripts/build_site.py --check` 与 `python scripts/validate.py`、上传 `site/` 为 Pages artifact 并部署 `github-pages` 环境。
  2. 推送到 `origin/main` 后 GitHub Actions 运行成功；`https://whispering233.github.io/learn-art-style/`、`/gallery/index.html`、`/research/styles/001-german-expressionism.html` 返回可访问页面。
- **回滚**：`git revert <sha>`；不影响已有数据。
- **参考**：`docs/design/40-site-spec.md#发布`、`docs/design/build.md#github-pages-发布`
