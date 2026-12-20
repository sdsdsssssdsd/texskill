# 工程学术报告 LaTeX 模板 · Lite（轻量单章报告）

适用：8–12 页的轻量报告（阶段总结、周报、小型技术方案）。
结构：单章 `ch01-report.tex` 承载问题—方法—验证—结论；一套前置部分、一张示例表、一张示例图、一个编号公式、一个附录。

## 文件说明

| 路径 | 作用 |
| --- | --- |
| `main.tex` | 唯一入口（封面 → 摘要 → 目录 → 正文 → 参考文献 → 附录） |
| `metadata.tex` | 可替换的项目参数 |
| `preamble.tex` | 与 Standard 相同的版式与宏包 |
| `latexmkrc` | XeLaTeX + BibTeX，产物 `build/` |
| `frontmatter/` | 标题页与中英文摘要 |
| `chapters/ch01-report.tex` | 正文（含表、图、公式各一） |
| `tables/example-table.tex` | 三线表示例 |
| `figures/example-figure.pdf` | 矢量示例图 |
| `bibliography/references.bib` | 2 条示例文献 |
| `appendices/A-usage.tex` | 使用说明 |
| `dist/TPL-LITE-MAIN-v1.0.pdf` | 编译成功 PDF |

## 构建

```powershell
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
python -X utf8 ../../../40-工具/latex_build.py .
```

最小示例即本模板：可直接编译。示例数字为合成演示数据；替换 `metadata.tex` 与正文即可使用。
