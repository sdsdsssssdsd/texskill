> 恢复来源：J_TeX 归档 10_提示语库/08_编译排错与交付自检.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 08 · 编译排错与交付自检

> 来源：TEXSKILL `references/pitfalls.md` + `scripts/build.sh`、`check.py`、`check_bounds.py`、`check_text_on_line.py`。
> 一句话：**改格式不编译等于没改；交付前 build.sh 零报错 + 自检清单全过。**

## 8.1 一键编译流水线

```bash
bash scripts/build.sh main.tex     # xelatex ×2（有 bibdata 时自动插 bibtex）
python scripts/check.py main.log   # 日志检查：error / undef ref / 缺字
```

四条检查脚本（TEXSKILL `scripts/`）：

| 脚本 | 查什么 |
|---|---|
| `check.py` | 日志里的 `!` 错误、undefined reference、Missing character |
| `check_bounds.py main.pdf` | 图表/公式是否越出版心（288dpi 渲染左右边距带，墨迹法） |
| `check_margins.py main.pdf` | 版心越界（默认按 A4+3.17cm 几何推算；`--auto` 才用正文行估计） |
| `check_text_on_line.py main.pdf` | 斜线/曲线是否压住文字（水平线与垂直线不报，避免表格线假阳性） |
| `gen_figlist.py main.tex -o figlist.md` | 从 caption 生成图/表清单（章内编号，algorithm 题注不计入） |

**六个脚本都做过双向验证**（正常文档 0 命中 / 故意越界被抓到），不是「跑通就算」：见 `SYNC.md` 一·补3。

## 8.2 报错对照表

**编译前**

| 现象 | 原因 | 修 |
|---|---|---|
| 中文全乱码/不显示 | 用了 pdflatex | 换 xelatex |
| `fontset` 找不到字体 | Linux 无 Windows 字体 | `fontset=fandol` 或 `fontset=ubuntu` |
| `ctexart` 未找到 | 未装 ctex | `tlmgr install ctex` |

**编译中**

| 报错 | 原因 | 修 |
|---|---|---|
| `Missing \begin{document}` | 导言区里有会排版内容的命令 | 移到 `\begin{document}` 后 |
| `\multicolumn is obsolete` | tabularray 不支持 | 改 `\SetCell[c=6]{l}` |
| `Table width is too small` | 列宽总和超 `\linewidth` | 加宽或减列，或用 `X` 列 |
| `headheight is too small` | fancyhdr 页眉超高 | `\setlength{\headheight}{15pt}` |
| `Unknown float option` | 用 `[H]` 没加载 float | `\usepackage{float}` |
| `Too many }'s` | 花括号不配对 | 从报错行往前找 |
| `Illegal unit of measure` | `width=\figscale*0.47\linewidth` 之类尺寸乘法 | 改用 `\scalebox` |
| `Environment groupplot undefined` | 忘了 `\usepgfplotslibrary{groupplots}` | 补上 |
| `Dimension too large` | tikz 用绝对年份当坐标 | 改 `(年份-1929)` |

**编译后**

| 现象 | 原因 | 修 |
|---|---|---|
| 引用显示 `??` | 少跑一遍 xelatex | 再编一遍 |
| 文献显示 `[?]` | 没跑 bibtex | 见 `07_参考文献与GB7714.md` |
| 目录页码错 | 目录是上一遍结果 | 至少编两遍 |
| Overfull hbox | 某行超宽 | >5pt 才处理 |
| 续表标记还是英文 | 变体写成 `normal` | 改 `default` |
| 表格断页无表头 | 忘了 `rowhead=1` | 加上 |
| 表格行间多线 | 写了 `hlines` | 删掉 |
| 断页处多一条收口线 | `lastfoot` 模板默认画线 | 保留或 `\SetTblrTemplate{lastfoot}{empty}` |

**longtblr 专属**

| 现象 | 原因 |
|---|---|
| 不跨页、硬挤一页 | 外层包了 `table` 浮动体 |
| 续页题注重复 | 同时用了 `caption` 键和 `\caption` |
| 表内脚注跑到页底 | 用了 `\footnote`，应改 `note{}` |

## 8.3 定位报错行

日志里 `l.123` 表示第 123 行出错，但 TeX 常在错误**之后**才报，**往前看 5–10 行**更准。

## 8.4 交付自检清单（打印出来逐条勾）

- [ ] 零 `!` 错误，零 undefined reference
- [ ] 目录页码与正文一致（编了两遍以上）
- [ ] 表格断页处有表头与「（续）」
- [ ] 图题在下、表题在上、均居中
- [ ] 图与数据来源同页
- [ ] 图表公式都在版心内（`check_bounds.py` 退出码 0）
- [ ] 图内标签不压线（`check_text_on_line.py`）
- [ ] 摘要分段、首行缩进、关键词行缩进、英文标签加粗
- [ ] 参考文献编号连续、正文都有引用
- [ ] 无 Overfull 超过 5pt 的行
- [ ] 引号无 「」、破折号无单 —

## 8.5 提示语

