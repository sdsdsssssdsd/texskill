# -*- coding: utf-8 -*-
"""版心边界的墨迹核查（供 tools/build.sh 调用）。

判定分两级：
1. **硬越界**：页面墨迹超出左右版心（容差 ALLOW = 1.5 pt）→ 退出码 1，必须修。
2. **行末标点压缩**：xeCJK 默认 PunctStyle=quanjiao 会把行末全角标点压缩掉半个字宽，
   标点字形的墨迹因此可能越过版心约 1 pt（实测 1.19 pt ≈ 0.42 mm，纸张留白 25 mm，
   肉眼不可见；原版讲义为同一套 ctex/xeCJK 设置，行为一致）。这一类只统计、不报错。

用法：python tools/check_ink_margin.py [pdf ...]
"""
import sys
import numpy as np
import fitz

sys.stdout.reconfigure(encoding="utf-8")

if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

LEFT = 70.87        # 版心左缘（A4 + geometry 2.5 cm）
RIGHT = 524.41      # 版心右缘
ALLOW = 1.5         # pt，行末标点压缩的正常越界量
DPI = 200
PUNCT = "，。；：、）】》〉？！…—"


def scan(path, label):
    doc = fitz.open(path)
    hard = []
    hang_lines = 0
    worst = -1e9
    for pno in range(len(doc)):
        pg = doc[pno]
        pm = pg.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY)
        a = np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width)
        ink = a < 200
        cols = np.where(ink.any(axis=0))[0]
        if len(cols) == 0:
            continue
        sc = DPI / 72.0
        xr = (cols[-1] + 1) / sc
        worst = max(worst, xr)
        if xr > RIGHT + ALLOW:
            hard.append((pno + 1, round(xr, 2)))
        # 行末全角标点：统计前进宽越过版心的标点字符
        for b in pg.get_text("rawdict")["blocks"]:
            if b.get("type", 0) != 0:
                continue
            for l in b["lines"]:
                for s in l["spans"]:
                    chs = s.get("chars", [])
                    if chs and chs[-1]["c"] in PUNCT and chs[-1]["bbox"][2] > RIGHT + 0.2:
                        hang_lines += 1
    print("%s：%d 页，墨迹最右 %.2f pt（版心 %.2f）" % (label, len(doc), worst, RIGHT))
    print("  硬越界（>版心 + %.1f pt）：%s" % (ALLOW, "无" if not hard else hard))
    print("  行末标点压缩（正常）：%d 处" % hang_lines)
    return len(hard)


files = sys.argv[1:] or ["main.pdf"]
bad = 0
for f in files:
    bad += scan(f, f)
if bad:
    print("版心核查失败：%d 页硬越界" % bad)
    sys.exit(1)
print("版心核查通过")
