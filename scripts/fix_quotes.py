# -*- coding: utf-8 -*-
"""把证据表逐字引文精确对齐到原文（截断到最长精确子串），报告截断情况。"""
import pathlib
import re

def normalize(s):
    s = re.sub(r"\s+", "", s)
    s = s.replace("“", "\"").replace("”", "\"").replace("‘", "'").replace("’", "'")
    s = s.replace("「", "\"").replace("」", "\"").replace("＂", "\"")
    return s

BASE = pathlib.Path(__file__).resolve().parent.parent
EVID = BASE / "04-knowledge" / "evidence"
SRC = ""
for p in sorted((BASE / "02-sources" / "design-history-textbook").glob("*.md")):
    SRC += p.read_text(encoding="utf-8")
SRC_N = normalize(SRC)


def auto_fix(quote):
    q = quote.rstrip()
    while q and normalize(q) not in SRC_N:
        q = q[:-1].rstrip()
    return q


changed = []
for p in sorted(EVID.rglob("*.md")):
    if p.name == "README.md":
        continue
    lines = p.read_text(encoding="utf-8").splitlines()
    out = []
    for line in lines:
        s = line.strip()
        if not s.startswith("|"):
            out.append(line)
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) != 9 or cells[0] in ("evidence_id",) or cells[0].startswith("---"):
            out.append(line)
            continue
        old = cells[5]
        new = auto_fix(old)
        if new != old:
            changed.append((p.name, cells[0], len(old) - len(new)))
        cells[5] = new
        out.append("| " + " | ".join(cells) + " |")
    p.write_text("\n".join(out) + "\n", encoding="utf-8")

print("修正 %d 处引文" % len(changed))
for name, eid, cut in sorted(changed, key=lambda x: -x[2]):
    flag = "  <-- 截断较多，需人工补图注" if cut > 2 else ""
    print("  %s %s 截断 %d 字符%s" % (name, eid, cut, flag))
