# 安装与诊断

只需安装一种包含 XeLaTeX 的 TeX 发行版。先确认本机是否已有可用环境。下列工具按默认流程列出，换编译器、字体或验版方案时按实际需求调整。

| 用途 | 安装内容 | 何时需要 |
|---|---|---|
| 编译 | Windows 可选 [MiKTeX](https://miktex.org/download) 或 TeX Live，Linux 可选 TeX Live，macOS 可选 MacTeX。见 [LaTeX 官方下载页](https://www.latex-project.org/get/) | 默认编译必需，确认 `xelatex` 在 PATH 中 |
| 中文和数学 | `ctex`、`xeCJK`、`fontspec`、`unicode-math`、`amsmath`、`hyperref`、`booktabs`、`graphicx` | 模板的直接依赖，由发行版管理及解析传递依赖 |
| 文档 | `geometry`、`ctexart.cls` | 普通 PDF |
| 展示与绘图 | `beamer`、`ctexbeamer.cls`、`pgf`（含 TikZ） | 幻灯片或使用 TikZ 的文档 |
| 拉丁及数学字形 | [tex-gyre](https://ctan.org/pkg/tex-gyre) 与 [tex-gyre-math](https://ctan.org/pkg/tex-gyre-math) | Pagella 的 regular、bold、italic、bolditalic 及 math OTF |
| 中文字体 | Windows 预设使用宋体、黑体、楷体、仿宋，行楷用于可选结束页。其他平台默认采用 [Fandol](https://ctan.org/pkg/fandol) | 两套预设择一，也可改用本机已有字体。Windows 已具备上述常用字体时无需另装 Fandol |
| 脚本 | [Python 3.10+](https://www.python.org/downloads/)，只使用标准库 | 初始化、自动编译、归档。直接用 XeLaTeX 不要求 Python |
| 验版 | [Poppler](https://poppler.freedesktop.org/) 的 `pdfinfo`、`pdffonts`、`pdftoppm` | 前两者检查尺寸和嵌入，第三个渲染 PNG。缺少时可用其他 PDF 工具并说明检查范围 |
| 编辑 | [VS Code](https://code.visualstudio.com/) 和 [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop) | 可选，保存编译及 SyncTeX 双向跳转 |
| 其他 | BibTeX 或 Biber、索引程序、特定模板宏包 | 由项目实际引用或索引流程决定 |

## 首次准备

1. 按发行版官方安装向导安装，重新打开终端。MiKTeX 用 Console 的 Packages 搜索包，TeX Live 用其包管理器；系统软件源安装的 TeX Live 优先用系统包管理器。先检查现有发行版，避免同一 PATH 混用两个发行版。无需单独安装 pdfLaTeX、Ghostscript、latexmk 或完整 Python 科学计算环境来运行这些模板。
2. 在技能目录运行 `python scripts/check_environment.py`。Windows 可用 `Get-Command xelatex,python,pdfinfo,pdffonts,pdftoppm`，其他平台可用 `command -v xelatex` 和 `python3`。若路径不在 PATH，可临时设置 `$env:XELATEX = '编译器完整路径'`。只有版本和命令路径检查通过，不能证明全部宏包已就绪。
3. 在空目录试编译，读取日志的第一个错误。确认需要安装后，先列明名称、用途、官方来源、安装范围和目标位置，按用户给出的授权操作。未授权时不自动下载安装，不修改全局设置。MiKTeX 编译加 `--disable-installer`，TeX Live 不传该专用参数。

## 排错

- “fresh TeX installation”伴随拒绝访问时，先检查运行账户与 MiKTeX 配置目录权限。切勿据此直接重装。
- 在 MiKTeX 上，查询不存在的文件也可能弹出安装窗口。不要用 `kpsewhich` 批量探测候选字体。若弹窗显示 `othello / OT.mf`，先取消，检查日志中的真实字体名、OpenType 参数和字体加载顺序。模板本身不依赖 othello。
- 公式里出现中文缺字时，检查是否把汉字放进 `\mathrm`。文本下标可用 `Y_{\text{处理组}}`。替换字体后检查粗体、斜体、数学符号和 PDF 字体表。
- 跨平台重新生成模板时可用 `--fontset fandol`，也可编辑导言区指定本机字体。若指定字体缺失，说明可选方案，避免静默更换。
