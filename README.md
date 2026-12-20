# latex-cn-paper（TEXSKILL）

中文 LaTeX 的**可执行排版规范**：17 条铁律 + 19 篇专题 references + 12 套单文件骨架 + 8 套完整模板工程 + 11 个检查脚本。
主文件见 `SKILL.md`。

## 30 秒上手

1. 复制骨架：把 assets/course-paper.tex（或 thesis-skeleton.tex）拷到工作目录；要成套模板就从 assets/templates/ 整目录复制。
2. 编译：`xelatex main.tex` 两遍；有参考文献按 `xelatex → bibtex → xelatex ×2`。
3. 体检（全部 exit 0 才算交付）：
   - `python scripts/precheck.py main.tex`
   - `python scripts/check.py main.log`
   - `python scripts/check_margins.py main.pdf`
   - `python scripts/check_bounds.py main.pdf`
   - `python scripts/check_text_on_line.py main.pdf`
   - `python scripts/check_figrefs.py main.tex --pdf main.pdf`
4. 有 FAIL 就按输出改，别目测。

## 目录

- `SKILL.md` —— 17 条铁律 + 专题索引 + 本机环境坑 + 工作流 + 恢复日志
- `references/` —— 19 篇专题，按任务查（索引见 SKILL.md §二）；模板选型见 templates.md
- `assets/` —— 12 套单文件骨架 + templates/ 下 8 套完整模板工程（含成品 PDF），均实测编译通过（状态表见 assets/README.md）
- `scripts/` —— 11 个检查/构建脚本，全部支持 `-h`

## 脚本速查

| 脚本 | 什么时候用 | 通过标准 |
| --- | --- | --- |
| `precheck.py` | 编译前 | 无 FAIL；`--strict` 时无 WARN |
| `check.py` | 每次编译后 | 错误 0 / 未定义 0 / 缺字 0 |
| `check_margins.py` | 交付前 | 左右越界 ≤ 1.5 pt |
| `check_bounds.py` | 交付前（图多必查） | 墨迹不出版心 |
| `check_text_on_line.py` | 有 TikZ/PGFPlots | 无斜线压字 |
| `check_figrefs.py` | 有图/表/算法 | 每个标签都有浮动体外 `\ref` |
| `check_disp_text.py` | 公式多的稿 | 行间公式后无紧贴正文 |
| `selfcheck.py` | 改完技能后 | 文件齐套 + 脚本可跑 |

解释器：`C:\python\python3-12.3\python.exe`（PyMuPDF 1.28.2）。

## 状态（2026-11-18 重建）

- references 18 篇：来源 `E:\py\毕设接单\数字视觉ppt\tex提示语\10_提示语库\`，原文逐字保留，每篇首行标注恢复来源。
- assets 12 项：全部 xelatex 编译 exit 0（course-paper 78.5 KB、thesis-skeleton 74.3 KB、book-skeleton 5 页、refs.bib 配 bibtex 全链条通过）。
- scripts 11 个：双向验证（正例通过；故意做坏的 `bad-print.tex` 报左越界 73.04 pt，墨迹 70.87 pt，压字命中「一行被强制向左越出」）。
- 已知限制：本机 `subfiles` 类不可用（改用 `*-standalone.tex` 套壳）；`-output-directory` 失效（必须原地编译）；`remember picture` 必须编译两遍。

## 模板模块（2026-11-18 并入）

- assets/templates/ 8 套完整工程：中文课程论文、中文长篇报告（正大杯版式）、英文 elsarticle、英文 IEEEtran、中文 beamer 16:9、ElegantPaper、ElegantNote、工程学术报告体系（08，DSH 项目默认主模板）；每套带成品 PDF。
- 选型表、编译命令、验证记录：references/templates.md。
- 原 tex-templates 技能保留为指针（SKILL.md 指向本模块），模板只有这一份权威副本。
