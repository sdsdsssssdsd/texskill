> 恢复来源：J_TeX 归档 10_提示语库/03_图与图形规范.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 03 · 图与图形规范

> 来源：TEXSKILL `references/figures.md`（含 2026-10-21 新增的「图表不得越出版心」「图内标签不许压线」）。
> 核心三句：**图题在图下、图内不写标题、图与数据来源同页；坐标框刻度全黑；图和表不许越出版心。**

## 3.1 基本图与子图

```latex
\begin{figure}[htbp]
\centering
\includegraphics[width=0.8\linewidth]{fig/chart.pdf}
\caption{化学战史上的关键节点}
\label{fig:timeline}
\par\vspace{2pt}{\footnotesize 数据来源：JST R6，1929—1938 年，作者自制。}
\end{figure}
```

- 图题在**图下方**、居中、五号字：`\captionsetup[figure]{position=bottom}`、`\captionsetup{font=small, labelsep=quad}`
- 子图用 `subfigure` + `subcaption`，引用子图 `图~\ref{fig:a}`
- 要就地放置 `[H]` 需 `\usepackage{float}`；`[H]` 会留大片空白，正式排版尽量 `[htbp]`

## 3.2 图内不要重复图题

matplotlib / R / Excel 导出 PNG 时**不要在图内加整图标题**（`plt.suptitle("图 3-2 …")`）。图题由 `\caption` 提供；图内再写一遍，成稿就出现上下两条题注。

例外：子图面板小标题（「丹麦」「瑞典」、`(a)(b)`）、坐标轴标题、单位、来源注保留。

## 3.3 正文怎么写图（不写设计说明）

- **图注**：图号题名、编码说明（实线/虚线/灰框）、口径（字段、样本、基期、缺失、断点）、数据来源。**不写结论**。
- **正文**：图前 1 句说明看图任务；图后 2—4 句「端点 → 支持哪个命题 → 不支持什么」。每图至少一处「（图X-Y）」。
- **禁止**：`拟用 figures/xxx.png`、`设计：`、`读图要点：`、`这幅图的重点并非…`。
- **不要设以图命名的节**（「三张图的分析设计」），图应放进它服务的论证节。

判断标准：任意一页的图，图题与数据来源必须同页；全文搜不到「设计/读图要点/重点并非」。

## 3.4 先决定用什么画

| 图形 | 用什么 | 判据 |
|---|---|---|
| 示意图、时间线、流程/传导图、标注图 | **TikZ** | 元素 ≤ 50，无数据坐标 |
| 折线、散点、柱、双轴、小多图 | **PGFPlots**（可读 csv） | 点 ≤ 数千，坐标轴规整 |
| 小提琴、热力、聚类、3D 曲面、>10^4 点 | **matplotlib** | 需统计变换或大量图元 |
| 抖动散点 | PGFPlots（先算好抖动坐标） | 随机抖动写成数据列 |

## 3.5 论文级图形：八条硬规则

1. **坐标框与刻度全黑**：`axis line style={black}`、`tick style={black}`、刻度标签 `text=black`。彩色轴直接不合格。
2. **颜色先登记后使用**：代码最前面注释「用途 #RRGGBB」，正文只引用 `\definecolor` 宏名。
3. **图例在图正下方**，且每条曲线都有图例项。
4. **图内文字用中文**。
5. **数学符号用正体**：`$\mathrm{T}$` 而不是 `$T$`。
6. **整图缩放二选一**：要么 `width=0.9\linewidth`（推荐，配 `scale only axis`），要么 `\def\figscale{0.92}` + `\scalebox{\figscale}{…}`。**两者叠用会再缩一次**（实测 `0.47\linewidth` + `\scalebox{0.92}` 实际只占 0.432，图偏小且与面板预算对不上）。
7. **标记与刻度重合**：刻度标签后加英文括号，如 `1932$\mathrm{(T)}$`。**`\mathrm` 必须在数学模式里**——写成 `1932(\mathrm{T})` 会报 `\mathrm allowed only in math mode`（实测）。
8. **排版尺度**：刻度图例 `\scriptsize`/`\footnotesize`，线宽 `thick`，图内不写标题。

可编译模板：`assets/figures-pgfplots-template.tex`（TEXSKILL）。

## 3.6 多面板（groupplots）预算

