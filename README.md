# LaTeX-Skills

用 Codex 将课程资料、研究笔记或论文整理成 **可编辑的 LaTeX 文档和南开大学 Beamer 幻灯片**。两个 Skill 都能独立安装，也可以一起生成幻灯片和配套讲稿。

Two independent Codex skills for LaTeX documents and Nankai Beamer presentations.

| Skill | 适合制作 | 示例 |
| --- | --- | --- |
| [`$latex-pdf`](skills/latex-pdf/SKILL.md) | 论文、讲义、笔记、习题和数学证明，默认 A4 | Metropolis–Hastings 算法与后验抽样 · [PDF](examples/latex-pdf/paper.pdf) · [源码](examples/latex-pdf) |
| [`$nankai-beamer`](skills/nankai-beamer/SKILL.md) | 课程展示、论文汇报和答辩，默认 4:3，内置南开经院原版主题和校徽 | 用马尔可夫链估计后验概率 · [PDF](examples/nankai-beamer/slides.pdf) · [源码](examples/nankai-beamer) |

## 安装

1. **准备编译环境。** 安装一套带 XeLaTeX 的 [MiKTeX](https://miktex.org/download)、[TeX Live 或 MacTeX](https://www.latex-project.org/get/)。默认模板使用 `ctex`、中文字体、TeX Gyre Pagella 和 Pagella Math。初始化和构建脚本使用 Python 3.10+ 标准库。自动验版需要 Poppler，VS Code 与 LaTeX Workshop 可选。
2. **安装所需的 Skill。** 将 [`skills/latex-pdf`](skills/latex-pdf) 或 [`skills/nankai-beamer`](skills/nankai-beamer) 整个文件夹复制到 `~/.agents/skills/`。只想在一个项目里使用时，复制到项目的 `.agents/skills/`。保留文件夹里的脚本、模板和资源。
3. **打开新会话。** 在目标工作目录启动 Codex，输入 `$` 查找已安装的技能。

每个 Skill 自带一份安装和排错清单，详见 [PDF 文档环境](skills/latex-pdf/references/installation.md) 或 [Beamer 环境](skills/nankai-beamer/references/installation.md)。

<details>
<summary>可选：用目录链接安装，方便跟随本地仓库更新</summary>

在仓库根目录运行。已复制安装同一技能时，先核对现有目录，避免重复安装。

**Windows PowerShell**（一次链接整个仓库）

```powershell
$base = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $base | Out-Null
$link = Join-Path $base 'LaTeX-Skills'
if (Test-Path -LiteralPath $link) { throw 'Target already exists' }
New-Item -ItemType Junction -Path $link -Target (Get-Location).Path
```

**macOS / Linux**（按需选择对应的链接命令）

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/latex-pdf" "$HOME/.agents/skills/latex-pdf"
ln -s "$PWD/skills/nankai-beamer" "$HOME/.agents/skills/nankai-beamer"
```

</details>

## 使用

在 Codex 对话中直接说明材料、用途和交付要求。

```text
用 $latex-pdf 把本目录的课堂笔记整理成复习讲义，保留例题，补全公式推导。

用 $nankai-beamer 将这篇论文做成 12 分钟的南开模板汇报，重点讲清研究设计。

用 $nankai-beamer 和 $latex-pdf 制作答辩幻灯片和独立讲稿，沿用同一套符号。
```

**本次要求优先于默认设置。** 临时调整可以直接写进请求。长期偏好可以修改 [文档默认值](skills/latex-pdf/defaults.json) 或 [幻灯片默认值](skills/nankai-beamer/defaults.json)，也可以在初始化时传入 `--config "偏好.json"`。已有项目直接修改项目内的源文件和配置。

<details>
<summary>用命令行新建项目、编译和导出</summary>

从仓库根目录运行。下面两组命令可以单独使用。只有 `python3` 命令时，将 `python` 换成 `python3`。

```powershell
python skills/latex-pdf/scripts/check_environment.py
python skills/latex-pdf/scripts/init_project.py "课程讲义" --kind handout --entry handout
```

```powershell
python skills/nankai-beamer/scripts/check_environment.py
python skills/nankai-beamer/scripts/init_project.py "论文汇报"
```

文档类型可选 `article`、`handout`、`homework` 或 `notes`。若要在前面生成的讲义项目中增加幻灯片，可运行 `python skills/nankai-beamer/scripts/init_project.py "课程讲义" --add`。

进入生成的项目目录，编辑主 `.tex` 文件，然后运行

```powershell
python build.py --entry all --render
# 检查 build 中的预览和每页图片后，导出已验版的 PDF
python build.py --entry all --existing --export
```

默认预览位于 `build/<入口名>/`，正式稿位于 `output/`。更换正式稿前，旧版本会归档到 `.history/`。

</details>

<details>
<summary>直接编译仓库里的两个示例</summary>

示例保留了独立编译所需的源文件和素材。下载完整示例目录，在该目录中运行以下 PowerShell 命令。编译幻灯片时，将第一行的 `paper` 改成 `slides`。

```powershell
$entry = 'paper'
New-Item -ItemType Directory -Force -Path "build/$entry" | Out-Null
foreach ($pass in 1..2) {
    xelatex --disable-installer -synctex=1 -interaction=nonstopmode -halt-on-error -file-line-error "-output-directory=build/$entry" "$entry.tex"
    if ($LASTEXITCODE -ne 0) { throw 'XeLaTeX failed' }
}
```

上面的命令适用于 MiKTeX。TeX Live 用户请移除 `--disable-installer`。两个示例均使用构造数据，已在 Windows 上编译。其他系统需根据可用字体调整 `fontset=windows` 和导言区的中文字体设置。重新编译的 PDF 位于 `build/` 下，保留同目录的原始示例 PDF。

</details>

[文档写作与数学排版](skills/latex-pdf/references/writing.md) · [南开主题与汇报设计](skills/nankai-beamer/references/presentation.md) · [编译、SyncTeX 与版本归档](skills/latex-pdf/references/workflow.md)

## 效果预览

<table>
<tr>
<td width="52%" rowspan="2"><a href="examples/latex-pdf/paper.pdf"><img src="images/handout.png" alt="MH 算法单页讲义，展示抛硬币的后验概率与抽样步骤"></a></td>
<td width="48%"><a href="examples/nankai-beamer/slides.pdf"><img src="images/title.png" alt="Metropolis–Hastings 算法的南开经院 Beamer 封面"></a></td>
</tr>
<tr>
<td><a href="examples/nankai-beamer/slides.pdf"><img src="images/talk.png" alt="MH 抽样直方图与后验密度曲线"></a></td>
</tr>
</table>

## 许可

项目原创代码、说明和示例源文件采用 [MIT 许可](LICENSE)。
