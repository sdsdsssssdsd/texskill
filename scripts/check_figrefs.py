#!/usr/bin/env python3
r"""浮动体引用检查器：每张图、每张表、每个算法都必须在正文（浮动体之外）被 \ref 引用，
且首次引用在浮动体之前。对应 latex-cn-paper 铁律 14（图/表/算法都要点名）。

用法:
    python tools/check_figrefs.py chapters/ch01.tex
    python tools/check_figrefs.py chapters/*.tex --aux build/chapters/ch01.aux

判据:
  FAIL  某个 \label{fig:/tab:/alg:...} 在浮动体之外没有任何 \ref —— 读者找不到它用在哪个文段
  FAIL  \ref{fig:/tab:/alg:X} 指向不存在的标签
  FAIL  浮动体没有 \label（无法被引用）
  WARN  首次正文引用出现在 \begin{...} 之后（没有前置引用，读数时要往回翻）

退出码: 0 通过（允许 WARN）；1 有 FAIL。
"""
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 类型 -> (环境名列表, 标签前缀, 中文名, 表头列名)
KINDS = [
    ("fig", ("figure", "figure*"), "fig:", "图"),
    ("tab", ("table", "table*"), "tab:", "表"),
    ("alg", ("algorithm",), "alg:", "算法"),
]
ENV2KIND = {}
for key, envs, prefix, zh in KINDS:
    for env in envs:
        ENV2KIND[env] = key

RE_BEGIN = re.compile(r"\\begin\{(" + "|".join(re.escape(e) for e in ENV2KIND) + r")\}")
RE_END = re.compile(r"\\end\{(" + "|".join(re.escape(e) for e in ENV2KIND) + r")\}")
RE_LABEL = re.compile(r"\\label\{((?:fig|tab|alg):[^}]+)\}")
RE_REF = re.compile(r"\\(?:ref|eqref|autoref|cref|Cref|pageref)\{((?:fig|tab|alg):[^}]+)\}")


if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

def strip_comments(text):
    """去掉 % 注释（保留转义的 \%），行长不变，便于报行号。"""
    out = []
    for line in text.split("\n"):
        cut = len(line)
        for i, ch in enumerate(line):
            if ch == "%" and (i == 0 or line[i - 1] != "\\"):
                cut = i
                break
        out.append(line[:cut])
    return "\n".join(out)


def find_floats(text):
    """返回 [(kind, label, label_pos, env_start, env_end)]，无标签的浮动体 label=None。"""
    envs = []
    for m in RE_BEGIN.finditer(text):
        env = m.group(1)
        end = RE_END.search(text, m.end())
        stop = end.start() if end else len(text)
        envs.append((ENV2KIND[env], m.start(), stop, text[m.start():stop]))
    floats = []
    for kind, start, stop, body in envs:
        labels = [(lm.group(1), start + lm.start()) for lm in RE_LABEL.finditer(body)]
        if not labels:
            floats.append((kind, None, None, start, stop))
        for name, pos in labels:
            floats.append((kind, name, pos, start, stop))
    return floats


def load_aux_pages(paths):
    pages = {}
    pat = re.compile(r"\\newlabel\{((?:fig|tab|alg):[^}]+)\}\{\{([^}]*)\}\{([^}]*)\}")
    for p in paths:
        f = Path(p)
        if not f.exists():
            continue
        for m in pat.finditer(f.read_text(encoding="utf-8", errors="ignore")):
            pages[m.group(1)] = (m.group(2), m.group(3))
    return pages


