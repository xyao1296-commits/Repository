# -*- coding: utf-8 -*-
"""补最后两个可核实缺口（圣阿舍利坐标与异名），并修台账分类：
生卒不详者的 birth_death 归 N/A（保持未载才是对的），圣阿舍利的 period_active 是文化年代、字段语义不符，归 SRC。
"""
import json
import pathlib
import re

BASE = pathlib.Path("E:/知识库/my-agent")
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"

# ---- 1. 台账分类规则 ----
lp = BASE / "scripts/refill_ledger.py"
s = lp.read_text(encoding="utf-8")
old = '''SPECIAL = {
    "units/persons/byzas": {"birth_death": "传说人物，无可靠生卒年"},
}'''
new = '''SPECIAL = {
    "units/persons/byzas": {"birth_death": "传说人物，无可靠生卒年"},
    "units/persons/exekias": {"birth_death": "生卒不详，仅有活跃期（见 period_active）"},
    "units/persons/polykleitos": {"birth_death": "生卒不详，仅有活跃期（见 period_active）"},
    "units/places/saint-acheul": {"period_active": "该字段指地点使用期；阿舍利文化年代是文化年代，填此不成立"},
}'''
assert old in s
s = s.replace(old, new, 1)
lp.write_text(s, encoding="utf-8")
print("台账分类已修")

# ---- 2. 卡片与证据 ----
CARD = UNITS / "places/saint-acheul.md"
c = CARD.read_text(encoding="utf-8")

repl = {
    "- **historical_names**: 未载":
        "- **historical_names**: St. Acheul（英文缩写形式）；阿舍利文化（Acheulean）即由此地名派生",
    "- **coordinates**: 未载":
        "- **coordinates**: 49.8787°N, 2.3288°E（亚眠市圣阿舍利区考古花园；注意与索姆省同名市镇 Saint-Acheul（50.1914°N, 2.1644°E）不是同一地）",
}
for a, b in repl.items():
    assert a in c, a
    c = c.replace(a, b, 1)

entry = ('  - citation: "Wikidata Q17630743（Archeological Garden of Saint-Acheul）"\n'
         '    location: "Coordinates"\n'
         '    origin: external\n'
         '    accessed: 2026-12-03\n'
         '    evidence_ref:\n'
         '      doc_id: wikidata\n'
         '      url: "https://www.wikidata.org/wiki/Q17630743"\n')
m = re.search(r"(?m)^source_count:\s*(\d+)\s*$", c)
assert m
c = c[:m.start()] + entry + c[m.start():]
c = re.sub(r"(?m)^source_count:\s*\d+\s*$", "source_count: %d" % (int(m.group(1)) + 1), c, count=1)

c = c.replace(
    "- limits: 仅记录「阿舍利得名于此」与「19 世纪发现样品」；具体位置待外部来源核实。",
    "- limits: 仅记录「阿舍利得名于此」与「19 世纪发现样品」。"
    "同名陷阱：法国有两个 Saint-Acheul——亚眠市内的圣阿舍利区（阿舍利文化命名地，本卡所指）"
    "与索姆省同名市镇（位于亚眠以北约 37 公里），二者坐标不同，引用时须分清。")
CARD.write_text(c, encoding="utf-8")
print("圣阿舍利卡已补")

# 证据行
ep = EVID / "places/saint-acheul.md"
lines = ep.read_text(encoding="utf-8").splitlines()
ROWS = [
    ("evd-saint-acheul-004", "historical_names", "wikidata", "Aliases",
     "St. Acheul", "basic_fact", "wikimedia"),
    ("evd-saint-acheul-005", "coordinates", "wikidata", "Coordinates",
     "Coordinates 49.8787° N, 2.3288° E", "basic_fact", "wikimedia"),
]
for eid, field, sid, span, quote, scope, group in ROWS:
    assert not any(l.strip().startswith("| " + eid + " |") for l in lines), eid
    lines.append("| %s | units/places/saint-acheul | %s | %s | %s | %s | %s | %s | 2026-12-03 |"
                 % (eid, field, sid, span, quote, scope, group))
ep.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("证据行 +2")

# 判读
jp = EVID / "_claim_reviews.jsonl"
claims = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
have = {c["claim_id"] for c in claims}
NEW = [
    ("claim-saintacheul-004", "historical_names", "圣阿舍利的英文缩写形式为 St. Acheul，阿舍利文化由此地名派生"),
    ("claim-saintacheul-005", "coordinates", "圣阿舍利（亚眠）考古花园位于 49.8787°N, 2.3288°E，与索姆省同名市镇非同一地"),
]
for cid, field, claim in NEW:
    assert cid not in have, cid
    claims.append({"claim_id": cid, "ku_id": "units/places/saint-acheul", "field": field,
                   "claim": claim, "outcome": "supported",
                   "source_reviews": [{"source_id": "wikidata", "verdict": "supported",
                                       "reason": "Wikidata 条目明载，坐标为 Q17630743 声明值"}]})
jp.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in claims) + "\n", encoding="utf-8")
print("判读 +2，共", len(claims))

# ---- 3. registry 加 wikidata ----
rp = BASE / "02-sources" / "registry.yml"
r = rp.read_text(encoding="utf-8")
if "  wikidata:\n" not in r:
    r = r.rstrip() + '''
  wikidata:
    kind: web
    url: https://www.wikidata.org/
    independence_group: wikimedia
    accessed: 2026-12-03
    status: registered
    note: "仅取条目声明值（坐标、异名）。与 Wikipedia 同属 wikimedia，不构成第二独立来源。"
'''
    rp.write_text(r, encoding="utf-8")
    print("registry +wikidata")
