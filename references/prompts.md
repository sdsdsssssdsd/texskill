> 恢复来源：J_TeX 归档 10_提示语库/01_Markdown转LaTeX.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 01 · Markdown → LaTeX 的提示语

> 来源：`30_原始归档/01,03,05,06,07,09,11,13,16,19`，并已与 TEXSKILL（`latex-cn-paper`）的 `references/prompts.md` 对齐。
> 用法：整段复制，把最后的「下面是 md 原文」换成本文。

## 1.1 标准转换（最常用，六条约束）

```text
将下面 md 一点不变转化为 latex，保持内容完整，可独立编译。
图片放在同目录 figures/ 下。

（1）全文表格做成各列可独自调列宽、不跟随页宽的、可跨页的表格，续页做好；
    表格设置内嵌在表格代码里，用 tabularray，续页改为中文，可以用 begingroup。
（2）图表自动编号。
（3）公式按章节自动编号。
（4）全文对公式、图表的引用都用标准 \ref。
（5）每个 URL 用 \url{} 包裹。
（6）文末列全参考文献。

下面是 md 原文：
```

四个约束的实质：

| 约束原话 | 落到哪 |
|---|---|
| 各列可独自调列宽、不跟随页宽 | `Q[l,m,wd=3.2cm]`，**不是** `X`（`X` 会拉伸到 `\linewidth`） |
| 可跨页 | `longtblr` |
| 续页改为中文 | `\DefTblrTemplate{conthead-text}{default}{（续）}` |
| 设置内嵌在表格代码里 | 全部写进方括号，用 `\begingroup … \endgroup` 限域，不改全局 |

## 1.2 章节化转换（书/学位论文）

```text
将下面 md 一点不变转化为 latex 的 chapter，给出转换完成的完整 latex 代码。
层次序号：第一章；（一）；1.；（1）；
在导言区设好 \chapter / \section / \subsection / \subsubsection / \paragraph 与之对应。
对于文中应加脚注的，使用脚注：\footnote{…}。
圈号 ①②③ 用 \newcommand{\circnum}[1]{\textcircled{\scriptsize #1}}，不要依赖字体。
```

原话变体：`层次序号为：一、；（一）；1.；（1），在 latex 中设置好分别对应 \chapter,\section,\subsection,\subsubsection,\paragraph`。

## 1.3 子文件（subfiles）写法

```text
将下面第 N 章 md 代码完整转化为 latex 代码，作为 subfiles 的子文件：
\documentclass[../main.tex]{subfiles}
页眉页尾沿用原来的，不用清除。
```

## 1.4 只要「改既有论文」，不要重写

```text
把全文表格统一改成 longtblr + 三线表，各列宽度自定义、不跟随页宽，允许跨页并做好续页。
变体必须写成 default：
\DefTblrTemplate{conthead-text}{default}{（续）}
\DefTblrTemplate{contfoot-text}{default}{续表见下页}
去掉文中所有人手编号（"一、""1."），交给 LaTeX 自动编号。
给出修改后的完整代码。
```

## 1.5 润色（去 AI 味）

```text
精简优化第 N 章：去除 AI 表达，符合人类中文语序，语言优美，更像中文学术论文；
表格保持 longtblr 三线表不变；逻辑严谨、前后过渡自然。
给出修改后的完整第 N 章 latex 代码。
```

## 1.6 图片只按文件树取，不许编

```text
图片只插入下面文件树中真实存在的文件，不要虚构路径。
图用 [H] 紧跟文本；文件树：
（粘贴 tree /F /A 的输出）
```

## 1.7 一句话触发（给自己用）

| 你说 | 触发 |
|---|---|
| "三线表 + 跨页 + 中文续页" | `02_表格_longtblr三线表.md` |
| "列宽不跟随页宽" | `Q[wd=…]`，不是 `X` |
| "图表自动编号" | 删手写编号，`\caption`+`\label`+`\ref` |
| "公式按章编号" | `05_公式与化学式.md` |
| "五级编号 (1) A. a. I. i." | `04_列表与编号.md` |
| "图片越出版心 / 压边" | `03_图与图形规范.md` 末节 |
| "编译报错" | `08_编译排错与交付自检.md` |

## 1.8 交付惯例（每次都要）

给出**完整可编译代码**，不要只给 diff 片段；改完必须编译一遍再交付（见 08）。

## 1.9 从「题目 + 摘要」生全文

```text
下面是要写的 latex 论文的题目和摘要：
（粘贴题目、作者、摘要、关键词）

按我给的章节安排写全文，章节要落到 \chapter/\section，不要只给提纲；
每个含分式、求和、多行的公式单独成行并自动编号；
图片只从下面文件树取，缺失的图先问我，不要虚构路径；
表格用 longtblr 三线表，公式与图表引用统一 \ref/\eqref；
给出可直接编译的完整 latex 代码，最后跑两遍编译确认零报错。
```

对应原始记录：`30_原始归档/14_提1.md`（给题目+摘要生整篇）、`16_提示语撰写.md`。

## 1.10 粘连公式必须重排

从 Markdown/PDF 粘过来的公式常把下标、希腊字母粘成一串，例如
`Jv=LNAkT[1+Hs−vv0(Hs−H∞)]`。指令里先示范「正确写法」，再点名要求重排：

```text
每个公式的代码格式严格如下：$$J=\int_{0}^{\infty}\left(\frac{x}{e^x-1}\right)^2 dx$$
遇到这种粘连的坏公式 Jv=LNAkT[1+Hs−vv0(Hs−H∞)]，
必须转化为 $$J_v = L N_A k T \left[1 + H_s - \frac{v}{v_0}(H_s - H_\infty)\right]$$
```

对应原始记录：`30_原始归档/10_2025第六届华数杯竞赛论文模板.md` 末尾的原始要求。
