---
index: 79
code: "079"
name_zh: 体素
name_en: Voxel art
slug: voxel-art
category: 数字艺术与游戏美术
sources_count: 14
authoritative_sources_count: 7
verified_sources_count: 5
---

# 079 体素 · Voxel art

## 1. 概览与定位

编号 079，中文名「体素」，英文名 Voxel art，又称体素艺术、方块艺术，归入数字艺术与游戏美术。它不是流派或运动，而是以等大立方体为最小单位、在三维网格上堆叠造型的数字媒介风格：形体、场景与光影都被拆成同尺寸方块，轮廓与曲面由阶梯状边界形成。索引提示语「把空间拆成有体积的小方块，轮廓随方块改变。」点出两个核心：体素是有体积的像素，方块堆叠直接决定轮廓的锯齿。本报告将其作为索引线索，并补充其技术前史、工具生态与 AI 生成语境。

## 2. 历史脉络与时代语境

体素概念来自三维成像与体数据表示：医学与科学计算用规则立方网格存储体数据，后来才被当作视觉风格；voxel 由 volume（体积）与 pixel（像素）组合而来。1980–90 年代，游戏用高度图或体素处理地形与载具，如高度图渲染的《Comanche》与 1999 年《Command & Conquer: Tiberian Sun》的体素载具；多边形渲染随后胜出，体素退居边缘。有资料指出，《Outcast》（1999）常被称为体素先驱，但它只把地面当作高度表面，并未真正建模三维体素；《Minecraft》的方块世界在技术上也常被指出并非严格体素。[6][7][9]

2009 年 Markus Persson 发布《Minecraft》首个公开版本，仅 32 种方块；2011 年正式发售，方块建造由技术手段变成大众审美，该作 2020 年入选 Strong 博物馆的世界电子游戏名人堂。2014 年《Crossy Road》把极简体素带入移动端。[8][10][14]

2015 年后进入工具与多元阶段：MagicaVoxel 以免费、轻量与路径追踪成为独立创作者常用工具，The Sandbox 的 VoxEdit 把体素资产带入用户创作平台；2020 年前后《Cloudpunk》《Teardown》把体素用于赛博城市与可破坏物理；2021 年起神经渲染与生成模型把方块世界当作可学习对象。[2][3][4][11][13]

## 3. 关键人物、团体与代表作品

**核心创作者与团队**

- Markus Persson（Notch）与 Mojang（斯德哥尔摩）：《Minecraft》（2009 年首次公开、2011 年发售），方块沙盒的代表作，2020 年世界电子游戏名人堂入选作。[8][14]【未核实】
- Metin Seven 与 Ben Weatherall（体素插画与移动游戏）：Seven 自述 2000 年代中期以体素做等距插画与公路游戏原型，2014 年《Crossy Road》采用 Weatherall 的体素车与道具，极简体素风由此普及。[10]【未核实】
- ephtracy（独立开发者）：MagicaVoxel，免费 GPU 体素编辑器与路径追踪渲染器，日志自 2015 年延续至 2025 年的 0.99.7.2，含世界编辑器、调色板与动画。[11]【未核实】
- Sir Carma（巴黎体素艺术家）：以体素制作微型立体模型，访谈中把体素工具形容为电脑里的无限乐高。[12]【未核实】
- Tuxedo Labs（瑞典）：《Teardown》（2020 年抢先体验），官方商店页以完全可破坏的体素环境为卖点，体素同时是美术与物理单位。[4]
- ION LANDS（柏林）：《Cloudpunk》（2020），设定在垂直赛博都市 Nivalis 的探索游戏；体素城市出自开发者自述，未见一手说明。[5]【未核实】

**外围平台与研究**

- The Sandbox：以 VoxEdit 提供体素建模与动画工具，让用户制作可在平台交易的体素资产。[13]【未核实】
- AI 研究团队：GANcraft（2021）以方块世界为神经渲染对象；DreamCraft（2024）从文本生成功能性方块建筑；Voxify3D（2025）把网格模型转为 2–8 色的体素艺术。[1][2][3]

## 4. 视觉语法拆解