1. `width` **包含**轴标签与刻度；加 `scale only axis` 后 `width` 才是纯图区。
2. 面板宽预算：两面板 ≤ 0.40`\linewidth`、三面板 ≤ 0.27、四面板 2×2 ≤ 0.36，横间距 1.5–1.9cm。超了先减宽度，不要减字号。
3. 多面板用 `(a)/(b)` 角标 + 每面板国名，比塞四国图例清楚；每面板一条曲线时不要再放图例。
4. 共享图例只在**第一个**轴写 `\addlegendentry`，其余轴只画线。
5. 图例顺序 = `\addlegendentry` 顺序，与 `\addplot` 顺序解耦。

**五个坑**（都踩过）：

1. 忘 `\usepgfplotslibrary{groupplots}` → `Environment groupplot undefined`，还会连带一堆 `Missing character`。
2. `width=\figscale*0.47\linewidth` **不合法**（pgfplots 不做尺寸乘法）→ `Illegal unit of measure`。缩放一律 `\scalebox` 包整图。
3. 10 个年份刻度并排必重叠 → `rotate=45, anchor=north east, font=\scriptsize`。
4. 图例 `at={(0.5,-0.3)}` 会压住 `xlabel` → 至少 `-0.55`，或先渲染再调。
5. 年份显示成「1,930」→ `xticklabel style={/pgf/number format/1000 sep={}}`。

## 3.7 图和表不得越出版心（硬验收）

正文版心 = 页宽 − 左右边距。A4、左右各 3.17cm 时为 **89.9–505.4pt（约 14.66cm）**。超出即压边。

**验收判据（在 PDF 上量，不看源码）**

```bash
python scripts/check_bounds.py main.pdf   # 288dpi 渲染左右边距带，检非白墨迹
```

中文行末标点悬挂 7–9bp 属 xeCJK 正常，≤12bp 豁免；**图表不豁免**。越界即退出码 1。

**四条做法（按序，前一条能解决就不用后一条）**

1. **先算宽**，让图自然落在版心内。面板图轴宽公式：

   `w = [W − (n−1)·s − L − R − ε] / n`（W 版心宽、n 面板数、s 间距、L/R 外侧标签与图例余量、ε=0.2cm）

   ```latex
   width={\dimexpr(\linewidth-3.0cm-1.1cm-0.2cm)/3\relax}
   ```

   **必须同时加 `scale only axis`**，否则 width 含轴标签、公式失效。

2. **adjustbox 只作兜底**：`max width=\linewidth` 等比缩整图，字号跟着缩（实测超版心 27% 时 6pt 被压到 4.4pt）。只有无法再排且缩放后仍 ≥6pt 才用。
3. **表格**：`longtblr` 的 `width=\linewidth` 只约束表体；用 `Q[wd=2.8cm,l]` + `X[..]`、`colsep=3pt`。跨页长表**禁止** resizebox/adjustbox。
4. **长公式与长串**：把 `A\to B\to C\to D` 拆三段；仍不行 `\setlength{\emergencystretch}{2em}` 用伸展换行，不硬顶。

**字号下限**：图中文字按 `f·min(1, W/B) ≥ 6pt` 核算（B 为自然宽）；PyMuPDF 抽查 span 字号 < 5.98bp 即失败。

## 3.8 图内标签不许压线

三类事故：标签压在箭头上、压在数据线上、被坐标框裁掉。四条做法：

1. 标签宽度 ≤ 线/箭头净空：三字标签 8pt 约 0.85cm，两框间净空至少 1.2cm；不够就缩框、减字或移到线外。
2. 标签放线上方时给白底：`node[above=1pt, fill=white, inner sep=1pt]`。
3. 端点值标签避开线本身：哑铃图放条上方（`anchor=south west, yshift=2pt`），配对图两侧分列。
4. 给标签留版图余量：最长线的端点值最靠右，`xmax` 要留出标签宽度（实测 127.3 在 xmax=131 时被裁成「127.」）。

检测：`python scripts/check_text_on_line.py main.pdf`（只查斜线/曲线压字；水平与垂直线不报——表格线、下划线、页眉横线合法穿过文字，全查会假阳性；命中需人工确认）。实测：斜线穿字 → 命中 1 处、退出码 1；正常文档 → 0 处、退出码 0。

## 3.9 提示语

```text
按论文级图形规范出图：坐标框与刻度全黑；颜色在代码前用注释登记（用途 #RRGGBB）；
图例放图正下方且每条曲线都有；图内文字中文、数学符号用 \mathrm；图内不写整图标题；
整图缩放用 \scalebox 包住，不要写 width=\figscale*…；
生成后量一遍版心：图、表、公式都不许超出左右边距（用 scripts/check_bounds.py 验），
越界先按公式算宽度重排，不要直接 adjustbox 缩字号。
```
