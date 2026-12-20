---
name: latex-cn-paper
description: 中文论文/报告的 LaTeX 写作规范与工具链（TEXSKILL）：17 条铁律 + 19 篇专题 references + 12 套单文件骨架 + 8 套完整模板工程（assets/templates/）+ 11 个检查脚本。写中文论文、学位论文、课程论文、期刊投稿、beamer、书籍讲义，或需要查排版规范、表格/公式/图/列表写法、编译排错与版心验收时先来这里。
---

# latex-cn-paper（TEXSKILL）

中文 LaTeX 的**可执行排版规范**：先读铁律，再查专题，最后用脚本验收。§17 条铁律都有对应的 references 章节与检查手段，§assets 是直接可编译的工程骨架，§scripts 把「看着差不多」改成「量出数字」。

## 一、铁律（违反即返工）

1. **只改格式，不改内容。** 转换/排版任务里不许增删句子、改数字、换术语、补因果。原文有病句也照排，另开一份「文字问题清单」交回。（references/prompts.md §1.1）
2. **行间公式一律 amsmath 环境。** `equation` / `equation*` / `align` / `gather`；禁 `$$…$$`，禁 `eqnarray`。行内统一 `\(…\)`，一篇里不许 `$…$` 与 `\(…\)` 混用。（math.md §5.1–5.2）
3. **表示数值或量的分数一律 `\frac`**，行内也一样（textstyle 不撑行距）。只剩命名与中文并列可以用斜线：`L_0/L_1`、ISTA/FISTA、先验/正则化。（math.md；skill-notes L19）
4. **行间公式后面跟文字，必须空一行**，后面的文字才是新的缩进段。中句续写不能只补空行——先改写公式前的引导句，让公式成为一句的结尾。（math.md、theorems.md §6；skill-notes L25）
5. **表格一律 tabularray 的 `longtblr` + 三线表**；跨页要在导言区把续页提示中文化（`\DefTblrTemplate{conthead-text}{default}{（续）}`）；表格不得越出版心，宽表先 `\small` 再 `\arraystretch{0.92}`。（tables.md §2.1–2.7）
6. **表题在表上方，图题在图下方**；表、图、算法都要在正文里被点名：每个 `\label{fig:/tab:/alg:}` 至少一处浮动体外的 `\ref`，且首引在浮动体之前。漏点名时优先把浮动体挪到已引用它的那段之后，**不要硬加句子**（实测补 1.5 行会把下一节挤到新页）。（figures.md §3.7、tables.md §2.7；skill-notes L21/L23）
7. **图用 PGFPlots/TikZ 画，图内不重复图题、标签不压线**；图件按 600 dpi 出，正文里只写「图说明了什么」，不写「本图用 xx 绘制」。（figures.md §3.2–3.5 §3.8）
8. **列表缩进一次设好**：`\setlist[itemize]{labelindent=2em,labelsep=0.5em,leftmargin=*}`；enumerate **不能**用 `leftmargin=*`（「10.」会被推到「1.」左边），改 `labelwidth=1.5em,leftmargin=4em,align=left`；列表结束必须空一行再接正文，否则那段首行顶格。（lists.md §4.1；skill-notes L18）
9. **定理类环境的「头」缩进先定方向，全章只出现一个值**：A 顶格（70.9 pt）或 B 2 em（92.7 pt），由 `\newtheoremstyle` 第 4 个参数决定，`proof` 配 `\itemindent`。允许按环境细分（如「注」单开 remarkpar），但不许同一环境逐处不同。盒内「体」是普通段落，本就该 2 em——盒内公式后紧跟文字顶格，是铁律 4 没做到，不是环境缩进错。（theorems.md §2–§6；skill-notes L20/L24）
10. **算法用 ruled 版式 + Step 步骤**：`\floatstyle{ruled}` + `\restylefloat{algorithm}` + `\numberwithin{algorithm}{chapter}`（算法 1.1），步骤用 `\newlist{algsteps}{enumerate}{1}` 且 `label=\textbf{Step \arabic*}`，位置 `[htbp]` 不用 `[H]`。**坑**：`\@fs@pre` 由 float.sty 排版浮动体时才定义，导言区只改它会报 undefined → 整份重定义 `\fs@ruled`。（code.md §14.3、§14.7；skill-notes L22）
11. **数学里的标点与长数字串**：载 `\usepackage{icomma}` 治「逗号硬占位」（实测逗号后空隙 3.24→1.32 pt）；`(11.111,22.222,33.333)` 这种长数字串在 `\(…\)` 里不可断行，改写文本模式。**不要**为这两件事换 unicode-math。（math.md；skill-notes L26）
12. **参考文献走 GB/T 7714**：`\usepackage{gbt7714}` + `\bibliographystyle{gbt7714-numerical}`。**坑**：gbt7714 自带 `\bibstyle`，再写 `\bibliographystyle` 会被 bibtex 报 `Illegal, another \bibstyle command` ——只留一条。编译顺序 `xelatex → bibtex → xelatex → xelatex`。（bibliography.md）
13. **版心必须量，不许目测**：交付前三件套——`check_margins.py`（文字层左右）、`check_bounds.py`（288 dpi 墨迹，图表不豁免）、`check_text_on_line.py`（斜线/曲线压字）。容差 1.5 pt（xeCJK 行末全角标点压缩正常溢出约 1.2 pt）。（delivery.md §16.5）
14. **交付前日志三查**：`check.py` 扫 `!` 错误、undefined Reference/Citation、Missing character；再看字体嵌入（投稿必查）与交付清单。（delivery.md §16.3–16.6）
15. **beamer 三点最容易被打回**：字号别小于 `\small`、别把整段正文搬上胶片、每页只讲一件事；配色用主题别自调 RGB。（beamer.md §13.4）
16. **期刊/报告的格式先落成参数再写正文**：题目、作者、摘要字数、关键词、中图分类号、页数上限、页边距、字体字号，逐项对到导言区宏包参数上，不靠正文手调。（journal.md §11.1–11.6）
17. **摘要只有一个事实源**，字号行距按学校/期刊规范；中文字体要能在 Windows 与 Linux 都编过（`ctex` 的 `fontset=` 显式给定，不要依赖默认）。（typography.md §6.7–6.11、thesis.md §17.2）

