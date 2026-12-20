> 恢复来源：J_TeX 归档 10_提示语库/06_排版基线.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 06 · 排版基线：页面 / 字号 / 行距 / 标题 / 页眉 / 摘要

> 来源：TEXSKILL `references/typography.md`。
> 一句话：**正文小四（`\zihao{-4}`）、1.5 倍行距、页边距 3.17/2.54cm；摘要必须分段且首行缩进；图题在下、表题在上。**

## 6.1 页面

```latex
\usepackage[top=2.54cm,bottom=2.54cm,left=3.17cm,right=3.17cm]{geometry}
```

Word「普通」预设就是这组值；学校另有规定（常见左右 3cm）以规定为准。

## 6.2 字号：中文号数制

| 号数 | 命令 | 磅值 | 用途 |
|---|---|---|---|
| 小初 | `\zihao{-1}` | 36pt | 封面主标题 |
| 一号 | `\zihao{1}` | 26pt | 封面 |
| 二号 | `\zihao{2}` | 22pt | 封面 |
| 三号 | `\zihao{3}` | 16pt | 一级标题 |
| 小三 | `\zihao{-3}` | 15pt | 一级标题（常见） |
| 四号 | `\zihao{4}` | 14pt | 二级标题 |
| 小四 | `\zihao{-4}` | 12pt | **正文标准** |
| 五号 | `\zihao{5}` | 10.5pt | 图表题、脚注 |

## 6.3 行距

```latex
\usepackage{setspace}
\linespread{1.5}
```

`\linespread` 直接作用于 baselineskip；`\onehalfspacing` 对中文段落效果偏弱。
注意 1.5 会渗进表格把行撑空 → 用 `\AtBeginEnvironment` 钩子压回（见 `02_表格_longtblr三线表.md` §2.5）。

## 6.4 标题层级

```latex
\ctexset{
  section       = {format = \heiti\zihao{-3}\centering,
                   beforeskip = 1.0ex plus .2ex, afterskip = 1.0ex},
  subsection    = {format = \heiti\zihao{4}},
  subsubsection = {format = \heiti\zihao{-4}},
}
```

- 一级标题居中或左对齐，各校不同，查格式文件
- 中文标题黑体、正文宋体、强调楷体
- **不要用 `titlesec` 改 section 格式**——会和 ctex 打架，用 `\ctexset`

## 6.5 页眉页脚

```latex
\usepackage{fancyhdr}
\setlength{\headheight}{15pt}   % 不设会报 headheight too small
\pagestyle{fancy}
\fancyhf{}
\fancyhead[C]{\zihao{5}\songti 论文题目}
\fancyfoot[C]{\zihao{5}\thepage}
\renewcommand{\headrulewidth}{0.4pt}
```

## 6.6 目录

```latex
\tableofcontents
\newpage
% 需要「目 录」：
\renewcommand{\contentsname}{目\quad 录}
```

## 6.7 摘要（最容易被打回的地方）

**中英文摘要都要分段、首行缩进；关键词行同样缩进。**

```latex
\begin{center}{\heiti\zihao{-3} 摘\quad 要}\end{center}
\vspace{0.3cm}

本文第一段……（首行自动缩进 2 字符）

本文第二段……（段间空一行，同样缩进）

\vspace{0.4cm}
{\heiti 关键词：}甲；乙；丙
```

- 中文摘要 2—4 段，英文摘要同样 2—4 段；段首用默认 `\parindent`
- **不要整段 `\noindent`**，也不要 `\hspace*{2em}` 手补缩进
- `\noindent` 只用于图表说明这类独立行
- **英文标签要真加粗**：`\heiti` 只切 CJK 字体，拉丁字母仍是正体，必须 `\heiti\bfseries`

```latex
{\heiti\bfseries Keywords:} Gold Standard; Monetary Policy Autonomy
{\heiti\bfseries\zihao{-3} Abstract}
```

**常见错误**：整段 `\noindent` 使首行顶格；摘要写成一整段；英文摘要套用西文「段首不缩进」；关键词行顶格。
**验收**：PDF 里中英文摘要首段首字、关键词行首字都比正文左边距右移两个汉字（英文两字符），且摘要各至少两段。

## 6.8 中文引号与破折号

- 引号只用 “ ”，内层 ‘ ’；不用 「」『』，不用 ASCII 直引号
- 破折号 ——（两个 em dash）；单个 — 只用于数字区间（1929—1938）
- 不要把链条写成“甲—乙—丙”，改写成“甲即乙、乙即丙”或分句

```bash
grep -n "「\|」" docs/*.md                                   # 扫 Markdown
python -c "import fitz; t=''.join(p.get_text() for p in fitz.open('main.pdf')); print(t.count(chr(0x300c)))"   # 复核 PDF，应为 0
```

## 6.9 摘要只留一个事实源

摘要常同时写在 Markdown 稿和 `main.tex` 里，改一处漏一处。做法：Markdown 唯一来源，脚本同步到 `main.tex` 并挂在编译前；验收 PDF 摘要段数、关键词与 md 一致。

## 6.10 提示语

```text
按中文论文基线排版：页面 top/bottom 2.54cm、left/right 3.17cm；正文 \zihao{-4}、\linespread{1.5}；
标题用 \ctexset 设黑体与字号（不要用 titlesec）；页眉页脚 fancyhdr 且设 headheight=15pt；
中英文摘要都分段、首行缩进 2 字符，关键词/Keywords 行也缩进，英文标签用 \heiti\bfseries；
表题在上、图题在下；引号只用 “ ”，破折号 ——。
```

## 6.11 字体跨平台（同稿在 Windows / Linux 都要能编）

| 环境 | 写法 | 说明 |
|---|---|---|
| Windows / macOS | `\documentclass[zihao=-4]{ctexart}` | 默认用系统字库（SimSun/SimHei 或 Songti/Heiti） |
| Linux / 容器 / CI | `\documentclass[fontset=fandol,zihao=-4]{ctexart}` | Fandol 随 TeX Live 分发，不依赖 Windows 字体 |
| 只想临时覆盖 | `\PassOptionsToClass{fontset=fandol}{ctexart}` | 不动正文，只在编译入口切 |

判断：编译报「fontset 找不到字体」或 PDF 里中文全缺字 → 换 `fontset=fandol`。
**不要在正文里写 `\setCJKmainfont{SimSun}`**：换台机器就崩，交给 `fontset`。

对应原始记录：`30_原始归档/03_论文提示语.md`、`05_latex格式.md`（都用了 `fontset=fandol`）。
