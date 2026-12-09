# -*- coding: utf-8 -*-
"""预检第36章卡片脚本：提取所有 ("字段", "引文") 元组，检查引文在清洗件中是否唯一命中。"""
import pathlib
import re
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch36-asia-japan-1900-1937.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
CH = BASE / "scripts/chapters"

# 为 exec 卡片脚本准备占位 Topic 常量
ns = {}
main = (CH / "gen_ch36.py").read_text(encoding="utf-8")
for m in re.finditer(r'^([A-Z]\d*)\s*=\s*"([^"]+)"', main, re.M):
    ns[m.group(1)] = m.group(2)
exec(compile("CARDS = []\ndef PK(*a, **k): pass\ndef CK(*a, **k): pass\ndef C(*a, **k): pass\n", "stub", "exec"), ns)

pat = re.compile(r'\("([^"]+)",\s*"([^"]+)"\)')
bad = []
for p in sorted(CH.glob("gen_ch36_cards_*.py")):
    text = p.read_text(encoding="utf-8")
    for m in pat.finditer(text):
        field, quote = m.group(1), m.group(2)
        if field in ("person", "term", "work", "institution", "publication", "event", "place", "procedure"):
            continue
        hits = [i + 1 for i, line in enumerate(LINES) if quote in line]
        if len(hits) != 1:
            bad.append((p.name, field, len(hits), quote[:90]))

print("引文总数检查：%d 处异常" % len(bad))
for name, field, n, quote in bad:
    print("[%s] %s 命中%d处: %s" % (name, field, n, quote))
sys.exit(1 if bad else 0)