> 这 17 条的原文清单在 2026-11-08 的机器清理中丢失，本表按 `references/*.md` 的章节与项目 `docs/skill-notes.md` 的 L17–L26 逐条复原（2026-11-18）。条文与 references 一一对应，可回溯。

## 二、按任务查专题（references/，19 篇）

| 你要做的事 | 读哪篇 |
| --- | --- |
| Markdown/Word 稿转 LaTeX、给 AI 下转换指令 | `prompts.md` |
| 三线表、跨页表、量表题表 | `tables.md` |
| 图、子图、多面板、图内标签 | `figures.md` |
| 列表、编号、圈号、接续编号 | `lists.md` + `lists-prompts.md` |
| 公式、化学式、单位、定理、交叉引用 | `math.md` |
| 页面/字号/行距/页眉/目录/摘要 | `typography.md` |
| 参考文献与 bibtex | `bibliography.md` |
| 报错、编译流水线、交付清单 | `pitfalls.md` + `delivery.md` |
| LaTeX→Word、文件树、BibTeX 命令行 | `tools.md` |
| 书/讲义工程、分文件 | `book.md` |
| 期刊投稿、大赛报告格式 | `journal.md` / `report.md` |
| 数学建模竞赛模板 | `contest.md` |
| 幻灯片 | `beamer.md` |
| 代码与算法排版 | `code.md` |
| 学位论文（含盲审版） | `thesis.md` |
| 找成套模板（课程论文 / 长篇报告 / 英文期刊 / 双栏 / beamer / Elegant 系） | `templates.md` |

## 三、工程骨架（assets/）

| 文件 | 用途 | 编译 |
| --- | --- | --- |
| `course-paper.tex` | 中文课程论文/小论文（ctexart + gbt7714 + 五级列表） | xelatex ×2，78.5 KB |
| `thesis-skeleton.tex` + `thesis-preamble.tex` + `chapters/` | 学位论文多文件工程（ctexbook，导言区单独成文件） | xelatex ×2，74.3 KB |
| `chapters/ch1-standalone.tex` / `ch2-standalone.tex` | 单章预览套壳（本机 subfiles 不可用，见 §五） | xelatex |
| `figures-pgfplots-template.tex` | 单图 + 子图 PGFPlots 模板 | xelatex |
| `figures-pgfplots-panels.tex` | groupplots 双面板/四面板 | xelatex ×2，36.5 KB |
| `lists-demo.tex` / `lists-mix-demo.tex` / `lists-options-demo.tex` / `lists-recipes-demo.tex` | 列表五种用法：五级编号、混合嵌套、参数微调、现成配方（zhlist/steplist/circlist/tightlist） | xelatex ×2 |
| `preamble.tex` | 通用导言区（可直接 `\input`） | 作为导言区实测 22.7 KB |
| `refs.bib` | GB/T 7714 示例库 | 配 bibtex 全链条通过 |
| `book-skeleton/` | 书/讲义分文件骨架（main + stys + chapters） | xelatex ×2，5 页 |
| `latexmkrc` | latexmk 一键编译配置 | — |

用法：把需要的文件复制到工作目录再改，**不要**直接改技能里的原件。

### 3.1 通用模板模块（assets/templates/，8 套完整工程，均编译通过）

