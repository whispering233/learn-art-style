# 架构与技术选型

## 架构概览

纯静态研究网站：`docs/research/` 保存 Markdown 研究内容与风格索引；`site/svg/` 保存 100 张原创 SVG；`scripts/build_site.py` 在构建期把研究总览、画廊与 100 篇风格研究渲染/生成为 HTML，并输出到 `site/`；生成结果提交到 git，由 GitHub Actions 发布到 GitHub Pages。站点运行时无后端、无第三方依赖、无浏览器端 Markdown 渲染，读者可直接双击 `site/index.html` 离线浏览。

```text
视频 + 本地参考原图（仅内部调研，不进入对外内容）
        │
        ├── 风格索引 docs/research/00-overview.md
        │        │
        │        ├── 100 篇风格研究 docs/research/styles/NNN-slug.md（对外内容已净化）
        │        ├── 内部调研文档 docs/research/{10-research-method,20-reference-projects}.md（不发布、不入包）
        │        └── 100 张 SVG 示例 site/svg/NNN-slug.svg
        │
        ├── scripts/build_site.py ──▶ site/
        │        ├── index.html                 # 画廊首页
        │        ├── research/00-overview.html  # 研究总览
        │        ├── research/styles/*.html     # 100 篇风格阅读页
        │        └── css/site.css
        │
        ├── scripts/build_package.py ──▶ dist/art-style-collection/ + zip（.gitignore 忽略）
        ├── scripts/validate.py（全量校验）
        ├── .github/workflows/pages.yml（校验并发布 site/）
        │
        └── references/art-styles/NNN.webp（.gitignore 忽略）
```

## 技术栈

| 层 | 选型 | 理由 |
| :--- | :--- | :--- |
| 内容 | Markdown + YAML front matter | 可读、可 diff、可脚本校验，是唯一内容事实源 |
| SVG 示例 | 原生 SVG 1.1/2 元素 | 纯矢量、无位图、可离线渲染 |
| 站点生成 | Python 3 + `mistune`（`table` 插件，HTML 转义） | 轻量纯 Python、构建期单依赖、无需前端框架 |
| 站点页面 | 生成 HTML5 + 共享 CSS（`site/css/site.css`）+ 画廊内联原生 JS | 零运行时依赖、离线和 Pages 子路径均可用 |
| 站点样式 | 系统字体栈 + 纸本/墨色/深青 tokens | 不加载 Web Font，视觉统一，可离线 |
| 校验脚本 | Python 3 标准库 + `defusedxml`（SVG XML 解析） | 校验期依赖；无 PIL/numpy 依赖 |
| 浏览器 | Chrome（本机已安装） | 仅用于人工/主会话验证渲染与交互，不参与构建 |
| 发布 | GitHub Actions → GitHub Pages artifact `site/` | 与仓库当前 `workflow` 发布模式一致 |
| 制作期辅助 | pi-subagents 内置 researcher / worker / reviewer / evidence-auditor | 非运行时依赖；单次最大并发 8 |

## 约束

- 不在站点引入 React/Vue/前端 Markdown 运行时/CSS 框架/打包器；站点 HTML 生成结果提交进 git。
- 站点页面在 `file://` 下完整工作：不依赖 `fetch()`、ES Module、Service Worker；画廊搜索使用内联经典 `<script>`。
- 所有站内链接与资源使用相对路径，兼容 GitHub Pages 项目子路径 `/learn-art-style/`。
- 所有页面不引用外部 URL、图片、字体或脚本作为资源；外部链接只作普通 `<a href>`。
- 研究文档与站点页面不出现来源视频、视频时间码、来源视频引述、参考原图、本地路径与内部工程/流程用语；研究主题本身的视频媒介讨论（如 VHS、短视频、沙动画、录像艺术）保留；来源说明只保留在内部 `README.md`、`docs/research/00-overview.md`、`docs/research/10-research-method.md` 与 git 历史。
- 参考原图只存在于本地 `references/art-styles/`，仅用于仓库内部调研与 SVG 设计观察，不进入 git、不进入站点或售卖包。
- 售卖包只包含买家可见内容，不含脚本、设计/内部文档、来源记录与工程脚手架；`dist/` 不提交，CI 不生成也不检查售卖包。
- 不复制第三方数据集/词条/提示词/图片；外部参考只借鉴结构与证据方法（详见 `docs/research/20-reference-projects.md`）。
- `site/css/site.css` 是全局共享样式与 tokens 的唯一样式源；不引入 `heti`/`han.css` 整包。

## 产物与数据流

