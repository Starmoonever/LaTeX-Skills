# 项目、编译和交付

这些步骤是可改的默认值。用户指定目录、模板、编辑器、生成物、验版范围或编译方式时据此调整。脚本无法表达的要求可直接编辑项目或采用其他流程，不要求用户迁就脚本。

## 新建与修订

以当前授权工作目录为基准，默认建 `YYYY-MM-DD_任务名`。先看局部指令、原文、模板和既有配置。修订沿用原文件夹，保留已有姓名、定制样式、文献工具、按键及无关设置，不批量迁移历史任务。只修改已有文档时不用初始化器。

用技能目录的 `scripts/init_project.py` 指向目标路径。`--config 用户.json` 读取部分覆盖项，命令行优先于该文件，文件优先于 `defaults.json`。`size` 如 `11pt`，`fontset` 如 `windows`、`fandol`，`passes` 默认 2。`entry` 和 `output` 可指定入口名及带扩展名的交付文件名。保持配置与 TeX 文件来源可信。

同一项目第二个入口用 `--add --entry script`。只对本工具已建项目使用，保留已有配置，共享 fonts.tex，拒绝同名入口和冲突主题。每个入口独立使用 `build/入口名/`。变更已有项目时编辑 `project.json` 的 entries、主文件和 README，必要时调整 recipe。更改默认配置只影响新项目。

章节按需拆入 sections，顶部写 `% !TeX root = ../paper.tex`，替换成对应入口。公共内容用 `\input`。资源使用项目相对路径。数据和引文记录来源、日期、范围、单位和具体使用位置，研究任务可用 sources.md。模板不提供作者个人身份。

## 编译

在项目目录运行以下命令。Windows 也可用 `.\build.ps1 -Entry all -Render`。PowerShell 禁止执行脚本时直接运行 Python，不调整全局执行策略。

```text
python build.py --entry all --render
python inspect_pdf.py build/paper/paper.pdf --render
python build.py --entry all --existing --export
```

第二行适用于单独检查 paper，替换为实际文件。脚本默认两遍，遇到交叉引用变更可额外编译两遍。预览与 .synctex.gz、日志、辅助文件同目录。手工运行先创建输出目录，MiKTeX 示例为

```text
xelatex --disable-installer -synctex=1 -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build/paper paper.tex
```

如使用文献工具，在第一次 XeLaTeX 后按项目配置运行 BibTeX 或 Biber，接着再编译至引用稳定。例如 Biber 可用 `biber --input-directory=build/paper --output-directory=build/paper paper`，确认 .bib 仍能解析。内置脚本只提供 XeLaTeX 流程，复杂文献、索引或自定义引擎在项目脚本和编辑器配方中一起调整。

## 编辑器

.vscode/settings.json 仅在项目文件夹作为工作区时直接生效。打开上层文件夹时核对实际工作区或用户级设置。默认 onSave，%DIR%/build/%DOCFILE%，命令传 -output-directory=%OUTDIR%，关闭覆盖配方的编译魔法注释，内置 tab 预览。换发行版时检查安装开关和编译命令。Windows 下 Ctrl+Alt+V 查看，Ctrl+Alt+J 正向跳转，Ctrl+单击反向跳转。检查预览 PDF 和同步文件后，区分文件已生成与真实界面验证。未经要求不改个人全局设置。

## 验版和导出

- 查日志中缺字、未定义文献或引用、字体替代、越界、重跑提示。对照原材料核对公式、样本和作者信息。渲染最新 PDF，按页检查裁切、重叠、空白、孤行、页脚与目录。旧 review 可能有上次多出的图片，按当次页数查看。没有实际检查的项目写明限制。
- 仅预览时不导出。验版后确认源文件未变化，用 `--existing --export` 导出同一份已编译 PDF。脚本核对 PDF 哈希，不核对源文件新旧；源码改动后重新编译验版。`--export` 单独使用会重新编译。若已核实警告可接受，可对对应入口设置 `"accept_warnings": true`，写明原因。
- 成品默认直放 output。内容不同先复制旧稿进 .history 并核对 SHA-256，再替换。更改交付名时手动归档原名文件并验证，保留无关文件。更新 README 的入口、成品和局限，交付 PDF 及可编辑源。
