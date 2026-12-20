> 恢复来源：J_TeX 归档 10_提示语库/04_列表与编号.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 04 · 列表与编号

> 来源：TEXSKILL `references/lists.md` + `references/lists-prompts.md`。
> 一句话：**五级编号 (1) A. a. I. i.，每级 `wide=\parindent, nosep`，接续用 `resume` 不用 `start=`。**

## 4.1 导言区：五级编号一次设好

```latex
\usepackage{enumitem}
\setlistdepth{9}
\renewlist{enumerate}{enumerate}{5}

\setlist[enumerate,1]{label=\textbf{(\arabic*)}, wide=\parindent, nosep}
\setlist[enumerate,2]{label=\textbf{\Alph*.},   wide=\parindent, nosep}
\setlist[enumerate,3]{label=\textbf{\alph*.},   wide=\parindent, nosep}
\setlist[enumerate,4]{label=\textbf{\Roman*.},  wide=\parindent, nosep}
\setlist[enumerate,5]{label=\textbf{\roman*.},  wide=\parindent, nosep}
```

- `wide=\parindent`：编号悬挂在版心左侧，条目标题与正文首行对齐（**前提是 `\parindent` 不为 0**）
- `nosep`：压掉条目间距
- 条目里有大段文字、第二段顶格 → 补 `leftmargin=*`

## 4.2 中文编号（一、（一）、1.）

```latex
\newlist{zhlist}{enumerate}{2}
\setlist[zhlist,1]{label=\chinese{zhlisti}、,    wide=\parindent, nosep}
\setlist[zhlist,2]{label=（\chinese{zhlistii}）, wide=\parindent, nosep}
```

`\chinese{counter}` 由 ctex 提供，把阿拉伯数字转成「一二三」。写 `\arabic` 就会显示成阿拉伯数字。

## 4.3 圈号列表

```latex
\newlist{circlist}{enumerate}{1}
\setlist[circlist,1]{label=\Circled{\arabic*}, wide=\parindent, nosep}   % 需 circledsteps
% 或稳妥写法（不依赖字体）：
\newcommand{\circnum}[1]{\textcircled{\scriptsize #1}}
```

## 4.4 接续编号：用 resume，不要 start=

```latex
\begin{enumerate}[label=\textbf{(\arabic*)}, wide=\parindent, nosep]
  …
\end{enumerate}
正文插一段……
\begin{enumerate}[label=\textbf{(\arabic*)}, wide=\parindent, nosep, resume]
  …
\end{enumerate}
```

`start=5` 是硬编码，前面增删条目就失准；`resume` 要求前后是同一列表类型。

## 4.5 参数速查（下指令时点名）

| 想要的效果 | 让 AI 用的键 |
|---|---|
| 编号悬挂、条目与正文同宽 | `wide=\parindent` |
| 压掉条目间距 | `nosep` / `noitemsep` |
| 从第 N 条开始 | `start=N`（慎用，见 4.4） |
| 接着上一个列表 | `resume` |
| 正文里短列举 | `enumerate*`（需 enumitem 的 inline） |
| 引用只显示数字 | `ref=\arabic*` |
| 编号与正文间距 | `labelsep=0.5em` |
| 按最宽编号对齐 | `widest=9, align=left` |
| 像 (1)(2) 那样 | `shortlabels` + `[(1)]` |

## 4.6 提示语

```text
把下面 md 里的无序列表转成 LaTeX 的有序列表，用 enumitem：
全文统一五级编号 —— 一级 (1)、二级 A.、三级 a.、四级 I.、五级 i.，编号加粗；
每级都加 wide=\parindent 与 nosep；条目文字保持原样，不要改写。
超过三级的部分，先问我是否需要合并。
下面是原文：
```

```text
全文的 enumerate 与 itemize 统一成同一套：
1. 五级编号：(1) A. a. I. i.，编号加粗
2. 统一 wide=\parindent, nosep
3. 已有的自定义 label 保留，但间距参数换成上面这套
4. 冲突的地方列出来给我看，不要自行取舍
给出修改后的完整代码。
```

```text
这两个列表之间插了正文，但编号要连续。
用 enumitem 的 resume 键实现，不要手写 start= 硬编码数字 —— 前面增删条目时 start= 会失准。
```

```text
这篇要手写誊抄，列表抄出来层级容易乱。
请把三级以上的列表改成正文段落：条目内容不变，用「其一……其二……」或分号连接；
只保留最外层编号，或干脆取消编号。不要删信息，只改组织形式。
```

```text
逐条检查全文列表：1) 编号样式有没有混用（(1) 与 1.、A. 与 a.）；
2) 间距是否一致；3) 嵌套是否超过三级；4) 跨页后编号是否连续。
只列问题和位置，不要重写全文。
```

## 4.7 坑

| 现象 | 原因 | 修 |
|---|---|---|
| `Too deeply nested` | 默认只到第 4 级 | `\setlistdepth{9}` + `\renewlist` |
| 编号跑到页边 | `\parindent` 为 0 | 先 `\setlength{\parindent}{2em}` |
| 编号与正文不齐 | 各级缩进不同 | 统一 `wide=\parindent` |
| 第二段顶格 | 缺 `leftmargin=*` | `\setlist[enumerate]{leftmargin=*}` |
| 中文编号显示阿拉伯数字 | 用了 `\arabic` 或计数器名错 | `\chinese{列表名i}` |

## 4.8 段级小标题（1. / (1)）：加粗 + 自动缩进 + 与正文同段

书稿里常要求四级以下的小标题直接起在段首（「**1. 小标题**　正文……」）。用 ctex 的 `paragraph` /
`subparagraph` 实现，靠 `runin=true` 与 `indent` 控制。**已实测编译通过**：编号与标题加粗、缩进两个字、
正文紧跟其后同段。

```latex
\setcounter{secnumdepth}{5}   % book 类默认只到 3，要显式打开 4、5 级
\ctexset{
  paragraph = {
    number      = \arabic{paragraph},
    aftername   = {.\ },
    format      = \bfseries,   % 编号与标题一起加粗
    indent      = 2\ccwd,      % 缩进两个字（ccwd = 一个汉字宽）
    runin       = true,        % 与正文同段
    beforeskip  = 0.6ex,
    afterskip   = 0pt,
  },
  subparagraph = {
    number      = {(\arabic{subparagraph})},
    aftername   = {\ },
    format      = \bfseries,
    indent      = 2\ccwd,
    runin       = true,
    beforeskip  = 0.4ex,
    afterskip   = 0pt,
  },
}
```

正文写 `\paragraph{第一小标题}` 得「**1. 第一小标题**　正文……」；`\subparagraph{…}` 得「**(1) …**」。

三点注意：

1. 缩进写 `2\ccwd`（ctex 的汉字宽），不要写 `2em`——英文 em 与汉字宽不等，缩进会对不齐。
2. 再往下的 `a.` / `I.` 两级 ctex 不提供；用 `enumerate*`（inline 列表）或正文手写 `\textbf{a.}`，不要硬改 `paragraph`。
3. 段级标题过多会把页面切碎；一句话说完的层级并进正文，用分号分句。

对应原始记录：`30_原始归档/09_5,6提示语.md` 的「对于小标题使用 1;(1)；a.;I.，格式都用 \textbf，让它自动缩进」。
