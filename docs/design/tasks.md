# 任务卡片清单

> 仅主会话可修改本文件。编号 T01–T11 为当前批次；每张卡完成并验证后立即删除该卡并修复其他卡的依赖引用。编号不复用。

**批次依赖**：T01–T10 互不依赖（改动范围无交集），按顺序执行以避免 worktree 合并冲突；T11 依赖 T01–T10 全部完成。并发上限 8；每卡前置步骤 0 `scripts/validate.py` 必须先完成。

## 任务卡

### T01 风格 001–010 研究文档、低保真原型与 SVG 示例

- **目标**：完成 001–010 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{001-german-expressionism,002-baroque-chiaroscuro,003-metaphysical-painting,004-art-nouveau,005-analytical-cubism,006-impressionism,007-neo-impressionism-pointillism,008-fauvism,009-surrealism,010-italian-futurism}.md`；`docs/ui/prototype/lowfi/{001-german-expressionism,002-baroque-chiaroscuro,003-metaphysical-painting,004-art-nouveau,005-analytical-cubism,006-impressionism,007-neo-impressionism-pointillism,008-fauvism,009-surrealism,010-italian-futurism}/`；`docs/ui/prototype/svg/{001-german-expressionism,002-baroque-chiaroscuro,003-metaphysical-painting,004-art-nouveau,005-analytical-cubism,006-impressionism,007-neo-impressionism-pointillism,008-fauvism,009-surrealism,010-italian-futurism}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（前置：步骤 0 `scripts/validate.py` 已完成）
- **验收**：
  1. `python scripts/validate.py --range 001-010` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T02 风格 011–020 研究文档、低保真原型与 SVG 示例

- **目标**：完成 011–020 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{011-chinese-ink-wash-landscape,012-dunhuang-mural-feitian,013-chinese-paper-cutting,014-blue-and-white-porcelain-pattern,015-ukiyo-e-nishiki-e,016-byzantine-mosaic,017-gothic-stained-glass,018-art-deco,019-bauhaus,020-pop-art}.md`；`docs/ui/prototype/lowfi/{011-chinese-ink-wash-landscape,012-dunhuang-mural-feitian,013-chinese-paper-cutting,014-blue-and-white-porcelain-pattern,015-ukiyo-e-nishiki-e,016-byzantine-mosaic,017-gothic-stained-glass,018-art-deco,019-bauhaus,020-pop-art}/`；`docs/ui/prototype/svg/{011-chinese-ink-wash-landscape,012-dunhuang-mural-feitian,013-chinese-paper-cutting,014-blue-and-white-porcelain-pattern,015-ukiyo-e-nishiki-e,016-byzantine-mosaic,017-gothic-stained-glass,018-art-deco,019-bauhaus,020-pop-art}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 011-020` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T03 风格 021–030 研究文档、低保真原型与 SVG 示例

- **目标**：完成 021–030 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{021-black-and-white-woodcut,022-dada-photomontage,023-retrofuturism,024-cyberpunk,025-dreamcore,026-pixel-art,027-cyanotype,028-film-noir,029-glitch-art,030-two-color-stencil-printing}.md`；`docs/ui/prototype/lowfi/{021-black-and-white-woodcut,022-dada-photomontage,023-retrofuturism,024-cyberpunk,025-dreamcore,026-pixel-art,027-cyanotype,028-film-noir,029-glitch-art,030-two-color-stencil-printing}/`；`docs/ui/prototype/svg/{021-black-and-white-woodcut,022-dada-photomontage,023-retrofuturism,024-cyberpunk,025-dreamcore,026-pixel-art,027-cyanotype,028-film-noir,029-glitch-art,030-two-color-stencil-printing}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T02 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 021-030` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T04 风格 031–040 研究文档、低保真原型与 SVG 示例

