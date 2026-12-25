# 构建与运行说明

本项目无需构建即可浏览；以下命令只用于维护（生成预览图、校验、生成画廊数据）。

## 环境

- 浏览器：Chrome 已安装于 `C:/Program Files/Google/Chrome/Application/chrome.exe`（headless 模式可用）。
- Python 3.13（`python` 命令）：校验脚本以标准库为主，XML 解析用本机已装 defusedxml、PNG 像素非空检测用 PIL/numpy（均仅校验期使用，不是运行时依赖）。
- Node.js 24（可选；仅运行内置脚本时使用）。
- Git Bash 用于命令行示例。

## 直接浏览

- 汇总画廊：双击 `docs/ui/prototype/index.html`。
- 任一风格原型：双击 `docs/ui/prototype/lowfi/NNN-slug/index.html`。
- 任一 SVG：双击 `docs/ui/prototype/svg/NNN-slug.svg`。
- 研究文档：用任意 Markdown 阅读器打开 `docs/research/styles/NNN-slug.md`。

所有页面在 `file://` 下离线可用，不发起网络请求。

## 生成 HTML 原型预览图

在某个原型目录内（`index.html` 所在目录，worktree 或主工作区均可）执行：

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
python scripts/validate.py                # 全量校验（缺少任一交付物即失败）
python scripts/validate.py --range 001-010  # 任务卡内只校验指定编号区间的产物
```

校验内容见 `test.md`：文件数量与命名、文档 12 节/字数/来源计数、HTML 自包含与标签、`preview.png` 尺寸与非空、SVG 结构/禁止项/大小、画廊内链与条目数、原图忽略状态。

## 画廊

画廊 `docs/ui/prototype/index.html` 为单文件离线页面，数据内联；当 100 个风格全部完成后由主会话按 `30-gallery-spec.md` 生成/更新并校验。

## 参考原图（本地，不提交）

将 `C:/download/100张原图/N.webp` 复制为 `references/art-styles/NNN.webp`（零填充编号），由 `.gitignore` 忽略；不要提交。

## 临时 worktree 与读图

任务卡执行使用临时 worktree/branch（位于系统临时目录，不放进仓库内）；合并后 `git worktree remove` 并删除分支。参考原图从主工作区 `C:/projects/learn-art-style/references/art-styles/NNN.webp` 读取绝对路径（worktree 内无此目录）。

- worker / researcher 可先用 `read` 直接读取该 `.webp` 图片（工具支持图片附件）；若读图失败，降级为读取同风格研究文档第 5 节文字，并用本机 Python/PIL 统计原图主色板/亮度分布（只取色彩与密度统计，不复制构图）。
