# 主题与汇报设计

## 选择模板

1. 默认使用技能随附的 [南开经院主题](../assets/nankai/NankaiBeamer.sty) 和 [校徽](../assets/nankai/pic/Nankai_Logo.pdf)。新项目会得到 `NankaiBeamer.sty` 和 `pic/Nankai_Logo.pdf`，可以独立编译。若直接手工建项目，保留这两个文件的相对位置。
2. 用户指定其他主题时，可用 `--theme-dir "模板目录"` 或环境变量 `NANKAI_THEME_DIR`。命令行目录优先。自定义目录中放 NankaiBeamer.sty 和可选的 pic/Nankai_Logo.pdf。不要将自定义主题与内置校徽自动混用。
3. 若用户明确希望使用[无校徽的备选主题](../assets/portable.sty)，可加 `--portable`。如只想隐藏校徽又保留原主题，删除项目入口中 `\showtitle` 的校徽插图即可。

默认 4:3，主题色 RGB(126,12,110)。Windows 使用楷体，检测到华文行楷时将它用于结束页，否则沿用楷体。`professionalfonts` 配合 Pagella。按需修改项目副本中的 `\setbeamercolor`、`\setbeamerfont`、`\title[短标题]{完整标题}`、`\author`、`\institute` 和 `\date`。不推断演讲人的学校或身份。

若用户给出其他比例，初始化用 `--aspect` 传相应 Beamer 编码。已有项目改 `aspectratio` 并把 project.json 的 ratio 同步为宽除以高。自定义尺寸可直接用 geometry 设置并复核 PDF MediaBox，脚本未覆盖的形式按用户要求实现。原模板在章节开始处自动加目录，入口默认关闭此钩子以便手动安排。要恢复时删去对应的空 `\AtBeginSection[]{}` 和 `\AtBeginSubsection[]{}`，避免重复目录。

## 面向听众

- 先写能回答的研究问题，再选最能支撑结论的图、表或等式。短汇报可以从现象直接进入机制，不为凑页数强设目录。长报告可按研究问题、识别、结果、解释和局限安排。
- 每页突出一步推理。表格过宽先提取核心列或改成系数图。标注置信区间、单位、样本、必要的短引文。复杂公式拆页，避免整页缩小。区分相关、预测与因果，不能从图形直接断言机制。
- 图注和脚注保留对理解有用的参数与引文。长来源记录放 sources.md，默认不加单独的来源页。展示页省略作者备课提醒、播放指令和内部文件名。结束页、致谢、附录均可按用户要求调整。
- 讲稿可按帧标题组织，说明上一页留下的问题、读图顺序、重要数值、过渡和备答。用时长反推信息密度，核对每页与讲稿中的指标、方向和单位。
