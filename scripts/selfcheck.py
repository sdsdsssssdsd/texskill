#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""技能自检：文件齐套 + 每个脚本能起来 + SKILL.md 有 YAML frontmatter。

用法:
    python scripts/selfcheck.py
    python scripts/selfcheck.py --root C:\Users\34054\.dsh\skills\latex-cn-paper

判据: 必需文件缺失、参考文档空文件、脚本 --help 非 0、SKILL.md 无 name/description → FAIL。
退出码: 0 通过；1 有 FAIL。
"""
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if "-h" in sys.argv or "--help" in sys.argv:
    print(__doc__)
    sys.exit(0)

REQUIRED = ["SKILL.md", "README.md", "references", "assets", "scripts"]


def main():
    argv = sys.argv[1:]
    root = Path(__file__).resolve().parent.parent
    if "--root" in argv:
        root = Path(argv[argv.index("--root") + 1])
    print("== 技能根：%s" % root)
    fails = []

    for name in REQUIRED:
        p = root / name
        if not p.exists():
            fails.append("缺 %s" % name)

    skill = root / "SKILL.md"
    if skill.exists():
        head = skill.read_text(encoding="utf-8", errors="replace")[:600]
        has_name = re.search(r"^---\s*$[\s\S]*?^name:\s*\S+", head, re.M) is not None
        has_desc = re.search(r"^description:\s*\S+", head, re.M) is not None
        if not (has_name and has_desc):
            fails.append("SKILL.md 缺 YAML frontmatter 的 name/description")

    refs = sorted((root / "references").glob("*.md")) if (root / "references").exists() else []
    empty = [r.name for r in refs if r.stat().st_size < 200]
    print("   references：%d 篇%s" % (len(refs), ("，空/过短：" + ", ".join(empty)) if empty else ""))
    if empty:
        fails.append("references 有 %d 篇空文件" % len(empty))

    assets = [p for p in (root / "assets").rglob("*") if p.is_file()] if (root / "assets").exists() else []
    tex = [p for p in assets if p.suffix == ".tex"]
    print("   assets：%d 个文件（.tex %d 个）" % (len(assets), len(tex)))
    if not tex:
        fails.append("assets 里没有 .tex")

    scripts = sorted((root / "scripts").glob("*")) if (root / "scripts").exists() else []
    scripts = [s for s in scripts if s.suffix in (".py", ".sh")]
    print("   scripts：%d 个" % len(scripts))
    for s in scripts:
        if s.suffix != ".py":
            continue
        try:
            r = subprocess.run([sys.executable, str(s), "--help"], capture_output=True,
                              text=True, timeout=30, encoding="utf-8", errors="replace")
        except Exception as exc:                                  # noqa: BLE001
            fails.append("%s 起不来：%s" % (s.name, exc))
            continue
        out = (r.stdout or "") + (r.stderr or "")
        if r.returncode != 0 and "用法" not in out and "usage" not in out.lower():
            fails.append("%s --help 返回 %d" % (s.name, r.returncode))
    print("-" * 56)
    if fails:
        for f in fails:
            print("   FAIL %s" % f)
        print("自检失败：%d 项" % len(fails))
        return 1
    print("自检通过")
    return 0


if __name__ == "__main__":
    sys.exit(main())
