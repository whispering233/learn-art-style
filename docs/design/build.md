# 构建与运行说明

本项目无需构建即可浏览；以下命令只用于维护（生成预览图、校验、更新画廊数据）。

## 环境

- 浏览器：Chrome 已安装于 `C:/Program Files/Google/Chrome/Application/chrome.exe`（headless 模式可用）。
- Python 3.13（`python` 命令）：校验脚本以标准库为主，XML 解析用本机已装 defusedxml、PNG 像素非空检测用 PIL/numpy（均仅校验期使用，不是运行时依赖）。
- Git Bash 用于命令行示例。

## 直接浏览

- 汇总画廊：双击 `docs/ui/prototype/index.html`。
- 任一风格原型：双击 `docs/ui/prototype/lowfi/NNN-slug/index.html`。
- 任一 SVG：双击 `docs/ui/prototype/svg/NNN-slug.svg`。
- 研究文档：用任意 Markdown 阅读器打开 `docs/research/styles/NNN-slug.md`。

所有页面在 `file://` 下离线可用，不发起网络请求。

## 生成 HTML 原型预览图

在某个原型目录内（`index.html` 所在目录）执行：

```bash
CHROME="/c/Program Files/Google/Chrome/Application/chrome.exe"
DIR="$(pwd)"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=1280,720 --virtual-time-budget=1000 \
  --screenshot="$(cygpath -m "$DIR/preview.png")" \
  "file://$(cygpath -m "$DIR/index.html")"
```

- 输出应为 1280×720 PNG；每个 `index.html` 对应同目录 `preview.png`。
- 批量生成可循环进入 `docs/ui/prototype/lowfi/*/` 执行同一命令。

## 校验

```bash
python scripts/validate.py                  # 全量校验（缺少任一交付物即失败）
python scripts/validate.py --range 001-010  # 只校验指定编号区间的产物（增量修改时使用）
python scripts/validate.py --docs-only      # 只校验研究文档
```

校验内容见 `test.md`：文件数量与命名、文档 12 节/字数/来源计数、HTML 自包含与标签、`preview.png` 尺寸与非空、SVG 结构/禁止项/大小、画廊内链与条目数、原图忽略状态。

## 画廊

画廊 `docs/ui/prototype/index.html` 为单文件离线页面，包含 100 条内联数据；新增或修改风格后，按 `30-gallery-spec.md` 同步更新索引、卡片与内联数据，并运行全量校验。

## 参考原图与读图

参考原图位于本地 `references/art-styles/NNN.webp`（由 `.gitignore` 忽略，不提交）。从原始素材复制时：

```bash
# 示例：将 C:/download/100张原图/N.webp 复制为 references/art-styles/NNN.webp
```

分析时可直接用 `read` 读取本地 `.webp` 图片；若读图失败，读取同风格研究文档第 5 节文字，并用本机 Python/PIL 统计原图主色板/亮度分布（只取色彩与密度统计，不复制构图）。
