> 恢复来源：J_TeX 归档 10_提示语库/14_代码与算法排版.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 14 · 代码与算法排版

> 实测环境：TeX Live 2025；`listings` 含中文注释编译通过并渲染正常；`algorithm`/`algpseudocode` 已在书籍骨架里实测；`minted`/`algorithm2e` 本机已安装（minted 需 `-shell-escape`）。
> 一句话：**默认用 listings（不依赖 Python），中文注释不会挂；minted 好看但要求 shell-escape，交付前先问环境。**

## 14.1 代码块：listings（推荐默认）

```latex
\usepackage{listings}
\usepackage{xcolor}
\lstset{
  basicstyle=\ttfamily\small,
  breaklines=true,              % 长行自动折行
  frame=single,                 % 边框（要三线感可用 frame=tb）
  numbers=left, numberstyle=\tiny\color{gray},
  keywordstyle=\color{blue},
  commentstyle=\color{gray},
  stringstyle=\color{red!70!black},
  showstringspaces=false,
  columns=fullflexible,         % 中文不挤字
  keepspaces=true,
  extendedchars=false,          % 中文交给 xeCJK，不要 listings 自己处理
}

\begin{lstlisting}[language=Python, caption={平方函数}, label={lst:sq}]
def f(x):
    return x ** 2  # 中文注释可以直接写
\end{lstlisting}
```

- `language=Python/C/C++/Matlab/Java` 等内置；没有的语言用 `language={}` 当纯文本
- **中文注释**：`extendedchars=false` + xeCJK 即可，不要加 `\lstset{inputencoding=utf8}`（xelatex 下会打架）
- 引用代码：`代码~\ref{lst:sq}`（需要 caption/label，用 `captionpos=b` 让题注在下）

## 14.2 代码块：minted（可选，需 shell-escape）

```latex
\usepackage{minted}
\begin{minted}[linenos, frame=single, fontsize=\small]{python}
def f(x):
    return x ** 2
\end{minted}
```

编译必须：

```bash
xelatex -shell-escape main.tex
```

**限制**：需要 Python + pygments（`pip install pygments`）；投稿系统/他人机器常不允许 `-shell-escape`。交付给外部时默认用 listings。

## 14.3 算法伪代码：algorithm + algpseudocode（书籍/论文通用）

```latex
\usepackage{algorithm}
\usepackage{algpseudocode}
\floatname{algorithm}{算法}
\renewcommand{\algorithmicrequire}{\textbf{输入:}}
\renewcommand{\algorithmicensure}{\textbf{输出:}}

\begin{algorithm}[H]
\caption{正交匹配追踪（OMP）}\label{alg:omp}
\begin{algorithmic}[1]
\Require 字典 $\Phi$, 观测 $g$, 稀疏度 $K$
\Ensure 系数 $\alpha$, 支撑集 $S$
\State $S\gets\varnothing$, $r\gets g$
\For{$k=1$ \textbf{to} $K$}
  \State $j\gets\argmax_i |\langle \Phi_i, r\rangle|$
  \State $S\gets S\cup\{j\}$；在 $S$ 上最小二乘得 $\alpha_S$
  \State $r\gets g-\Phi_S\alpha_S$
\EndFor
\end{algorithmic}
\end{algorithm}
```

要点：

- `[H]` 需要 `float` 宏包；不写 `[H]` 就让它浮动
- 行号 `[1]`；`\Require/\Ensure` 必须重定义才是中文「输入/输出」
- 数学符号一律放 `$…$`，`\gets` 比 `=` 更像赋值
- 一页放不下的算法拆成「主流程 + 子过程」两个算法

## 14.4 算法伪代码：algorithm2e（可选，风格不同）

```latex
\usepackage[ruled,vlined,linesnumbered]{algorithm2e}
\begin{algorithm}[H]
\caption{梯度下降}\label{alg:gd}
\KwIn{初值 $x_0$, 步长 $\eta$, 迭代数 $T$}
\KwOut{$x_T$}
\For{$t=1$ \KwTo $T$}{
  $x_t \gets x_{t-1} - \eta \nabla f(x_{t-1})$\;
}
\end{algorithm}
```

与 `algorithm+algpseudocode` 二选一，**不要混用**（两份 `algorithm` 环境会冲突）。

## 14.5 不用宏包的极简方案

只要几行代码、不想引宏包时：

```latex
\begin{quote}\ttfamily\small
def f(x):\\
\quad return x ** 2
\end{quote}
```

或 beamer 里用 `semiverbatim`。缺点：没有行号/高亮/折行。

## 14.6 提示语

```text
把文中的代码块统一用 listings 排版：\ttfamily\small、breaklines、行号在左、
中文注释保留（extendedchars=false）、长行自动折行；每个代码块加 caption 与 label，
正文用 \ref 引用。算法伪代码用 algorithm + algpseudocode，输入输出重定义为「输入:/输出:」，
行号从 1 开始，数学符号用 $…$。给出完整可编译代码并跑两遍编译。
```

## 14.7 坑

| 现象 | 原因 | 修 |
|---|---|---|
| 中文注释变方块/乱码 | 让 listings 处理中文 | `extendedchars=false`，中文交给 xeCJK |
| 代码溢出右边 | 没开折行 | `breaklines=true` 或 `columns=fullflexible` |
| `minted` 报 `You must invoke LaTeX with the -shell-escape flag` | 没加参数 | `xelatex -shell-escape` |
| 算法编号「Algorithm 1」 | 没重定义 `\floatname` | `\floatname{algorithm}{算法}` |
| 两份算法环境冲突 | 同时加载 algorithm2e 与 algorithm | 二选一 |