1. **索引**：`docs/research/00-overview.md` 维护 100 行唯一清单；画廊卡片 DOM 与研究总览由该索引生成。
2. **研究文档**：按 `10-style-doc-spec.md` 撰写；第 12 节来源与证据核验可被证据审计子代理抽查。
3. **SVG**：按 `20-prototype-spec.md` 原创绘制，存放在 `site/svg/`。
4. **构建站点**：`python scripts/build_site.py` 生成 `site/index.html`（画廊首页）、`site/research/00-overview.html`（研究总览）与 `site/research/styles/*.html`（100 篇风格阅读页），共 102 页；`scripts/build_site.py --check` 检查生成物与源一致。
5. **生成售卖包**：`python scripts/build_package.py` 复用站点生成逻辑，输出 `dist/art-style-collection/`（HTML 站点 + CSS + 100 SVG + 100 篇清洗版 Markdown + README.txt）与 zip；`--check` 检查包内容与源一致、无禁止信息。
6. **校验**：`python scripts/build_package.py --check` + `python scripts/validate.py` 自动校验 + 独立复核抽样 + 主会话浏览器/离线复核。
7. **发布**：推送 `main` 后 `.github/workflows/pages.yml` 运行构建检查与校验，上传 `site/` 并部署 GitHub Pages。

## 存储与命名

- 交付产物全部提交到 git；参考原图、`dist/` 售卖包产物与临时文件（worktree、截图草稿）不提交。
- 公开页面与资产全部在 `site/` 下；研究源在 `docs/research/`；设计规范在 `docs/design/` 与 `docs/ui/DESIGN.md`。
- 文件命名遵循 `NNN-slug`；不允许空格、中文或大写（固定文件名除外）。
- 生成的 HTML 不手工修改；`site/css/site.css` 与 `site/svg/*.svg` 为手写资产。
- 站点不生成 `site/gallery/`、调研方法页、外部参考页或独立着陆页。

## 外部参考采用情况

| 参考 | 采用 | 不采用 |
| :--- | :--- | :--- |
| style-atlas（guoyunfeifeifei） | 单页离线检索 + 数据驱动列表 + cues 思路 | 其词条文本/图片/JSON；运行时多文件 fetch |
| art-aesthetic-vault-2.0（YanKaFei） | 来源—观察—提示词的证据链、显式标注未核实 | 其多许可图片、L0–L6 标签照搬、Obsidian 结构 |
| @genart-dev/styles | 分层提示词与配方理念 | npm 包依赖（运动覆盖不足） |
| `mistune` | 构建期 Markdown 渲染（BSD-3-Clause、纯 Python、table 插件、HTML 转义） | 运行时渲染、浏览器端依赖 |
| `marked` / `markdown-it` / `snarkdown` / `zero-md` | 作为候选完成体积、许可与表格/离线能力核查 | `snarkdown` 无表格；`zero-md` 依赖 HTTP 与 CDN；`marked` 不转义原始 HTML；不引入运行时代码 |
| `heti` / `han.css` | 作为中文排版参考（MIT，位于 `C:\projects\_refs\`） | 整包引入（`heti` 24KB、`han.css` 61KB+字体/JS），站点使用自有 tokens |
| Rough.js / SVG.js / Excalidraw | 仅作方法论参考（构建期/手工草稿） | 运行时代码、打包体积与外部依赖 |
| WikiArt / Tate / Met | 权威来源候选（Tate/Met 已核实可用） | WikiArt 图片复制、未核实页面当依据 |

## 风险与应对

- **来源失真或幻觉**：强制 ≥2 权威来源、已核实/未核实标记、证据审计抽查、自动 URL 校验。
- **100 篇文档质量波动**：固定 12 节模板 + 字数/来源自动校验 + 独立 reviewer 抽查。
- **生成物与 Markdown 漂移**：`scripts/build_site.py --check` + `scripts/validate.py` + CI 双重检查；生成 HTML 提交进仓库。
- **对外内容泄露来源或工程信息**：研究文档与站点页面写入中性表述；`scripts/validate.py` 与 `scripts/build_package.py` 做禁词/路径/清单检查。
- **离线/子路径断链**：页面只用相对路径；自动检查站内链接存在；主会话在 `file://` 与 GitHub Pages 线上地址验证。
- **视觉产物质量**：独立 reviewer 检查 SVG 源码；主会话抽样渲染检查 1280×720 构图与风格辨识度。
- **网络取证失败**：外部来源访问失败标注【未核实】；同一 URL 连续失败 2 次即停止探测。
- **文件体积**：SVG ≤300 KB；画廊 lazy loading；站点不生成位图截图。
- **许可合规**：不复制任何外部素材；文档只做原创转述与短引。
