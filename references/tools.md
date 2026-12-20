> 恢复来源：J_TeX 归档 10_提示语库/09_工具链_LaTeX转Word与BibTeX.md（2026-10-25，原文逐字保留）。
> 2026-11-18 由归档重建 latex-cn-paper（TEXSKILL）时回填。

# 09 · 工具链：LaTeX → Word、BibTeX、文件树

> 来源：归档 `23_latex转word.md`、`22_cmd命令行bibtex导入文献.md`、`20_市调_格式要求.md`。
> 用途：交稿要 docx、或要把 LaTeX 论文改成 Word 送审时用。

## 9.1 LaTeX → Word（pandoc）

最简（保留公式编号、分节编号、图题「图」「表」）：

```bash
pandoc "document.tex" \
  --from=latex --to=docx --standalone \
  --filter pandoc-crossref \
  -M chapters=true -M autoEqnLabels=true \
  -M figureTitle="图" -M tableTitle="表" -M listingTitle="代码" \
  --citeproc --number-sections --toc --toc-depth=3 --wrap=none \
  --resource-path="latex;latex/figures" \
  --reference-doc="学校论文模板.docx" \
  --extract-media="media" \
  -o "document.docx"
```

关键参数：

| 参数 | 作用 |
|---|---|
| `--reference-doc` | 用学校模板决定样式（字体、标题层级、页边距） |
| `--filter pandoc-crossref` | 让 `\ref{}`/`\label{}` 在 docx 里继续可用 |
| `-M chapters=true -M figureTitle=图` | 分章编号 + 中文题注前缀 |
| `-M autoEqnLabels=true` | 公式自动编号 |
| `--extract-media` | 把图片抽到目录，避免 docx 内嵌丢失 |
| `--resource-path` | 图片查找路径，**用分号分隔**（Windows） |

注意事项：

- pandoc 转换的是**结构**不是排版：`longtblr` 三线表会退化成普通表，跨页续表需在 Word 里重设
- 数学公式转成 OMML，复杂宏（`\newcommand` 自定义命令）可能失败 → 转换前用 `\def` 展开或替换成标准写法
- 转换后必须打开 Word 检查：题注是否重复、公式是否乱码、图表是否压边

## 9.2 BibTeX 在 Windows 命令行

```bat
cd /d D:\py\py\毕设接单\xxx\latex     :: 切盘必须用 /d
xelatex main
bibtex main
xelatex main
xelatex main
```

`cd` 到另一个盘只改该盘的当前目录，不切活动驱动器——这是"`cd` 了但提示符还在 C:\" 的原因。

## 9.3 让 AI 先看文件树（避免虚构图片路径）

```text
下面是我创建的文件夹的文件树，图片只从里面取，缺失的先问我：
（粘贴 PowerShell: tree /F /A "D:\py\py\..." 的输出）
```

## 9.4 提示语

```text
把这份 latex 用 pandoc 转成 docx，套用我给的学校模板（--reference-doc），
保留分节编号、图表编号与公式编号（pandoc-crossref + autoEqnLabels），
图片用 --extract-media 抽出来；给出完整命令并说明转换后会丢哪些排版（如 longtblr 跨页续表），
转完你自己打开 docx 检查题注、公式、图表压边三处。
```
