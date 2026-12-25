# 总体设计

## 定位

`learn-art-style` 是一个以 100 种艺术风格为对象的研究与视觉演示内容库：以 B 站视频《100种艺术风格 × AI娘》（BV1iV1jzqEM5）的 100 张参考图与画面标签为索引，为每种风格交付一篇深度研究文档、一个低保真 HTML 视觉原型、一张 SVG 图片示例，并提供离线汇总画廊。

项目是纯静态内容库：读者直接双击 HTML 即可浏览，无需构建、联网、后端或数据库。

## 唯一事实源

| 内容 | 唯一事实源 |
| :--- | :--- |
| 100 种风格索引（编号、中英文名、slug、分类、视频时间码、视频原句） | `docs/research/00-overview.md` |
| 每种风格的调研内容 | `docs/research/styles/NNN-slug.md` |
| 每种风格的低保真视觉原型 | `docs/ui/prototype/lowfi/NNN-slug/index.html` + `preview.png` |
| 每种风格的 SVG 图片示例 | `docs/ui/prototype/svg/NNN-slug.svg` |
| 离线汇总画廊 | `docs/ui/prototype/index.html` |
| 参考原图（本地、不提交） | `references/art-styles/NNN.webp` |

## 交付物

| 交付物 | 数量 | 说明 |
| :--- | :--- | :--- |
| 深度研究文档 | 100 | 12 节，正文 2000–3000 汉字（校验容差 1800–3300），≥5 来源（≥2 权威），见 `10-style-doc-spec.md` |
| 低保真 HTML 视觉原型 | 100 | 1280×720 单文件自包含画板，附 1280×720 `preview.png`，见 `20-prototype-spec.md` |
| SVG 图片示例 | 100 | `viewBox="0 0 1280 720"` 纯矢量，无可见文字，见 `20-prototype-spec.md` |
| 汇总画廊 | 1 | 单文件离线页面，展示 100 个风格并提供搜索与分类筛选，见 `30-gallery-spec.md` |
| 风格总览与索引 | 1 | 100 行风格表、分类统计、来源说明与视频/原图映射 |
| 调研方法 | 1 | 需求分类、外部参考、证据规则与局限 |

## 风格体系

100 种风格按视频顺序编号 `001–100`，每种取一个主类别用于检索与画廊筛选；类别只作导航，不是学术分类定论。

| 类别 | 数量 |
| :--- | ---: |
| 绘画与纯艺术 | 34 |
| 网络美学与亚文化 | 17 |
| 版画、插画与漫画 | 10 |
| 工艺与装饰 | 9 |
| 摄影与电影 | 8 |
| 数字艺术与游戏美术 | 6 |
| 动画 | 6 |
| 建筑、工业与空间设计 | 5 |
| 平面设计与字体 | 5 |

## 设计原则

1. **原图只读**：参考原图仅用于文档分析与 SVG/原型设计的观察依据，不进入仓库、不进入页面、不进入矢量文件。
2. **原创视觉**：HTML 原型与 SVG 全部用代码原创绘制；不复制参考原图画面、第三方插画、Logo 或受版权保护角色。
3. **可核对**：研究文档的来源必须真实可访问并标注核实状态；未核实内容显式标注，不把推断写成事实。
4. **离线可用**：画廊、原型、SVG 不依赖 CDN、外部字体、网络接口或构建产物。
5. **质量优先于铺量**：每张任务卡完成 10 个风格并独立验收，未通过不合并。

## 范围与非目标

### 范围内

- 100 种风格的研究文档、HTML 原型、SVG 示例、总览索引与离线画廊。
- 调研方法、外部参考与组件核查记录。
- 风格英文名与 slug 的标准化、来源标注与验证工具。

### 非目标

- 不构建生产级 Web 应用、后端服务、数据库或用户系统。
- 不做 100 张商业级精细插画；SVG 与原型用于说明风格视觉语法。
- 不搬运或重新分发第三方图片、词条文本、提示词或数据集。
- 不处理视频剪辑、字幕重制或音频内容。

## 总体验收

- 交付物数量：研究文档 100、HTML 原型 100、`preview.png` 100、SVG 100、画廊 1、总览 1。
- 命名与索引：文件路径 `NNN-slug` 与 `docs/research/00-overview.md` 完全一致。
- 规格符合：`10-style-doc-spec.md`、`20-prototype-spec.md`、`30-gallery-spec.md` 的强制项全部通过。
- 离线与合规：画廊无网络请求；仓库不跟踪 `references/art-styles/`；HTML/SVG 无外链、无位图、无第三方素材。
- 验证方式与子代理样本上限见 `test.md`。

## 文档地图

| 想知道 | 看 |
| :--- | :--- |
| 100 种风格清单与分类 | `docs/research/00-overview.md` |
| 需求分类、调研方法与外部参考 | `docs/research/10-research-method.md`、`docs/research/20-reference-projects.md` |
| 研究文档模板 | `docs/design/10-style-doc-spec.md` |
| 原型、SVG 与画廊规范 | `docs/design/20-prototype-spec.md`、`docs/design/30-gallery-spec.md` |
| 技术架构、构建与验证 | `docs/design/architecture.md`、`docs/design/build.md`、`docs/design/test.md` |
| 当前任务卡 | `docs/design/tasks.md` |
