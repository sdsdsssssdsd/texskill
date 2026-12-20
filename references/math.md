> 恢复来源：J_TeX 归档 10_提示语库/05_公式与化学式.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 05 · 公式与化学式

> 来源：TEXSKILL `references/math.md`。
> 一句话：**行间公式一律 `equation` 自动编号、按节编号；含分式/求和的大公式必须单独成行。**

## 5.1 编号规则（中文论文的硬要求）

导言区：

```latex
\usepackage{amsmath}
\numberwithin{equation}{section}
% 若模板把 \thesection 改成「第X章」，再补一行，编号才是阿拉伯数字
\renewcommand{\theequation}{\arabic{section}.\arabic{equation}}
```

正文：

```latex
\begin{equation}
  E_{i,k}=100\frac{y_{i,T_i+k}}{y_{i,T_i-1}},\qquad k\in\{-2,-1,0,1,2\}.
  \label{eq:growth}
\end{equation}
```

引用：`\eqref{eq:growth}`（带括号）或 `\cref{...}`（"式(1)"）。

判断标准：**含分式、求和号、多行或跨行的公式，必须单独成行编号**；只有 `k=t-T_i` 这类短关系可留行内。推导中间过渡式用 `equation*` 或 `\[…\]`，成稿里应尽量少。

## 5.2 多行对齐与不编号

```latex
\begin{align}
  a &= b + c \\
  d &= e - f
\end{align}

\[ E = mc^2 \]
\begin{equation*} … \end{equation*}
```

不要用 `eqnarray`（间距难看）。

## 5.3 化学式（mhchem）

```latex
\usepackage[version=4]{mhchem}
\ce{H2SO4}
\ce{(ClCH2CH2)2S + 2H2O -> (HOCH2CH2)2S + 2HCl}

\begin{equation}
\ce{(ClCH2CH2)2S + 2H2O -> (HOCH2CH2)2S + 2HCl}
\end{equation}
```

## 5.4 单位（siunitx）

```latex
\SI{20}{\celsius}
\SI{1.5e-3}{\milli\gram\per\cubic\metre}
\num{1e5}
```

数字与单位之间由宏包处理，不要手打空格。

## 5.5 公式溢出

```latex
\begin{multline}
  … \\
  …
\end{multline}
```

或 `\resizebox{0.95\linewidth}{!}{$…$}`（不推荐，字号会不一致）。宽公式也是"版心越界"的高发区，见 `03_图与图形规范.md` §3.7 第 4 条。

## 5.6 数学环境里不能用转义下划线（高频事故）

Markdown 里为防下标被解析写成 `T\_i^L`，进了 `$...$` 后 `\_` 是**下划线字符**而不是下标，会排出「T_ i^L」并多一条孤立底线。正确：`$T_{i}^{L}$`。

排查：

```bash
grep -n '\$[^$]*\\_[^$]*\$' docs/*.md
```

另两个连带错误：下标后跟空格（`a_ b`）、下标为空（`_^`、`_{}` 连带标点）。三者都让公式"看起来一个符号，其实是两个字"。

## 5.7 符号与写法约定

- 数学符号正体：向量/矩阵用 `\bm` 或 `\mathbf`，算子用 `\operatorname{}`（如 `\operatorname{div}`、`\operatorname{TV}`）
- 编号后的引用一律 `\ref`/`\eqref`，不手写「式(3.2)」
- 希腊字母与单位分开：`$5\,\mathrm{mm}$`
- `\star` 标难题，`\dagger` 标需注释项

## 5.8 提示语

```text
全文行间公式按节自动编号（\numberwithin{equation}{section}），含分式、求和、多行的公式必须单独成行编号；
引用统一用 \eqref；中间推导过程用 equation* 不编号；
检查 Markdown 里 "\_" 误用、下标后空格、空下标三处；给出修改后的完整代码。
```


---

> 恢复来源：J_TeX 归档 10_提示语库/15_定理环境与交叉引用.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 15 · 定理环境与交叉引用

> 实测环境：TeX Live 2025。
> 一句话：**定理环境按章编号；中文文档的交叉引用用 `\autoref` + 汉化名字，不要用 `cleveref`（在 ctex 下会报错）。**

## 15.1 定理类环境

```latex
\usepackage{amsmath,amssymb,amsthm}
\numberwithin{equation}{chapter}          % 论文用 {section}
\theoremstyle{plain}
\newtheorem{theorem}{定理}[chapter]
\newtheorem{proposition}{命题}[chapter]
\newtheorem{lemma}{引理}[chapter]
\newtheorem{corollary}{推论}[chapter]
\theoremstyle{definition}
\newtheorem{definition}{定义}[chapter]
\newtheorem{example}{例}[chapter]
\newtheorem{remark}{注}[chapter]
\theoremstyle{remark}
\newtheorem*{note}{注}                    % 不编号
```