- **构图与空间**：多用等距或正面略俯视的平行投影，物体像摆在基座上；远近尺度差被压缩，空间读成微缩模型台。
- **色彩与调性**：调色板受严格限制，研究中体素转译常用 2–8 色；同一色相不同明度靠整块方块切换，形成硬边色阶。[1]
- **线条与形状**：没有真正曲线，斜边和圆弧由逐层错位的方块拼成阶梯；小分辨率下锯齿更明显，成为风格签名。
- **光影与明暗**：每个方块的顶面、受光面、背光面各用一档明度，拐角处环境遮蔽加深；常以暖色灯点对撞冷色环境光。
- **材质、笔触与纹理**：表面是无笔触的平色方块，纹理只能是方块级换色、棋盘抖动或小型浮雕凸起。
- **细节密度**：以最少方块数换取最高辨识度，密集花纹区与空白墙面互为节奏。
- **母题与符号**：微缩建筑与地形、角色小雕像、机械载具；统一单元尺度带来玩具感。

## 5. 视觉示例细读

随包交付的 SVG 示例是等距视角的体素山巅天文台：深蓝夜空左上有像素化圆月与星点，山体由同一网格的等大方块层层堆起，山顶覆盖雪块，其上为青绿穹顶观测厅、外伸望远镜与下行阶梯，山坡点缀方块松树，底部铺开蓝色云海。

**符合风格特征**
1. 统一方块网格：山岩、雪顶、观测厅墙体、穹顶、窗灯、台阶与松树都由等大立方体拼成，圆弧与斜边以逐层错位的方块形成阶梯轮廓。
2. 按面分色：每个方块的顶面、左侧面、右侧面各用固定明度，如山岩顶面中灰蓝、左侧更深、右侧最暗，雪块顶白、侧灰，拐角压深，没有渐变与描边。
3. 暖冷对照：观测厅与门灯的暖橙窗光、望远镜镜头的奶黄高光点亮深蓝山夜，冷蓝云海与星空作底，统一网格尺度带来玩具模型感。

**偏离与简化**：夜空采用连续渐变，窗灯与镜头外有柔和径向光晕；月亮用更小的七像素方块、云海用大块横向色带，与山体方块尺度不统一。

**不应作为必要特征的装饰**：天文台题材、穹顶望远镜、松树、像素月亮、云海与暖色光晕都属场景选择；核心是统一立方网格与按面分色，换成别的建筑同样成立。

**与索引提示语的对应**：提示语「把空间拆成有体积的小方块，轮廓随方块改变」——山巅天文台由等大方块堆成，山脊、穹顶与台阶轮廓随方块错位呈阶梯状，体积感来自各面明度。

## 6. 技法、媒介与制作流程

**媒介与工具**

媒介包括体素模型与体素渲染（路径追踪、光线步进）、由网格离散得到的体素化模型，以及游戏内的方块引擎。常用工具：MagicaVoxel 建模并路径追踪渲染，VoxEdit 制作平台体素资产，通用三维软件与游戏引擎负责动画、物理与关卡。[4][11][13]

**制作流程**

1. 定网格分辨率，先决定一个方块代表多少细节；
2. 搭体块与剪影，保证低分辨率下仍可辨认；
3. 用有限调色板给每个面分配明度；
4. 加方块级细节（花纹、凹凸、植被），删去读不出的方块；
5. 布一至两个主光加环境光，渲染或导出为游戏资产。

**关键限制**

关键限制是几何抽象、语义保持与离散配色互相冲突，过度简化会丢语义；提高分辨率会让方块数量立方增长，曲线与细线要用更多方块，常被简化为台阶与整块色。相关研究以 2–8 色、20–50 倍分辨率区间做实验，并报告了 77.90% 的用户偏好。[1]

## 7. 变体、分支与相邻风格

**变体**：极简体素（大方块、少色）、精细微缩体素（小方块加路径追踪材质）、体素角色头像、体素破坏模拟、方块沙盒，以及受像素艺术监督的体素转译（2–8 色）。[1][4]

**脉络**：上游是像素艺术与体素化三维重建；同时期相邻的是低多边形、等距游戏美术与积木玩具美学；下游包括体素动画、AI 生成方块世界与体素资产平台。[1][2][13]

