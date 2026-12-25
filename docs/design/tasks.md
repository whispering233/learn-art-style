# 任务卡片清单

> 仅主会话可修改本文件。编号 T11 为当前批次；每张卡完成并验证后立即删除该卡并修复其他卡的依赖引用。编号不复用。

**批次依赖**：T11 依赖 T01–T10 全部完成（已完成）。并发上限 8；每卡前置步骤 0 `scripts/validate.py` 必须先完成。

## 任务卡

### T11 离线汇总画廊与全局验收

- **目标**：交付 `docs/ui/prototype/index.html` 离线画廊（100 个风格卡片、搜索、分类筛选、原型/SVG/文档跳转），并完成全量自动校验与全局目视抽查。
- **改动范围**：`docs/ui/prototype/index.html`；不改 100 篇文档、原型、SVG、索引与设计文档。
- **依赖**：T01–T10 全部完成并合并到 main（已完成）。
- **验收**：
  1. `python scripts/validate.py` 全部通过（含画廊 100 条记录、所有相对路径存在、无外链资源）。
  2. 按 `docs/design/30-gallery-spec.md` 5 条验收：100 卡片无断链；3 个关键词与 2 个分类筛选结果正确；375px 与 1280px 无横向溢出；离线 `file://` 无网络请求错误；内链均存在。
  3. 独立 `reviewer` 静态复核画廊（内联数据/筛选逻辑/alt/aria-live/无外链）PASS（≤25 次工具调用）；375px/1280px 溢出、搜索筛选结果与 `file://` 无网络请求由主会话用浏览器实测；主会话完成 100 张 preview 与 100 张 SVG 联系表目视抽查。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/30-gallery-spec.md`、`docs/ui/DESIGN.md`、`docs/design/test.md`、`docs/design/20-prototype-spec.md`
