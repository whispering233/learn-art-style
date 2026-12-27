# 静态网站规范

## 定位

`site/` 是完整的对外发布产物：读者可直接双击 `site/index.html` 离线浏览，或访问 GitHub Pages 地址 `https://whispering233.github.io/learn-art-style/`。站点只有两个顶层页面：**画廊页**（`site/index.html`）与**研究总览**（`site/research/00-overview.html`）；100 篇风格研究的阅读页从研究总览进入。`docs/research/**/*.md` 是研究内容的唯一事实源；站点 HTML 由构建脚本生成并提交到 git，读者浏览不需要构建。

## 目录与产物

| 路径 | 性质 | 说明 |
| :--- | :--- | :--- |
| `site/index.html` | 生成 | 画廊首页（站点入口，直接展示 100 张 SVG 卡片与搜索/分类筛选） |
| `site/research/00-overview.html` | 生成 | 研究总览（分类统计与 100 种风格索引，链接到风格阅读页与 SVG） |
| `site/research/styles/NNN-slug.html` | 生成 | 100 篇风格研究阅读页 |
| `site/css/site.css` | 手写 | 全站唯一共享样式与视觉 tokens，规范见 `docs/ui/DESIGN.md` |
| `site/svg/NNN-slug.svg` | 手写 | 100 张原创 SVG 示例，规范见 `20-prototype-spec.md` |
| `scripts/build_site.py` | 工具 | 构建期生成站点 HTML，提供 `--check` |
| `scripts/validate.py` | 工具 | 交付物自动校验 |
| `.github/workflows/pages.yml` | 工具 | GitHub Actions 构建校验并发布 `site/` |

- 站点共 **102 个 HTML 页面**：画廊首页 1 + 研究总览 1 + 风格研究阅读页 100。
- `docs/research/10-research-method.md`、`docs/research/20-reference-projects.md` 保留为仓库内部调研文档，**不生成站点页面**；站点不设 `site/gallery/` 子目录、调研方法页、外部参考页或独立着陆页。

## 生成规则

- `python scripts/build_site.py` 读取 `docs/research/00-overview.md` 的 100 行索引、`docs/research/styles/NNN-slug.md` 与固定模板，生成 `site/index.html`、`site/research/00-overview.html` 和 100 篇 `site/research/styles/NNN-slug.html`；生成结果确定、可重复。
- `python scripts/build_site.py --check` 不写文件，逐页比较当前 `site/` 与重新生成结果；有缺失或差异则失败。
- `site/css/site.css` 与 `site/svg/*.svg` 是手写资产，不由构建脚本生成；不要手工修改生成的 HTML 页面。
- 研究总览由索引行与分类统计生成，仅展示编号、中文名、英文名、分类、风格阅读页链接与 SVG 链接；不展示视频起始时间码、视频原句、来源视频、转录说明或内部产物路径规则。
- 风格阅读页的正文由 Markdown 经 Python `mistune` 渲染（`table` 插件、HTML 转义、剥离 YAML front matter）；标题生成稳定锚点供目录使用；Markdown 中相对 `.md` 链接重写为对应 `.html`。
- 研究 Markdown 直接以中性表述撰写（索引提示语、视觉示例细读）；站点渲染保留对来源视频词、参考原图词与本地路径词的兜底清理，防止回流；研究内容中关于视频媒介本身的一般讨论保留。
- 画廊首页不输出内联 JSON 数据块（`styles-data`）；筛选脚本直接读取卡片 DOM 的 `data-*` 属性。
- 所有站内链接使用相对路径，不使用以 `/` 开头的根路径；外部 HTTP(S) 链接只作正文文字或 `<a href>`，不得作为脚本、样式、字体或图片资源加载。
- 站点页面不发起运行时 `fetch()`；Markdown 不在浏览器端渲染；画廊搜索/筛选使用内联原生 JS，不引入第三方库。

## 页面模板

### 公共结构

- `<html lang="zh-CN">`，UTF-8，含 `viewport`、`<title>`、`meta description` 与 `<meta name="author" content="deepseek-v4.1-flash-1214">`。
- 引用共享样式：首页 `css/site.css`，研究总览 `../css/site.css`，风格阅读页 `../../css/site.css`。
- 统一页头：站点名链接到 `index.html`；导航仅两项——「画廊」（指向首页 `index.html`）与「研究总览」（指向 `research/00-overview.html`）；当前页使用 `aria-current="page"`。
- 统一页脚：仅显示作者声明「本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。」；**不显示来源视频、参考原图、本地路径或工程内部信息**。
- 站点页面不出现对外内容禁词（来源视频信息、参考原图与本地路径、内部路径与流程词，完整清单见 `50-sale-package.md`），也不输出 `styles-data`。研究主题本身的视频媒介讨论（如 VHS、短视频、沙动画）允许保留。

