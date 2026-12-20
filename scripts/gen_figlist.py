#!/usr/bin/env python3
"""图表清单生成器：扫 .tex 的 caption 生成图/表清单，不手维护。

用法:
    python tools/gen_figlist.py main.tex                # 输出到 stdout
    python tools/gen_figlist.py main.tex -o docs/figures.md  # 写到文件

规则（与 SKILL.md「图表清单也是产物」一致）:
  - 编号由章内出现顺序推算：第 4 章第 2 张图为 4-2；附录为 A-1
  - 标题取 caption，来源取 caption 之后最近的「数据来源／资料来源」
  - 空 caption（如 caption = {}）回退到节标题里的「表 A-1 …」
  - 输出首行写「自动生成，勿手改」

退出码: 0 成功（即使 0 张图也成功）；1 输入文件不存在。
"""
import re
import sys
from pathlib import Path
# Windows 控制台默认 GBK，强制 UTF-8 输出避免中文乱码（与 check.py 一致）
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

HEADER = "<!-- 自动生成，勿手改：python tools/gen_figlist.py -->\n"

# 章标题：\chapter{...}  （附录由 \appendix 切换）
RE_CHAPTER = re.compile(r"^[^%]*\\chapter\*?\{([^}]*)\}")
RE_APPENDIX = re.compile(r"^[^%]*\\appendix\b")
# 前置/正文分界：前置部分的 \chapter* 不占章号（实测符号表被错编成「表 2-1」）
RE_FRONTMATTER = re.compile(r"^[^%]*\\frontmatter\b")
RE_MAINMATTER = re.compile(r"^[^%]*\\mainmatter\b")
# 图/表题注：\caption{...} 与 longtblr 的 caption = {...}
RE_CAPTION = re.compile(r"\\caption\{")
RE_TBLCAPTION = re.compile(r"\bcaption\s*=\s*\{")
# 数据来源：紧跟在 caption 之后的「数据来源／资料来源」
RE_SOURCE = re.compile(r"(数据来源|资料来源)\s*[:：]\s*([^\n}{]{0,120})")


def read_balanced(text, start):
    """从 start（指向 { 之后）开始，读到配对的右花括号，返回内容。"""
    depth, i = 1, start
    while i < len(text) and depth:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[start:i], i
        i += 1
    return text[start:i], i


