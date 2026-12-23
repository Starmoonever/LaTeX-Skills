---
name: nankai-beamer
description: 使用内置南开经院原版主题和校徽或用户指定的模板制作、修改和编译 LaTeX Beamer 幻灯片，适用于论文汇报、课程展示、答辩和配套讲稿。可由“南开模板做幻灯片”或未指定主题的 Beamer 制作请求触发。普通 PDF、指定其他主题或要求原生 PPTX 时优先使用对应流程。
---

# 南开大学 Beamer 幻灯片

**用户当前明确要求优先。** 以下格式、字体、比例、工具、目录、交付方式和检查流程都只是未指定时的默认值。保留已有项目的必要约定。用户提出例外时直接调整本次项目，不把例外写回通用配置。工具选项不能表达时，编辑模板或使用用户指定的流程。

## 运行准备

- 读取源材料与目标目录指令。现有项目就地修订。新任务在用户指定的位置建立独立子目录，不依赖任何旧项目。模板中的例文、标题和元数据均应替换。
- 默认编译需要一套带 XeLaTeX 的 MiKTeX、TeX Live 或 MacTeX，配备 ctex、fontspec、unicode-math、TeX Gyre Pagella 与 Pagella Math、中文字体。脚本用 Python 3.10+ 标准库，自动验版用 Poppler，编辑器可选 VS Code 与 LaTeX Workshop。详见 [安装清单及排错](references/installation.md)。缺少依赖时说明用途、来源和范围，按用户安装授权处理。
- 下方命令从本 SKILL.md 所在目录运行，路径为示例，实际传入目标绝对路径。先运行 `python scripts/check_environment.py`。可通过 [defaults.json](defaults.json)、`--config` 指定的 JSON、命令行及项目源码逐层调整。

## 建立展示项目

另需 beamer、ctexbeamer、pgf 和 booktabs。默认使用 4:3，在入口显式写 `aspectratio=43`。初始化示例

```text
python scripts/init_project.py "目标目录"
```

已有本工具创建的讲义项目时添加 `--add`。默认从本技能的 [assets/nankai](assets/nankai) 复制原版主题和校徽，标题页展示校徽。单独安装本技能即可使用，无需额外指定资源目录。若内置文件缺失，先检查安装是否完整。按 [主题选择与展示设计](references/presentation.md) 设置页面、内容和字体。默认保留南开紫、楷体、标题、顶部导航与双层页脚，拉丁字母与数学用 Pagella，末页居中大号“谢谢”。用户指定其他比例、颜色、结尾或模板时同时调整源码和验版目标。

先确定听众、时长、核心问题和证据。按内容分配页面，长证明、转场和讲解提示放进按需制作的独立讲稿。可配合 `$latex-pdf`，也可在同目录写独立的 script.tex 并登记到 project.json，无需其他 Skill 才能制作幻灯片。

## 编译与验版

按 [项目工作流](references/workflow.md) 在任务目录编译，默认 `python build.py --entry all --render`。手动检查日志与每页图片，核对交叉引用、缺字、页脚、字号和内容。修正后重新编译。需要完整成品时，验版后运行 `python build.py --entry all --existing --export`，核对 output 与历史版本，更新 README，给出 PDF 和可编辑源文件链接。只要源稿、只验版或用户不允许导出时按要求执行。区分实际完成的检查、未测试的编辑器操作和平台限制。

逐页核对比例、导航圆点、短标题、页码、图表字号、公式和叠层。讲稿页码与幻灯片帧号分别处理。
