# 售卖包规范

## 定位

售卖包是面向买家的独立交付物：由仓库现有研究内容与视觉资产生成，包含可直接离线浏览的 HTML 站点、100 张原创 SVG 与 100 篇可编辑 Markdown 调研文档。售卖包不暴露来源视频、参考原图、本地路径、工程脚手架或内部协作流程。

## 输出与目录

- 生成命令：`python scripts/build_package.py`；检查命令：`python scripts/build_package.py --check`。
- 输出目录：`dist/art-style-collection/`；压缩包：`dist/art-style-collection.zip`（压缩包含一层同名根目录）。
- `dist/` 由 `.gitignore` 忽略，构建产物不提交进仓库；仓库只保留生成脚本与校验逻辑。

包内目录固定如下：

| 路径 | 说明 |
| :--- | :--- |
| `README.txt` | 买家使用说明：`index.html` 打开方式、`markdown/` 与 `svg/` 用途；不列目录树、不写构建/校验/工程信息、不含模型或作者说明 |
| `index.html` | 画廊首页（画廊入口，离线可打开） |
| `research/00-overview.html` | 研究总览 |
| `research/styles/NNN-slug.html` | 100 篇风格研究阅读页 |
| `css/site.css` | 站点唯一共享样式 |
| `svg/NNN-slug.svg` | 100 张原创 SVG 示例 |
| `markdown/NNN-slug.md` | 100 篇清洗后的 Markdown 调研文档 |

不进入售卖包的仓库内部文件：`scripts/`、`docs/design/`、`docs/ui/`、`docs/docs-map.md`、`docs/research/00-overview.md`、`docs/research/10-research-method.md`、`docs/research/20-reference-projects.md`、`AGENTS.md`、`README.md`、`CHANGELOG.md`、`.github/`、`references/`、`.gitignore` 及本地缓存/临时目录。

## 内容净化规则

### 来源视频

- 研究文档与站点页面不得出现来源视频的名称、链接、BV 号、UP 主、转录说明、视频时间码、视频原句或来源视频引述。
- 原先行文中作为索引线索的句子统一改写为「提示语」「索引提示语」等中性表述；不改变其作为风格线索的说明作用。
- 保留研究对象本身的视频媒介讨论（如 VHS、短视频、沙动画、录像艺术、AI 视频等），不得与来源视频混淆。
- 来源视频的映射与转录记录只保留在仓库内部文档（`README.md`、`docs/research/00-overview.md`、`docs/research/10-research-method.md`）与 git 历史中，不进入研究文档与站点页面。

### 参考原图与本地路径

- 研究文档与站点页面不得出现「参考原图」「参考图」「原图」「原图精读」「视频参考原图」及本地参考图文件名（`NNN.webp`）或路径（`references/art-styles/`）。
- 第 5 节统一为「视觉示例细读」：观察对象为随包交付的对应 SVG 示例 `site/svg/NNN-slug.svg`；至少写 3 条符合该风格的特征、1 条偏离或简化之处、1 条不应作为风格必要特征的装饰/元素；说明与索引提示语的对应关系。
- 提示词依据声明统一为视觉语法模板化整理，非对既有图像或原始提示词的逆向转写。
- 第 12 节局限说明只保留证据核验与历史事实限制；不写未随包交付图像的来源与观察限制。

### 工程架构与文件组织

- 对外内容禁词（研究文档与站点页面统一遵守）：来源视频词（`参考视频来源`、`视频起始时间码`、`视频起始`、`视频时间码`、`视频时间`、`视频原句`、`视频句`、`视频说`、`视频主持形象`、`视频索引`、`视频参考`、`参考视频`、`来源视频`、`原句`、`BV1iV1jzqEM5`、`bilibili.com`）；参考原图与本地路径词（`参考原图`、`参考原图精读`、`视频参考原图`、`原图精读`、`参考图`、`原图`、`references/art-styles`、`.webp`）；内部路径与流程词（`docs/research`、`docs/design`、`docs/ui`、`docs/docs-map`、`site/svg`、`site/research`、`scripts/build_site.py`、`scripts/validate.py`、`scripts/build_package.py`、`.github/`、`AGENTS.md`、`source_check`、`researcher`、`不入库`、`不嵌入`、`不提交`、`本地分析`、`本地观察`、`产物中引用`、`不在产物`、`校验脚本`、`shell 工具`）；模型名称、作者声明与 `meta author`（说明见 `README.md`）。
- 第 5 节正文用「随包交付的 SVG 示例」或「视觉示例」指代观察对象，不写源文件路径。
- 保留学术证据说明：来源 URL、访问日期、类型、已核实/未核实标记、403/访问受限与检索摘要限制等。
- 售卖版 Markdown 不做站内 HTML 链接重写；源 Markdown 中若有相对 `.md` 链接，生成时扁平化为同目录 `NNN-slug.md`（或移除），不得保留 `../styles/` 等源仓库目录层级；`markdown/*.md` 不得出现指向不存在文件的相对链接。
- 仓库内风格文档保留精简 front matter（`index`、`code`、`name_zh`、`name_en`、`slug`、`category` 与三个来源计数字段），不再包含 `video_timecode` 与 `reference_image`。
- 售卖版 Markdown 去掉全部 YAML front matter，文首补一级标题 `# NNN 中文名`，正文与站点阅读页一致。
- 画廊首页不输出内联 `styles-data` JSON；筛选脚本只读取卡片 DOM 的 `data-*` 属性。
- 保留站点运行所需的公开相对链接（`css/site.css`、`svg/NNN-slug.svg`、`research/styles/NNN-slug.html`、`research/00-overview.html`）。

## 模型与作者说明

- 售卖包所有 HTML 页面、页面元数据与 `README.txt` 不出现模型名称、作者声明或 `<meta name="author">`；说明仅保留在仓库 `README.md`。
- 售卖包生成与检查时扫描并禁止模型名称、作者声明与 `meta author`。
- 不修改 100 张 SVG 的视觉内容与元数据。

## 生成与检查

- `scripts/build_package.py` 复用 `scripts/build_site.py` 的页面生成逻辑，复制共享样式与 SVG，生成清洗后的 Markdown 与 `README.txt`，并打包为确定性 zip。
- 生成前/检查时扫描售卖包全部文件：禁止出现来源视频词、参考原图词、本地路径、内部工具/角色/流程词与工程文件名。
- 检查包内文件清单与预期完全一致：`README.txt`、`index.html`、`research/00-overview.html`、`research/styles/NNN-slug.html`×100、`css/site.css`、`svg/NNN-slug.svg`×100、`markdown/NNN-slug.md`×100；另检查 `dist/art-style-collection.zip` 存在且解压内容与目录一致。
- 检查 HTML 站内相对链接全部指向包内存在文件，页面无外部资源引用与运行时 `fetch()`；检查 Markdown 均可解析且带一级标题。

## 验收

1. `python scripts/build_site.py --check`、`python scripts/validate.py`、`python scripts/build_package.py --check` 全部通过。
2. 售卖包内不存在任何工程/设计/脚本/来源记录文件，也不存在 `styles-data` JSON、对外内容禁词、模型/作者说明或本地路径；`README.txt` 含打开方式与 `markdown/`、`svg/` 用途。
3. 包内画廊首页、研究总览、100 篇阅读页与 100 篇 Markdown 的标题、编号、正文一致；100 张 SVG 与源文件逐字节一致。
4. `file://` 直接打开包内 `index.html`、研究总览与抽样阅读页可正常阅读与筛选，控制台无网络请求错误。
5. `dist/art-style-collection.zip` 可解压出与目录一致的 `art-style-collection/` 内容。