| 易混风格 | 共同点 | 关键差异 | 判断要点 |
| :--- | :--- | :--- | :--- |
| 像素画 | 网格化、色数有限 | 二维平面，无体积与真实遮挡 | 能否看到多面明暗与前后遮挡 |
| 低多边形 | 低分辨率几何、硬边 | 靠三角面塑形，没有统一立方网格 | 面是三角形还是正交方块 |
| 等距游戏美术 | 平行投影、微缩感 | 可用手绘精灵，不必是方块 | 表面是否有体素接缝 |
| 积木玩具摄影 | 方块堆叠、玩具感 | 是真实积木，有注塑孔与实物光照 | 材质是否真实、有无数字网格 |

## 8. 跨文化比较与影响

**结构比较**：以格为单位造像的传统可对照中国的十字挑花、拼豆串珠一类工艺，它们同样由等距色格决定轮廓；拼插积木提供模块化世界的玩法隐喻；日本箱庭与微缩场景审美解释了体素场景为何常被做成可俯视的小世界。这些是结构类比而非风格渊源，属研究者解释框架。

**影响**：游戏里体素成为玩法单位（可破坏环境、方块建造）；插画与动画里，独立作者用等距体素做海报、吉祥物与循环动画；平面与空间设计出现体素化三维字体与装置，但缺少可核实案例；影视与广告中的方块化角色与玩具、游戏视觉互相借势，属推论；AI 生成领域已把方块世界作为生成与风格化对象。[1][4][10]

## 9. 常见误区与识别要点

**常见误区**

- 误区一：把像素画挤出厚度就当成体素。错在体素是占据三维网格的体积单元，有真实遮挡、多面受光与空间摆放。
- 误区二：把带方块纹理或马赛克滤镜的图当作体素风格。错在体素要求全图共享同一网格尺度，各面明暗按同一尺度分配。
- 误区三：认为体素等于低精度、做不了细腻画面。错在分辨率可选，配合路径追踪可表现玻璃、金属与次表面散射等材质。[11]

**识别要点**

- 看轮廓是否由同尺寸方块逐级错位形成曲线；
- 看不同物体是否共享同一网格尺度与朝向；
- 看每个方块的各个面是否只用固定色档而非平滑渐变；
- 看细节是否以整块换色或凸起实现；
- 看空间是否有可信遮挡与投影关系。

## 10. 学习与创作要点

**观察方法**：先估最小方块与画面宽度之比，再数主色档数，接着看各面的明度分配与主光方向；临摹按轮廓、体块、色档三步走。

**练习**：一，在 32 格立方内做一个 4 色小道具，训练剪影；二，同一物体用低、高两档分辨率各做一版，记录先被迫删掉的细节；三，只用一束暖光加冷色环境光给方块面分档；四，把简单网格模型降采样为体素，或把体素渲染成 2D 像素图，体会正交投影与调色板约束。[1]

**可复用配方清单**

- 单元：全图统一一种方块尺寸，曲面用逐级台阶，不做斜切块；
- 调色：主色不超过 8 档，每种材质备亮、中、暗三档加一档高光；
- 构图：等距或一点俯视，主体置于基座或台阶，留出水或纯色空地；
- 光影：暖色主光加冷色环境光，接触处加深；
- 细节：花朵、文字、纹样都简化为可读的方块模板；
- 加分：在方块表面加一两层浮雕凸起（砖缝、花藤、灯罩格栅）。

## 11. AI 绘图提示词分层

