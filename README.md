# learn-art-style

本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。

当前版本：`v0.2.0`（变更记录见 [CHANGELOG.md](CHANGELOG.md)）。

以 100 种艺术风格为对象的调研与静态图鉴网站。风格索引来自 B 站视频《100种艺术风格 × AI娘》（BV1iV1jzqEM5）的 100 张参考图与画面标签；交付内容：

- 100 篇 12 节风格研究文档（含来源与证据核验），以及仓库内部保留的调研方法与外部参考文档（不发布到站点）
- 100 张独立原创 SVG 图片示例（1280×720，纯矢量，无可见文字）
- 离线可读的静态网站：画廊首页、研究总览与 100 篇风格研究阅读页，共享样式 `site/css/site.css`
- 可重复生成的售卖包：HTML 站点 + 100 张 SVG + 100 篇清洗版 Markdown + 买家使用说明（`dist/art-style-collection/`，不提交）

全部产物为原创内容与原创矢量/代码视觉，不包含参考原图、不搬运第三方素材。线上地址：<https://whispering233.github.io/learn-art-style/>

## 从哪里开始

| 想知道 | 打开 |
| :--- | :--- |
| 浏览画廊首页（站点入口） | `site/index.html`（直接双击，离线可用） |
| 看 100 种风格清单与研究总览 | `site/research/00-overview.html` |
| 读某一风格的研究 | `site/research/styles/NNN-slug.html`（源文档：`docs/research/styles/NNN-slug.md`） |
| 看某一风格的 SVG 示例 | `site/svg/NNN-slug.svg` |
| 查看文档地图、规范与设计 | `docs/docs-map.md` |

本地离线直接打开 `site/index.html` 即可浏览全站；线上访问 `https://whispering233.github.io/learn-art-style/`。

## 目录结构

```text
site/                         # 对外发布的静态站点（生成物已提交）
  index.html                  # 画廊首页（站点入口，100 种风格卡片、搜索、分类筛选）
  research/00-overview.html   # 研究总览（分类统计与 100 种风格索引）
  research/styles/            # 100 篇风格研究阅读页
  css/site.css                # 全站唯一共享样式
  svg/NNN-slug.svg            # 100 张原创 SVG 示例
docs/
  docs-map.md                 # 文档地图
  design/                     # 设计、规范与验证文档
  research/                   # 研究总览索引、调研方法与外部参考（内部文档）、100 篇风格研究 Markdown
    styles/NNN-slug.md        # 100 篇风格研究源文档
  ui/DESIGN.md                # 站点视觉规范（docs/ui/DESIGN.md）
scripts/
  build_site.py               # 从研究 Markdown 生成 site HTML（--check 检查漂移）
  build_package.py            # 生成售卖包 dist/art-style-collection/ 与 zip（--check 检查）
  validate.py                 # 交付物自动校验
.github/
  workflows/pages.yml         # GitHub Actions 校验并发布 site/ 到 GitHub Pages
references/
  art-styles/                 # 本地参考原图，.gitignore 忽略，不提交
```

## 维护命令

```bash
python -m pip install mistune==3.3.4 defusedxml==0.7.1   # 仅维护期依赖，不是站点运行时依赖
python scripts/build_site.py          # 从研究 Markdown 重新生成站点 HTML
python scripts/build_site.py --check  # 检查生成站点与源一致，不写文件
python scripts/validate.py            # 全量校验
python scripts/validate.py --range 001-010
python scripts/validate.py --docs-only
python scripts/build_package.py       # 生成售卖包与 zip
python scripts/build_package.py --check  # 检查售卖包与源一致且合规
```

读者浏览 `site/` 不需要构建或联网，站点不发起运行时网络请求。构建与验证细节见 `docs/design/build.md` 与 `docs/design/test.md`；售卖包规范见 `docs/design/50-sale-package.md`。

## 参考来源与声明

- 视频：[100种艺术风格 × AI娘](https://www.bilibili.com/video/BV1iV1jzqEM5/)（UP 主：子时以后）。
- 参考原图：100 张 AI 生成风格示意图，仅本地分析使用，已在 `.gitignore` 中忽略，不随仓库分发。
- 研究文档中的事实来自公开来源并在各文档第 12 节标注【已核实】/【未核实】；本文档库为学习调研，不构成专业艺术史或法律意见。
- SVG 与站点页面为原创示意，用于说明风格视觉语法，不代表任何具体艺术家作品。
- 本项目由 deepseek-v4.1-flash-1214 调研分析与绘制。
