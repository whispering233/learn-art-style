# 任务卡片清单

### T12 重建站点与生成售卖包
- **目标**：由清洗后的研究文档重新生成 `site/`（移除 `styles-data` 与全部来源/工程表述），生成 `dist/art-style-collection/` 与 zip，并通过全量校验与售卖包检查。
- **改动范围**：`site/index.html`、`site/research/00-overview.html`、`site/research/styles/*.html`（100 篇）；不改研究文档、脚本、SVG 与设计文档；`dist/` 为忽略产物不入库。
- **依赖**：无
- **验收**：
  1. `python scripts/build_site.py` 生成成功且 `python scripts/build_site.py --check` 通过。
  2. `python scripts/validate.py` 全量通过。
  3. `python scripts/build_package.py` 与 `python scripts/build_package.py --check` 通过；售卖包含 100 篇 HTML、100 篇 Markdown、100 张 SVG、README.txt、索引与样式，且无对外内容禁词、工程文件与 `styles-data`；zip 与目录内容一致。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/50-sale-package.md#输出与目录`、`docs/design/40-site-spec.md#生成规则`、`docs/design/test.md#自动校验项`
