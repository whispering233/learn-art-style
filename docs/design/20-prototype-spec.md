# 原型与 SVG 规范

## 通用要求

- 每风格 1 个 HTML 低保真视觉原型与 1 张独立 SVG 图片示例；二者相互独立，题材可相关但不必同构图。
- 全部原创绘制，主题自选（每风格自由选材），但必须体现该风格研究文档第 4 节总结的视觉语法。
- 禁止：复制参考原图画面或其中角色；使用第三方图片、Logo、受版权保护角色；外链 CDN、外部字体、远程请求；在文件中引用 `references/art-styles/`。
- 命名与路径由 `docs/research/00-overview.md` 决定：
  - `docs/ui/prototype/lowfi/NNN-slug/index.html`
  - `docs/ui/prototype/lowfi/NNN-slug/preview.png`
  - `docs/ui/prototype/svg/NNN-slug.svg`

## HTML 低保真视觉原型

### 画板与缩放

- 固定逻辑画板 **1280×720**（16:9），`overflow: hidden`；在 1280×720 视口下无滚动条、无留白。
- 浏览器窗口任意尺寸时，画板等比缩放并居中（允许内联少量原生 JS 做缩放；不引入库）。不允许画板内元素溢出或被裁切。
- 单文件自包含：所有样式、结构与数据写在 `index.html` 内。
- 允许：HTML、CSS 静态样式（渐变、阴影、`clip-path`、`mask`、`filter` 等）、内联 SVG（形状、路径、渐变、pattern、filter、mask、`<use>`，可带内部 `<defs>`）。
- 禁止：`<img>`、`<canvas>`、`<video>`、`<audio>`、`<iframe>`、`<object>`、`<embed>`、位图 data URI、外部 URL（`http://`/`https://`）、外部字体/脚本/样式、网络请求、第三方库；禁止 `@keyframes`、`animation`、`transition` 动画行为。原型为静态画面，确保截图确定。
- 字体只用系统字体栈（如 `"Microsoft YaHei", "Noto Sans CJK SC", "PingFang SC", "Hiragino Sans GB", sans-serif`），中文标签必须可读。
- 画面是“低保真视觉原型”：用有限的基础形、色块、渐变、线条、纹理与简化构图表达风格，不追求照片级细节；但必须是完整构图（至少含背景/主体/前景层次），不能是单个色块或空白。

### 身份标签

- 画面内必须包含一处可读的小标签，文字格式固定为：`NNN · 中文名 / English Name`（例如 `001 · 德国表现主义 / German Expressionism`）。
- 标签位置、字体、装饰可随风格设计，但必须与背景有足够对比（正文文字对比度目标 ≥ 4.5:1），不得被裁切、遮挡或溢出画板。
- 除该标签外，画面内可含与风格相符的极少量装饰性文字/符号（不得是大段说明文字；如含非中文文字，不得做成乱码或假文）。

### 文档元数据

- `<html lang="zh-CN">`。
- `<title>NNN 中文名 · 低保真风格原型</title>`。
- `<meta name="description" content="...">` 用 1 句中文说明该原型展示的风格视觉语法。
- 主画板元素加 `role="img"` 与 `aria-label="NNN 中文名 风格低保真原型"`；装饰性图形 `aria-hidden="true"`。

### 渲染预览

每个 `index.html` 必须配一张由 Chrome headless 渲染的 `preview.png`：

- 尺寸 1280×720、RGB/RGBA PNG；内容与 `index.html` 在 1280×720 视口下的首屏一致。
- 渲染命令见 `build.md`「生成 HTML 原型预览图」（在工作区任意目录内用 `$(pwd)` 与 `cygpath -m` 取绝对路径）。
- 渲染后必须检查：图像不是空白/纯色；标签文字可读；无滚动条；主体在画板内。
- `index.html` 与 `preview.png` 必须同时提交；缺一视为未完成。

## SVG 图片示例

- 独立 `.svg` 文件，UTF-8 XML，根元素：
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" role="img" aria-labelledby="st-title st-desc">`
- 必须有 `<title id="st-title">NNN 中文名</title>` 与 `<desc id="st-desc">一句话描述画面与风格</desc>`。
- **画面内无可见文字**：禁止 `<text>`、`<tspan>`、`<textPath>`（`<title>`/`<desc>` 元数据除外）。
- 纯矢量：允许 `<path>`、`<rect>`、`<circle>`、`<ellipse>`、`<polygon>`、`<polyline>`、`<line>`、`<g>`、`<defs>`、`<linearGradient>`、`<radialGradient>`、`<pattern>`、`<clipPath>`、`<mask>`、`<filter>`、`<use>`、`<symbol>`、`<style>`（内联）。
- 禁止：`<image>`、`<foreignObject>`、`<script>`、`<text>`、`<tspan>`、`<video>`、`<audio>`、`<iframe>`、任何 `http://`/`https://` 链接、外部 `href`/`xlink:href`、`data:image` 位图、外部字体。
- 必须是一幅完整构图（背景层 + 主体层 + 至少一层细节/前景），能体现该风格的核心视觉语法；不是简单几何图标。
- 文件大小 ≤ 300 KB；XML 必须良构（可被标准 XML 解析器解析）。
- 与 HTML 原型不同，SVG 作为独立矢量插图可含复杂路径、渐变与滤镜，但应控制节点数量与滤镜复杂度，保证浏览器离线流畅渲染。

## 低保真与原创边界

- 允许参考该风格代表性艺术家/流派的一般视觉语言（如笔触、色板、构图习惯），但不临摹某一具体作品或角色。
- 不复制视频参考图中的 AI 少女角色造型、服饰、镜像元素的具体细节；如画面需要人物，使用原创简化造型。
- 不在 SVG/HTML 中嵌入、链接或数据化参考原图。

## 机器可校验的强制项

1. HTML 文件存在且单文件自包含；`<title>`、标签文字、1280×720 画板样式存在；无 `http(s)://`、无 `<img>`/`<canvas>`/`<iframe>`/`<video>`/`data:image`。
2. `preview.png` 存在且为 1280×720，并非常见空白图（非单一颜色）。
3. SVG 存在、XML 良构、`viewBox="0 0 1280 720"`、含 `<title>`/`<desc>`、无可见文字/位图/外链/脚本/`foreignObject`、≤300 KB。
4. 上述项由 `test.md` 中的自动化校验与人工/子代理复查共同确认。
