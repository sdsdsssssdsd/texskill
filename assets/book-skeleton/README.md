# book-skeleton —— 书籍 / 讲义骨架

2026-11-18 由 J_TeX 归档（10_书籍与讲义工程、21_书籍大模板_文件结构）重建，已实测
xelatex 两遍 exit 0。

## 结构

    book-skeleton/
    ├─ main.tex              入口：只 \usepackage{stys/myconfig} + \include 章节
    ├─ stys/myconfig.sty     全部宏包与全局样式（唯一要改的配置点）
    ├─ chapters/chap01.tex   章文件（只写内容）
    └─ README.md             本文件

## 用法

1. 复制整个目录改名，改掉 \title / \author。
2 每章一个 chapters/chapNN.tex，main.tex 里 \include{chapters/chapNN}。
3. 编译：xelatex main.tex 跑两遍（目录/交叉引用需要第二遍），或 latexmk -xelatex main.tex。

## 为什么这样拆

- 配置集中在 myconfig.sty：换书只换内容，排版不走样。
- 章文件不带 \documentclass：单独编译需要 subfiles，本书骨架用 \include 更稳。
- 续页中文化写在 myconfig.sty：tabularray 的模板变体必须是 default，写 normal 会静默失效。

## 已知边界

- 未包含封面/扉页：不同出版社模板差异大，等拿到模板再套（见 references/book.md 的「封面解耦」）。
- 页眉用 \leftmark/\rightmark，章节标题过长会在页眉溢出，必要时用 \chapter[短标题]{长标题}。
