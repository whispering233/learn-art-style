# 任务卡片清单

- 本文件只由主会话维护。
- 后续新批次任务卡按 `AGENTS.md` 规则从 `T01` 起编号；每张卡完成并验证通过后立即删除，并修复其余卡片的依赖引用，不保留已完成卡片。

### T03 GitHub Pages 发布流水线
- **目标**：推送到 `main` 后通过 GitHub Actions 自动校验 `site/` 并发布到 GitHub Pages，线上地址可访问首页、画廊与文档页。
- **改动范围**：`.github/workflows/pages.yml`、`scripts/validate.py`、`docs/design/test.md`；不改 `site/**`、其他 `scripts/**`、其他 `docs/**`。
- **依赖**：无
- **验收**：
  1. workflow 配置 `push` main 与 `workflow_dispatch`、`pages: write`/`id-token: write` 权限、安装 `mistune==3.3.4` 与 `defusedxml==0.7.1`、运行 `python scripts/build_site.py --check` 与 `python scripts/validate.py`、上传 `site/` 为 Pages artifact 并部署 `github-pages` 环境；validate.py 在 `GITHUB_ACTIONS=true` 且缺少本地 `references/art-styles/` 时跳过原图存在性检查（仍校验 `.gitignore` 与 git 未跟踪/忽略），本地校验仍严格，`docs/design/test.md` 同步说明。
  2. 推送到 `origin/main` 后 GitHub Actions 运行成功；`https://whispering233.github.io/learn-art-style/`、`/gallery/index.html`、`/research/styles/001-german-expressionism.html` 返回可访问页面。
- **回滚**：`git revert <sha>`；不影响已有数据。
- **参考**：`docs/design/40-site-spec.md#发布`、`docs/design/build.md#github-pages-发布`
