# assets 状态表

全部实测编译（xelatex，TeX Live 2025，2026-11-18）。用法：复制到工作目录再改，不要改技能原件。

| 文件 | 体积 | 编译方式 | 备注 |
| --- | --- | --- | --- |
| `course-paper.tex` | 78.5 KB | xelatex ×2 | ctexart + gbt7714 + 五级列表 + 三线表 + PGFPlots |
| `thesis-skeleton.tex` | 74.3 KB | xelatex ×2 | ctexbook，`\input{thesis-preamble}` + `\include{chapters/ch1,ch2}` |
| `thesis-preamble.tex` | 1,784 B | 被 `\input` | 不含 `\documentclass`；geometry/amsmath/tabularray/enumitem/fancyhdr/hyperref + 续页中文化 + `\autoref` 汉化 |
| `chapters/ch1.tex` / `ch2.tex` | 756 / 879 B | 被 `\include` | 只放正文 |
| `chapters/ch1-standalone.tex` / `ch2-standalone.tex` | 420 B | xelatex | 单章预览套壳（替代不可用的 subfiles） |
| `figures-pgfplots-template.tex` | 1,847 B | xelatex | 单图 + 子图 |
| `figures-pgfplots-panels.tex` | 36.5 KB | xelatex ×2 | groupplots 2×1 与 2×2，`paper/.style` 黑框黑刻度 |
| `lists-demo.tex` | 22.6 KB | xelatex ×2 | 五级编号 + 圈号 |
| `lists-mix-demo.tex` | 34.7 KB | xelatex ×2 | 混合嵌套 |
| `lists-options-demo.tex` | 35.8 KB | xelatex ×2 | label/start/resume/enumerate*/widest/ref/shortlabels（**shortlabels 必须在载入 enumitem 时给**） |
| `lists-recipes-demo.tex` | 30 KB | xelatex ×2 | zhlist / steplist / circlist / tightlist 四个配方 |
| `preamble.tex` | 8,957 B | 作为导言区 `\input` | 产出 22.7 KB |
| `refs.bib` | 1,035 B | bibtex 全链条 | 配 `gbt7714` + `\bibliographystyle{gbt7714-numerical}`，**不要再写第二条 bibstyle** |
| `book-skeleton/` | 5 页 | xelatex ×2 | main.tex + stys/myconfig.sty + chapters/chap01.tex + README.md |
| `latexmkrc` | 126 B | latexmk | 一键配置 |
