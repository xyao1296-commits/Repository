# -*- coding: utf-8 -*-
"""修两处语义层真问题：删重复且归错卡的证据行；给大篆补「前序文字」字段与判读。"""
import json
import pathlib

BASE = pathlib.Path("E:/知识库/my-agent")
EVID = BASE / "04-knowledge/evidence"
UNITS = BASE / "04-knowledge/units"

# 1) 删 evd-bronze-inscriptions-003：引文与 evd-large-seal-script-004 完全相同，
#    内容讲的是大篆的命运，不在金文卡上。
p = EVID / "terms/bronze-inscriptions.md"
lines = p.read_text(encoding="utf-8").splitlines()
keep = [l for l in lines if not l.strip().startswith("| evd-bronze-inscriptions-003 |")]
assert len(keep) == len(lines) - 1, "未找到目标证据行"
p.write_text("\n".join(keep) + "\n", encoding="utf-8")
print("删除 evd-bronze-inscriptions-003")

# 2) 大篆卡补「前序文字」条目（原文：与甲骨文相关的一种文字是古文）
card = UNITS / "terms/large-seal-script.md"
s = card.read_text(encoding="utf-8")
assert "- **前序文字**" not in s
anchor = "- **年代**: 未载（原文只归到「周代」）"
assert anchor in s
s = s.replace(anchor, "- **前序文字**: 与甲骨文相关的古文（古代图形文字），见于商朝晚期与周朝早期铭文\n" + anchor, 1)
card.write_text(s, encoding="utf-8")
print("大篆卡补入「前序文字」")

# 3) 证据行 field 改名为「前序文字」
q = EVID / "terms/large-seal-script.md"
t = q.read_text(encoding="utf-8")
assert "| 前序文字（古文） |" in t
t = t.replace("| 前序文字（古文） |", "| 前序文字 |", 1)
q.write_text(t, encoding="utf-8")
print("证据行 field 改为「前序文字」")

# 4) 补判读
jp = EVID / "_claim_reviews.jsonl"
claims = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
cid = "claim-large-seal-script-004"
assert cid not in {c["claim_id"] for c in claims}
claims.append({
    "claim_id": cid, "ku_id": "units/terms/large-seal-script", "field": "前序文字",
    "claim": "大篆之前有一种与甲骨文相关的古文，见于商朝晚期与周朝早期铭文",
    "outcome": "supported",
    "source_reviews": [{"source_id": "design-history-textbook", "verdict": "supported",
                        "reason": "原文逐字支持"}],
})
jp.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n", encoding="utf-8")
print("补判读，共", len(claims))
