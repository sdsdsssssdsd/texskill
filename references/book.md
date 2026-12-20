> 恢复来源：J_TeX 归档 10_提示语库/10_书籍与讲义工程.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 10 · 书籍 / 讲义工程（ctexbook 分文件模板）

> 来源：归档 `21_书籍大模板_文件结构.md`（ctexbook + `stys/` 拆分）、`09_5,6提示语.md`、`19_企业战略管理_14提示语.md`（长书章节转换）、`20_市调_格式要求.md`（主控 + subfiles 结构）。
> 适用：书籍、讲义、长篇报告的「主文件 + 章节子文件 + 样式宏包」工程。

## 10.1 目录结构

```
book/
├─ main.tex             # 只放导言区调用 + 封面 + 目录 + \subfile 章节
├─ chapters/
│   ├─ chap01.tex       # 每章一个文件，以 \chapter 开头
│   └─ …
├─ stys/                # 样式宏包（每个 .sty 只管一件事）
│   ├─ myconfig.sty     # 基础配置：\usepackage、字体、颜色
│   ├─ Titlepage.sty    # 封面（\makecover）
│   ├─ myfancyhf.sty    # 页眉页脚（TikZ 装饰）
│   ├─ mytitles.sty     # 标题与目录样式
│   └─ myboxes.sty      # 习题/定理/tcolorbox 环境
├─ figures/
└─ refs.bib
```

## 10.2 主文件骨架

```latex
\documentclass[zihao=-4,twoside,openany]{ctexbook}

\usepackage{stys/myconfig}    % 1. 基础配置
\usepackage{stys/Titlepage}   % 2. 封面
\usepackage{stys/myfancyhf}   % 3. 页眉页脚
\usepackage{stys/mytitles}    % 4. 标题与目录
\usepackage{stys/myboxes}     % 5. 习题与盒子

\title{书籍标题}\subtitle{副标题}\edition{版本}\author{作者}
\pressname{Springer}\presslogo{figures/logo.png}

\begin{document}
  \makecover
  \pagenumbering{arabic}\setcounter{page}{1}

  % 目录页脚切换成「纯黑居中无装饰」，且要同时覆盖 plain（首页）与续页
  \ofoot[\footstyleBlack]{\footstyleBlack}
  \tableofcontents
  \newpage
  \ofoot[\footstyleNormal]{\footstyleNormal}   % 正文恢复装饰页脚

  \subfile{chapters/chap01}
\end{document}
```

要点：**封面、页眉页脚、标题样式、盒子环境各自一个 `.sty`**，主文件只做装配；换书只改 `myconfig` 与内容。

## 10.3 章节文件用 subfiles

章节文件既能被主文件 `\subfile`，也能单独编译：

```latex
\documentclass[../main.tex]{subfiles}
\begin{document}
\chapter{章标题}\label{ch:xxx}
…
\end{document}
```

单独编译时导言区从 `../main.tex` 继承，所以 `stys/` 里的配置一致；交付前仍要用主文件跑一遍。

## 10.4 封面解耦（推荐）

封面排版常与正文冲突。做法：封面单独一个 `cover.tex` 编译成 `cover.pdf`，主文件里用

```latex
\includepdf[pages=1]{cover.pdf}
```

好处：封面改动不动正文宏包；坏处：封面页码/书脊要对齐，改完必须比对一次。

## 10.5 长书章节的转换提示语

```text
将下面 md 一点不变转化为 latex 的 chapter，全书表格做成各列可独自调列宽、不跟随页宽的、可跨页的表格，
续页做好（中文「（续）」），表格设置内嵌在表格代码中；
图表自动编号，插图片只从下面文件树取，图片用 [H]；公式按章自动编号；
小标题用 1.;（1）;a.;I. 四级，全部用 \textbf 且自动缩进，不要自定义命令；
圈号 ①②③ 用 \newcommand{\circnum}[1]{\textcircled{\scriptsize #1}}，不依赖字体。
下面是 md 原文与文件树：
```

## 10.6 讲义/教材特有的三件事

1. **每章末给习题**（`\section*{习题}`，难题加 `\star`），并且和正文定理环境分开编号。
2. **定理类环境按章编号**：`\newtheorem{theorem}{定理}[chapter]`、`\numberwithin{equation}{chapter}`。
3. **可跳过的进阶内容**放独立盒子（`tcolorbox` 的 `advanced` 环境），保证主线不被高阶材料打断。

## 10.7 坑

| 现象 | 原因 | 修 |
|---|---|---|
| `stys/xxx.sty` 找不到 | 编译目录不是 main.tex 所在目录 | `cd` 到 main.tex 目录再编，或设 `TEXINPUTS` |
| 目录页脚把装饰带进目录 | 只改了 `\ofoot{}` 的必选参数 | 同时写 `\ofoot[...]{...}` 覆盖 `plain` |
| 章节单独编译报 `\chapter undefined` | 用了 `article` 基类 | 章节须是 `book/report` 类或 subfiles 继承 |
| 封面页码错乱 | 封面单独 PDF 与正文页码未衔接 | 封面用 `\includepdf` 后 `\setcounter{page}{1}` |

## 10.8 现成可编译骨架

TEXSKILL 里已有落地版，实测 xelatex 两遍 exit 0、5 页、零未定义引用：

```
C:\Users\34054\.dsh\skills\latex-cn-paper\assets\book-skeleton\
├─ main.tex              # ctexbook + \subfile{chapters/chap01}
├─ stys/myconfig.sty     # 页面/字体/数学/表格/盒子/算法/页眉/链接
├─ chapters/chap01.tex   # 示范章：定义→命题→证明→关键点→进阶→算法→小结→习题
└─ README.md
```

```bash
cp -r book-skeleton mybook && cd mybook
mkdir -p out          # 必须先建目录，否则 xelatex 报 cannot write main.log
xelatex -interaction=nonstopmode -output-directory=out main.tex   # 跑两遍
```

细节与扩展点见骨架自带的 `README.md`；本文件 §10.1–10.7 是它的设计说明。
