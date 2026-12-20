#!/usr/bin/env bash
# 一键编译：全本 + 单章预览，并把 PDF 拷到 output/
# 用法：bash tools/build.sh
set -euo pipefail
cd "$(dirname "$0")/.."

latexmk -interaction=nonstopmode -halt-on-error main.tex
latexmk -interaction=nonstopmode -halt-on-error preview.tex

# 图件引用检查：每张图都要在正文中被引用，且首引在浮动体之前（latex-cn-paper 铁律 14）
for f in chapters/*.tex; do
  python tools/check_figrefs.py "$f" --aux "build/chapters/$(basename "$f" .tex).aux"
done

# 公式检查：行间公式后紧跟正文要补空行，否则后文顶格（latex-cn-paper 铁律 16）
for f in chapters/*.tex; do
  python tools/check_disp_text.py "$f"
done

# 版心核查：墨迹是否越过左右版心（允许 1.5 pt 行末标点压缩）
python tools/check_ink_margin.py build/preview.pdf build/main.pdf

mkdir -p output
cp build/main.pdf    "output/图像处理讲义-全本.pdf"
cp build/preview.pdf "output/图像处理讲义-单章预览.pdf"
echo "完成：output/图像处理讲义-全本.pdf, output/图像处理讲义-单章预览.pdf"
