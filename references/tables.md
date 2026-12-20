> 恢复来源：J_TeX 归档 10_提示语库/02_表格_longtblr三线表.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 02 · 表格：longtblr + 三线表

> 来源：TEXSKILL `references/tables.md`（2026-10 版）+ 归档 `08_yt1.md`、`13_s2.md`、`09_5,6提示语.md`。
> 一句话：**跨页用 longtblr，不要 longtable；线只有三条；列宽自定义用 Q 不用 X；续页模板变体必须写 default。**

## 2.1 单页三线表

```latex
\begin{table}[htbp]
\centering
\caption{四次大规模化学战事件的时间与伤亡}
\label{tab:events}
\begin{tblr}{
  width   = \linewidth,
  colspec = {X[1.1,l] X[1.5,l] X[1.4,l] X[0.9,r]},
  row{1}     = {halign=c},   % 表头整行居中
  hline{1,Z} = {1pt},        % 顶线 + 底线
  hline{2}   = {0.5pt},      % 表头线
}
  时间 & 地点 & 主要毒剂 & 估计伤亡 \\
  1915.04 & 比利时伊普尔 & 氯气 & 5000+ \\
\end{tblr}
\end{table}
```

`hline{n}` 指第 n 条横线（按行边界计），不是"第 n 行之后"。

## 2.2 跨页表

```latex
\begin{longtblr}[
  caption = {主要化学毒剂的分类与关键性质},
  label   = {tab:agents},
  note{a} = {蒸汽压为 20\,$^\circ$C 下的近似值。},
  remark{资料来源} = {据 SIPRI 与 OPCW 公开资料整理。},
]{
  width   = \linewidth,
  colspec = {X[1.55,l] X[1.00,l] X[0.75,c] X[1.95,l] X[0.85,r] X[0.90,c]},
  rowhead = 1,
  row{1}     = {halign=c},
  hline{1,Z} = {1pt},
  hline{2}   = {0.5pt},
}
  代号 & 中文名 & …… \\
  ……
\end{longtblr}
```

- `rowhead = 1`：第 1 行当表头，跨页自动重复
- `note{}` + `\TblrNote{a}`：表内脚注，自动跟到最后一页
- `remark{}`：表下注释行（数据来源必须有）
- **不要在 longtblr 外层再包 `table` 浮动体**，否则不跨页

## 2.3 中文化续页（最常见的坑）

```latex
\DefTblrTemplate{caption-sep}{default}{\quad}
\DefTblrTemplate{conthead-text}{default}{（续）}
\DefTblrTemplate{contfoot-text}{default}{（接下页）}
```

变体**必须写 `default`**。写 `normal` 不报错但静默失效——tabularray 加载时已把 `normal` 拷进 `default`。
不想显示断页提示：`\DefTblrTemplate{contfoot-text}{default}{}`。
模板名是小写 `contfoot-text` / `conthead-text`；写成 `contFoot-text` 同样静默失效。

## 2.4 自定义列宽（不跟随页宽）

```latex
\begingroup
  \setlength{\tabcolsep}{2pt}
  \renewcommand{\arraystretch}{1.5}
  % 外层已有题注时，关掉 tabularray 自带题注容器
  \SetTblrTemplate{caption}{empty}
  \SetTblrTemplate{capcont}{empty}
  \begin{longtblr}[entry=none,label=none]{
    colspec={ Q[l,m,wd=3.2cm] Q[c,m,wd=1.95cm] Q[c,m,wd=1.60cm] },
    hline{1,Z}={1pt}, hline{2}={0.5pt},
    cells={valign=m},
    rowhead = 1,
  }
    表头 & 列二 & 列三 \\
    内容 & ● & ● \\
  \end{longtblr}
\endgroup
```

- `wd=` 总和要 ≤ `\linewidth`，否则报 `Table width is too small`
- `\begingroup … \endgroup` 把设置限制在单张表内，不污染全局
- `X[2,l]` 是 `X[1,l]` 的两倍宽；数字列 `X[r]`

## 2.5 表内行距被正文 1.5 倍行距撑高

`stretch=1` **无效**（默认就是 1，撑高的是 baselineskip 本身）。挂环境钩子：

```latex
\usepackage{etoolbox}
\AtBeginEnvironment{longtblr}{\linespread{1}\selectfont}
\AtBeginEnvironment{tblr}{\linespread{1}\selectfont}
```

## 2.6 表头规则

**表头整行居中，数据行按类型对齐**，两者分开设置：

```latex
colspec = {Q[l,m,wd=3.2cm] Q[c,m,wd=1.6cm] Q[r,m,wd=1.2cm]},
row{1}  = {halign=c},   % 只让第 1 行居中，跨页重复的表头也保持居中
```

