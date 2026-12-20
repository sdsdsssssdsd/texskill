#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""编译日志体检：错误、未定义引用、缺字、字体告警、Overfull/Underfull 一次报全。

用法:
    python scripts/check.py build/main.log
    python scripts/check.py build/*.log

判据（对应铁律 16 的交付口径：四类告警必须为 0）:
  FAIL  以 ! 开头的错误行
  FAIL  LaTeX Warning: Reference ... undefined / Citation ... undefined
  FAIL  Missing character
  WARN  LaTeX Font Warning（字体形状缺失，印出来是替代字形）
  WARN  Overfull \hbox（越界）/ Underfull \hbox（松排）
退出码: 0 = 无 FAIL；1 = 有 FAIL。
"""
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

RE_ERR = re.compile(r"^! (.+)$")
RE_REF = re.compile(r"LaTeX Warning: (Reference|Citation) .+ undefined")
RE_MISS = re.compile(r"Missing character: There is no (.+?) in font")
RE_FONT = re.compile(r"LaTeX Font Warning: (.+)")
RE_OVER = re.compile(r"Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\)")
RE_UNDER = re.compile(r"Underfull \\[hv]box \(badness (\d+)\)")


def scan(path):
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    errs, undef, miss, font, over, under = [], [], [], [], [], []
    for i, line in enumerate(lines, 1):
        m = RE_ERR.match(line)
        if m:
            errs.append((i, m.group(1).strip()[:110]))
            continue
        if RE_REF.search(line):
            undef.append((i, line.strip()[:110]))
        m = RE_MISS.search(line)
        if m:
            miss.append((i, m.group(1)[:40]))
        m = RE_FONT.search(line)
        if m:
            font.append((i, m.group(1)[:110]))
        m = RE_OVER.search(line)
        if m:
            over.append((i, float(m.group(1))))
        m = RE_UNDER.search(line)
        if m:
            under.append((i, int(m.group(1))))

    name = Path(path).name
    print("== %s" % name)
    print("   错误 %d / 未定义引用 %d / 缺字 %d / 字体告警 %d / Overfull %d / Underfull %d"
          % (len(errs), len(undef), len(miss), len(font), len(over), len(under)))
    for tag, items in (("错误", errs), ("未定义引用", undef), ("缺字", miss),
                       ("字体告警", font), ("Overfull", over), ("Underfull", under)):
        for it in items[:8]:
            print("   [%s] L%s %s" % (tag, it[0], it[1]))
        if len(items) > 8:
            print("   [%s] … 其余 %d 条" % (tag, len(items) - 8))
    bad = len(errs) + len(undef) + len(miss)
    return bad, len(font) + len(over) + len(under)


files = sys.argv[1:]
if not files:
    print("用法: python scripts/check.py <main.log> [...]")
    sys.exit(2)
total_bad = 0
total_warn = 0
for f in files:
    b, w = scan(f)
    total_bad += b
    total_warn += w
print("-" * 56)
if total_bad:
    print("日志体检失败：%d 项 FAIL" % total_bad)
    sys.exit(1)
print("日志体检通过：0 错误%s" % ("（有 %d 项 WARN 待看法）" % total_warn if total_warn else "，0 告警"))
