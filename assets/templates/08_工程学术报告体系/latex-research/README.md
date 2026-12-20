# 工程学术报告 LaTeX 模板 · Research（研究型项目报告）

适用：需要研究型论证的项目报告（算法/系统研究、技术预研、评测报告）。
结构：七章——引言 → 相关工作 → 研究问题与假设 → 方法与设计 → 实验设计 → 结果与讨论 → 有效性威胁与结论；两个附录（符号与术语、复现信息）。

## 文件说明

| 路径 | 作用 |
| --- | --- |
| `main.tex` | 唯一入口（正文、参考文献、附录装配） |
| `metadata.tex` | 可替换的项目参数（标题、编号、版本、作者、关键词） |
| `preamble.tex` | 与 Standard 相同的版式与宏包 |
| `latexmkrc` | XeLaTeX + BibTeX，产物 `build/` |
| `frontmatter/` | 标题页与中英文摘要 |
| `chapters/ch01`–`ch07` | 七章正文 |
| `tables/related-table.tex`、`setup-table.tex`、`results-table.tex` | 三张示例三线表 |
| `figures/example-figure.pdf` | 四组配置对比示例图（矢量） |
| `bibliography/references.bib` | 13 条示例文献，正文全部引用 |
| `appendices/A-notation.tex`、`B-reproduce.tex` | 符号表与复现信息 |
| `dist/TPL-RES-MAIN-v1.0.pdf` | 编译成功 PDF |

## 构建

```powershell
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
python -X utf8 ../../../40-工具/latex_build.py .
```

## 示例要素对照

- 公式 2 个（`eq:score`、`eq:rrf`），正文均以 `\eqref` 引用；
- 表 3 张（`tab:related`、`tab:setup`、`tab:results`），图 1 张（`fig:results`），均有 `\label` 且正文引用；
- 摘要含中英文版本与关键词；标题页含"模板声明：合成样例"；
- 研究问题给出可证伪判据（提升阈值 + 95% 置信区间 + 延迟/成本约束），结论章回到 RQ 编号。

示例数字为合成演示数据；替换 `metadata.tex` 与各章内容后即可用于真实项目，并按《规范 09》验收。
