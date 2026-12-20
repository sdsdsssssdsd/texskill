# 通用模板模块（templates/，8 套完整工程）

本模块于 2026-11-18 从独立技能 tex-templates 整体并入 latex-cn-paper，**唯一权威副本在这里**（tex-templates 已改为指针，不再存模板，避免两份漂移）。

前七套模板 2026-11-18 用 latexmk 实测编译通过；08 工程学术报告体系 2026-12-19 复编通过（见 §四）。各自带成品 PDF 作排版参照。用法：整目录复制到工作目录再改，不要直接改技能里的原件。

## 〇、模板选型与入库约定

1. **两处对照。** 新选或替换模板时，同时查 [Overleaf 官方模板库](https://www.overleaf.com/gallery) 与本地 `assets/templates/`，按文档场景及适用格式、中文字体与本地引擎、图表和附录需求比较。选型记录包含两处的候选、来源、版本、线上访问日期、取舍理由和试编结果；某处无合适结果或不可达时如实记录。
2. **选前核实许可。** 采用线上模板前，查作者和源代码许可，确认允许本地归档与预期复用，再把模板复制到项目目录适配。许可不明或不支持入库时，保留来源供参考，另选可归档的模板。
3. **用后内化。** 项目报告验收后，在实际维护的 `latex-cn-paper/assets/templates/` 下新增独立模板目录。使用通用样例替换项目正文、身份信息、真实数据和私有资产；保留必要的类文件、样式和可再用资源，注明上游链接、作者、版本、访问日期、许可证、适配改动、依赖与编译命令。
4. **复编再登记。** 从入库目录的干净副本独立编译并运行适用的 TEXSKILL 检查，留示例 PDF 和验证结果。更新本页选型表以及实际使用的宿主目录索引；已有同源同版模板时更新其可复用适配记录，避免再存一份。记录入库路径和验证结果，未复编通过的模板不列为可用。

## 一、选哪一套

| 编号 / 目录 | 场景 | 文档类与引擎 | 文件数 | 参照 PDF |
| --- | --- | --- | --- | --- |
| 01_中文课程论文 | 课程论文、小论文、课程报告 | ctexart + gbt7714，xelatex + bibtex | 3 | main.pdf |
| 02_中文长篇报告 | 竞赛报告、项目结题、多章长文（正大杯同款版式） | ctexrep + subfiles 章节，xelatex + bibtex | 14 | main.pdf |
| 03_英文期刊_elsarticle | Elsevier 期刊投稿 | elsarticle，pdflatex + bibtex | 4 | main.pdf |
| 04_英文双栏_IEEEtran | IEEE 会议/期刊双栏 | IEEEtran，pdflatex + bibtex | 3 | main.pdf |
| 05_中文汇报_beamer | 中文答辩/汇报幻灯片 16:9 | ctexbeamer + Madrid，xelatex | 4 | main.pdf |
| 06_ElegantPaper_中文论文 | 想直接好看的论文（Overleaf 同源） | elegantpaper.cls，xelatex + bibtex | 8 | elegantpaper-cn.pdf |
| 07_ElegantNote_讲义笔记 | 讲义、读书笔记、实验记录 | elegantnote.cls，xelatex | 11 | elegantnote-cn.pdf |
| 08_工程学术报告体系 | DSH 项目工程/技术报告默认主模板：无指定模板用 latex-standard；轻量单章用 latex-lite，研究型七章用 latex-research | ctexrep + gbt7714，xelatex + bibtex（latexmkrc 产物 build/） | 15 / 19 / 24（三档） | main.pdf（三档各一份：8 / 14 / 18 页） |

另有单文件骨架 assets/beamer-16x9.tex（与 05 同源，适合只想要一页幻灯片起步时直接复制）。

## 二、编译命令

全部在模板目录内原地编译（本机 -output-directory 会失效，见 SKILL.md §五.2）：

1. 中文 01 / 02：latexmk -xelatex main.tex；有参考文献时 latexmk 会自动跑 bibtex。
2. 英文 03 / 04：latexmk -pdf main.tex。
3. 幻灯片 05 与 07：latexmk -xelatex main.tex。
4. 06：latexmk -xelatex elegantpaper-cn.tex（英文版同名 -en）。
5. 08（三档）：在变体目录内 `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`。
6. 清中间文件：latexmk -c。

## 三、与主技能的分工

- 要规范（铁律、表格、图、公式、列表、版心验收）→ 回 SKILL.md 与对应 references。
- 要一个能跑的起点 → 从这里整目录复制。
- 要检查交付 → scripts/precheck.py、check.py 与三件套版心检查；模板里的成品 PDF 可作为“应该长这样”的对照。

## 四、验证记录（2026-11-18）

| 模板 | 编译结果 | 成品 |
| --- | --- | --- |
| 01 中文课程论文 | exit 0（xelatex + bibtex） | main.pdf 87 KB |
| 02 中文长篇报告 | exit 0（六章 + 参考文献） | main.pdf 157 KB |
| 03 elsarticle | exit 0 | main.pdf 201 KB |
| 04 IEEEtran | exit 0 | main.pdf 116 KB |
| 05 ctexbeamer | exit 0 | main.pdf 97 KB |
| 06 ElegantPaper | exit 0 | elegantpaper-cn.pdf 238 KB |
| 07 ElegantNote | exit 0 | elegantnote-cn.pdf 331 KB |
| 08 工程学术报告体系（lite / standard / research） | exit 0（latexmk，三档；TeX Live 2025，2026-12-19） | main.pdf 8 / 14 / 18 页（148 / 223 / 291 KB） |

08 三档 2026-12-19 另过 TEXSKILL 检查：precheck、check.py（0 错；research 2 项 Underfull WARN）、check_margins（--margin 2.65，0.00pt）、check_bounds、check_text_on_line、check_figrefs、check_disp_text 全部 exit 0；项目侧 latex_build.py 错误 0 / 警告 0 / lint HIGH 0 / Overfull 0。

已知坑：01 里 gbt7714 自带 bibstyle，不要再写 bibliographystyle，否则 bibtex 报 Illegal, another bibstyle command（已在该模板中删除该行）。

## 五、来源与许可

01–05 为本机自建于 2026-11-18（02 的版式取自 2027 市调项目的正大杯标准模板）。08 为 DSH 项目「工程学术报告体系」自建模板（无上游第三方模板或样式文件），2026-12-19 内化；规范与工具仍在项目 `E:\dsh项目报告体系\工程学术报告体系`。06 / 07 取自 GitHub ElegantLaTeX/ElegantPaper 与 ElegantNote 的 master 分支（作者自述已上传 Overleaf），目录内保留 GPL-3.0 License 原文。