| 层级 | 中文描述 | English keywords |
| :--- | :--- | :--- |
| 主体与母题 | 等大立方体搭成的山巅天文台：雪顶、青绿穹顶观测厅、外伸望远镜、下行阶梯、方块松树与云海 | equal-sized cubes, mountaintop observatory, snow-capped peak, teal dome, telescope, descending stairs, blocky pine trees, sea of clouds |
| 构图与空间 | 等距平行投影，天文台居雪顶中央，阶梯向右下延伸，底部铺开云海 | isometric projection, observatory centered on snowy summit, stairs descending to the right, sea of clouds below, model-stage layout |
| 媒介、笔触与材质 | 体素网格堆叠，面为无笔触平色块，边缘呈阶梯状，可加方块级浮雕与路径追踪光照 | voxel grid, flat per-face colors, stair-stepped edges, voxel relief, path-traced lighting |
| 色彩与光影 | 有限调色板，每面一档明度；暖橙窗灯与镜头高光对深蓝夜空、冷蓝云海，方块拐角加深 | limited palette, per-face shading, warm orange window glow and lens highlight vs deep blue night and cold blue clouds, corner ambient occlusion |
| 氛围与情绪 | 安静、清冷、玩具感的夜间山巅，温暖窗光与冷冽夜色并存 | quiet, crisp, toy-like, dreamy, warm windows against cold night |
| 负向词与避开项 | 平滑曲面、连续渐变、非统一方块网格、写实照片质感、运动模糊、水印与乱码文字 | smooth curves, continuous gradients, uneven voxel sizes, photorealistic grain, motion blur, watermark, garbled text |

**简洁正向提示词**

中文：等距视角的体素山巅天文台，等大方块堆出雪顶、青绿穹顶观测厅、望远镜与阶梯，暖橙窗灯点亮深蓝夜空，底部是冷蓝云海。

English: Isometric voxel diorama of a mountaintop observatory, equal-sized cubes building a snowy summit, a teal dome, a telescope and stairs, warm orange windows glowing against a deep blue night sky above a cold blue sea of clouds.

**详细正向提示词**

English: Voxel art of a mountaintop observatory in isometric projection, everything built from equal-sized cubes on one strict grid. A snow-capped peak of stepped blocks rises above a sea of blocky blue clouds; on its summit stands a small observatory with a teal dome, an extended telescope tube with a warm lens, glowing orange windows and a door, with blocky stairs descending the slope. Blocky pine trees cling to the mountain, a pixelated round moon and scattered stars hang in the deep navy sky. Limited palette of about eight hues, warm orange lamplight against cold blue night, per-face shading with the top face brightest, darker ambient occlusion at block corners, flat untextured cube surfaces, crisp readable silhouette, path-traced voxel render.

**负向提示词**

smooth curves, rounded surfaces, continuous gradients, uneven voxel sizes, non-cubic geometry, photorealistic textures, motion blur, depth of field, watermark, signature, garbled text, smooth moon disc

**依据声明**

以上提示词为模板化整理：依据第 4、5 节归纳的视觉语法（统一方块网格、阶梯轮廓、有限调色板、按面明暗、暖冷对冲）写成，属模板化转写，非对既有图像或原始提示词的逆向转写。

## 12. 参考资料与证据核验

