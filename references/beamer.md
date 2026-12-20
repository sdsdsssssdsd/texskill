> 恢复来源：J_TeX 归档 10_提示语库/13_beamer演示文稿.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 13 · 演示文稿（ctexbeamer）

> 实测环境：TeX Live 2025，`ctexbeamer` 文档类可用；10pt + 16:9 + Madrid 主题编译通过，中文标题/正文/公式/项目符号全部正常。
> 一句话：**中文 beamer 用 `ctexbeamer`，不要用 `beamer` 再手动配 xeCJK。**

## 13.1 最小可编译

```latex
%!TEX program = xelatex
\documentclass[10pt,aspectratio=169]{ctexbeamer}   % 16:9；4:3 去掉 aspectratio
\usetheme{Madrid}
\title{报告标题}
\author{姓名}
\date{\today}

\begin{document}
\frame{\titlepage}

\begin{frame}{一页标题}{副标题（可选）}
中文 beamer 测试：公式 $E=mc^2$。
\begin{itemize}
  \item 第一条
  \item 第二条
\end{itemize}
\end{frame}
\end{document}
```

要点：

- 必须 **xelatex**；pdflatex 下中文不显示
- `aspectratio=169` 是投影/屏幕常用比例，`43` 为 4:3
- 每页用 `\begin{frame}{标题}…\end{frame}`；`\frame{\titlepage}` 是封面
- 一页字数控制在 40–60 字，超过就拆页

## 13.2 常用版式

```latex
\begin{frame}{两种排版块}
  \begin{block}{结论}
    关键结论写在这里。
  \end{block}
  \begin{alertblock}{注意}
    易错点、风险项。
  \end{alertblock}
  \begin{exampleblock}{例}
    一个小例子。
  \end{exampleblock}
\end{frame}

\begin{frame}{分栏}
  \begin{columns}[T]
    \begin{column}{0.48\textwidth}
      左栏文字或图。
    \end{column}
    \begin{column}{0.48\textwidth}
      右栏文字或图。
    \end{column}
  \end{columns}
\end{frame}
```

- 表格：`\begin{tabular}{...}` + `booktabs` 三线（一页只放一张小表，宽表改两页）
- 图：`\includegraphics[width=0.8\linewidth]{fig.pdf}`，不要用 `figure` 浮动体（beamer 不浮动）
- 代码：`\begin{lstlisting}` 需 `listings`，或 `semiverbatim` 环境（beamer 自带，无需宏包）
- 逐条出现：`\pause`，或 `\begin{itemize}[<+->]`

## 13.3 中文与字体

- `ctexbeamer` 默认按平台选字库；Linux/CI 上加 `fontset=fandol`
- 主题字号偏小可加 `\documentclass[10pt]{ctexbeamer}` → `11pt`/`12pt`
- 数学符号正体、单位 `siunitx` 规则同论文（见 `05_公式与化学式.md`）

## 13.4 排版纪律（评审最容易挑的三点）

1. **一页一个论点**：标题就是结论句，正文是支撑，不要把论文段落搬上来。
2. **字号下限**：正文 ≥18pt（10pt 文档类下视觉等价），图内字 ≥12pt，否则后排看不见。
3. **页码/进度**：加 `\setbeamertemplate{footline}[frame number]` 或主题自带；超过 25 页要给目录页。

## 13.5 导出与交付

```bash
xelatex -interaction=nonstopmode slides.tex     # 两遍（目录/页码）
pdfinfo slides.pdf | grep "Page size"           # 应为 160mm×90mm（16:9）
```

- 需要 PDF 动画/视频嵌入：用 `multimedia` 宏包，且放映端必须是 Adobe Reader
- 需要 PPTX：beamer 不能直接导出，走 `dsh-ppt` / `python-pptx` 重做，或 `pdf2pptx` 工具（版式会走形）

## 13.6 提示语

```text
用 ctexbeamer（xelatex，10pt，aspectratio=169，Madrid 主题）做一份 N 页的报告幻灯片：
一页一个论点，标题写成结论句；正文用 block 分「结论/注意/例」三类；
公式按需给，图用 \includegraphics[width=0.8\linewidth]，不要用 figure 浮动体；
一页文字不超过 60 字，超了就拆页；最后给完整可编译代码并跑两遍编译。
```

## 13.7 现成模块（直接可编译）

- 完整工程：assets/templates/05_中文汇报_beamer/main.tex（ctexbeamer 10pt，aspectratio=169，Madrid 主题，含封面/目录/背景/方法/结果/结论/致谢 8 页；目录内带成品 main.pdf 作参照）。
- 单文件起步：assets/beamer-16x9.tex（同源，一个文件即可 latexmk -xelatex）。
- 换 4:3：删掉文档类选项 aspectratio=169。
- 本机验证（2026-11-18）：xelatex 编译 exit 0，成品 99 KB / 8 页，版式与本文纪律一致（正文不小于 small、一页一个论点、配色走主题）。
- 交付前检查：slides.pdf 的 Page size 应为 160mm x 90mm（16:9）；页码/目录两遍编译才对。
