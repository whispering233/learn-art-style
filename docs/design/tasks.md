# 任务卡片清单

### T01 工具链适配对外内容净化与售卖包
- **目标**：构建、校验与打包脚本按新规范工作：站点移除 `styles-data` 且保留兜底净化；校验覆盖新节标题、精简 front matter、对外内容禁词与 `dist/`/`.worktree/` 忽略；新增售卖包生成与 `--check` 检查。
- **改动范围**：`scripts/build_site.py`、`scripts/validate.py`、`scripts/build_package.py`（新增）、`.gitignore`；不改研究文档、站点 HTML 与 SVG。
- **依赖**：无
- **验收**：
  1. `python -m py_compile scripts/build_site.py scripts/validate.py scripts/build_package.py` 通过。
  2. `python scripts/validate.py --docs-only --range 001-001` 返回非 0，指出旧第 5 节标题/front matter 旧字段/对外禁词，且不出现异常栈。
  3. `python scripts/build_package.py --check` 在未清洗仓库返回非 0 并输出不合规项，不出现异常栈。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/50-sale-package.md#生成与检查`、`docs/design/40-site-spec.md#生成规则`、`docs/design/test.md#自动校验项`

### T02 清洗风格文档 001–010
- **目标**：001–010 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/001-*.md` 至 `docs/research/styles/010-*.md`（10 篇，按 `docs/research/00-overview.md` 索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 001-010` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T03 清洗风格文档 011–020
- **目标**：011–020 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/011-*.md` 至 `docs/research/styles/020-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 011-020` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T04 清洗风格文档 021–030
- **目标**：021–030 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/021-*.md` 至 `docs/research/styles/030-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 021-030` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T05 清洗风格文档 031–040
- **目标**：031–040 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/031-*.md` 至 `docs/research/styles/040-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 031-040` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T06 清洗风格文档 041–050
- **目标**：041–050 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/041-*.md` 至 `docs/research/styles/050-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 041-050` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T07 清洗风格文档 051–060
- **目标**：051–060 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/051-*.md` 至 `docs/research/styles/060-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 051-060` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T08 清洗风格文档 061–070
- **目标**：061–070 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/061-*.md` 至 `docs/research/styles/070-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 061-070` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T09 清洗风格文档 071–080
- **目标**：071–080 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/071-*.md` 至 `docs/research/styles/080-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 071-080` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T10 清洗风格文档 081–090
- **目标**：081–090 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/081-*.md` 至 `docs/research/styles/090-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 081-090` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T11 清洗风格文档 091–100
- **目标**：091–100 十篇风格文档符合新研究规范：第 5 节为分析随包 SVG 的「视觉示例细读」；无来源视频、参考原图、本地路径与内部流程用语；front matter 移除来源字段；字数与来源校验通过。
- **改动范围**：`docs/research/styles/091-*.md` 至 `docs/research/styles/100-*.md`（10 篇，按索引）
- **依赖**：T01
- **验收**：
  1. `python scripts/validate.py --docs-only --range 091-100` 通过。
  2. 独立 reviewer 复核 10 篇 PASS：第 5 节对应各自 SVG、含 ≥3 条风格特征/≥1 条偏离或简化/≥1 条非风格必要元素，全文无对外内容禁词且保留证据说明。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md#正文结构（12 节，标题与顺序固定）`、`docs/design/50-sale-package.md#内容净化规则`

### T12 重建站点与生成售卖包
- **目标**：由清洗后的研究文档重新生成 `site/`（移除 `styles-data` 与全部来源/工程表述），生成 `dist/art-style-collection/` 与 zip，并通过全量校验与售卖包检查。
- **改动范围**：`site/index.html`、`site/research/00-overview.html`、`site/research/styles/*.html`（100 篇）；不改研究文档、脚本、SVG 与设计文档；`dist/` 为忽略产物不入库。
- **依赖**：T01、T02、T03、T04、T05、T06、T07、T08、T09、T10、T11
- **验收**：
  1. `python scripts/build_site.py` 生成成功且 `python scripts/build_site.py --check` 通过。
  2. `python scripts/validate.py` 全量通过。
  3. `python scripts/build_package.py` 与 `python scripts/build_package.py --check` 通过；售卖包含 100 篇 HTML、100 篇 Markdown、100 张 SVG、README.txt、索引与样式，且无对外内容禁词、工程文件与 `styles-data`；zip 与目录内容一致。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/50-sale-package.md#输出与目录`、`docs/design/40-site-spec.md#生成规则`、`docs/design/test.md#自动校验项`