- **目标**：完成 031–040 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{031-post-impressionism-van-gogh,032-morandi-style-still-life,033-dutch-vanitas,034-romanticism,035-pre-raphaelite-brotherhood,036-french-realism,037-suprematism,038-de-stijl,039-color-field-painting,040-op-art}.md`；`docs/ui/prototype/lowfi/{031-post-impressionism-van-gogh,032-morandi-style-still-life,033-dutch-vanitas,034-romanticism,035-pre-raphaelite-brotherhood,036-french-realism,037-suprematism,038-de-stijl,039-color-field-painting,040-op-art}/`；`docs/ui/prototype/svg/{031-post-impressionism-van-gogh,032-morandi-style-still-life,033-dutch-vanitas,034-romanticism,035-pre-raphaelite-brotherhood,036-french-realism,037-suprematism,038-de-stijl,039-color-field-painting,040-op-art}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T03 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 031-040` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T05 风格 041–050 研究文档、低保真原型与 SVG 示例

- **目标**：完成 041–050 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{041-symbolism,042-gongbi-bird-and-flower,043-rinpa-school,044-persian-miniature,045-arts-and-crafts-movement,046-constructivism,047-international-typographic-style,048-memphis-design,049-ligne-claire,050-american-newspaper-comic-strip}.md`；`docs/ui/prototype/lowfi/{041-symbolism,042-gongbi-bird-and-flower,043-rinpa-school,044-persian-miniature,045-arts-and-crafts-movement,046-constructivism,047-international-typographic-style,048-memphis-design,049-ligne-claire,050-american-newspaper-comic-strip}/`；`docs/ui/prototype/svg/{041-symbolism,042-gongbi-bird-and-flower,043-rinpa-school,044-persian-miniature,045-arts-and-crafts-movement,046-constructivism,047-international-typographic-style,048-memphis-design,049-ligne-claire,050-american-newspaper-comic-strip}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T04 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 041-050` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T06 风格 051–060 研究文档、低保真原型与 SVG 示例

- **目标**：完成 051–060 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{051-natural-history-illustration,052-silhouette-animation,053-steampunk,054-cassette-futurism,055-solarpunk,056-vaporwave,057-y2k-aesthetic,058-claymation,059-pinscreen-animation,060-sand-animation}.md`；`docs/ui/prototype/lowfi/{051-natural-history-illustration,052-silhouette-animation,053-steampunk,054-cassette-futurism,055-solarpunk,056-vaporwave,057-y2k-aesthetic,058-claymation,059-pinscreen-animation,060-sand-animation}/`；`docs/ui/prototype/svg/{051-natural-history-illustration,052-silhouette-animation,053-steampunk,054-cassette-futurism,055-solarpunk,056-vaporwave,057-y2k-aesthetic,058-claymation,059-pinscreen-animation,060-sand-animation}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T05 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 051-060` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T07 风格 061–070 研究文档、低保真原型与 SVG 示例

- **目标**：完成 061–070 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{061-german-expressionism-die-bruecke,062-pictorialism,063-new-vision-photography,064-early-film-hand-coloring,065-rococo,066-false-color-infrared-photography,067-tilt-shift-miniature-faking,068-vhs-aesthetic,069-chinese-oldcore,070-liminal-space}.md`；`docs/ui/prototype/lowfi/{061-german-expressionism-die-bruecke,062-pictorialism,063-new-vision-photography,064-early-film-hand-coloring,065-rococo,066-false-color-infrared-photography,067-tilt-shift-miniature-faking,068-vhs-aesthetic,069-chinese-oldcore,070-liminal-space}/`；`docs/ui/prototype/svg/{061-german-expressionism-die-bruecke,062-pictorialism,063-new-vision-photography,064-early-film-hand-coloring,065-rococo,066-false-color-infrared-photography,067-tilt-shift-miniature-faking,068-vhs-aesthetic,069-chinese-oldcore,070-liminal-space}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T06 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 061-070` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T08 风格 071–080 研究文档、低保真原型与 SVG 示例

- **目标**：完成 071–080 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{071-weirdcore,072-synthwave,073-frutiger-aero,074-kidcore,075-cloisonne,076-cel-animation,077-rubber-hose-animation,078-low-poly,079-voxel-art,080-isometric-game-art}.md`；`docs/ui/prototype/lowfi/{071-weirdcore,072-synthwave,073-frutiger-aero,074-kidcore,075-cloisonne,076-cel-animation,077-rubber-hose-animation,078-low-poly,079-voxel-art,080-isometric-game-art}/`；`docs/ui/prototype/svg/{071-weirdcore,072-synthwave,073-frutiger-aero,074-kidcore,075-cloisonne,076-cel-animation,077-rubber-hose-animation,078-low-poly,079-voxel-art,080-isometric-game-art}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T07 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 071-080` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T09 风格 081–090 研究文档、低保真原型与 SVG 示例

- **目标**：完成 081–090 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{081-ascii-art,082-minimalism,083-psychedelic-poster,084-wood-type-poster,085-acid-graphics,086-moebius-style-scifi-comics,087-classical-ornate-shojo-manga,088-superflat,089-technical-cutaway-illustration,090-dieselpunk}.md`；`docs/ui/prototype/lowfi/{081-ascii-art,082-minimalism,083-psychedelic-poster,084-wood-type-poster,085-acid-graphics,086-moebius-style-scifi-comics,087-classical-ornate-shojo-manga,088-superflat,089-technical-cutaway-illustration,090-dieselpunk}/`；`docs/ui/prototype/svg/{081-ascii-art,082-minimalism,083-psychedelic-poster,084-wood-type-poster,085-acid-graphics,086-moebius-style-scifi-comics,087-classical-ornate-shojo-manga,088-superflat,089-technical-cutaway-illustration,090-dieselpunk}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T08 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 081-090` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T10 风格 091–100 研究文档、低保真原型与 SVG 示例

