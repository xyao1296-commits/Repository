# -*- coding: utf-8 -*-
"""独立复检：不采信 check_pipeline 的结论，重查它没查的方向。"""
import sys, json, re, collections, pathlib
sys.path.insert(0, r"E:/知识库/my-agent/scripts")
import kds_lib as L
import check_pipeline as C

BASE = L.BASE
out = []
def p(*a): out.append(" ".join(str(x) for x in a))

cards = {}
for path in L.find_cards():
    fm = L.parse_frontmatter(path)
    ku = "units/" + path.relative_to(L.UNITS).as_posix().rsplit(".", 1)[0]
    cards[ku] = {"path": path, "fm": fm, "draft": L.is_draft(fm) if fm else True}

# ---------- 1. 证据行 field 是否落在卡片声明字段内（反向锚点，check_pipeline 未查）----------
p("## 1. 证据行 field ↔ 卡片字段")
bad_ev = []
rows_total = 0
for tp in sorted((BASE / "04-knowledge" / "evidence").rglob("*.md")):
    if tp.name == "README.md":
        continue
    for row in C.parse_evidence_table(tp):
        rows_total += 1
        info = cards.get(row["ku_id"])
        if not info:
            bad_ev.append((row["evidence_id"], row["ku_id"], row["field"], "ku 不存在"))
            continue
        fields = C.declared_fields(info["path"], info["fm"])
        if C.canon_field(row["field"]) not in fields:
            bad_ev.append((row["evidence_id"], row["ku_id"], row["field"], "卡内无此字段"))
p("  证据行 %d 条，field 在卡内找不到的 %d 条" % (rows_total, len(bad_ev)))
for b in bad_ev:
    p("   ", b)

# ---------- 2. 卡 ↔ topic 双向 + role 白名单 ----------
p("\n## 2. 卡 ↔ Topic 双向 / membership_role")
topic_files = {q.stem: q for q in (L.STRUCTURE / "topics").glob("*.md")}
member_tbl = {}
for stem, q in topic_files.items():
    txt = q.read_text(encoding="utf-8")
    members = []
    for line in txt.splitlines():
        m = re.match(r"^\s*-\s*\[[^\]]+\]\(\.\./\.\./units/([^)]+\.md)\)", line)
        if not m:
            continue
        members.append({"ku": "units/" + m.group(1).rsplit(".", 1)[0], "role": "", "primary": ""})
    member_tbl[stem] = members

declared = collections.defaultdict(set)   # card -> topics
for ku, info in cards.items():
    for m in (info["fm"].get("topic_memberships") or []):
        tp = (info["path"].parent / m.get("topic", "")).resolve()
        stem = tp.stem
        declared[ku].add(stem)
        if stem not in topic_files:
            p("  [悬空] %s 声明 topic=%s 不存在" % (ku, m.get("topic")))
        if not any(x["ku"] == ku for x in member_tbl.get(stem, [])):
            p("  [单向] %s 声明属 %s，但该 topic 成员表无此卡" % (ku, stem))
        if "primary" not in m:
            p("  [无主属] %s → %s 未写 primary 字段" % (ku, stem))
roles = collections.Counter()
for ku, info in cards.items():
    for m in (info["fm"].get("topic_memberships") or []):
        roles[m.get("role")] += 1
for stem, ms in member_tbl.items():
    for x in ms:
        if x["ku"] not in cards:
            p("  [幽灵] topic %s 列了不存在的卡 %s" % (stem, x["ku"]))
        elif stem not in declared.get(x["ku"], set()):
            p("  [单向] topic %s 列了 %s，但卡未声明" % (stem, x["ku"]))
        roles["topic表:成员"] += 1
p("  卡侧 role 取值：%s" % dict(collections.Counter(
    m.get("role") for i in cards.values() for m in (i["fm"].get("topic_memberships") or []))))
p("  topic 表侧成员条数：%d（列表仅记归属，不记 role）" % sum(len(m) for m in member_tbl.values()))
multi = {k: len(v) for k, v in declared.items() if len(v) > 1}
p("  声明了多个 topic 的卡：%s" % (multi or "无"))

# ---------- 3. 判读：claim 与证据行是否真的对得上 ----------
p("\n## 3. 判读陈述 ↔ 证据行")
claims = [json.loads(l) for l in (BASE / "04-knowledge" / "evidence" / "_claim_reviews.jsonl")
          .read_text(encoding="utf-8").splitlines() if l.strip()]
ev_by_kf = collections.defaultdict(list)
for tp in (BASE / "04-knowledge" / "evidence").rglob("*.md"):
    if tp.name == "README.md":
        continue
    for row in C.parse_evidence_table(tp):
        ev_by_kf[(row["ku_id"], C.canon_field(row["field"]))].append(row)