- [1] Yu-Lun Liu 等. Voxify3D: Pixel Art Meets Volumetric Rendering. https://arxiv.org/abs/2512.07834. 访问日期：2026-12-25. 类型：学术. 【已核实】. 支持：体素艺术的定义特征（几何抽象、语义保持、离散配色、调色板约束）与 2–8 色、20–50 倍分辨率实验区间及 77.90% 用户偏好。
- [2] Arun Mallya 等. GANcraft: Unsupervised 3D Neural Rendering of Minecraft Worlds. https://arxiv.org/abs/2104.07659. 访问日期：2026-12-25. 类型：学术. 【已核实】. 支持：方块世界作为语义方块体积与神经渲染、可生成对象。
- [3] Sam Earle 等. DreamCraft: Text-Guided Generation of Functional 3D Environments in Minecraft. https://arxiv.org/abs/2404.15538. 访问日期：2026-12-25. 类型：学术. 【已核实】. 支持：文本生成 Minecraft 功能性地块建筑与量化表示。
- [4] Tuxedo Labs（Steam 商店页）. Teardown on Steam. https://store.steampowered.com/app/1167630/Teardown/. 访问日期：2026-12-25. 类型：一般. 【已核实】. 支持：Teardown 官方描述「Fully destructible voxel environments」，体素即可破坏环境与玩法单位。
- [5] ION LANDS（Steam 商店页）. Cloudpunk on Steam. https://store.steampowered.com/app/746850/Cloudpunk/. 访问日期：2026-12-25. 类型：一般. 【已核实】. 支持：Cloudpunk 为设定在 Nivalis 的赛博都市探索游戏（体素美术来自开发者自述，另行标注未核实）。
- [6] Wikipedia. Voxel. https://en.wikipedia.org/wiki/Voxel. 访问日期：2026-12-25. 类型：百科. 【未核实】. 支持：体素与像素的对应关系，以及《Outcast》被称为体素先驱但并非真正三维体素的辨析。
- [7] 百度百科. 体素艺术. https://baike.baidu.com/item/%E4%BD%93%E7%B4%A0%E8%89%BA%E6%9C%AF/69510930. 访问日期：2026-12-25. 类型：百科. 【未核实】. 支持：中文语境下体素艺术为像素艺术三维版本的定义、《Comanche》高度图与《Minecraft》带动复兴。
- [8] The Strong National Museum of Play. 2020 at The Strong National Museum of Play. https://www.museumofplay.org/app/uploads/2021/08/Strong-End-of-Year-2020.pdf. 访问日期：2026-12-25. 类型：博物馆. 【未核实】. 支持：《Minecraft》于 2020 年入选世界电子游戏名人堂、博物馆的 Minecraft 相关合作。
- [9] Zach Soares. Voxelart Styles in Video Games. https://www.gamedeveloper.com/art/voxelart-styles-in-video-games. 访问日期：2026-12-25. 类型：一般. 【未核实】. 支持：体素渲染与多边形的竞争史、早期体素游戏举例及《Minecraft》后的回归。
- [10] Metin Seven. A history of creating voxel artwork. https://www.archive.org/download/a-history-of-making-voxel-artwork-by-metin-seven/A%20history%20of%20making%20voxel%20artwork%20-%20by%20Metin%20Seven.pdf. 访问日期：2026-12-25. 类型：一般. 【未核实】. 支持：体素插画师 Metin Seven 的创作历程、早年缺少专用编辑器，以及 2014 年《Crossy Road》的体素美术与 Ben Weatherall 的参与。
- [11] ephtracy. MagicaVoxel. https://ephtracy.github.io/. 访问日期：2026-12-25. 类型：一般. 【未核实】. 支持：MagicaVoxel 为免费轻量 GPU 体素编辑器与交互式路径追踪渲染器，版本日志含 2015 至 2025 年条目。
- [12] 80.lv. Great Voxel Art by Sir Carma. https://80.lv/articles/sir-carma-magica-voxel-was-like-having-infinite-legos-in-my-computer. 访问日期：2026-12-25. 类型：一般. 【未核实】. 支持：巴黎体素艺术家 Sir Carma 的微型立体模型实践与工具观感。
- [13] Zenodo（预印本仓储）. Blockchain for the Metaverse: A Review. https://zenodo.org/records/8386714. 访问日期：2026-12-25. 类型：学术. 【未核实】. 支持：The Sandbox 以 VoxEdit 提供体素资产创作与交易。
- [14] BBC Newsround. Minecraft: Mojang celebrates 15th anniversary of game. https://www.bbc.co.uk/newsround/48103684. 访问日期：2026-12-25. 类型：一般. 【未核实】. 支持：《Minecraft》2009 年 5 月首次公开、创作者 Markus Persson 与早期 32 种方块。

### 矛盾与缺口

- 术语侧重点不同：中文资料把体素艺术表述为像素艺术的三维版本，偏艺术谱系；英文技术资料把 voxel 当作体数据表示与渲染方法，偏工程谱系，两者对起源叙述并不一致。
- 早期作品归属有争议：有来源把 1997–1999 年游戏列为早期体素美术，另一来源则指出《Outcast》并未建模三维体素；本文只保留年代相对明确、且标注未核实的例子。
- 《Minecraft》是否算体素：教学资料称其技术上并非严格体素，大众却视其为体素代表；本文按方块世界与体素化美学处理，并在第 9 节列为误区。
- 未核实项：来源 [6]–[14] 均因 403、超时、域名解析失败或网络限制未能直接读取正文，相关事实仅来自检索片段，均标【未核实】；来源 [5] 的体素美术说法亦缺一手说明。
- 缺少可靠资料：体素插画的展览与藏馆记录、具体作品年份、市场规模等未找到可核实统计；第 8 节关于平面、影视与广告影响的判断为研究者推论。