def main(argv):
    auxes, files = [], []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--aux":
            i += 1
            if i < len(argv):
                auxes.append(argv[i])
        elif a.startswith("--aux="):
            auxes.append(a.split("=", 1)[1])
        else:
            files.append(a)
        i += 1
    if not files:
        print("用法: python tools/check_figrefs.py <tex 文件...> [--aux build/chapters/ch01.aux]")
        return 1

    docs = []
    for path in files:
        f = Path(path)
        if not f.exists():
            print("[错误] 找不到文件: %s" % path)
            return 1
        docs.append((path, strip_comments(f.read_text(encoding="utf-8", errors="ignore"))))

    floats = []
    all_labels = {}
    stream = []
    for idx, (path, text) in enumerate(docs):
        for kind, name, pos, start, stop in find_floats(text):
            lineno = text.count("\n", 0, start) + 1
            floats.append({"kind": kind, "file": idx, "label": name,
                           "start": start, "stop": stop, "line": lineno})
            if name:
                all_labels.setdefault(name, []).append(idx)
        for rm in RE_REF.finditer(text):
            stream.append({"file": idx, "pos": rm.start(), "target": rm.group(1)})

    def env_of(idx, pos):
        for fl in floats:
            if fl["file"] == idx and fl["start"] <= pos < fl["stop"]:
                return fl
        return None

    for ref in stream:
        fl = env_of(ref["file"], ref["pos"])
        ref["in_env"] = fl["label"] if fl else None

    pages = load_aux_pages(auxes)
    fails, warns, rows = [], [], []
    for fl in floats:
        name = fl["label"]
        if name is None:
            fails.append("%s 环境没有 \\label：%s:%d" % (fl["kind"], files[fl["file"]], fl["line"]))
            continue
        idx = fl["file"]
        others = [r for r in stream if r["target"] == name
                  and not (r["file"] == idx and fl["start"] <= r["pos"] < fl["stop"])]
        in_caption = [r for r in others if r["in_env"] is not None]
        body_refs = [r for r in others if r["in_env"] is None]
        body_sorted = sorted(body_refs, key=lambda r: (r["file"], r["pos"]))
        first = body_sorted[0] if body_sorted else None
        forward = bool(first and (first["file"] < idx or (first["file"] == idx and first["pos"] < fl["start"])))
        num, page = pages.get(name, ("?", "?"))
        locs = ", ".join("%s:%d" % (files[r["file"]].split("/")[-1],
                                    docs[r["file"]][1].count("\n", 0, r["pos"]) + 1) for r in body_sorted)
        if not body_refs:
            fails.append("%s：正文里没有一处 \\ref（只有浮动体内部互指 %d 处）" % (name, len(in_caption)))
        elif not forward:
            warns.append("%s：首次正文引用在浮动体之后（%s:%d），建议在浮动体之前先点名" % (
                name, files[first["file"]], docs[first["file"]][1].count("\n", 0, first["pos"]) + 1))
        rows.append({"kind": fl["kind"], "name": name, "num": num, "page": page,
                     "state": "OK" if body_refs and forward else ("无前置引用" if body_refs else "FAIL"),
                     "locs": locs or "—", "caption_refs": len(in_caption)})

    for ref in stream:
        if ref["target"] not in all_labels:
            fails.append("\\ref{%s} 指向不存在的标签（%s 第 %d 行）" % (
                ref["target"], files[ref["file"]], docs[ref["file"]][1].count("\n", 0, ref["pos"]) + 1))

    for key, envs, prefix, zh in KINDS:
        sub = [r for r in rows if r["kind"] == key]
        if not sub:
            continue
        sub.sort(key=lambda r: (int(r["page"]) if r["page"].isdigit() else 999, r["num"]))
        w = max([len(r["name"]) for r in sub] + [8])
        print("======= %s =======" % zh)
        print("%-*s %-5s %-4s %-8s %s" % (w, "标签", zh + "号", "页", "状态", "正文引用位置"))
        for r in sub:
            print("%-*s %-5s %-4s %-8s %s%s" % (
                w, r["name"], r["num"], r["page"], r["state"], r["locs"],
                "" if not r["caption_refs"] else "  [浮动体内互指 %d]" % r["caption_refs"]))
        print("  小计：%d 个，%d 通过，%d 无前置引用，%d 失败" % (
            len(sub), sum(1 for r in sub if r["state"] == "OK"),
            sum(1 for r in sub if r["state"] == "无前置引用"),
            sum(1 for r in sub if r["state"] == "FAIL")))
        print("")

    print("合计 %d 个浮动体：%d 通过，%d 无前置引用，%d 失败（另有 %d 条悬空引用或缺失标签）" % (
        len(rows), sum(1 for r in rows if r["state"] == "OK"),
        sum(1 for r in rows if r["state"] == "无前置引用"),
        sum(1 for r in rows if r["state"] == "FAIL"),
        len([m for m in fails if "没有一处" not in m and "没有 \\label" not in m])))
    for m in warns:
        print("  [WARN] " + m)
    for m in fails:
        print("  [FAIL] " + m)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
