# 任务卡片清单

- 本文件只由主会话维护。
- 后续新批次任务卡按 `AGENTS.md` 规则从 `T01` 起编号；每张卡完成并验证通过后立即删除，并修复其余卡片的依赖引用，不保留已完成卡片。

### T05 站点正文来源视频引述中性化
- **目标**：站点风格阅读页正文不再出现来源视频引述（视频原句/原句/视频说/视频句/视频主持形象等），改为中性“提示语”等表述；研究内容中关于视频媒介本身的一般讨论保留；不修改 `docs/research/styles/*.md` 源文件。
- **改动范围**：`scripts/build_site.py`、`scripts/validate.py`、`site/research/styles/*.html`、`site/research/00-overview.html`（重新生成）；不改 `docs/**`、`README.md`、`AGENTS.md`、`CHANGELOG.md`、`.github/**`。
- **依赖**：无
- **验收**：
  1. `python scripts/build_site.py --check` 与 `python scripts/validate.py`（含 `--docs-only`、`--range 001-010`）通过。
  2. 全部站点 HTML 中 `视频原句`、`视频句`、`视频说`、`视频主持形象`、`原句`、`视频起始时间码`、`视频时间码`、`参考视频来源`、`BV1iV1jzqEM5`、`bilibili.com` 0 命中；研究正文中关于视频媒介的一般讨论（如 dreamcore、sand animation、VHS 等文档中的“视频”“短视频”）保留。
  3. 抽样风格页（001、003、012、019、060、082、086、089）文字通顺、无残留标点；源 Markdown 未被修改。
- **回滚**：`git revert <sha>`；无数据迁移。
- **参考**：`docs/design/40-site-spec.md`、`docs/design/test.md`