- **目标**：完成 091–100 共 10 种风格的 12 节深度研究文档、1280×720 低保真 HTML 原型（含 `preview.png`）与独立 SVG 示例，全部通过自动校验与独立验证。
- **改动范围**：`docs/research/styles/{091-biopunk,092-post-apocalyptic-wasteland,093-metabolist-architecture,094-afrofuturism,095-brutalist-architecture,096-streamline-moderne,097-precisionism,098-harlem-renaissance-painting,099-mexican-muralism,100-maki-e}.md`；`docs/ui/prototype/lowfi/{091-biopunk,092-post-apocalyptic-wasteland,093-metabolist-architecture,094-afrofuturism,095-brutalist-architecture,096-streamline-moderne,097-precisionism,098-harlem-renaissance-painting,099-mexican-muralism,100-maki-e}/`；`docs/ui/prototype/svg/{091-biopunk,092-post-apocalyptic-wasteland,093-metabolist-architecture,094-afrofuturism,095-brutalist-architecture,096-streamline-moderne,097-precisionism,098-harlem-renaissance-painting,099-mexican-muralism,100-maki-e}.svg`；不改索引、设计文档、脚本、画廊与 `docs/design/tasks.md`。
- **依赖**：无（改动范围与 T01–T09 无交集；按顺序执行）
- **验收**：
  1. `python scripts/validate.py --range 091-100` 通过：10 篇文档（12 节、1800–3300 汉字、≥5 来源且 ≥2 权威、front matter 一致）、10 个 HTML 自包含、10 张 `preview.png` 为 1280×720 非空、10 个 SVG 合规。
  2. 2 个独立 `reviewer` 各负责 5 个风格（各 ≤25 次工具调用），文档/预览/SVG 全部 PASS；`evidence-auditor` 抽 4 条主张无 contradicted。
  3. 10 张 `preview.png` 标签可读、无空白或裁切；10 张 SVG 纯矢量、无可见文字、风格可辨；均未引用参考原图。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/10-style-doc-spec.md`、`docs/design/20-prototype-spec.md`、`docs/design/test.md`、`docs/research/00-overview.md`

### T11 离线汇总画廊与全局验收

- **目标**：交付 `docs/ui/prototype/index.html` 离线画廊（100 个风格卡片、搜索、分类筛选、原型/SVG/文档跳转），并完成全量自动校验与全局目视抽查。
- **改动范围**：`docs/ui/prototype/index.html`；不改 100 篇文档、原型、SVG、索引与设计文档。
- **依赖**：T01–T10 全部完成并合并到 main。
- **验收**：
  1. `python scripts/validate.py` 全部通过（含画廊 100 条记录、所有相对路径存在、无外链资源）。
  2. 按 `docs/design/30-gallery-spec.md` 5 条验收：100 卡片无断链；3 个关键词与 2 个分类筛选结果正确；375px 与 1280px 无横向溢出；离线 `file://` 无网络请求错误；内链均存在。
  3. 独立 `reviewer` 静态复核画廊（内联数据/筛选逻辑/alt/aria-live/无外链）PASS（≤25 次工具调用）；375px/1280px 溢出、搜索筛选结果与 `file://` 无网络请求由主会话用浏览器实测；主会话完成 100 张 preview 与 100 张 SVG 联系表目视抽查。
- **回滚**：`git revert <sha>`；无数据迁移
- **参考**：`docs/design/30-gallery-spec.md`、`docs/ui/DESIGN.md`、`docs/design/test.md`、`docs/design/20-prototype-spec.md`