使用：

```latex
\begin{definition}[线性退化模型]\label{def:deg}
设 $A\in\R^{M\times N}$，则 $g=Au+n$ 称为线性退化模型。
\end{definition}

\begin{theorem}\label{thm:main}
若 $A$ 可逆，则 $\|\hat u-u\|\le\|A^{-1}\|\,\|n\|$。
\end{theorem}
\begin{proof}
由 $\hat u=A^{-1}g=u+A^{-1}n$ 与算子范数次乘性即得。
\end{proof}
```

要点：

- `[chapter]`/`[section]` 决定编号形如「定理 3.2」；不写则全文连续编号
- `\begin{definition}[名字]` 的方括号是**环境名**，不是编号
- `proof` 环境自带证毕符号；不想要用 `\begin{proof}[\textbf{证明}]` 或 `\renewcommand{\qedsymbol}{}`
- 定理名与正文之间不要手工加粗/换行，交给环境格式

## 15.2 交叉引用：基础写法

```latex
\section{方法}\label{sec:method}
\begin{equation}\label{eq:model} g=Au+n \end{equation}
\begin{figure}\caption{…}\label{fig:pipe}\end{figure}

见第 \ref{sec:method} 节、式 \eqref{eq:model}、图 \ref{fig:pipe}。
```

- `\ref` 给编号，`\eqref` 给带括号的公式编号
- **必须编译两遍**，否则显示 `??`
- 标签命名统一前缀：`ch:` 章、`sec:` 节、`fig:` 图、`tab:` 表、`eq:` 式、`thm:` 定理、`def:` 定义、`alg:` 算法、`lst:` 代码

## 15.3 中文自动引用：`\autoref`（**实测可用**）

```latex
\usepackage{hyperref}
\def\sectionautorefname{节}
\def\subsectionautorefname{小节}
\def\figureautorefname{图}
\def\tableautorefname{表}
\def\equationautorefname{式}
\def\chapterautorefname{章}
\def\theoremautorefname{定理}
```

```latex
正文见\autoref{sec:method}、\autoref{tab:main}、\autoref{eq:model}。
```

渲染为「见节 2、表 1、式 (3.1)」，且带超链接。**实测：ctexart + hyperref + 上述 6 行汉化，两遍编译 exit 0，PDF 显示「节 1」「表 1」正确。**

注意：`\autoref` 的名字表按**计数器**取，自定义环境（如 `theorem`）需要
`\def\theoremautorefname{定理}`；没有定义的计数器会退化成 `\ref` 的裸编号。

## 15.4 `cleveref` 的坑（重要）

- 英文文档里 `\cref` 正常（`article` 类实测 exit 0）
- **`ctexart`/`ctexbook` 下 `\cref` 报 `! Extra \endcsname.`**（实测，最小用例即可复现）
- 结论：**中文文档别用 cleveref**，用 `\autoref` + 汉化（见 15.3）；确实需要「式(1.2)与图1」这种合并引用时，手写 `\autoref` 拼接即可

## 15.5 标签维护纪律

1. 每个 `\label` 紧跟在 `\caption{}`/`\section{}` **之后**，不要写在环境末尾（容易错挂）
2. 不用中文标签（`\label{图1}` 在部分宏包下失效），全用 ASCII + 前缀
3. 交付前查孤立标签与未引用标签：

```bash
grep -o '\\label{[^}]*}' *.tex | sort | uniq -d      # 重复标签
grep -o '\\ref{[^}]*}\|\\autoref{[^}]*}' *.tex | sort -u   # 被引用集合
```

4. 删章节时同步删标签，否则 `\autoref` 会指向不存在的编号（编译只剩 warning，容易漏）

## 15.6 提示语

```text
所有定理类内容用 amsthm 环境：定理/命题/引理/推论用 plain 风格，定义/例/注用 definition 风格，
按章编号（\newtheorem{theorem}{定理}[chapter]），证明用 proof 环境。
交叉引用一律 \ref/\eqref；需要「节/图/表」中文名的地方用 hyperref 的 \autoref
并在导言区 \def\sectionautorefname{节} 等汉化，不要用 cleveref（ctex 下会报 Extra \endcsname）。
标签统一 ASCII 前缀命名；改完编译两遍，确认没有 ?? 与 undefined reference。
```
