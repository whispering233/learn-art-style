# 架构与技术选型

## 架构概览

纯静态内容库：文档（Markdown）、原型（单文件 HTML）、矢量示例（独立 SVG）与离线画廊（单文件 HTML）直接存放在 `docs/` 下；无运行时、无后端、无第三方依赖。读者无需构建即可浏览。

```text
视频 + 本地参考原图（仅本地分析）
        │
        ├── 风格索引 docs/research/00-overview.md
        │        │
        │        ├── 100 篇研究文档 docs/research/styles/NNN-slug.md
        │        ├── 100 个 HTML 原型 + preview.png docs/ui/prototype/lowfi/NNN-slug/
        │        ├── 100 张 SVG 示例 docs/ui/prototype/svg/NNN-slug.svg
        │        └── 离线画廊 docs/ui/prototype/index.html
        │
        └── references/art-styles/NNN.webp（.gitignore 忽略）
```

## 技术栈

| 层 | 选型 | 理由 |
| :--- | :--- | :--- |
| 内容 | Markdown + YAML front matter | 可读、可 diff、可脚本校验 |
| HTML 原型 | 原生 HTML + CSS + 内联 SVG（可选极少内联 JS 只做缩放） | 单文件离线、无构建、截图确定 |
| SVG 示例 | 原生 SVG 1.1/2 元素 | 纯矢量、无位图、可离线渲染 |
| 画廊 | 原生 HTML + 内联 CSS/JS/JSON | 单文件离线、无网络请求 |
| 渲染 | Chrome headless（本机已安装） | 1280×720 预览与校验，无需安装 Playwright |
| 校验/构建脚本 | Python 3 标准库 + 校验期可用本机已装 defusedxml（XML 解析）、PIL/numpy（像素方差） | 均为校验期依赖，非运行时依赖；环境已有 Python 3.13、defusedxml、PIL/numpy |
| 制作期辅助 | pi-subagents 内置 researcher / worker / reviewer / evidence-auditor | 非运行时依赖；批量调研、制作与复核时使用，单次最大并发 8 |

## 约束

- 不在本项目引入 React/Vue/构建器/打包器/CSS 框架；不做过度设计。
- 画廊与原型在 `file://` 下完整工作：不依赖 `fetch()`、ES Module、Service Worker。
- 所有视觉产物不引用外部 URL、图片与字体；系统字体栈即可。
- 参考原图只存在于本地 `references/art-styles/`，不进入 git、不进入产物。
- 不复制第三方数据集/词条/提示词/图片；外部参考只借鉴结构与证据方法（详见 `docs/research/20-reference-projects.md`）。

## 产物与数据流

1. **索引**：`docs/research/00-overview.md` 维护 100 行唯一清单；画廊内联数据由该索引生成，不是独立事实源。
2. **研究文档**：按 `10-style-doc-spec.md` 撰写；第 12 节来源与证据核验可被证据审计子代理抽查。
3. **HTML 原型与 SVG**：worker 依据研究文档第 4、5 节创作；依赖本地参考原图观察（路径由索引给出），不复制原图。
4. **预览图**：Chrome headless 将 `index.html` 渲染为 `preview.png`。
5. **画廊**：从索引生成 100 条内联记录，引用各原型的 `preview.png` 与 SVG 文件。
6. **校验**：`scripts/validate.py` 自动化校验 + 独立复核抽样 + 主会话目视复核。

## 存储与命名

- 交付产物全部提交到 git；参考原图与临时文件（worktree、截图草稿）不提交。
- 文件命名遵循 `NNN-slug`；不允许空格、中文或大写（画廊等固定文件名除外）。
- `docs/design/`、`docs/ui/`、`docs/research/` 目录职责见 `docs/docs-map.md`。

## 外部参考采用情况

| 参考 | 采用 | 不采用 |
| :--- | :--- | :--- |
| style-atlas（guoyunfeifeifei） | 单页离线检索 + 数据驱动列表 + cues 思路 | 其词条文本/图片/JSON；运行时多文件 fetch |
| art-aesthetic-vault-2.0（YanKaFei） | 来源—观察—提示词的证据链、显式标注未核实 | 其多许可图片、L0–L6 标签照搬、Obsidian 结构 |
| @genart-dev/styles | 分层提示词与配方理念 | npm 包依赖（30 个运动覆盖不足） |
| Rough.js / SVG.js / Excalidraw | 仅作方法论参考（构建期/手工草稿） | 运行时代码、打包体积与外部依赖 |
| WikiArt / Tate / Met | 权威来源候选（Tate/Met 已核实可用） | WikiArt 图片复制、未核实页面当依据 |

## 风险与应对

- **来源失真或幻觉**：强制 ≥2 权威来源、已核实/未核实标记、证据审计抽查、主会话抽查与自动 URL 校验。
- **100 篇文档质量波动**：固定 12 节模板 + 字数/来源自动校验 + 独立 reviewer 抽查。
- **视觉产物同质或敷衍**：独立 reviewer 逐张检查 `preview.png` 与 SVG 源码；主会话做 100 张联系表目视复核；不合格退回重做。
- **网络取证失败**：外部来源访问失败标注【未核实】；同一 URL 连续失败 2 次即停止探测。
- **文件体积**：SVG ≤300 KB；画廊 lazy loading；预览 PNG 单张约 100 KB–2 MB。
- **许可合规**：不复制任何外部素材；文档只做原创转述与短引。