### 画廊首页（`site/index.html`）

- 站点入口即画廊页，不设额外首页说明、入口卡片、统计区块或着陆页。
- 页头：标题「100 种艺术风格 · 调研与 SVG 图鉴」、说明“100 篇研究文档 · 100 张 SVG 示例”，下方显著展示作者声明；不显示来源视频信息。
- 页面主体直接是搜索/分类筛选工具条与 100 张风格卡片（详见 `30-gallery-spec.md`）；卡片链接指向相对站点根、但不以 `/` 开头的相对路径 `svg/NNN-slug.svg` 与 `research/styles/NNN-slug.html`。

### 研究总览（`site/research/00-overview.html`）

- 标题「100 种艺术风格总览与索引」；简短说明介绍本页是 100 种风格索引与分类统计。
- 分类统计表与 100 行风格索引表；索引列只包含编号、中文名（链接到风格阅读页）、英文名、分类与 SVG 链接；不包含视频起始/视频原句列。
- 不渲染 `来源与转录说明`、视频相关说明或内部产物路径规则。
- 提供目录（分类统计 / 100 种风格索引）与返回画廊入口。

### 风格研究阅读页（`site/research/styles/NNN-slug.html`）

- 顶部显示文档标题；元信息条包含：编号、中文名、英文名、分类、SVG 示例链接、来源数量（来源总数/权威/已核实）；**不包含视频起始时间码**。
- 元信息下方直接渲染对应 SVG 示例（`<figure class="doc-svg">` 内含指向 `../../svg/NNN-slug.svg` 的链接与 `<img src="../../svg/NNN-slug.svg" width="1280" height="720" loading="lazy" decoding="async" alt="NNN 中文名 SVG 示例">`），同时保留元信息中的 SVG 链接。
- 目录由正文二级/三级标题自动生成：桌面端为侧栏导航，移动端可折叠；目录锚点可键盘访问。
- 风格文档底部提供上一篇/下一篇（按 001–100 顺序）、返回画廊（`../../index.html`）、查看该风格 SVG（`../../svg/NNN-slug.svg`）、返回研究总览（`../00-overview.html`）；首尾不渲染越界链接。
- 正文表格在窄屏可横向滚动而不撑破页面；站内不提供指向未发布 `docs/**/*.md` 的链接。

## 作者声明

- 全站每个生成页面的页脚显示：`本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。`
- 画廊首页标题区显眼位置再次展示同一句声明。
- 所有生成页面在 `<head>` 中包含 `<meta name="author" content="deepseek-v4.1-flash-1214">`。
- `README.md` 顶部包含同一句声明。
- 不修改 100 张 SVG 的视觉内容与元数据。

## 发布

- GitHub Pages 采用 GitHub Actions 工作流发布；workflow 在推送到 `main` 或手动触发时运行。
- 工作流步骤：检出仓库 → 安装 Python 与固定版本 `mistune==3.3.4`、`defusedxml==0.7.1` → 运行 `python scripts/build_site.py --check` → 运行 `python scripts/validate.py` → 上传 `site/` 产物 → 部署到 `github-pages` 环境。
- 部署产物根为 `site/`；GitHub Pages 入口为 `site/index.html`。

## 验收

1. `python scripts/build_site.py --check` 通过；`python scripts/validate.py` 全量通过。
2. `site/index.html`、`site/research/00-overview.html` 与 100 篇风格研究 HTML 全部存在，所有站内相对链接指向存在的文件；`site/gallery/`、`site/research/10-research-method.html`、`site/research/20-reference-projects.html` 不存在。
3. 全部 102 个站点 HTML 页面包含共享样式、导航、页脚作者声明、`meta author` 与 `meta description`，且无外部资源引用，也不包含来源视频、参考原图、本地路径与内部流程用语（禁止词见 `50-sale-package.md`）。
4. 风格阅读页包含 SVG 元信息链接与下方渲染的 SVG 示例；研究总览不含视频相关列或说明；画廊首页含搜索、分类筛选与 100 张 SVG 卡片。
5. 375px 与 1280px 宽度下页面无横向溢出；目录、上下篇、画廊搜索筛选可键盘操作。
6. 断网或 `file://` 直接打开 `site/index.html`、研究总览及抽样文档页可正常阅读，控制台无网络请求错误。
7. 推送到 `main` 后 GitHub Actions 发布成功，线上地址可访问画廊首页、研究总览与风格阅读页。
8. 售卖包符合 `50-sale-package.md` 的目录、净化与验收规则。
