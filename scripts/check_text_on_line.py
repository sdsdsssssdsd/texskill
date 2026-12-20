#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""斜线/曲线压字检查：真正穿过文字的斜线、曲线报错；水平/垂直线（表格线、下划线）不报。

用法:
    python scripts/check_text_on_line.py build/main.pdf
    python scripts/check_text_on_line.py build/main.pdf --min-len 10 --shrink 0.15 --debug

判据:
  把每个图形项拆成线段（贝塞尔按 8 段采样），丢掉 |dx| 或 |dy| <= 2pt 的近水平/近竖直线；
  线段长度 >= --min-len；线段与文字 span 的包围盒（四边各内缩 --shrink 比例）相交 → 命中。
退出码: 0 无命中；1 有命中（打印页码、线段方向与被打中的文字）。
"""
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

try:
    import pymupdf as fitz
except ImportError:
    import fitz


if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

def bezier_points(p0, p1, p2, p3, n=8):
    pts = []
    for k in range(n + 1):
        t = k / n
        u = 1 - t
        x = u ** 3 * p0.x + 3 * u * u * t * p1.x + 3 * u * t * t * p2.x + t ** 3 * p3.x
        y = u ** 3 * p0.y + 3 * u * u * t * p1.y + 3 * u * t * t * p2.y + t ** 3 * p3.y
        pts.append(fitz.Point(x, y))
    return pts


def segments_of(drawings):
    segs = []
    for d in drawings:
        for item in d["items"]:
            kind = item[0]
            try:
                if kind == "l":
                    segs.append((item[1], item[2]))
                elif kind == "c":
                    pts = bezier_points(item[1], item[2], item[3], item[4])
                    segs.extend(zip(pts[:-1], pts[1:]))
                elif kind == "qu":
                    q = item[1]
                    mid = fitz.Point((q.ul.x + q.ur.x) / 2, (q.ul.y + q.lr.y) / 2)
                    segs.extend([(q.ul, mid), (mid, q.lr)])
                elif kind == "re":
                    r = item[1]
                    segs.extend([(r.tl, r.tr), (r.tr, r.br), (r.br, r.bl), (r.bl, r.tl)])
            except Exception:
                continue
    return segs


def shrink_rect(r, k):
    w, h = r.width, r.height
    return fitz.Rect(r.x0 + w * k, r.y0 + h * k, r.x1 - w * k, r.y1 - h * k)


def seg_hits_rect(p, q, r):
    """Liang–Barsky：线段是否与矩形内部相交。"""
    if r.is_empty:
        return False
    dx, dy = q.x - p.x, q.y - p.y
    t0, t1 = 0.0, 1.0
    for pv, qv in ((-dx, p.x - r.x0), (dx, r.x1 - p.x), (-dy, p.y - r.y0), (dy, r.y1 - p.y)):
        if pv == 0:
            if qv < 0:
                return False
        else:
            t = qv / pv
            if pv < 0:
                if t > t1:
                    return False
                t0 = max(t0, t)
            else:
                if t < t0:
                    return False
                t1 = min(t1, t)
    return t0 <= t1


def main():
    argv = sys.argv[1:]
    pdf = None
    min_len = 10.0
    shrink = 0.15
    debug = False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--min-len":
            min_len = float(argv[i + 1]); i += 1
        elif a == "--shrink":
            shrink = float(argv[i + 1]); i += 1
        elif a == "--debug":
            debug = True
        elif not a.startswith("-"):
            pdf = a
        i += 1
    if not pdf:
        print("用法: python scripts/check_text_on_line.py <pdf> [--min-len 10] [--shrink 0.15] [--debug]")
        return 2

    doc = fitz.open(pdf)
    hits = []
    n_seg = 0
    for pno in range(len(doc)):
        page = doc[pno]
        segs = []
        import math
        for p, q in segments_of(page.get_drawings()):
            dx, dy = abs(q.x - p.x), abs(q.y - p.y)
            if dx <= 2 or dy <= 2:          # 近水平/近竖直：表格线、下划线，不报
                continue
            if math.hypot(dx, dy) < min_len:
                continue
            segs.append((p, q))
        n_seg += len(segs)
        if not segs:
            continue
        for b in page.get_text("dict")["blocks"]:
            if b.get("type", 0) != 0:
                continue
            for line in b["lines"]:
                for span in line["spans"]:
                    if not span["text"].strip():
                        continue
                    r = shrink_rect(fitz.Rect(span["bbox"]), shrink)
                    for p, q in segs:
                        if seg_hits_rect(p, q, r):
                            hits.append((pno + 1, round(math.degrees(math.atan2(q.y - p.y, q.x - p.x)), 1),
                                         span["text"][:24]))
                            break
    print("== %s：%d 页，参与判定的斜线/曲线 %d 条" % (pdf, len(doc), n_seg))
    if debug:
        print("   （--debug：近水平/近竖直线已全部排除，命中即代表线真的穿过文字包围盒）")
    if hits:
        for h in hits[:15]:
            print("   FAIL p%d 线段角度 %.1f° 压住「%s」" % h)
        if len(hits) > 15:
            print("   … 其余 %d 处" % (len(hits) - 15))
        print("压字检查失败：%d 处" % len(hits))
        return 1
    print("压字检查通过：无斜线/曲线穿过文字")
    return 0


if __name__ == "__main__":
    sys.exit(main())
