> 恢复来源：J_TeX 归档 10_提示语库/17_学位论文.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 17 · 学位论文（本科 / 硕士）

> 说明：各校格式文件差异很大，本文件给**通用结构与对接方法**，具体数字以本校《学位论文撰写规范》为准。
> 一句话：**先看学校有没有 .cls/Word 模板；有就套，没有就用 ctexbook 自建骨架（见 10）。**

## 17.1 标准结构（顺序不能乱）

```
封面
独创性声明 / 使用授权书
中文摘要（含关键词）
英文摘要（Abstract / Keywords）
目录
（图目录、表目录 —— 学校要求时加）
主要符号表（理工科常见）
第 1 章 绪论
  1.1 研究背景与意义
  1.2 国内外研究现状
  1.3 研究内容与技术路线
  …
第 2–5 章 主体
结论与展望
参考文献
致谢
附录（代码、数据、证明）
攻读学位期间成果（论文/专利）
```

## 17.2 常见排版参数（用来对照本校规范）

| 项 | 常见值 | 备注 |
|---|---|---|
| 纸张 | A4，双面打印 | 单面交电子版时可开 `oneside` |
| 页边距 | 上 2.5–3.0、下 2.5、左 3.0–3.5（装订边更宽）、右 2.5 cm | 左宽右窄是为了装订 |
| 正文字号 | 小四（12pt），行距 1.5 倍 | 见 `06_排版基线.md` |
| 一级标题 | 三号或小三黑体，居中 | 章起新页 |
| 页眉 | 章标题或「XX大学硕士学位论文」 | 常要求奇数页章名、偶数页论文名 |
| 页码 | 摘要/目录用罗马数字，正文从 1 开始阿拉伯数字 | `\frontmatter` / `\mainmatter` |
| 参考文献 | GB/T 7714，顺序编码制 | 见 `07_参考文献与GB7714.md` |

双面 + 奇偶页眉的最小配置：

```latex
\documentclass[zihao=-4,twoside,openany]{ctexbook}
\usepackage[a4paper,top=2.8cm,bottom=2.5cm,left=3.2cm,right=2.5cm]{geometry}
\usepackage{fancyhdr}
\pagestyle{fancy}\fancyhf{}
\fancyhead[LE]{\small\leftmark}          % 偶数页（左页）章名
\fancyhead[RO]{\small\rightmark}         % 奇数页（右页）节名
\fancyfoot[LE,RO]{\small\thepage}
\renewcommand{\headrulewidth}{0.4pt}
```

## 17.3 摘要页模板（中英文各一页）

```latex
\chapter*{摘\quad 要}
\addcontentsline{toc}{chapter}{摘要}
\markboth{摘要}{摘要}

本文第一段……（首行缩进 2 字符，2—4 段）

\vspace{0.4cm}
{\heiti 关键词：}甲；乙；丙

\newpage
\chapter*{Abstract}
\addcontentsline{toc}{chapter}{Abstract}
\markboth{Abstract}{Abstract}

This thesis …（首行同样缩进 2 字符，2—4 段）

\vspace{0.4cm}
{\heiti\bfseries Keywords:} A; B; C
```

英文标签必须 `\heiti\bfseries`（`\heiti` 对拉丁字母无效，见 `06_排版基线.md` §6.7）。

## 17.4 与学校模板对接的三种情况

| 学校给的是 | 做法 |
|---|---|
| `.cls`（如 `xxxthsis.cls`） | 直接用：`\documentclass{xxxthsis}`，按其 README 填元数据；**不要改 .cls** |
| Word 模板 + 规范文档 | 用 ctexbook 自建（见 `10_书籍与讲义工程.md`），逐条对照规范核字号/页边距/页眉 |
| 只有 PDF 样例 | 量出参数（页面、版心、字号、行距），用 `geometry`+`\zihao`+`\ctexset` 复刻 |

## 17.5 盲审版（送审前必做）

- 删除：封面姓名/学号、致谢（部分学校要求删）、页眉学校名、成果页
- 检查：PDF 元数据标题/作者（`pdfinfo` 可看）、图片里的姓名水印、代码注释里的个人信息
- 做法：同一份源文件加一个开关，避免维护两套：

```latex
\newif\ifblind
\blindtrue      % 送审版；正式版改 \blindfalse
\ifblind
  \author{匿名}
\else
  \author{张三}
\fi
```

## 17.6 提交前清单

- [ ] 结构顺序与本校规范一致（声明页、摘要、目录、正文、参考文献、致谢、附录）
- [ ] 页边距、字号、行距、页眉页脚逐条对照
- [ ] 图表编号连续、题注位置正确（表上、图下）
- [ ] 参考文献编号连续、正文都有引用
- [ ] 目录页码与正文一致（编两遍以上）
- [ ] 字体全部嵌入（`pdffonts`）
- [ ] 盲审版个人信息清干净
- [ ] 查重版/正式版分开导出（查重通常要 docx 或 PDF 去图）

## 17.7 提示语

```text
按下面这份学位论文规范做排版：ctexbook（zihao=-4，twoside），
页边距上 2.8/下 2.5/左 3.2/右 2.5cm，正文小四 1.5 倍行距；
摘要/目录用罗马页码，正文从 1 开始；奇偶页页眉分别为章名/节名；
表题在上、图题在下；参考文献 GB/T 7714 顺序编码制。
先给完整可编译的主文件与章节子文件结构，跑两遍编译，再逐项对照清单核对。
另外准备一个 \ifblind 开关：送审版去掉姓名、学号、致谢和学校名。
```
