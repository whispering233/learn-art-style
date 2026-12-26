# 静态网站规范

## 定位

`site/` 是完整的对外发布产物：读者可直接双击 `site/index.html` 离线浏览，或访问 GitHub Pages 地址 `https://whispering233.github.io/learn-art-style/`。`docs/research/**/*.md` 是研究内容的唯一事实源；站点 HTML 由构建脚本生成并提交到 git，读者浏览不需要构建。

## 目录与产物

| 路径 | 性质 | 说明 |
| :--- | :--- | :--- |
| `site/index.html` | 生成 | 站点首页 |
| `site/gallery/index.html` | 生成 | 100 种风格画廊，规范见 `30-gallery-spec.md` |
| `site/research/00-overview.html` | 生成 | 风格总览与索引 |
| `site/research/10-research-method.html` | 生成 | 调研方法 |
| `site/research/20-reference-projects.html` | 生成 | 外部参考项目 |
| `site/research/styles/NNN-slug.html` | 生成 | 100 篇风格研究阅读页 |
| `site/css/site.css` | 手写 | 全站唯一共享样式与视觉 tokens，规范见 `docs/ui/DESIGN.md` |
| `site/svg/NNN-slug.svg` | 手写 | 100 张原创 SVG 示例，规范见 `20-prototype-spec.md` |
| `scripts/build_site.py` | 工具 | 构建期生成站点 HTML，提供 `--check` |
| `scripts/validate.py` | 工具 | 交付物自动校验 |
| `.github/workflows/pages.yml` | 工具 | GitHub Actions 构建校验并发布 `site/` |

## 生成规则

- `python scripts/build_site.py` 读取 `docs/research/**/*.md`、`docs/research/00-overview.md` 与固定模板，生成 `site/index.html`、`site/gallery/index.html` 和 103 篇研究文档 HTML；生成结果确定、可重复。
- `python scripts/build_site.py --check` 不写文件，逐页比较当前 `site/` 与重新生成结果；有缺失或差异则失败。
- `site/css/site.css` 与 `site/svg/*.svg` 是手写资产，不由构建脚本生成；不要手工修改生成的 HTML 页面。
- Markdown 渲染使用 Python `mistune`（`table` 插件、HTML 转义、剥离 YAML front matter）；标题生成稳定锚点供目录使用；研究文档中的相对 `.md` 链接重写为对应 `.html`。
- 所有站内链接使用相对路径，不使用以 `/` 开头的根路径；外部 HTTP(S) 链接只作正文文字或 `<a href>`，不得作为脚本、样式、字体或图片资源加载。
- 站点页面不发起运行时 `fetch()`；Markdown 不在浏览器端渲染；画廊搜索/筛选使用内联原生 JS，不引入第三方库。

## 页面模板

### 公共结构

- `<html lang="zh-CN">`，UTF-8，含 `viewport`、`<title>`、`meta description` 与 `<meta name="author" content="deepseek-v4.1-flash-1214">`。
- 引用共享样式：首页 `css/site.css`，画廊 `../css/site.css`，研究文档 `../css/site.css` 或 `../../css/site.css` 等相对路径。
- 统一页头导航：站点名/首页、画廊、研究总览。
- 统一页脚：包含声明「本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。」与参考视频来源注记（普通外链，不加载外部资源）。
- 页面不引用外部字体、CDN、统计脚本或任何远程图片。

### 首页

- 标题「100 种艺术风格 · 调研与 SVG 图鉴」、简短项目说明与显眼的作者声明。
- 入口链接：画廊、研究总览、调研方法、外部参考项目。
- 数量总览：100 种风格 / 100 篇风格研究 / 100 张 SVG / 9 个类别；分类列表与数量来自索引统计。

### 研究文档阅读页

- 顶部显示文档标题；风格文档显示元信息条：编号、中文名、英文名、分类、视频起始时间码、来源数量。
- 目录由正文二级/三级标题自动生成：桌面端为侧栏导航，移动端可折叠；目录锚点可键盘访问。
- 风格文档底部提供上一篇/下一篇（按 001–100 顺序）、返回画廊、查看该风格 SVG（`../../svg/NNN-slug.svg`）、返回研究总览；最后一篇与第一篇不渲染越界链接。
- 顶栏与目录链接覆盖 3 篇总览/方法/参考文档；正文表格在窄屏可横向滚动而不撑破页面。
- 站内不提供指向未发布 `docs/**/*.md` 的链接；Markdown 源文件保留在仓库中。

## 作者声明

- 全站每个生成页面的页脚显示：`本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。`
- 首页在标题区域显眼位置再次展示同一句声明。
- 所有生成页面在 `<head>` 中包含 `<meta name="author" content="deepseek-v4.1-flash-1214">`。
- `README.md` 顶部包含同一句声明。
- 不修改 100 张 SVG 的视觉内容与元数据。

## 发布

- GitHub Pages 采用 GitHub Actions 工作流发布；workflow 在推送到 `main` 或手动触发时运行。
- 工作流步骤：检出仓库 → 安装 Python 与固定版本 `mistune==3.3.4`、`defusedxml==0.7.1` → 运行 `python scripts/build_site.py --check` → 运行 `python scripts/validate.py` → 上传 `site/` 产物 → 部署到 `github-pages` 环境。
- 部署产物根为 `site/`；GitHub Pages 入口为 `site/index.html`。

## 验收

1. `python scripts/build_site.py --check` 通过；`python scripts/validate.py` 全量通过。
2. `site/index.html`、`site/gallery/index.html` 与 103 篇研究文档 HTML 全部存在，所有站内相对链接指向存在的文件。
3. 全部 105 个站点 HTML 页面包含共享样式、导航、作者声明、`meta author` 与 `meta description`，且无外部资源引用。
4. 375px 与 1280px 宽度下页面无横向溢出；目录、上下篇、画廊搜索筛选可键盘操作。
5. 断网或 `file://` 直接打开 `site/index.html`、画廊及抽样文档页可正常阅读，控制台无网络请求错误。
6. 推送到 `main` 后 GitHub Actions 发布成功，线上地址可访问首页、画廊与文档页。
