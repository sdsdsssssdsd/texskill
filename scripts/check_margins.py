#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""版心核查（文字层）：逐行文字 span 不得越过左右版心；可选查上下是否压到纸边。

用法:
    python scripts/check_margins.py build/main.pdf
    python scripts/check_margins.py build/main.pdf --margin 2.5
    python scripts/check_margins.py build/main.pdf --left 3.0 --right 2.5      # 学位论文装订线
    python scripts/check_margins.py build/main.pdf --vertical --edge 1.0       # 再查上下压纸边
    python scripts/check_margins.py build/main.pdf --auto                      # 以内容包围盒当版心

为什么默认不查上下:
  页眉、页脚本来就排在上下页边距里（geometry 的 headheight/headsep），按版心判上下会全本误报。
  上下方向真正的缺陷是「内容压到纸边、印不出来」，所以 --vertical 用「离纸边 < --edge cm」判。

判据: 越界量 > ALLOW(1.5pt) 记 FAIL。容差来源: xeCJK 行末全角标点压缩正常溢出约 1.2pt。
退出码: 0 通过；1 有越界；2 参数错。
"""
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

try:
    import pymupdf as fitz
except ImportError:                                   # 兼容旧版 PyMuPDF
    import fitz

CM = 72.0 / 2.54
ALLOW = 1.5


def parse_args(argv):
    o = {"pdf": None, "margin": 2.5, "left": None, "right": None,
         "vertical": False, "edge": 1.0, "auto": False, "top": None, "bottom": None}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--auto":
            o["auto"] = True
        elif a == "--vertical":
            o["vertical"] = True
        elif a in ("--margin", "--left", "--right", "--top", "--bottom", "--edge"):
            o[a.lstrip("-")] = float(argv[i + 1])
            i += 1
        elif not a.startswith("-"):
            o["pdf"] = a
        i += 1
    return o


def h_area(page, o):
    w = page.rect.width
    m = o["margin"] * CM
    left = (o["left"] if o["left"] is not None else o["margin"]) * CM
    right = (o["right"] if o["right"] is not None else o["margin"]) * CM
    return left, w - right


def text_area(page, o):
    blocks = [b for b in page.get_text("blocks") if b[4].strip()]
    if not blocks:
        return None
    x0 = min(b[0] for b in blocks)
    y0 = min(b[1] for b in blocks)
    x1 = max(b[2] for b in blocks)
    y1 = max(b[3] for b in blocks)
    return x0 - 0.5, y0 - 0.5, x1 + 0.5, y1 + 0.5


def main():
    o = parse_args(sys.argv[1:])
    if not o["pdf"]:
        print("用法: python scripts/check_margins.py <pdf> [--margin 2.5 | --left/--right] [--vertical --edge 1.0] [--auto]")
        return 2
    doc = fitz.open(o["pdf"])
    fails = []
    worst = {"左": 0.0, "右": 0.0, "上": 0.0, "下": 0.0}
    for pno in range(len(doc)):
        page = doc[pno]
        if o["auto"]:
            area = text_area(page, o)
            if area is None:
                continue
            left, top, right, bottom = area
            vtop = (o["top"] if o["top"] is not None else top / CM)
            vbot = (o["bottom"] if o["bottom"] is not None else (page.rect.height - bottom) / CM)
        else:
            left, right = h_area(page, o)
            vtop = (o["top"] if o["top"] is not None else o["margin"])
            vbot = (o["bottom"] if o["bottom"] is not None else o["margin"])
        for b in page.get_text("dict")["blocks"]:
            if b.get("type", 0) != 0:
                continue
            for line in b["lines"]:
                for span in line["spans"]:
                    if not span["text"].strip():
                        continue
                    sx0, sy0, sx1, sy1 = span["bbox"]
                    d = {"左": left - sx0, "右": sx1 - right}
                    for side, val in d.items():
                        worst[side] = max(worst[side], val)
                        if val > ALLOW:
                            fails.append((pno + 1, side, round(val, 2), span["text"][:26]))
                    if o["vertical"]:
                        edge = o["edge"] * CM
                        dv = {"上": (edge - sy0) if not o["auto"] else (vtop * CM - sy0),
                              "下": (sy1 - (page.rect.height - edge)) if not o["auto"] else (sy1 - (page.rect.height - vbot * CM))}
                        for side, val in dv.items():
                            worst[side] = max(worst[side], val)
                            if val > ALLOW:
                                fails.append((pno + 1, side, round(val, 2), span["text"][:26]))
    print("== %s：%d 页%s" % (o["pdf"], len(doc), "（含上下，按离纸边 %.1f cm 判）" % o["edge"] if o["vertical"] else "（只查左右）"))
    if o["vertical"]:
        print("   最深溢出：左 %.2f / 右 %.2f / 上 %.2f / 下 %.2f pt（容差 %.1f）"
              % (worst["左"], worst["右"], worst["上"], worst["下"], ALLOW))
    else:
        print("   最深溢出：左 %.2f / 右 %.2f pt（容差 %.1f）" % (worst["左"], worst["右"], ALLOW))
    if fails:
        for f in fails[:12]:
            print("   FAIL p%d %s 越界 %.2f pt  %s" % (f[0], f[1], f[2], f[3]))
        if len(fails) > 12:
            print("   … 其余 %d 处" % (len(fails) - 12))
        print("版心核查失败：%d 处越界" % len(fails))
        return 1
    print("版心核查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
