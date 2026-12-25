# 验证与测试说明

## 验证层级

1. **自动校验（100% 覆盖）**：`python scripts/validate.py` 检查全部交付物的强制项，任何一项失败即阻断合并；任务卡执行中可用 `--range NNN-MMM` 只检查本卡 10 个风格（仅检查已存在的产物）。
2. **子代理独立验证（每卡）**：
   - `reviewer`：每卡 2 个 reviewer，各负责 5 个风格；每人检查 5 篇研究文档的结构/事实表述/引用格式、5 张 `preview.png` 目视与 5 个 SVG 源码（不改文件、不渲染；大 SVG 可用 `grep` 扫描禁止项 + 分段读取头部与结构）。每人工具调用上限 **25 次**，超时 20 分钟；输出逐项 PASS/FAIL 与证据位置。SVG 渲染、浏览器交互与溢出检查由主会话执行。
   - `evidence-auditor`：每卡抽取 **2 个风格 × 2 条主张 = 4 条主张**，最多 8 次检索；核对【已核实】来源是否支持正文表述，输出 supported / contradicted / unclear。
3. **主会话复核**：
   - 每卡合并前查看 reviewer 报告与自动校验输出；失败项退回修复。
   - 全部完成后制作 100 个 `preview.png` 与 100 张 SVG 的联系表（10×10 缩略图），逐张目视；抽样打开 10 个原型与 10 张 SVG 检查 1280×720 实际渲染。
   - 抽查 10 篇文档的正文与来源。
4. **画廊验收**：见 `30-gallery-spec.md` 的 5 条验收。

## 自动校验项（`scripts/validate.py`）

### 文件与命名

- `docs/research/00-overview.md` 存在，含 100 行索引表；索引中 100 个 `NNN-slug` 唯一、连续 `001–100`。
- 每个风格对应：`docs/research/styles/NNN-slug.md`、`docs/ui/prototype/lowfi/NNN-slug/index.html`、`preview.png`、`docs/ui/prototype/svg/NNN-slug.svg` 均存在；无多余未登记文件。
- `references/art-styles/` 下 100 张原图存在（本地），且 `git check-ignore` 命中、`git ls-files` 未跟踪任何原图。

### 研究文档

- Front matter 字段齐全且与索引一致（index/code/name_zh/name_en/slug/category/reference_image）。
- 12 个二级标题 `## 1. …` 至 `## 12. …` 全且顺序正确。
- 第 1–11 节汉字数（Unicode `U+4E00–U+9FFF`，含表格单元格中文，不含 front matter 与第 12 节）在 1800–3300 之间。
- 第 11 节含 6 层提示词表与简洁/详细/负向提示词及依据声明。
- 第 12 节来源列表 ≥5 条，含 URL、访问日期与 `类型：博物馆|学术|百科|机构|一般`；权威类型（博物馆/学术/百科/机构）≥2 条；`【已核实】` 至少 2 条；`sources_count`/`authoritative_sources_count`/`verified_sources_count` 与正文一致；不含明显占位符（如 TODO、待补）。
- 来源 URL 中无 `example.com` 等占位域名。

### HTML 原型与预览

- `<html lang="zh-CN">`、`<title>`、`meta description` 存在；标签文本与索引逐行精确匹配：`{code} · {name_zh} / {name_en}`（不做模糊正则）。
- 存在 1280×720 画板的明确声明（如 `width:1280px`、`height:720px` 或 `viewBox="0 0 1280 720"`）；无滚动条由主会话渲染/目视复核。
- 无 `http://`/`https://` 外链；无 `<img`、`<canvas`、`<iframe`、`<video`、`<audio`、`data:image`；无外链 `<script src`/`<link rel="stylesheet"`。
- `preview.png` 为 1280×720 PNG；用 PIL/numpy 计算像素方差高于空白阈值（非纯色）。

### SVG

- 标准 XML 解析成功；根 `svg` 的 `viewBox="0 0 1280 720"`；含 `<title>` 与 `<desc>`。
- 无 `<text`、`<tspan`、`<image`、`<foreignObject`、`<script`、`http(s)://`、`data:image`、外部 `href`/`xlink:href`；无 `@import`。
- 文件 ≤300 KB；含至少 8 个绘图元素（路径/形状/组等，排除 defs）且不是单一色块。

### 画廊

- 单文件内联 JSON 含 100 条记录，字段齐全；记录与 `00-overview.md` 一致。
- 所有 `preview`/`svg`/`prototype`/`doc` 相对路径在磁盘存在。
- 无 `http(s)://` 资源引用（文本中的来源 URL 不作为资源）；无外部字体；含搜索框、分类筛选、`aria-live` 计数。

## 子代理验证输出格式要求

`reviewer` 最终回复必须给出一张表：风格编号 | 文档 | HTML/预览 | SVG | 问题与证据；以及对每张卡的结论 `PASS` / `FAIL (n issues)`。禁止只说“看起来不错”。

`evidence-auditor` 输出：被抽主张、所依据 URL、判断（supported/contradicted/unclear）、一句话依据。

## 人工目视要点

- 预览图：是否像该风格而不仅是通用模板；标签是否可读、未被遮挡；是否有明显裁切/空白。
- SVG：主体是否完整、风格是否可辨、是否存在可见文字/栅格化痕迹/过小细节。
- 文档：第 4、5 节是否真正对应本地原图与风格语法；第 11 节提示词是否具体可执行；第 12 节来源是否可信。
