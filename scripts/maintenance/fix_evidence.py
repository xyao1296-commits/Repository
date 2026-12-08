# -*- coding: utf-8 -*-
"""补齐证据行：有些字段与既有证据行共用同一句引文，只是没单独出行。
同一句原文同时支撑卡上多个字段时，按"一个字段一行"补行，引文照抄，不新造文字。
"""
import sys, re
sys.path.insert(0, r"E:/知识库/my-agent/scripts")
import kds_lib as L
import check_pipeline as C

EV = L.BASE / "04-knowledge" / "evidence"

# (证据表相对路径, 新 evidence_id, 新 field, 引文来源行 evidence_id)
ADD = [
    ("persons/christian-jurgensen-thomsen.md", "evd-christian-jurgensen-thomsen-003", "occupation",
     "evd-christian-jurgensen-thomsen-001"),
    ("persons/christian-jurgensen-thomsen.md", "evd-christian-jurgensen-thomsen-004", "name_zh",
     "evd-christian-jurgensen-thomsen-001"),
    ("persons/daniel-wilson.md", "evd-daniel-wilson-003", "occupation", "evd-daniel-wilson-001"),
    ("procedures/piece-mold-casting.md", "evd-piece-mold-casting-003", "period_developed",
     "evd-piece-mold-casting-001"),
    ("terms/greek-alphabet.md", "evd-greek-alphabet-002", "来源", "evd-greek-alphabet-001"),
    ("terms/large-seal-script.md", "evd-large-seal-script-004", "命运", "evd-large-seal-script-001"),
    ("terms/small-seal-script.md", "evd-small-seal-script-003", "年代", "evd-small-seal-script-001"),
    ("terms/regular-script.md", "evd-regular-script-004", "使用时长", "evd-regular-script-002"),
    ("terms/bronze-inscriptions.md", "evd-bronze-inscriptions-004", "时期",
     "evd-bronze-inscriptions-001"),
]

# (证据表, evidence_id, 旧 field, 新 field)
RENAME = [
    ("terms/aurignacian.md", "evd-aurignacian-004", "年代矛盾（图注）", "时期"),
    ("terms/bronze-inscriptions.md", "evd-bronze-inscriptions-002", "与甲骨文的区分", "与甲骨文的关系"),
    ("terms/regular-script.md", "evd-regular-script-002", "特征与使用时长", "特征"),
]


def load_rows(path):
    """返回 [(原始行, 8 个单元格)]，保持原顺序与原文。"""
    rows, lines = [], path.read_text(encoding="utf-8").splitlines()
    for line in lines:
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) != 9 or cells[0] in ("evidence_id",) or cells[0].startswith("---"):
            continue
        rows.append((line, cells))
    return rows, lines


for rel, new_id, field, src_id in ADD:
    path = EV / rel
    rows, lines = load_rows(path)
    src = next((c for _, c in rows if c[0] == src_id), None)
    assert src, "%s 找不到 %s" % (rel, src_id)
    if any(c[0] == new_id for _, c in rows):
        print("跳过（已存在）", new_id)
        continue
    new = [new_id, src[1], field, src[3], src[4], src[5], src[6], src[7], src[8]]
    lines.append("| " + " | ".join(new) + " |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("补行 %s · %s（引文同 %s）" % (rel, field, src_id))

for rel, eid, old, new in RENAME:
    path = EV / rel
    txt = path.read_text(encoding="utf-8")
    lines = txt.splitlines()
    hit = 0
    for i, line in enumerate(lines):
        if line.strip().startswith("| " + eid + " |"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells[2] != old:
                print("!! %s 当前 field=%s，非预期 %s" % (eid, cells[2], old))
                continue
            cells[2] = new
            lines[i] = "| " + " | ".join(cells) + " |"
            hit += 1
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("改名 %s: %s → %s（%d 处）" % (eid, old, new, hit))
