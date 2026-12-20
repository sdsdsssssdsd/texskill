> 恢复来源：J_TeX 归档 10_提示语库/07_参考文献与GB7714.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 07 · 参考文献（GB/T 7714）

> 来源：TEXSKILL `references/bibliography.md` + 归档 `22_cmd命令行bibtex导入文献.md`。
> 一句话：**gbt7714 宏包 + BibTeX，编译顺序 xelatex → bibtex → xelatex → xelatex。**

## 7.1 方案

```latex
\usepackage{gbt7714}
…
\bibliographystyle{gbt7714-numerical}   % 顺序编码制（多数学校）
%\bibliographystyle{gbt7714-author-year} % 著者-出版年制
\bibliography{refs}
```

## 7.2 bib 条目

```bib
@book{yalta,
  author    = {SIPRI},
  title     = {The Problem of Chemical and Biological Warfare},
  address   = {Stockholm},
  publisher = {Almqvist and Wiksell},
  year      = {1971},
  language  = {english},
}
@misc{opcw,
  author   = {{Organisation for the Prohibition of Chemical Weapons}},
  title    = {Annual Report},
  year     = {2023},
  url      = {https://www.opcw.org},
  language = {english},
}
```

- `language = {english}` / `{chinese}` 决定输出时的大小写与 `[M]`、`[EB/OL]` 处理
- 机构作者用**双层花括号** `{{…}}`，否则被拆成姓/名
- 中文条目格式 `[1] 张三. 题名[M]. 北京: 出版社, 2020.` 由宏包自动生成，不手写

## 7.3 编译顺序

```
xelatex → bibtex → xelatex → xelatex
```

少跑一遍会出现 `[?]` 或目录页码不对。`scripts/build.sh` 已封装（见 `08_编译排错与交付自检.md`）。

## 7.4 坑

| 现象 | 原因 | 修 |
|---|---|---|
| 显示 `[?]` | 没跑 bibtex，或 `\cite` 的键 bib 里没有 | 跑 bibtex，核对键名 |
| 参考文献不出现 | 漏 `\bibliography{}` 或 `\bibliographystyle{}` | 补上 |
| 编号乱序 | BibTeX 按引用顺序编号 | 正文引用顺序即编号顺序 |
| 中文乱码 | 用了 pdflatex | 必须 xelatex |
| bibtex 报 `I couldn't open database file` | `\bibliography{}` 路径相对 main.tex | 写相对 main 的路径 |

## 7.5 Windows 命令行的常见坑（来自归档 22）

`cmd.exe` 里 `cd` 到**另一个盘**的目录只改该盘的当前目录，不切换活动驱动器：

```bat
cd /d D:\py\py\毕设接单\...      :: 用 /d 才能真正切盘
:: 或者
D:
cd D:\py\py\毕设接单\...
```

PowerShell 里没有这个问题。跑 bibtex 时若报找不到 `.aux`，多半是没切到含 main.tex 的目录。

## 7.6 提示语

```text
参考文献用 gbt7714 宏包 + BibTeX 顺序编码制（gbt7714-numerical），
正文引用一律 \cite，文末列全；机构作者用双花括号；中文条目 language=chinese。
改完按 xelatex → bibtex → xelatex → xelatex 跑一遍，确认没有 [?] 和 undefined reference。
```
