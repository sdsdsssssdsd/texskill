> 恢复来源：J_TeX 归档 10_提示语库/12_竞赛论文模板.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 12 · 数学建模竞赛论文模板

> 来源：归档 `04_README.md`（51mcm 模板）、`10_2025第六届华数杯竞赛论文模板.md`、`15_latex提示语.md`（cumcmthesis）、`01_g1.md`。
> 用途：国赛/美赛/华数杯/五一赛等竞赛论文的排版与「模板不可乱改」纪律。

## 12.1 常用三类模板

| 模板 | 基类 | 特点 | 什么时候用 |
|---|---|---|---|
| `cumcmthesis` | article | 国赛官方推荐；`\tihao`、`\baominghao`、`\membera/b/c`、`\supervisor` 元数据；`withoutpreface` 去承诺页 | 全国大学生数学建模竞赛 |
| 51mcm-latex | article | 五一数学建模竞赛官方推荐，专注内容 | 五一赛 |
| 华数杯模板 | article | 首页参赛信息表 + 摘要 + 正文，规范细 | 华数杯 |

## 12.2 cumcmthesis 导言区（常用配置）

```latex
%! TEX program = xelatex
\PassOptionsToPackage{quiet}{xeCJK}
\documentclass[withoutpreface,bwprint]{cumcmthesis}

\usepackage{etoolbox}
\BeforeBeginEnvironment{tabular}{\zihao{-5}}      % 表格内统一小五
\usepackage[numbers,sort&compress]{natbib}         % 文献：按引用顺序、合并连续
\usepackage[framemethod=TikZ]{mdframed}
\usepackage{url}
\usepackage{subcaption}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{R}{>{\raggedleft\arraybackslash}X}
\newcolumntype{L}{>{\raggedright\arraybackslash}X}

\title{}\tihao{}\baominghao{}\schoolname{}
\membera{}\memberb{}\memberc{}\supervisor{}
\yearinput{}
```

## 12.3 竞赛论文的硬性格式（华数杯为例，可类推）

- **首页**：参赛信息表 + 标题 + 关键词 + 摘要，摘要不能超过首页
- **页码**：每页页脚中部，阿拉伯数字从「1」连续编号，从首页开始
- **字号**：摘要与正文宋体小四、单倍行距
- **正文篇幅**：原则上不超过 20 页
- **不设目录**
- **正文与附录不得出现页眉**，也不得出现任何显示身份与学校的信息
- **参考文献另起一页**，按正文引用次序编号；引用书籍要标页码
  - 书籍：作者. 书名. 出版地: 出版社, 出版年.
  - 期刊：作者. 论文名. 杂志名, 卷期号: 起止页码, 出版年.
  - 网络：作者. 资源标题. 网址, 访问时间.
- **附录另起一页**，页数不限；写明软件名、命令与全部源程序；赛题原始数据不必写入

## 12.4 从材料直接写全文的提示语

```text
按下面的模板规范，根据材料写一份中文论文解决 A 题。
每个公式的代码格式严格如下：$$
J=\int_{0}^{\infty}\left(\frac{x}{e^x-1}\right)^2 dx
$$，行内用 $J=\ldots$。
遇到这种粘连的坏公式 Jv=LNAkT[1+Hs−vv0(Hs−H∞)]，
必须转化为 $$J_v = L N_A k T \left[1 + H_s - \frac{v}{v_0}(H_s - H_\infty)\right]$$。
章节安排：1 引言（问题综述）2 问题一 3 问题二 4 问题三 5 问题四 6 总结 参考文献 附录。
模型变量做成变量表，公式推导做成推导表；引用文献时标注序号。
```

要点：**先给公式的「正确写法样例」**，再点名「粘连公式必须重排」——这是竞赛转写里最高频的错误来源（`J_v` 被粘成 `Jv=LNAkT[...]`，下标与希腊字母全丢）。

## 12.5 图片与文件树

竞赛论文的图常放在 `figures/`，且素材可能不在同一台机器的同一路径。规矩：

```text
图片只插入下面文件树中真实存在的文件，不要虚构路径；图片用 [H] 紧跟文本。
（粘贴 tree /F /A 输出）
```

见 `30_原始归档/01_g1.md`、`19_企业战略管理_14提示语.md` 的原始写法。

## 12.6 不要做的事

- **不要改模板导言区**（除非明确要求）：竞赛模板的页边距、承诺页、编号由组委会规定
- 不要给竞赛论文加目录（多数赛制明确不设）
- 不要在页眉写学校/姓名/队号（会判违规）
- 不要把附录堆到正文前；附录另起一页
- 不要用 pdflatex 编中文模板

## 12.7 提示语

```text
用 cumcmthesis 模板（xelatex）排这篇竞赛论文：不改模板导言区，表格内用 \zihao{-5}，
文献 natbib(numbers,sort&compress)，正文不设目录、页眉不写身份信息，
参考文献另起一页按引用顺序编号，附录另起一页放完整源程序。
先跑两遍编译确认零报错，再把 PDF 每页扫一遍看有无越界与孤行。
```
