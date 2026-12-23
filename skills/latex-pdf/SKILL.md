---
name: latex-pdf
description: 用 LaTeX 撰写、排版、编译和修订可编辑的中英文 PDF 文档，包括论文、报告、课程讲义、数学证明、作业、笔记及独立演讲稿。适用于 .tex 项目和从材料生成 PDF 的需求。单纯阅读、合并 PDF 或制作 Beamer 时无需启用。
---

# LaTeX 文档撰写与排版

**用户当前明确要求优先。** 以下格式、字体、比例、工具、目录、交付方式和检查流程都只是未指定时的默认值。保留已有项目的必要约定。用户提出例外时直接调整本次项目，不把例外写回通用配置。工具选项不能表达时，编辑模板或使用用户指定的流程。

## 运行准备

- 读取源材料与目标目录指令。现有项目就地修订。新任务在用户指定的位置建立独立子目录，不依赖任何旧项目。模板中的例文、标题和元数据均应替换。
- 默认编译需要一套带 XeLaTeX 的 MiKTeX、TeX Live 或 MacTeX，配备 ctex、fontspec、unicode-math、TeX Gyre Pagella 与 Pagella Math、中文字体。脚本用 Python 3.10+ 标准库，自动验版用 Poppler，编辑器可选 VS Code 与 LaTeX Workshop。详见 [安装清单及排错](references/installation.md)。缺少依赖时说明用途、来源和范围，按用户安装授权处理。
- 下方命令从本 SKILL.md 所在目录运行，路径为示例，实际传入目标绝对路径。先运行 `python scripts/check_environment.py`。可通过 [defaults.json](defaults.json)、`--config` 指定的 JSON、命令行及项目源码逐层调整。

## 按内容选入口

```text
python scripts/init_project.py "目标目录" --kind article --entry paper
python scripts/init_project.py "目标目录" --add --kind handout --entry script
```

第二行仅在需要第二份材料时运行。四种起点为 `article`、`handout`、`homework`、`notes`，可直接修改 [模板](assets/templates)。默认 ctexart、A4、12pt、25mm 页边距、宋体正文、黑体标题，强调可用楷体。调纸张与页边距可在配置中写 `{"paper":"a5paper","margin":"18mm","size":"11pt"}`。

先确定读者、篇幅和现有证据。按 [写作与数学排版](references/writing.md) 组织文稿。若要同时制作南开幻灯片，已安装时可配合 `$nankai-beamer`，共用项目但独立编译。不依赖其他技能即可单独交付文档。

## 编译与验版

按 [项目工作流](references/workflow.md) 在任务目录编译，默认 `python build.py --entry all --render`。手动检查日志与每页图片，核对交叉引用、缺字、页脚、字号和内容。修正后重新编译。需要完整成品时，验版后运行 `python build.py --entry all --existing --export`，核对 output 与历史版本，更新 README，给出 PDF 和可编辑源文件链接。只要源稿、只验版或用户不允许导出时按要求执行。区分实际完成的检查、未测试的编辑器操作和平台限制。