| 目录 | 场景 | 引擎 |
| --- | --- | --- |
| 01_中文课程论文 | 课程论文/小论文（ctexart + gbt7714） | xelatex + bibtex |
| 02_中文长篇报告 | 竞赛报告/结题报告（ctexrep 分章，正大杯同款版式） | xelatex + bibtex |
| 03_英文期刊_elsarticle | Elsevier 投稿 | pdflatex + bibtex |
| 04_英文双栏_IEEEtran | IEEE 双栏 | pdflatex + bibtex |
| 05_中文汇报_beamer | 中文答辩/汇报 16:9（ctexbeamer + Madrid） | xelatex |
| 06_ElegantPaper_中文论文 | 想直接好看的论文（Overleaf 同源） | xelatex + bibtex |
| 07_ElegantNote_讲义笔记 | 讲义/读书笔记/实验记录 | xelatex |
| 08_工程学术报告体系 | DSH 项目工程/技术报告默认主模板（无指定模板时用 `latex-standard`；另有 `latex-lite` / `latex-research`） | xelatex + bibtex |

- 单文件幻灯片骨架：assets/beamer-16x9.tex（与 05 同源）。
- 每套模板目录都带成品 PDF 作排版参照；选型、编译命令、验证记录见 references/templates.md。
- **DSH 项目报告没有指定模板时，默认用 08_工程学术报告体系 的 `latex-standard`**（轻量报告用 `latex-lite`，研究型用 `latex-research`）；08 三档的 `preamble.tex` 末尾保留 `\ctexset{punct=plain}`（防行末标点悬挂出版心）。
- 这套模块原为独立技能 tex-templates，2026-11-18 整体并入；tex-templates 现仅作指针，不存模板。

## 四、脚本（scripts/，11 个）

| 脚本 | 判据 | 退出码 |
| --- | --- | --- |
| `precheck.py` | 编译前静态：无 `\documentclass`、`$$`、`\eqnarray`、begin/end 不配对 → FAIL；`\[`、行内 `$`、固定 `width=..cm`、浮动体缺 label → WARN（`--strict` 转 FAIL） | 0/1 |
| `check.py` | 日志体检：`!` 错误、undefined Reference/Citation、Missing character → FAIL；Font Warning、Overfull/Underfull → WARN | 0/1 |
| `check_margins.py` | 文字层 span 不得越过左右版心（容差 1.5 pt）；`--vertical --edge 1.0` 才查上下压纸边 | 0/1 |
| `check_bounds.py` | 288 dpi 墨迹版心，图/表/线条不豁免 | 0/1 |
| `check_text_on_line.py` | 斜线/曲线压字：贝塞尔 8 段采样 + Liang–Barsky 判交；近水平/近竖直排除 | 0/1 |
| `check_figrefs.py` | 每个 fig:/tab:/alg: 标签必须被浮动体外 `\ref` 引用，且首引在浮动体之前 | 0/1 |
| `check_disp_text.py` | 行间公式后紧跟正文（没空行）逐处列出 | 0/1 |
| `check_ink_margin.py` | 旧版左右墨迹检查（硬编码 70.87/524.41 pt，保留兼容） | 0/1 |
| `gen_figlist.py` | 按目录生成图清单 | 0 |
| `build.sh` | 一键 `xelatex → bibtex → xelatex ×2` + 三查 | — |
| `selfcheck.py` | 技能自检：文件齐套 + 每个 .py 能 `--help` + SKILL.md frontmatter | 0/1 |

所有 `.py` 都支持 `-h/--help`。**双向验证过**：正例通过、故意做坏的文件能报出对应 FAIL（见 §六）。

## 五、本机环境坑（2026-11-18 实测，先看再动手）

1. **`subfiles` 类在本机 TeX Live 2025 不可用**：`\documentclass[../main.tex]{subfiles}` 触发 `LaTeX hooks Error: Missing \PopDefaultHookLabel` 与 `The label 'subfiles' was pushed but never popped`（仍出 PDF，但 exit=1）。→ 章节文件只放正文，单章预览用 `*-standalone.tex` 套一层 `\documentclass` + `\input{../thesis-preamble}`。
2. **`-output-directory=<新目录>` 失效**（`! I can't write on file 'xxx.log'.` / `! Emergency stop`）。→ 一切编译都在临时副本里原地跑，别指望输出到别的目录。
3. **`remember picture, overlay` 必须编译两遍**才定位；只编一遍时坐标会落到纸外（实测线段 `(94.9,-619.6)→(706.9,172.4)`），压字检查器自然抓不到——这是测试件的问题，不是检查器的。
4. PowerShell 控制台中文乱码，但文件本身 UTF-8 正常；`python -c` 传含引号的长脚本容易被吃掉引号，**写成 .py 文件再跑**。
5. 解释器用 `C:\python\python3-12.3\python.exe`（PyMuPDF 1.28.2 在它下面）。

## 六、验收记录（别信「应该没问题」）

