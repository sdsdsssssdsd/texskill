#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""编译前静态体检（不用 LaTeX）：把最常见、代价最高的几类写法先挡掉。

用法:
    python scripts/precheck.py main.tex chapters/ch1.tex
    python scripts/precheck.py main.tex --strict     # WARN 也算失败

FAIL（铁律口径，必须改）:
  1. 没有 \documentclass 却直接编译内容片段（会 fontslash 退化、中文全丢）
  2. 用 $$ ... $$ 做行间公式（AMS 要求 amsmath 环境）
  3. 用 \eqnarray（官方已不推荐）
  4. \begin{X} 与 \end{X} 数量不配对
WARN（能编但违反规范）:
  行内用 $...$（统一 \( ... \)）、\[ ... \] 行间（改 equation*/align*）、
  \includegraphics 写死厘米宽度（应 width=\linewidth）、
  浮动体没有 \label
退出码: 0 无 FAIL；1 有 FAIL（--strict 时 WARN 也返回 1）。
"""
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

RE_DOLLAR2 = re.compile(r"(?<!\\)\$\$")
RE_EQNARRAY = re.compile(r"\\begin\{eqnarray\*?\}")
RE_BEGIN = re.compile(r"\\begin\{([A-Za-z*]+)\}")
RE_END = re.compile(r"\\end\{([A-Za-z*]+)\}")
RE_BRACKET = re.compile(r"\\\[|\\\]")
RE_INLINE = re.compile(r"(?<!\\)\$(?!\$)")
RE_WIDTH_CM = re.compile(r"\\includegraphics\[[^\]]*width\s*=\s*[\d.]+\s*cm")
RE_FLOATS = {"figure": r"fig:", "figure*": r"fig:", "table": r"tab:", "table*": r"tab:"}
RE_LABEL = re.compile(r"\\label\{")


def strip_comments(text):
    out = []
    for line in text.split("\n"):
        cut = len(line)
        for i, ch in enumerate(line):
            if ch == "%" and (i == 0 or line[i - 1] != "\\"):
                cut = i
                break
        out.append(line[:cut])
    return "\n".join(out)


def check(path, strict):
    raw = Path(path).read_text(encoding="utf-8", errors="replace")
    text = strip_comments(raw)
    fatal, warn = [], []

    if "\\documentclass" not in text:
        fatal.append("无 \\documentclass：这是内容片段，不能直接编译（单章预览请用 *-standalone.tex 套壳）")

    n = len(RE_DOLLAR2.findall(text))
    if n:
        fatal.append("$$ 行间公式 %d 处：改 equation*/align*（铁律 8 的 AMS 口径）" % n)

    n = len(RE_EQNARRAY.findall(text))
    if n:
        fatal.append("\\eqnarray %d 处：改 align/align*" % n)

    counts = {}
    for m in RE_BEGIN.finditer(text):
        counts.setdefault(m.group(1), [0, 0])[0] += 1
    for m in RE_END.finditer(text):
        counts.setdefault(m.group(1), [0, 0])[1] += 1
    for env, (b, e) in counts.items():
        if b != e:
            fatal.append("\\begin{%s} × %d 与 \\end{%s} × %d 不配对" % (env, b, env, e))

    n = len(RE_BRACKET.findall(text)) // 2
    if n:
        warn.append("\\[ … \\] 行间公式 %d 块：改 equation*（铁律 8）" % n)

    n = len(RE_INLINE.findall(text))
    if n:
        warn.append("行内 $ … $ %d 处：统一 \\( … \\)（AMS 风格）" % n)

    n = len(RE_WIDTH_CM.findall(text))
    if n:
        warn.append("\\includegraphics 写死厘米宽 %d 处：改 width=\\linewidth（铁律 9 的缩放比=1）" % n)

    for env, prefix in RE_FLOATS.items():
        for m in re.finditer(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (env, env), text, re.S):
            if not RE_LABEL.search(m.group(1)):
                warn.append("\\begin{%s} 缺 \\label{%s...}：无法被正文点名（铁律 14）" % (env, prefix))

    print("== %s" % Path(path).name)
    for f in fatal:
        print("   FAIL %s" % f)
    for w in warn:
        print("   WARN %s" % w)
    if not fatal and not warn:
        print("   通过")
    if fatal or (strict and warn):
        return 1
    return 0


argv = sys.argv[1:]
strict = "--strict" in argv
files = [a for a in argv if not a.startswith("-")]
if not files:
    print("用法: python scripts/precheck.py <tex ...> [--strict]")
    sys.exit(2)
bad = 0
for f in files:
    bad += check(f, strict)
print("-" * 56)
if bad:
    print("静态体检失败：%d 个文件有问题" % bad)
    sys.exit(1)
print("静态体检通过")
