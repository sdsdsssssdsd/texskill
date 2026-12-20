# -*- coding: utf-8 -*-
r"""检查行间公式之后是否紧跟正文（应空一行另起段）。

用法:
    python check_disp_text.py chapters/*.tex

输出每处命中（文件:行号, 环境, 公式后紧跟的那行开头），退出码 1 = 有命中。
判据：\end{equation|equation*|align|align*|gather|gather*|multline|multline*|eqnarray|eqnarray*|displaymath}
的下一行如果不是空行，也不是 \item / \end / \begin / \section / \label / \intertext /
\caption / % 注释 / \\ 这类本来就不该分段的行，就报出来。
"""
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

END = re.compile(
    r"^\s*\\end\{(equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?|displaymath)\s*\}"
)
SKIP = re.compile(
    r"^\s*(\\end\{|\\begin\{|\\item|\\section\*?|\\subsection\*?|\\subsubsection\*?"
    r"|\\paragraph|\\intertext|\\noindent|%|\\caption|\\label|\\\\"
    r"|\\smallskip|\\medskip|\\bigskip|\\vspace)"
)


if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

def scan(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    hits = []
    for i, line in enumerate(lines):
        m = END.match(line)
        if not m:
            continue
        j = i + 1
        if j >= len(lines):
            continue
        nxt = lines[j]
        if nxt.strip() == "":
            continue
        if SKIP.match(nxt):
            continue
        hits.append((i + 1, m.group(1), nxt.strip()[:70]))
    return hits


def main(argv):
    files = argv[1:]
    if not files:
        print("用法: python check_disp_text.py chapters/*.tex")
        return 2
    total = 0
    for path in files:
        hits = scan(path)
        print("== %s: %d 处" % (path, len(hits)))
        for lineno, env, text in hits:
            print("   %s:%d  end{%s} 后紧跟正文：%s" % (path, lineno, env, text))
        total += len(hits)
    if total:
        print("合计 %d 处（应为 0：公式后补空行；中句续写先改写引导句）" % total)
        return 1
    print("合计 0 处，通过")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
