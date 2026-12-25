# learn-art-style

当前版本：`v0.1.0`（变更记录见 [CHANGELOG.md](CHANGELOG.md)）。

以 100 种艺术风格为对象的调研与视觉演示内容库。风格索引来自 B 站视频《100种艺术风格 × AI娘》（BV1iV1jzqEM5）的 100 张参考图与画面标签；每种风格交付：

- 1 篇深度研究文档（12 节，约 2000–3000 字，带来源与证据核验）
- 1 个低保真 HTML 视觉原型（1280×720，单文件离线可看）＋ `preview.png`
- 1 张独立 SVG 图片示例（纯矢量，无可见文字）
- 1 个离线汇总画廊（搜索、分类筛选、跳转）

全部产物为原创内容与原创矢量/代码视觉，不包含参考原图、不搬运第三方素材。

## 从哪里开始

| 想知道 | 打开 |
| :--- | :--- |
| 浏览 100 种风格 | `docs/ui/prototype/index.html`（直接双击，离线可用） |
| 看 100 种风格清单与分类 | `docs/research/00-overview.md` |
| 读某一风格的研究 | `docs/research/styles/NNN-slug.md` |
| 看某一风格的低保真原型 | `docs/ui/prototype/lowfi/NNN-slug/index.html` |
| 看某一风格的 SVG 示例 | `docs/ui/prototype/svg/NNN-slug.svg` |
| 了解调研方法与外部参考 | `docs/research/10-research-method.md`、`docs/research/20-reference-projects.md` |
| 查看文档地图、规范与设计 | `docs/docs-map.md` |

## 目录结构

```text
docs/
  docs-map.md                 # 文档地图
  design/                     # 设计、规范与验证文档
  research/                   # 调研方法、参考调研、100 篇风格研究
    styles/                   # 100 篇 NNN-slug.md
  ui/
    DESIGN.md                 # 画廊视觉规范
    prototype/
      index.html              # 离线汇总画廊
      lowfi/NNN-slug/         # index.html + preview.png
      svg/NNN-slug.svg        # 100 张 SVG 示例
scripts/
  validate.py                 # 交付物自动校验
references/
  art-styles/                 # 本地参考原图，.gitignore 忽略，不提交
```

## 参考来源与声明

- 视频：[100种艺术风格 × AI娘](https://www.bilibili.com/video/BV1iV1jzqEM5/)（UP 主：子时以后）。
- 参考原图：100 张 AI 生成风格示意图，仅本地分析使用，已在 `.gitignore` 中忽略，不随仓库分发。
- 研究文档中的事实来自公开来源并在各文档第 12 节标注【已核实】/【未核实】；本文档库为学习调研，不构成专业艺术史或法律意见。
- HTML 原型与 SVG 示例为原创示意，用于说明风格视觉语法，不代表任何具体艺术家作品。

## 验证

```bash
python scripts/validate.py
```

全量校验 100 个风格的文档、原型、预览图、SVG、画廊与参考原图忽略状态；说明见 `docs/design/test.md`，维护操作见 `docs/design/build.md`。