no_ev = [c for c in claims if (c["ku_id"], C.canon_field(c["field"])) not in ev_by_kf]
p("  判读 %d 条，对应不上任何证据行的 %d 条" % (len(claims), len(no_ev)))
for c in no_ev:
    p("   ", c["claim_id"], c["ku_id"], c["field"], "←", c["claim"][:40])
part = [c for c in claims if c["outcome"] != "supported"]
p("  非 supported：%s" % [(c["claim_id"], c["outcome"]) for c in part])

# ---------- 4. 关系：双向 / 自指 / 重复 ----------
p("\n## 4. 关系")
rels = []
for ku, info in cards.items():
    for r in (info["fm"].get("relations") or []):
        rels.append((ku, r))
p("  卡内关系 %d 条" % len(rels))
seen = collections.Counter((ku, r.get("relation_type"), str(r.get("target"))) for ku, r in rels)
for k, v in seen.items():
    if v > 1:
        p("  [重复] %s ×%d" % (k, v))
selfref = [k for k, r in rels if str(r.get("target", "")).endswith(k.rsplit("/", 1)[-1] + ".md")]
p("  自指：%s" % (selfref or "无"))


# ---------- 5. 索引 / catalog / README 数字一致 ----------
p("\n## 5. 计数一致性")
idx = json.loads((L.UNITS / "_index.json").read_text(encoding="utf-8"))
p("  _index.json：count=%s（source_backed=%s，draft=%s），cards 列出 %d 条"
  % (idx.get("count"), idx.get("source_backed"), idx.get("draft"), len(idx.get("cards") or [])))
for f in sorted((BASE / "03-processing" / "catalog").glob("*")):
    p("  catalog 文件：%s（%d 行）" % (f.name, len(f.read_text(encoding="utf-8").splitlines())))
readme = (BASE / "README.md").read_text(encoding="utf-8")
nums = re.findall(r"(\d+)\s*张(?:真实卡|卡|知识元)", readme)
p("  README 出现的「N 张卡」：%s" % nums)
p("  首段：%s" % " ".join(readme.split("\n")[0:1])[:120])

# ---------- 6. 文件卫生 ----------
p("\n## 6. 文件卫生")
crlf, bom, empty = [], [], []
for f in BASE.rglob("*.md"):
    raw = f.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        bom.append(L.rel(f))
    if b"\r\n" in raw:
        crlf.append(L.rel(f))
    if len(raw.strip()) < 50:
        empty.append(L.rel(f))
p("  BOM：%s；CRLF：%d 个文件；过短：%s" % (bom or "无", len(crlf), empty or "无"))
titles = collections.Counter(i["fm"].get("title") for i in cards.values() if i["fm"])
dup = {k: v for k, v in titles.items() if v > 1}
p("  重复 title：%s" % (dup or "无"))

print("\n".join(out))

# ---------- 7. Topic / 维度覆盖 ----------
p("\n## 7. Topic / 维度覆盖")
import yaml
for q in sorted((L.STRUCTURE / "topics").glob("*.md")):
    fm = L.parse_frontmatter(q)
    n = len(member_tbl.get(q.stem, []))
    p("  %-36s dim=%-30s 成员=%2d" % (q.stem, (fm or {}).get("dimension"), n))
dims = {q.stem for q in (L.STRUCTURE / "dimensions").glob("*.md")}
used = {(L.parse_frontmatter(q) or {}).get("dimension") for q in (L.STRUCTURE / "topics").glob("*.md")}
p("  维度无 topic：%s" % (sorted(dims - used) or "无"))
p("  topic 指向不存在的维度：%s" % (sorted(x for x in used if x not in dims) or "无"))
empty = [k for k, v in member_tbl.items() if not v]
p("  空 topic：%s" % (empty or "无"))

# ---------- 8. 判读结论分布 ----------
p("\n## 8. 判读结论")
oc = collections.Counter(c["outcome"] for c in claims)
p("  %s" % dict(oc))
for c in claims:
    if c["outcome"] != "supported" and not (c.get("source_reviews") or [{}])[0].get("reason"):
        p("  [缺理由] %s" % c["claim_id"])

# ---------- 9. README 数字 vs 实况 ----------
p("\n## 9. README 数字")
real = dict(cards=[k for k, i in cards.items() if not i["draft"]], draft=[k for k, i in cards.items() if i["draft"]])
p("  实况：真实卡 %d / 草稿 %d / 证据行 %d / 判读 %d / 关系 23" % (
    len(real["cards"]), len(real["draft"]), rows_total, len(claims)))
for kw in ["40 张", "12 张", "23 条", "122 条", "126 条"]:
    p("  README 含「%s」：%s" % (kw, "是" if kw in readme else "否"))
print("\n".join(out[-40:]))
