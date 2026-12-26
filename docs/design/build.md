# 构建与运行说明

本项目读者无需构建即可浏览：生成的站点页面已提交到 `site/`；以下命令只用于维护（重新生成站点、校验）。

## 环境

- Python 3.13（`python` 命令）：站点生成需要 `mistune==3.3.4`；校验需要 `defusedxml==0.7.1`。
- 安装构建/校验依赖（仅维护期使用，不是站点运行时依赖）：

```bash
python -m pip install mistune==3.3.4 defusedxml==0.7.1
```

- 浏览器：Chrome 已安装于 `C:/Program Files/Google/Chrome/Application/chrome.exe`，仅用于人工/主会话验证渲染与交互，不参与构建。
- Git Bash 用于命令行示例；无需 Node/npm。

## 直接浏览

- 站点首页/画廊：双击 `site/index.html`（或访问 GitHub Pages 地址）。
- 研究总览：双击 `site/research/00-overview.html`。
- 任一风格阅读页：双击 `site/research/styles/NNN-slug.html`。
- 任一 SVG：双击 `site/svg/NNN-slug.svg`。
- 研究内容源：`docs/research/styles/NNN-slug.md`（Markdown）；修改后需重新生成站点 HTML。

所有站点页面在 `file://` 下离线可用，不发起网络请求。

## 生成站点

```bash
python scripts/build_site.py          # 从研究索引与 Markdown 重新生成 site HTML
python scripts/build_site.py --check  # 只检查现有 site HTML 是否与源一致，不写文件
```

- 生成范围：`site/index.html`（画廊首页）、`site/research/00-overview.html`（研究总览）、`site/research/styles/NNN-slug.html` ×100，共 102 个 HTML。
- 站点不生成 `site/gallery/`、调研方法页、外部参考页；`docs/research/10-research-method.md` 与 `20-reference-projects.md` 仅作仓库内部文档保留。
- 不要手工修改生成的 HTML；修改索引、研究 Markdown 或构建模板后运行构建脚本。
- `site/css/site.css` 与 `site/svg/*.svg` 是手写资产，不由构建脚本生成或覆盖。
- 构建命令在缺少 `mistune` 时会失败；按上文安装依赖后重试。

## 校验

```bash
python scripts/validate.py                  # 全量校验（缺少任一交付物即失败）
python scripts/validate.py --range 001-010  # 只校验指定编号区间的产物（增量修改时使用）
python scripts/validate.py --docs-only      # 只校验研究文档
```

- 全量校验包含：文件数量与命名、文档 12 节/字数/来源计数、SVG 结构/禁止项/大小、站点页面存在性与结构、站内链接、作者声明、无来源视频信息、画廊内联数据、风格页 SVG 链接与渲染、构建物漂移、原图忽略状态。
- 校验内容与人工复核要点见 `test.md`。

## 画廊与站点

- 画廊即首页 `site/index.html`，由构建脚本从索引生成并内联 100 条数据；研究总览为 `site/research/00-overview.html`。
- 新增或修改风格后，按 `30-gallery-spec.md` 与 `40-site-spec.md` 同步索引、SVG 与站点页面，并运行构建与全量校验。
- 站点规范见 `40-site-spec.md`；共享样式见 `site/css/site.css` 与 `docs/ui/DESIGN.md`。

## GitHub Pages 发布

- 发布 workflow：`.github/workflows/pages.yml`（推送到 `main` 或手动触发）。
- 流程：安装 Python 依赖（`mistune==3.3.4`、`defusedxml==0.7.1`）→ `python scripts/build_site.py --check` → `python scripts/validate.py` → 上传 `site/` 为 Pages artifact → 部署到 `github-pages` 环境。
- 仓库 Pages 发布模式应为 GitHub Actions（当前已为 `workflow` 模式）；发布地址为 `https://whispering233.github.io/learn-art-style/`。
- 本地推送前应确保工作区干净且全量校验通过。

## 参考原图与读图

参考原图位于本地 `references/art-styles/NNN.webp`（由 `.gitignore` 忽略，不提交）。从原始素材复制时：

```bash
# 示例：将 C:/download/100张原图/N.webp 复制为 references/art-styles/NNN.webp
```

分析时可直接用 `read` 读取本地 `.webp` 图片；若读图失败，读取同风格研究文档第 5 节文字，并用本机 Python/PIL 统计原图主色板/亮度分布（只取色彩与密度统计，不复制构图）。