```text
改完先编译两遍（有 bib 就 xelatex → bibtex → xelatex ×2），
把日志里的 ! 错误、undefined reference、Missing character 全清掉；
再跑 scripts/check_bounds.py 与 check_text_on_line.py 验版心和压线；
最后按交付自检清单逐条核对，把结果贴给我，不要只说"已完成"。
```


---

> 恢复来源：J_TeX 归档 10_提示语库/16_编译工程与交付核查.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 16 · 编译工程与交付核查

> 一句话：**编译只要一条 latexmk；交付前查三件事——零错误、字体嵌入、版心不越界。**
> 实测环境：TeX Live 2025（`latexmk`、`pdffonts`、`pdftoppm` 均在 PATH）。

## 16.1 一条命令编译

```bash
latexmk -xelatex -interaction=nonstopmode -outdir=out main.tex
latexmk -c -outdir=out            # 清中间文件（保留 PDF）
```

- `-xelatex` 自动跑够遍数（含目录/引用），不用手数遍数
- `-outdir` 要求目录**已存在**：`mkdir -p out`，否则报 `I can't write on file 'main.log'`
- 有 bib 时 `latexmk` 自动插 bibtex；也可强制：`latexmk -xelatex -bibtex main.tex`

不想用 latexmk 时的手工顺序：

```
xelatex → (bibtex) → xelatex → xelatex
```

## 16.2 多文件工程

```
project/
├─ main.tex            # 只放导言区 + \include/\subfile
├─ chapters/ch01.tex   # 每章一个，首行 \chapter
├─ figs/
├─ refs.bib
└─ out/                # 编译产物，别提交
```

- 章节用 `\include{chapters/ch01}`：会分页、独立 .aux，适合大文档
- `\input{}` 不分页，适合片段
- `subfiles` 让章节能单独编译（见 `10_书籍与讲义工程.md`）
- 交付时清一次 `out/*.aux *.log *.toc *.synctex.gz`，或 `latexmk -c`

## 16.3 日志三查

```bash
grep -n "^! " out/main.log                 # 硬错误（应为空）
grep -c "LaTeX Warning: Reference" out/main.log   # 未定义引用（应为 0）
grep -c "Missing character" out/main.log   # 缺字（中文出现很危险）
```

- `l.123` 是出错行，但 TeX 常在错误**之后**才报，**往前看 5–10 行**更准
- `Overfull \hbox` >5pt 才处理；<5pt 可忽略
- `Underfull` 只影响美观，不改也行

## 16.4 字体嵌入核查（投稿必查）

```bash
pdffonts out/main.pdf
```

看 `emb` 列：全部 `yes` 才可投。出现 `no` 说明字体没嵌入，换字体或检查 `fontset`。
实测输出示例（正常）：

```
name                            type       encoding    emb  sub  uni
GZRUZC+LMRoman10-Regular        CID Type 0C Identity-H  yes  yes  yes
```

## 16.5 版面实测

```bash
pdfinfo out/main.pdf                       # 页数、页面尺寸
pdftoppm -png -r 100 out/main.pdf pg       # 逐页出图，肉眼查版式
```

- 页数、A4（595×842pt）是否与要求一致
- 图表是否压边：用 TEXSKILL 的 `scripts/check_bounds.py`
- 断页处：标题是否孤行、表格是否有表头与「（续）」

## 16.6 交付清单

- [ ] `latexmk` 收尾，零 `!` 错误
- [ ] 零 undefined reference / 零 `??`
- [ ] `pdffonts` 全部 embedded
- [ ] 页数、页面尺寸符合要求
- [ ] 目录页码与正文一致（编了两遍以上）
- [ ] 图表在版心内、题注位置正确
- [ ] 中间文件已清（`.aux .log .toc .out .synctex.gz`）
- [ ] 同目录留一份 `README`（怎么编、依赖哪些宏包/字体）

## 16.7 常见工程问题

| 现象 | 原因 | 修 |
|---|---|---|
| `I can't write on file 'main.log'` | `-outdir` 目录不存在，或文件被 PDF 阅读器占用 | 先 `mkdir -p out`；关掉占用该 PDF 的阅读器 |
| 目录页码不对 | 只编了一遍 | `latexmk` 或再编一遍 |
| 换目录后图片找不到 | 路径相对 main.tex | 统一 `\graphicspath{{figs/}}`，图片路径写相对 main |
| 参考文献 `[?]` | 没跑 bibtex | `latexmk -xelatex` 会自动跑 |
| 编译很慢 | 每次全量编 | `latexmk -pvc` 预览模式，或拆章 |
| 中文变方框 | 用了 pdflatex | 换 xelatex + `fontset` |

## 16.8 提示语

```text
用 latexmk -xelatex 一条命令编译（产物放 out/，目录先 mkdir），
编完检查：日志零 ! 错误、零 undefined reference、零 Missing character；
pdffonts 确认所有字体 emb=yes；pdfinfo 核对页数与 A4 尺寸；
再用 check_bounds.py 查图表是否越出版心。把四项检查的实际输出贴给我，不要只说"编过了"。
```
