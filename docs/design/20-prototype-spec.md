# SVG 规范

## 通用要求

- 每风格 1 张独立 SVG 图片示例，全部原创绘制；主题自选，但必须体现该风格研究文档第 4 节总结的视觉语法。
- 禁止：复制参考原图画面或其中角色；使用第三方图片、Logo、受版权保护角色；外链 CDN、外部字体、远程请求；在文件中引用 `references/art-styles/`。
- 同一 SVG 在售卖包内位于相对路径 `svg/NNN-slug.svg`，内容与元数据不变（见 `50-sale-package.md`）。
- 命名与路径由 `docs/research/00-overview.md` 决定：`site/svg/NNN-slug.svg`。

## SVG 图片示例

- 独立 `.svg` 文件，UTF-8 XML，根元素：
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720" role="img" aria-labelledby="st-title st-desc">`
- 必须有 `<title id="st-title">NNN 中文名</title>` 与 `<desc id="st-desc">一句话描述画面与风格</desc>`。
- **画面内无可见文字**：禁止 `<text>`、`<tspan>`、`<textPath>`（`<title>`/`<desc>` 元数据除外）。
- 纯矢量：允许 `<path>`、`<rect>`、`<circle>`、`<ellipse>`、`<polygon>`、`<polyline>`、`<line>`、`<g>`、`<defs>`、`<linearGradient>`、`<radialGradient>`、`<pattern>`、`<clipPath>`、`<mask>`、`<filter>`、`<use>`、`<symbol>`、`<style>`（内联）。
- 禁止：`<image>`、`<foreignObject>`、`<script>`、`<text>`、`<tspan>`、`<video>`、`<audio>`、`<iframe>`、任何 `http://`/`https://` 链接、外部 `href`/`xlink:href`、`data:image` 位图、外部字体。
- 必须是一幅完整构图（背景层 + 主体层 + 至少一层细节/前景），能体现该风格的核心视觉语法；不是简单几何图标。
- 文件大小 ≤ 300 KB；XML 必须良构（可被标准 XML 解析器解析）。
- SVG 作为独立矢量插图可含复杂路径、渐变与滤镜，但应控制节点数量与滤镜复杂度，保证浏览器离线流畅渲染。

## 原创边界

- 允许参考该风格代表性艺术家/流派的一般视觉语言（如笔触、色板、构图习惯），但不临摹某一具体作品或角色。
- 不复制参考原图中的 AI 少女角色造型、服饰、镜像元素的具体细节；如画面需要人物，使用原创简化造型。
- 不在 SVG 中嵌入、链接或数据化参考原图。

## 机器可校验的强制项

1. SVG 存在于 `site/svg/NNN-slug.svg`、XML 良构、`viewBox="0 0 1280 720"`、含 `<title>`/`<desc>`、无可见文字/位图/外链/脚本/`foreignObject`、≤300 KB。
2. 含至少 8 个绘图元素（路径/形状/组等，排除 defs）且不是单一色块。
3. 上述项由 `test.md` 中的自动化校验与独立复核共同确认。
