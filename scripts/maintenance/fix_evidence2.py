# -*- coding: utf-8 -*-
"""复检发现的三类问题一次性处理：
1. 引文归错卡（小篆的系统规模、罗马字母的传播）→ 删除 / 移到腓尼基字母；
2. 证据行 field 与卡字段不同名（战船推进方式、铁铸材料性质）→ 改名对齐；
3. 有卡字段但无判读 → 补判读（引文均已在证据表内，不新造文字）。
"""
import sys, json
sys.path.insert(0, r"E:/知识库/my-agent/scripts")
import kds_lib as L
import check_pipeline as C

EV = L.BASE / "04-knowledge" / "evidence"


def lines_of(name):
    return (EV / name).read_text(encoding="utf-8").splitlines()


def save(name, lines):
    (EV / name).write_text("\n".join(lines) + "\n", encoding="utf-8")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def row_line(c):
    return "| " + " | ".join(c) + " |"


# ---------- 1. 小篆「系统规模」：引文是公元前1400年的汉字字数，与小篆（前2世纪）无关；
#            同一句已作为 chinese-script 的 proposed_period 证据行存在 ----------
sf = "terms/small-seal-script.md"
ls = lines_of(sf)
before = len([l for l in ls if l.strip().startswith("| evd-")])
ls = [l for l in ls if not l.strip().startswith("| evd-small-seal-script-002 |")]
save(sf, ls)
print("删除 small-seal 002（归错卡且与 chinese-script 002 重复）：%d → %d 行"
      % (before, before - 1))

# ---------- 2. 罗马字母「传播」：引文讲的是腓尼基字母经商人传播，属腓尼基卡的 scope_note ----------
rf = "terms/roman-alphabet.md"
lr = lines_of(rf)
moved = next(cells(l) for l in lr if l.strip().startswith("| evd-roman-alphabet-003 |"))
lr = [l for l in lr if not l.strip().startswith("| evd-roman-alphabet-003 |")]
save(rf, lr)
moved[0] = "evd-phoenician-alphabet-004"
moved[1] = "units/terms/phoenician-alphabet"
moved[2] = "scope_note"
pf = "terms/phoenician-alphabet.md"
lp = lines_of(pf)
lp.append(row_line(moved))
save(pf, lp)
print("迁移 罗马字母003 → 腓尼基字母004（field=scope_note）")

# ---------- 3. 证据行 field 改名对齐卡字段 ----------
RENAME = [
    ("terms/bireme.md", "evd-bireme-004", "推进方式", "推进"),
    ("procedures/iron-casting.md", "evd-iron-casting-004", "材料性质", "意义"),
]
for name, eid, old, new in RENAME:
    ls = lines_of(name)
    for i, l in enumerate(ls):
        if l.strip().startswith("| " + eid + " |"):
            c = cells(l)
            assert c[2] == old, (eid, c[2])
            c[2] = new
            ls[i] = row_line(c)
    save(name, ls)
    print("改名 %s: %s → %s" % (eid, old, new))

# 铁器「意义」还有一句「早于欧洲2,000年」未被任何证据行记录，补一行
lf = lines_of("procedures/iron-casting.md")
lf.append(row_line([
    "evd-iron-casting-005", "units/procedures/iron-casting", "意义", "design-history-textbook",
    "「中国」", "中国出现铁器的时间大约比欧洲早2,000年。",
    "interpretive_claim", "book_design-history-textbook", "—"]))
save("procedures/iron-casting.md", lf)
print("补行 iron-casting 005（意义·早2,000年）")

# ---------- 4. 补判读 ----------
NEW = [
    ("claim-piecemoldcasting-071", "units/procedures/piece-mold-casting", "action_name",
     "该铸造法名为「范铸法」，原文称其「商朝最先应用」", "原文逐字支持"),
    ("claim-aurignacian-004", "units/terms/aurignacian", "制作者",
     "奥瑞纳工具由迁徙到欧洲的智人制造", "原文逐字支持"),
    ("claim-bireme-004", "units/terms/bireme", "设计要点",
     "双排桨设计在有限空间内把桨手数增至两倍，从而大幅提高航速", "原文逐字支持"),
    ("claim-bireme-005", "units/terms/bireme", "推进",
     "帆桨并用：船长主要依靠桅杆与船帆航行，无风时才命桨手划船", "原文逐字支持"),
    ("claim-mousterian-004", "units/terms/mousterian", "制作工艺",
     "莫斯特工具由勒瓦卢瓦技术制成，该技术把石芯像龟甲一样通体磨光", "原文逐字支持"),
    ("claim-regularscript-004", "units/terms/regular-script", "书写工具",
     "中国书法家用毛笔书写，并通过笔画变化创造书法", "原文逐字支持"),
    ("claim-ironcasting-004", "units/procedures/iron-casting", "意义",
     "中国出现铁器比欧洲早约 2,000 年；铁比青铜硬得多，令使用者获得军事优势", "原文逐字支持"),
]
jp = EV / "_claim_reviews.jsonl"
claims = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
have = {c["claim_id"] for c in claims}
for cid, ku, field, text, reason in NEW:
    if cid in have:
        print("跳过（已存在）", cid)
        continue
    claims.append({"claim_id": cid, "ku_id": ku, "field": field, "claim": text,
                   "outcome": "supported",
                   "source_reviews": [{"source_id": "design-history-textbook",
                                       "verdict": "supported", "reason": reason}]})
    print("补判读", cid, "·", field)
jp.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n", encoding="utf-8")
print("判读共", len(claims), "条")
