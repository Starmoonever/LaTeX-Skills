# 编辑与交付

在本目录运行 `python build.py --entry all --render`，逐页查看 build 下的 review 图片和日志，再运行 `python build.py --entry all --existing --export` 导出刚核对的版本。可将 all 改为入口名。Windows 也可用 `.\build.ps1 -Entry all -Render` 和 `.\build.ps1 -Entry all -UseExistingPdf -Export`。导出前确认源文件没有新修改。旧成品按时间归档到 .history。自定文件名后同步更新 project.json 和下表。

需要 XeLaTeX、ctex、Pagella 和中文字体。脚本用 Python 3.10+，渲染用 Poppler。换 TeX 发行版时同步调整 .vscode/settings.json 中的命令及 MiKTeX 专用安装开关。直接运行编译器也可生成预览。切换电脑或清理 build 后先运行一次脚本。

以本文件夹为 VS Code 工作区时使用 LaTeX Workshop 的 XeLaTeX (build) 配方，默认保存编译两遍，仅更新 build。打开上层目录时检查实际用户或工作区设置。使用预览 PDF 及同目录 SyncTeX，Windows 下 Ctrl+Alt+V 打开，Ctrl+Alt+J 正向跳转，Ctrl+单击反向跳转。界面操作需在本机验证。

## 入口与交付