- 想加粗表头：`row{1} = {halign=c, font=\heiti}`（中文习惯用黑体）
- **三线表只有三条线**：顶线 1pt、表头线 0.5pt、底线 1pt
- **不要写 `hlines`**（会给每行之间都加线 → 网格表），**不要写 `vlines`**（三线表无竖线）

## 2.7 表格不越出版心

`width=\linewidth` 只约束表体，长 URL、公式、`\mbox` 仍会撑破。
用 `Q[wd=2.8cm,l]` 定宽列 + `X[..]` 弹性列，`colsep=3pt` 收紧列距。
**跨页长表禁止 resizebox / adjustbox**——收成单盒会破坏分页。详见 `03_图与图形规范.md` §3.7。

## 2.8 提示语

```text
把全文表格统一改成 longtblr 三线表：各列可独自调列宽、不跟随页宽、允许跨页并做好中文续页；
表格设置内嵌在表格代码里（\begingroup 限域）；表头整行居中，数据列按类型对齐；
给出修改后的完整代码，并说明哪些表因列太多建议减列。
```

## 2.9 坑速查

| 现象 | 原因 | 修 |
|---|---|---|
| 表宽被拉满 | 用了 `X` 列 | 改 `Q[wd=…]` |
| 续表还是英文 | 变体写成 `normal` / 模板名大小写错 | 改 `default`、小写模板名 |
| 表格被挤在单页 | 外层套了 `table` 浮动体 | 去掉外层 |
| 续页题注重复 | 同时用 `caption` 键和 `\caption` | 只留一个 |
| 表内脚注跑页底 | 用了 `\footnote` | 改 `note{}` |
| 行间多出横线 | 写了 `hlines` | 删掉，只留 `hline{1,Z}` 与 `hline{2}` |
| 行高很空 | 正文 1.5 倍行距渗入 | `AtBeginEnvironment` 钩子 |
| `\multicolumn is obsolete` | tabularray 不支持 | 改 `\SetCell[c=6]{l}` |
| `Table width is too small` | 列宽总和超 `\linewidth` | 减列/加宽/改 `X` |

## 2.10 量表题表（问卷；网格线是唯一例外）

问卷量表题要求「每格一个圆圈」逐格勾选，**允许 `hlines` + `vlines`（网格）**；三线表规则只约束正文数据表。
**已实测编译通过**（tabularray + tikz），完整可编译版在 TEXSKILL 的 `references/tables.md`「量表题表」节。

```latex
\definecolor{qheader}{RGB}{198,210,221}
\definecolor{qstripe}{RGB}{231,237,243}
\newcommand{\choicecircle}{%
  \tikz[baseline=(char.base)]{%
    \node[draw, circle, line width=0.4pt, minimum size=1.6ex, inner sep=0pt] (char) {};%
  }%
}

\begingroup
  \setlength{\tabcolsep}{2pt}
  \renewcommand{\arraystretch}{1.5}
  % 外部已有题注：抹掉 tabularray 自带容器
  \DefTblrTemplate{conthead-text}{default}{}
  \DefTblrTemplate{contfoot-text}{default}{}
  \SetTblrTemplate{caption}{empty}
  \SetTblrTemplate{capcont}{empty}
  \SetTblrTemplate{firsthead}{empty}
  \SetTblrTemplate{middlehead}{empty}
  \SetTblrTemplate{lastfoot}{empty}

  \begin{longtblr}[entry=none, label=none]{
      colspec={ Q[l,m,wd=3.2cm] Q[c,m,wd=1.95cm] Q[c,m,wd=1.60cm]
               Q[c,m,wd=1.60cm] Q[c,m,wd=1.60cm] Q[c,m,wd=1.95cm] },
      hlines, vlines, cells={valign=m}, rowhead = 0,
      row{1}={bg=qheader, halign=c},
      row{2}={halign=c, bg=white,   ht=1.35cm},
      row{3}={halign=c, bg=qstripe, ht=1.35cm},
    }
    & 非常不同意 & 不同意 & 一般 & 同意 & 非常同意 \
    AI 显著提高了我的学习效率 & \choicecircle & \choicecircle & \choicecircle & \choicecircle & \choicecircle \
  \end{longtblr}
\endgroup
```

要点：

- 题干列 `wd=3.2cm` 常导致三行换行；题干长就加宽到 4.5–5cm 或整表 `\zihao{5}`，不要硬缩字号
- `row{1}` 表头底色用 `bg=`，数据行交替 `bg=qstripe` 做斑马行；`ht=1.35cm` 给圆圈留高度
- `rowhead=0`（不重复表头）更常见；跨页长问卷要重复则设 `1`

对应原始记录：`30_原始归档/08_yt1.md`（预调查问卷）。