def clean(s):
    """去掉粗体/命令包装，压缩空白，便于清单阅读。"""
    s = re.sub(r"\\(textbf|textit|emph|heiti|songti|kaishu)\{([^{}]*)\}", r"\2", s)
    s = re.sub(r"\\\\", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


RE_INCLUDE = re.compile(
    r"^\s*\\(?:include|input|subfile)\{([^}]+)\}\s*$", re.M)


def expand_includes(text, base_dir, seen=None, depth=0):
    """把 \\include / \\input / \\subfile 引用的子文件内容内联进来。

    为什么需要：分章节论文（学位论文的标准结构）的图表全在 chapters/*.tex 里，
    只扫 main.tex 会得到「图 0 张」的空清单——不报错，更容易被误信。
    只用「整行就是一条 include」的形式展开，避免误伤正文里的行内 \\input。
    """
    if seen is None:
        seen = set()
    if depth > 6:
        return text

    def repl(m):
        name = m.group(1).strip()
        if not name.lower().endswith(".tex"):
            name += ".tex"
        p = (base_dir / name)
        try:
            key = p.resolve()
        except OSError:
            key = p
        if key in seen or not p.is_file():
            return m.group(0)
        seen.add(key)
        sub = p.read_text(encoding="utf-8", errors="replace")
        # 子文件若是 subfiles 片段，去掉它的导言区/文档包装
        sub = re.sub(r"\\documentclass(?:\[[^\]]*\])?\{subfiles\}", "", sub)
        sub = re.sub(r"\\begin\{document\}|\\end\{document\}", "", sub)
        return expand_includes(sub, p.parent, seen, depth + 1)

    return RE_INCLUDE.sub(repl, text)


def scan(path):
    p0 = Path(path)
    text = p0.read_text(encoding="utf-8", errors="replace")
    text = expand_includes(text, p0.parent)
    lines = text.splitlines()

    # 1) 先给每行标注它属于第几章（章号或附录字母）
    chap_of_line = []
    chap_no = 0
    app_no = 0
    in_appendix = False
    in_frontmatter = False
    for line in lines:
        # \frontmatter 与 \mainmatter 之间是前置部分（摘要、符号表等）：
        # 那里的 \chapter* 不带编号，不能占用章号，否则后续章号整体错位。
        if RE_FRONTMATTER.search(line):
            in_frontmatter = True
        if RE_MAINMATTER.search(line):
            in_frontmatter = False
        if RE_APPENDIX.search(line):
            in_appendix = True
        m = RE_CHAPTER.match(line)
        if m:
            # \chapter*（星号版）不编号，不递增章号
            starred = m.group(0).lstrip().startswith("\\chapter*")
            if in_appendix:
                if not starred:
                    app_no += 1
            elif not (starred or in_frontmatter):
                chap_no += 1
        label = (chr(ord("A") + app_no - 1) if (in_appendix and app_no) else str(chap_no or 1))
        chap_of_line.append(label)

    figures, tables = [], []
    counters = {}          # label -> 已出现数量
    env_stack = []         # 当前所在的浮动环境（figure/table/algorithm…）
    RE_BEGIN = re.compile(r"\\begin\{(figure|table|algorithm|longtblr|tblr|minipage|subfigure)\*?\}")
    RE_END = re.compile(r"\\end\{(figure|table|algorithm|longtblr|tblr|minipage|subfigure)\*?\}")
    for idx, line in enumerate(lines):
        # 维护环境栈：algorithm 里的 \caption 是算法题注，不计入图
        for m in RE_BEGIN.finditer(line):
            env_stack.append(m.group(1))
        in_algorithm = "algorithm" in env_stack

        def close_envs(ln):
            for m in RE_END.finditer(ln):
                if env_stack and env_stack[-1] == m.group(1):
                    env_stack.pop()

        if "\\caption" not in line and "caption" not in line:
            close_envs(line)
            continue
        # 跳过注释行
        stripped = line.lstrip()
        if stripped.startswith("%"):
            close_envs(line)
            continue
        starts = []
        m = RE_CAPTION.search(line)
        if m:
            # \caption 的类型由所在环境决定：table 环境里是表，figure 里是图
            kind = "table" if ("table" in env_stack) else "figure"
            starts.append((m, kind))
        for m2 in RE_TBLCAPTION.finditer(line):
            starts.append((m2, "table"))
        if not starts:
            close_envs(line)
            continue
        for m, kind in starts:
            if in_algorithm:      # 算法题注不属于图/表清单
                continue
            brace = line.find("{", m.start())
            body, _ = read_balanced(line, brace + 1)
            chap = chap_of_line[idx] if idx < len(chap_of_line) else "1"
            counters[chap] = counters.get(chap, 0) + 1
            # 图与表各自编号，共用章内序号会错乱，这里分开计数
            key = f"{kind}:{chap}"
            counters[key] = counters.get(key, 0) + 1
            num = f"{chap}-{counters[key]}"
            title = clean(body) or "（空题注）"
            if not clean(body):
                # 回退：往上找最近的节标题
                for back in range(idx, max(-1, idx - 40), -1):
                    ms = re.search(r"\\(section|subsection)\*?\{([^}]*)\}", lines[back])
                    if ms:
                        title = f"{clean(ms.group(2))}（无题注）"
                        break
            # 来源：本条 caption 之后 12 行内最近的「数据来源／资料来源」
            src = ""
            window = "\n".join(lines[idx: idx + 12])
            ms = RE_SOURCE.search(window)
            if ms:
                src = clean(ms.group(2))
            entry = (num, title, src)
            (figures if kind == "figure" else tables).append(entry)
        close_envs(line)
    return figures, tables


def render(figures, tables):
    out = [HEADER, "# 图表清单\n"]
    out.append("## 图\n")
    if figures:
        out.append("| 编号 | 标题 | 数据来源 |")
        out.append("|---|---|---|")
        for num, title, src in figures:
            out.append(f"| 图 {num} | {title} | {src or '—'} |")
    else:
        out.append("_（未发现图）_")
    out.append("\n## 表\n")
    if tables:
        out.append("| 编号 | 标题 | 资料来源 |")
        out.append("|---|---|---|")
        for num, title, src in tables:
            out.append(f"| 表 {num} | {title} | {src or '—'} |")
    else:
        out.append("_（未发现表）_")
    out.append(f"\n<!-- 统计：图 {len(figures)} 张，表 {len(tables)} 个 -->")
    return "\n".join(out) + "\n"


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    src = argv[1]
    if not Path(src).is_file():
        print(f"找不到 {src}", file=sys.stderr)
        return 1
    out_path = None
    if "-o" in argv:
        i = argv.index("-o")
        if i + 1 < len(argv):
            out_path = argv[i + 1]

    figures, tables = scan(src)
    text = render(figures, tables)
    if out_path:
        Path(out_path).write_text(text, encoding="utf-8")
        print(f"已写入 {out_path}（图 {len(figures)} 张，表 {len(tables)} 个）")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))