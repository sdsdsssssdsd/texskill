# 工程学术报告 LaTeX 模板 · Standard（标准项目报告）

适用：需要完整工程学术论证链的项目报告（技术方案、研发总结、试点报告）。
结构：五章骨架——引言 → 相关工作 → 需求与设计 → 验证 → 结论；附录含复现步骤。

## 文件说明

| 路径 | 作用 |
| --- | --- |
| `main.tex` | 唯一入口：装配元数据、导言区、前置部分、章节与参考文献 |
| `metadata.tex` | 可替换的项目参数（标题、编号、版本、作者、关键词等） |
| `preamble.tex` | 版式与宏包（A4、ctexrep、Fandol、tabularray、gbt7714、fancyhdr） |
| `latexmkrc` | XeLaTeX + BibTeX，产物写到 `build/` |
| `frontmatter/` | 标题页、中英文摘要 |
| `chapters/ch01`–`ch05` | 五章正文，每章一个文件 |
| `tables/example-table.tex` | 被 `\input` 的三线表示例 |
| `figures/example-figure.pdf` | 矢量示例图 |
| `bibliography/references.bib` | 唯一文献库（6 条示例文献） |
| `appendices/A-reproduce.tex` | 复现步骤 |
| `dist/TPL-STD-MAIN-v1.0.pdf` | 编译成功的示例 PDF（14 页） |

## 构建

```powershell
# 方式一：直接 latexmk
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
# 方式二：走体系构建驱动（clean build + 清单 + 回执 + 日志分析）
python -X utf8 ../../../40-工具/latex_build.py .
```

最小示例即本模板本身：`main.tex` 可直接编译；示例表、图、公式均带 `\label` 并在正文引用，演示交叉引用与 manifest 追溯。替换 `metadata.tex` 与各章内容后即可用于真实项目，示例数字为合成演示数据。

## 写作约定（摘自规范 09/10）

- 图表公式必须有 `\label` 且在正文至少一次 `\ref`；不用"图 3/表 12"硬编码编号。
- 表用 `tabularray` + `booktabs` 三线表；宽表放进 `adjustbox`/`resizebox`；行间公式用 `equation`/`align`，不使用 `$$...$$`。
- 参考文献走 BibTeX，正文 `\cite` 与 `.bib` 双向闭环；不写 TODO/TBD。
- 摘要与摘要英文必须并存；样例/合成数据须显式声明。
