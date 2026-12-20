#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""版心核查（墨迹层，288 dpi）：图、表、线条一并算，图表不豁免。

用法:
    python scripts/check_bounds.py build/main.pdf
    python scripts/check_bounds.py build/main.pdf --dpi 288 --margin 2.5 --tol 1.5
    python scripts/check_bounds.py build/main.pdf --vertical --edge 1.0     # 再查上下压纸边

与 check_margins.py 的分工:
  check_margins.py  只看文字层 span，快，能指出是哪一行越界；
  check_bounds.py   渲染成位图量墨迹，能抓图片/TikZ/表格线越界（文字层看不见的东西），
                    代价约 0.2 s/页，用作最终交付门。
为什么不默认查上下: 页眉页脚本就排在页边距里；--vertical 用「离纸边不足 --edge cm」判压边。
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
except ImportError:
    import fitz

CM = 72.0 / 2.54


def main():
    argv = sys.argv[1:]
    pdf = None
    dpi = 288
    margin = 2.5
    tol = 1.5
    ink_max = 200
    vertical = False
    edge = 1.0
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--vertical":
            vertical = True
        elif a == "--dpi":
            dpi = int(argv[i + 1]); i += 1
        elif a == "--margin":
            margin = float(argv[i + 1]); i += 1
        elif a == "--tol":
            tol = float(argv[i + 1]); i += 1
        elif a == "--ink":
            ink_max = int(argv[i + 1]); i += 1
        elif a == "--edge":
            edge = float(argv[i + 1]); i += 1
        elif not a.startswith("-"):
            pdf = a
        i += 1
    if not pdf:
        print("用法: python scripts/check_bounds.py <pdf> [--dpi 288] [--margin 2.5] [--tol 1.5] [--vertical --edge 1.0]")
        return 2

    doc = fitz.open(pdf)
    m = margin * CM
    fails = []
    worst = {"左": 0.0, "右": 0.0, "上": 0.0, "下": 0.0}
    for pno in range(len(doc)):
        page = doc[pno]
        pm = page.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY)
        w, h = pm.width, pm.height
        buf = pm.samples
        sc = 72.0 / dpi
        left = right = top = bottom = None
        for y in range(h):
            row = buf[y * w:(y + 1) * w]
            for x in range(w):
                if row[x] < ink_max:
                    if top is None:
                        top = y
                    bottom = y
                    if left is None or x < left:
                        left = x
                    if right is None or x > right:
                        right = x
        if top is None:
            continue
        d = {"左": m - left * sc, "右": right * sc - (page.rect.width - m)}
        if vertical:
            d["上"] = edge * CM - top * sc
            d["下"] = bottom * sc - (page.rect.height - edge * CM)
        for side, val in d.items():
            worst[side] = max(worst[side], val)
            if val > tol:
                fails.append((pno + 1, side, round(val, 2)))
    print("== %s：%d 页，%d dpi 墨迹法（版心左右边距 %.1f cm%s）"
          % (pdf, len(doc), dpi, margin, "，上下按离纸边 %.1f cm 判" % edge if vertical else "，只查左右"))
    if vertical:
        print("   最深溢出：左 %.2f / 右 %.2f / 上 %.2f / 下 %.2f pt（容差 %.1f）"
              % (worst["左"], worst["右"], worst["上"], worst["下"], tol))
    else:
        print("   最深溢出：左 %.2f / 右 %.2f pt（容差 %.1f）" % (worst["左"], worst["右"], tol))
    if fails:
        for f in fails[:12]:
            print("   FAIL p%d %s 越界 %.2f pt" % f)
        if len(fails) > 12:
            print("   … 其余 %d 处" % (len(fails) - 12))
        print("墨迹版心核查失败：%d 页越界（图、表、线条不豁免）" % len({f[0] for f in fails}))
        return 1
    print("墨迹版心核查通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
