# 08 工程学术报告体系（三档可编译 LaTeX 模板）

来源：DSH 项目「工程学术报告体系」（`E:\dsh项目报告体系\工程学术报告体系`），2026-12-19 内化到 TEXSKILL。本目录是 TEXSKILL 的登记副本，原件仍在项目 `20-模板/00-主报告/`。

适用：需要正式 PDF 的工程/技术报告（研发总结、技术方案、试点报告、评测报告），且项目没有指定其他模板时，默认用本模块的 `latex-standard`。

## 一、三个变体

| 目录 | 适用 | 结构 | 成品页数 | 文件数（不含 main.pdf） |
| --- | --- | --- | --- | --- |
| `latex-lite` | 8–12 页轻量报告、阶段总结 | 单章：问题—方法—验证—结论；1 图 1 表 1 公式 | 8 | 15 |
| `latex-standard` | 标准项目报告（默认） | 五章：引言 → 相关工作 → 需求与设计 → 验证 → 结论 | 14 | 19 |
| `latex-research` | 研究型报告（预研、算法/评测） | 七章：引言 → 相关工作 → 研究问题与假设 → 方法 → 实验设计 → 结果与讨论 → 有效性威胁与结论 | 18 | 24 |

每个变体自带 `main.pdf`（与项目 `dist/TPL-*.pdf` 同一次构建的成品，供排版对照）。

## 二、目录结构（三个变体一致）

| 路径 | 作用 |
| --- | --- |
| `main.tex` | 唯一入口：元数据 → 导言区 → 前置部分 → 章节 → 参考文献 → 附录 |
| `metadata.tex` | 项目参数：标题、副标题、文档编号、版本、状态、日期、作者、单位、密级、项目、页眉、主题、中英文关键词 |
| `preamble.tex` | 版式与宏包：A4、ctexrep（fontset=fandol）、geometry、tabularray+booktabs、gbt7714、fancyhdr、adjustbox、enumitem、hyperref |
| `latexmkrc` | XeLaTeX + BibTeX，产物写到 `build/` |
| `frontmatter/` | `titlepage.tex`、`abstract-zh.tex`、`abstract-en.tex` |
| `chapters/` | 正文章节（lite 1 个文件，standard 5 个，research 7 个） |
| `tables/`、`figures/` | 被 `\input` / `\includegraphics` 的示例表与示例矢量图 |
| `bibliography/references.bib` | 唯一文献库（示例条目） |
| `appendices/` | 附录（标准版 1 个；研究型 2 个） |
| `README.md` | 对应变体的文件说明与写作约定 |
| `main.pdf` | 编译成品参照 |

## 三、构建

在变体目录内（或复制到项目后的 `latex/` 目录内）：

```powershell
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

需要 XeLaTeX、BibTeX、ctex（fontset=fandol）与 TeX Live 中的 tabularray、gbt7714、fancyhdr、adjustbox、enumitem、xurl 等宏包；本机 TeX Live 2025 实测通过。输出 `build/main.pdf`。

**不要直接改技能目录中的原件**：整目录复制到项目后再改。项目侧还可用 `40-工具/init_project.py` 或 `40-工具/latex_build.py` 生成/构建（完整规范与机器校验在项目仓库，不在本模块内）。

## 四、改写为真实报告

1. 改 `metadata.tex`：标题、编号、版本、作者、单位、日期、关键词等，去掉模板占位值。
2. 改 `frontmatter/abstract-zh.tex` 与 `abstract-en.tex`：中英文摘要并存。
3. 改 `chapters/`、`tables/`、`figures/`、`appendices/`：每个图、表、公式带 `\label` 并在正文用 `\ref`/`\eqref` 引用一次；表用 tabularray 三线表，宽表用 adjustbox/resizebox；行间公式用 equation/align。
4. 改 `bibliography/references.bib`，正文 `\cite` 与 bib 条目双向闭环。
5. `preamble.tex` 末尾的 `\ctexset{punct=plain}` 必须保留：否则行末全角标点会悬挂出版心，`check_margins.py` 会在 1.5pt 容差下报越界。
6. 模板内数字均为合成示例数据；真实报告须替换为项目自身证据。

## 五、复编与验证记录（2026-12-19）

从干净副本（不含 build/dist）以 latexmk 编译并运行 TEXSKILL 检查：

| 变体 | 编译 | 页数 | check.py | precheck(main.tex) | check_margins（2.65cm） | check_bounds | 压字 | figrefs | disp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| latex-lite | exit 0 | 8 | 0 错 0 警 | 通过 | 通过（0.00pt） | 通过 | 通过 | 2 浮动体全通过 | 0 处 |
| latex-standard | exit 0 | 14 | 0 错 0 警 | 通过 | 通过（0.00pt） | 通过 | 通过 | 2 浮动体全通过 | 0 处 |
| latex-research | exit 0 | 18 | 0 错（2 项 Underfull WARN） | 通过 | 通过（0.00pt） | 通过 | 通过 | 4 浮动体全通过 | 0 处 |

项目侧 `latex_build.py` 同时通过：错误 0、警告 0、lint HIGH 0 / MEDIUM 0、Overfull 0。

## 六、来源与许可

本模块为 DSH 项目「工程学术报告体系」自建模板（无上游第三方模板或样式文件），示例图与示例表由项目 `40-工具/make_template_figures.py` 等生成。规范全文（12 份规范、43 条机器校验规则、样例项目）在 `E:\dsh项目报告体系\工程学术报告体系`。