- 正例：`course-paper.tex` 3 页，`check_margins` 左右 0.00/0.00 pt、`check_bounds` 0.12/0.00 pt、`check_text_on_line` 参与判定 0 条 → 三项全过。
- 反例：`bad-print.tex`（`\hspace*{-3cm}` + 整页斜线，编译两遍）→ `check_margins` 报「左越界 73.04 pt」、`check_bounds` 报「左越界 70.87 pt」、`check_text_on_line` 报「线段角度 62.0° 压住『一行被强制向左越出』」。
- 日志：`\undefinedcmd` 测试件被 `check.py` 报 `L666 Undefined control sequence`，退出 1。
- 静态：`bad-style.tex`（无 documentclass + `$$` ×2 + `\begin{eqnarray}` + 少一个 `\end{itemize}`）4 条 FAIL 全中。
- 资产：12 项逐一 xelatex 编译，exit 0；`book-skeleton` 5 页；`refs.bib` 配 bibtex 全链条通过。

## 七、工作流（照这个顺序做）

1. 读任务：是转换、润色、新建还是修既有稿？**只改格式不改内容**（铁律 1）。
2. 选骨架：凡需要新选或替换模板，**同时检索 Overleaf 官方模板库与本地 `assets/templates/`，记录比较后选型**。已有指定模板且无需替换时，沿用现有工程。按 [模板选型与入库约定](references/templates.md) 在项目副本中试编。
3. 定参数：页边距、字号、行距、标题层级、参考文献样式先落到导言区（铁律 16）。
4. 写正文：公式（铁律 2–4）、表（铁律 5）、图（铁律 6–7）、列表（铁律 8）、定理（铁律 9）、算法（铁律 10）按条走。
5. 编译：临时副本原地 `xelatex`；有参考文献按 `xelatex → bibtex → xelatex ×2`。
6. 三查：`precheck.py` → `check.py` → 版心三件套（`check_margins` / `check_bounds` / `check_text_on_line`）→ `check_figrefs.py` / `check_disp_text.py`。
7. 交付：报告页数、体积、每项检查的实际数字；有未通过项就写清楚哪项、多少 pt、为什么不改。
8. 模板沉淀：**实际采用线上模板的项目，通过交付验收后须将通用版本归入本地 TEXSKILL**。按 [模板选型与入库约定](references/templates.md) 独立复编并更新模板索引，留存入库路径与检查结果。

## 八、恢复日志（2026-11-18）

本技能原名 **TEXSKILL**，路径 `C:\Users\34054\.dsh\skills\latex-cn-paper\`（187 行 SKILL.md / 17–18 references / 7 scripts / 14 assets）。2026-11-08 机器清理时目录消失，会话也被删（打捞库 `E:\py\workbuddy  consult\dsh-salvage` 里查无此技能）。

重建来源：
- `E:\py\毕设接单\数字视觉ppt\tex提示语\`（2026-10-25 的人读归档）：`10_提示语库/` 17 篇 → 本技能 references（原文逐字保留，每篇首行标注恢复来源）；`30_原始归档/` 21 份 → 结构参考。
- `E:\py\毕设接单\数字视觉ppt\tools\`：build.sh、gen_figlist.py、check_figrefs.py、check_disp_text.py、check_ink_margin.py 五个脚本原样迁入。
- `E:\py\毕设接单\数字视觉ppt\docs\skill-notes.md`（L1–L26 原始教训）与 `docs\plan\07-execution-record.md`（§9.3–§9.10 铁律演进）：复原铁律 8、12、13、14、15、16 与新增 17 的判据。
- 新增 6 个脚本（check.py / check_margins.py / check_bounds.py / check_text_on_line.py / precheck.py / selfcheck.py）与 6 个资产（figures-pgfplots-panels、lists-mix/options/recipes-demo、chapters 四件、thesis-preamble），补齐归档记载的「scripts 十一件 / assets 12」。

未复原项（如实记录）：`check_bounds/check_margins/check_text_on_line/check/precheck/selfcheck` 六个脚本的原始实现已不可得，现为按 references 判据重写；原 SKILL.md 的条文措辞不可得，铁律按 references 章节与 skill-notes 复原。

## 九、变更日志

- 2026-11-18 19:20 并入通用模板模块：tex-templates 的 7 套模板整目录迁入 assets/templates/，新增 references/templates.md 与 assets/beamer-16x9.tex；tex-templates 改为指针技能（避免两份漂移）。自检与编译验证记录见 references/templates.md §四。
- 2026-12-19 并入 08_工程学术报告体系（latex-lite / latex-standard / latex-research 三档，源自 DSH 项目「工程学术报告体系」）：三档均以 latexmk 复编并通过 TEXSKILL 检查（research 0 错 2 项 Underfull WARN），验证记录见 references/templates.md §四。
