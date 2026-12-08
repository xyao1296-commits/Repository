# -*- coding: utf-8 -*-
"""v1.3：part_of 扩 range + 新增 documented_in + 4 张端点卡 + 5 条关系。

全部引文先回原文逐字断言，再落盘；YAML 用 yaml.safe_load 回读验证。
"""
import json
import pathlib
import re

import yaml

BASE = pathlib.Path("E:/知识库/my-agent")
UNITS = BASE / "04-knowledge" / "units"
EVID = BASE / "04-knowledge" / "evidence"
SRC = "02-sources/design-history-textbook/ch03-classical-byzantine.md"
LINES = (BASE / SRC).read_text(encoding="utf-8").splitlines()
DOC = "design-history-textbook"
TODAY = "2026-12-03"


def yq(s):
    """转成 YAML 双引号标量（引号与反斜杠转义）。"""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def sec(line_no):
    """返回某行所属小节标题。"""
    head = None
    for i, l in enumerate(LINES[:line_no], 1):
        if l.startswith("## "):
            head = l[3:].strip()
    return head


# ---------- 1. 谓词契约 v1.3 ----------
rt = BASE / "relation-types.md"
t = rt.read_text(encoding="utf-8")

old_part = "| `part_of` | term → term | 同一分类体系内的层级包含（书体 ∈ 文字系统） | `has_part` |"
new_part = (
    "| `part_of` | term/work → term | 同一分类体系内的层级包含（书体 ∈ 文字系统；器物 ∈ 某考古文化） | `has_part` |\n"
    "| `documented_in` | work/procedure → publication | 某设计物/工艺见于某文献的记载 | `documents` |"
)
assert old_part in t, "part_of 总表行未找到"
t = t.replace(old_part, new_part, 1)

new_sec = """
### 2.5 语料驱动新增（v1.3）

第 3 章出现两类前 26 条谓词接不上的关系，按「先有实例、再动契约」的顺序处理：

| 谓词 | 改动 | 原文实例 | 落库 |
|---|---|---|---|
| `part_of` | range 由 `term` 扩到 `term/work` | ch03 L0119「拉坦诺文化后期的金属制品古讷斯楚普大锅」；ch02 L0157/L0159/L0163 书体序列 5 例 | 6 |
| `documented_in` | 新增（work/procedure → publication） | ch03 L0135「首次出现在他所著的《气体力学》一书中的水磨」、L0047「在《力学》一书中，希罗描述了螺旋压榨机……」 | 2 |

两条使用约束：

- `part_of` 用于 `work` 时**只许**「器物归属某考古文化/类型群」，note 必须点明是哪一文化；不许拿它记「某物属于某人收藏」（无此谓词）或「某物在某地」（用 `located_at`）。术语之间的用法不变，仍是同一分类体系的层级包含。
- `documented_in` 只记「某文献记载了某物/某工艺」，**不记作者**（作者用 `authored_by`），不记收藏与出土。引文必须含「一书中／所著／记载」这类记述语句，仅有同段共现不算。
- **未达标声明**：`documented_in` 当前只有 2 个实例，低于 §2.4 定的「新谓词 ≥5 条实例」门槛。此处按 `needs_evidence` 同级处理——先落库、标注未达标，待后续章节补到 5 例再视为转正；不写成已达标。这也是本契约里第一条「实例数不足即入库」的谓词，若第 4 章仍无新增，应回退。
"""
anchor = "## 三、关系记录字段"
assert anchor in t
t = t.replace(anchor, new_sec.strip() + "\n\n" + anchor, 1)

t = t.replace(
    "| v1.2 | 谓词总数不变（26）",
    "| v1.3 | 谓词 26 → 27：新增 `documented_in`（work/procedure → publication，2 实例，**未达 5 例门槛**）；`part_of` 的 range 由 term→term 放宽为 term/work→term；补 4 张端点卡（拜占斯、康斯坦丁、菲隆《气体力学》、希罗《力学》），关系 28 → 33 | 第 3 章 L0119 器物归属考古文化、L0135／L0047 文献记载，均在前表无谓词可用；见 `03-processing/reports/relations-backlog.md` 第四、五节 |\n| v1.2 | 谓词总数不变（26）",
    1,
)
rt.write_text(t, encoding="utf-8")
print("契约 v1.3 已写入")

# ---------- 2. 四张端点卡 ----------
CARDS = []

CARDS.append(dict(
    rel="persons/byzas.md", kind="person", sub="other",
    title="拜占斯（Byzas）", en="Byzas",
    span=sec(129), dim="objects-systems-design",
    topic=("../../structure/topics/iron-age-and-byzantium.md", "key_person"),
    desc_zh="传说中率希腊殖民者建立拜占庭城的国王，城名即由其名而来。",
    desc_en="Legendary Greek king after whom the city of Byzantium was named.",
    fields=[
        ("name_original", "Byzas"),
        ("name_zh", "拜占斯"),
        ("birth_death", "未载"),
        ("occupation", "国王（原文称「希腊国王」）"),
        ("nationality", "希腊"),
        ("contribution_scope", "公元前 667 年希腊殖民者建立的城市以其名命名，该城后为拜占庭；原文仅此一处提及，未述其他事迹"),
    ],
    links=["拜占庭](../places/byzantium.md", "君士坦丁堡](../places/constantinople.md"],
    limits="全文仅一句得名记载，无生卒、无事迹；原文冠以「据史料记载」，未辨其历史性。建卡是为承载 `named_after` 端点，不得据本卡作人物史陈述。",
))

CARDS.append(dict(
    rel="persons/constantine.md", kind="person", sub="other",
    title="康斯坦丁（Constantine）", en="Constantine",
    span=sec(129), dim="objects-systems-design",
    topic=("../../structure/topics/iron-age-and-byzantium.md", "key_person"),
    desc_zh="罗马皇帝，330 年在拜占庭重建皇宫；他去世后该城更名为君士坦丁堡。",
    desc_en="Roman emperor who rebuilt the palace at Byzantium in 330; the city was renamed Constantinople after his death.",
    fields=[
        ("name_original", "Constantine"),
        ("name_zh", "康斯坦丁（通行译「君士坦丁」，本库从原文）"),
        ("birth_death", "未载（原文仅记 330 年在拜占庭重建皇宫、337 年去世）"),
        ("occupation", "罗马皇帝"),
        ("nationality", "罗马"),
        ("contribution_scope", "330 年在拜占庭重建皇宫，使该城成为帝国都城；337 年去世后，该城更名为君士坦丁堡"),
    ],
    links=["拜占庭](../places/byzantium.md", "君士坦丁堡](../places/constantinople.md"],
    limits="原文只记与拜占庭相关的两事，未及其它营建活动。译名按原文作「康斯坦丁」，通行「君士坦丁」；slug 用 constantine，不随译名改（与 thomsen 卡同例）。",
))

CARDS.append(dict(
    rel="publications/pneumatics.md", kind="publication", sub="monograph",
    title="《气体力学》（Pneumatics，菲隆）", en="Pneumatics (Philon)",
    span=sec(135), dim="materials-craft-manufacture",
    topic=("../../structure/topics/greek-craft-and-invention.md", "source_publication"),
    desc_zh="拜占庭的菲隆所著力学著作，本章据以指出水磨「首次出现」于其中。",
    desc_en="Mechanical treatise by Philon of Byzantium, cited by the chapter as the first appearance of the water mill.",
    fields=[
        ("title_original", "《气体力学》（Pneumatics）"),
        ("author", "菲隆（Philon，拜占庭）"),
        ("publication_year", "未载"),
        ("publisher", "未载"),
        ("language", "未载"),
        ("core_arguments", "记水磨（原文称水磨「首次出现」于该书）；同段另记弩上链式续箭装置、盥洗盆自动出水装置、自动倾倒酒壶装置，原文未逐项标明是否均出自本书"),
        ("impact", "本章据以说明菲隆把力学一般原理用于民用器械"),
    ],
    links=["菲隆](../persons/philon.md", "直轮水磨](../works/water-mill.md", "《力学》](../publications/mechanics.md"],
    limits="原书未入库，内容仅据本章一句转述；「首次出现」为原文判断，本库未独立核实其是否确为最早记载。**同名书两见**：L0047 列希罗论著亦含《气体力学》（Pneumatics），L0135 的「他所著的《气体力学》」指菲隆。本卡只收菲隆本，希罗本未建卡（本章未述其内容）。",
))

CARDS.append(dict(
    rel="publications/mechanics.md", kind="publication", sub="monograph",
    title="《力学》（Mechanics，希罗）", en="Mechanics (Hero)",
    span=sec(47), dim="materials-craft-manufacture",
    topic=("../../structure/topics/greek-craft-and-invention.md", "source_publication"),
    desc_zh="亚历山大的希罗所著力学著作，其中描述了螺旋压榨机。",
    desc_en="Mechanical treatise by Hero of Alexandria, describing the screw press.",
    fields=[
        ("title_original", "《力学》（Mechanics）"),
        ("author", "希罗（Hero，亚历山大）"),
        ("publication_year", "未载（希罗约 10—70 年）"),
        ("publisher", "未载"),
        ("language", "未载"),
        ("core_arguments", "描述螺旋压榨机如何把橄榄油从橄榄中压榨出来，以及从葡萄中萃取红酒"),
        ("impact", "与《气体力学》《折光仪》《弹弩》并列，为原文所列希罗四种论著之一"),
    ],
    links=["希罗](../persons/hero.md", "螺旋压榨机](../procedures/screw-press.md", "《气体力学》](../publications/pneumatics.md"],
    limits="原书未入库，内容仅据本章一句。**勿与菲隆《力学纲要》（Mechanike Syntaxis）混同**——后者是另一人另一书，见 `persons/philon.md`；两书均属力学传统，但记载对象不同。",
))

for c in CARDS:
    fm = [
        "---",
        "title: %s" % yq(c["title"]),
        "name_en: %s" % yq(c["en"]),
        "type: %s" % c["kind"],
        "sub_type: %s" % c["sub"],
        "evidence_status: source_backed",
        "consensus: tentative",
        "confidence: medium",
        "sources:",
        '  - citation: "设计史教材（书名、作者待补），第 3 章「古典时期和早期拜占庭」"',
        "    location: %s" % yq("「%s」一节" % c["span"].lstrip("·")),
        "    evidence_ref:",
        "      doc_id: %s" % DOC,
        "      source_file: %s" % yq(SRC),
        "      chapter_id: ch03-classical-byzantine",
        "      source_span: %s" % yq("「%s」" % c["span"].lstrip("·")),
        "source_count: 1",
        "created: %s" % TODAY,
        "updated: %s" % TODAY,
        "last_verified: %s" % TODAY,
        "review_due: 2027-12-03",
        "version: 1",
        "primary_domain: design-history",
        "primary_dimension: %s" % c["dim"],
        "topic_memberships:",
        "  - topic: %s" % c["topic"][0],
        "    role: %s" % c["topic"][1],
        "    primary: true",
        "---",
        "",
        "## 描述",
        "",
        "**中文：** %s" % c["desc_zh"],
        "",
        "**English:** %s" % c["desc_en"],
        "",
        "## 核心内容",
        "",
    ]
    fm += ["- **%s**: %s" % (k, v) for k, v in c["fields"]]
    fm += ["", "## 相关知识元", ""]
    fm += ["- [%s" % l for l in c["links"]]
    fm += [
        "",
        "## 验证状态",
        "",
        "- evidence_status: source_backed（单来源）",
        "- verification_level: 未填",
        "- limits: %s" % c["limits"],
        "",
    ]
    p = UNITS / c["rel"]
    assert not p.exists(), "卡片已存在 %s" % c["rel"]
    p.write_text("\n".join(fm), encoding="utf-8")
    print("建卡", c["rel"])

# ---------- 3. 证据表 ----------
EV = {
    "persons/byzas.md": [
        ("evd-byzas-001", "units/persons/byzas", "contribution_scope", "拜占庭",
         "据史料记载，公元前667年，希腊殖民者发现了后来作为拜占庭帝国首都的城市，他们以希腊国王\"拜占斯\"（Byzas）之名为其命名。",
         "source_claim"),
    ],
    "persons/constantine.md": [
        ("evd-constantine-001", "units/persons/constantine", "contribution_scope", "拜占庭",
         "其绝佳的地理位置吸引了罗马康斯坦丁（Constantine）大帝，康斯坦丁于330年在这里重建皇宫。337年，康斯坦丁大帝去世后，这座城市更名为君士坦丁堡。",
         "source_claim"),
    ],
    "publications/pneumatics.md": [
        ("evd-pneumatics-001", "units/publications/pneumatics", "core_arguments", "拜占庭",
         "他随后又将目光转向了其他领域的物品上，如首次出现在他所著的《气体力学》（Pneumatics）一书中的水磨",
         "source_claim"),
    ],
    "publications/mechanics.md": [
        ("evd-mechanics-001", "units/publications/mechanics", "core_arguments", "希腊手工艺品及发明",
         "在《力学》一书中，希罗描述了螺旋压榨机如何把橄榄油从橄榄中压榨出来，以及从葡萄中萃取红酒。",
         "source_claim"),
    ],
}

for rel, rows in EV.items():
    p = EVID / rel
    hdr = [
        "# 证据表 — %s" % next(c["title"] for c in CARDS if c["rel"] == rel),
        "",
        "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for eid, ku, field, span, quote, scope in rows:
        assert quote in (BASE / SRC).read_text(encoding="utf-8"), ("引文不存在", eid)
        line_no = next(i for i, l in enumerate(LINES, 1) if quote.split("。")[0][:20] in l)
        assert sec(line_no).lstrip("·") == span, ("小节不符", eid, sec(line_no), span)
        hdr.append("| %s | %s | %s | %s | 「%s」 | %s | %s | book_%s | — |"
                   % (eid, ku, field, DOC, span, quote, scope, DOC))
    p.write_text("\n".join(hdr) + "\n", encoding="utf-8")
    print("证据表", rel, len(rows), "行")

# ---------- 4. 判读 ----------
jp = EVID / "_claim_reviews.jsonl"
claims = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
have = {c["claim_id"] for c in claims}
NEW = [
    ("claim-byzas-001", "units/persons/byzas", "contribution_scope",
     "拜占斯为传说中希腊国王，前 667 年希腊殖民者以其名为所建城市命名", "原文逐字支持"),
    ("claim-constantine-001", "units/persons/constantine", "contribution_scope",
     "康斯坦丁于 330 年在拜占庭重建皇宫，337 年去世后该城更名为君士坦丁堡", "原文逐字支持"),
    ("claim-pneumatics-001", "units/publications/pneumatics", "core_arguments",
     "水磨首次出现在菲隆所著《气体力学》一书中", "原文逐字支持（「首次出现」系原文判断）"),
    ("claim-mechanics-001", "units/publications/mechanics", "core_arguments",
     "希罗在《力学》中描述了螺旋压榨机榨橄榄油、从葡萄萃取红酒", "原文逐字支持"),
]
for cid, ku, field, text, reason in NEW:
    assert cid not in have, cid
    claims.append({"claim_id": cid, "ku_id": ku, "field": field, "claim": text,
                   "outcome": "supported",
                   "source_reviews": [{"source_id": DOC, "verdict": "supported", "reason": reason}]})
jp.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n", encoding="utf-8")
print("判读共", len(claims))

# ---------- 5. 五条关系 ----------
R = {}

R["places/byzantium.md"] = dict(
    type="named_after", target="../persons/byzas.md", tt="person", role="得名",
    note="原文直书「以希腊国王拜占斯之名为其命名」，place → person 正是 `named_after` 的标准 domain/range。拜占斯的卡只因该句而建，不据此反推任何建城细节。",
    conf="high", src="explicit", review="evidence_backed_relation", line=129,
    quote="他们以希腊国王\"拜占斯\"（Byzas）之名为其命名。")

R["places/constantinople.md"] = dict(
    type="named_after", target="../persons/constantine.md", tt="person", role="得名",
    note="原文只记「337 年康斯坦丁大帝去世后，这座城市更名为君士坦丁堡」，未写「以其名命名」。得名由城名本身推得，故记 inferred 而非 explicit；若后续章节出现「以他命名」的原句，应升为 explicit。",
    conf="medium", src="inferred", review="evidence_backed_relation", line=129,
    quote="337年，康斯坦丁大帝去世后，这座城市更名为君士坦丁堡。")

R["works/gundestrup-cauldron.md"] = dict(
    type="part_of", target="../terms/la-tene-culture.md", tt="term", role="文化归属",
    note="原文称其为「拉坦诺文化后期的金属制品」，器物归属该考古文化器群。按 v1.3 放宽后的 `part_of`，work → term 只许记这一类归属，note 点明体系为拉坦诺文化。",
    conf="high", src="explicit", review="evidence_backed_relation", line=119,
    quote="其中最为鲜明的例子便是拉坦诺文化后期的金属制品古讷斯楚普大锅（Gundestrip Cauldron）")

R["works/water-mill.md"] = dict(
    type="documented_in", target="../publications/pneumatics.md", tt="publication", role="文献记载",
    note="原文「首次出现在他所著的《气体力学》一书中的水磨」。指菲隆本《气体力学》，非希罗同名书；本边只记「见于该文献」，不记作者（作者关系另属 `authored_by`，未建）。",
    conf="high", src="explicit", review="evidence_backed_relation", line=135,
    quote="如首次出现在他所著的《气体力学》（Pneumatics）一书中的水磨")

R["procedures/screw-press.md"] = dict(
    type="documented_in", target="../publications/mechanics.md", tt="publication", role="文献记载",
    note="原文「在《力学》一书中，希罗描述了螺旋压榨机……」。此书为希罗《力学》，勿与菲隆《力学纲要》混同；本边不记作者。",
    conf="high", src="explicit", review="evidence_backed_relation", line=47,
    quote="在《力学》一书中，希罗描述了螺旋压榨机如何把橄榄油从橄榄中压榨出来，以及从葡萄中萃取红酒。")

for rel, r in R.items():
    p = UNITS / rel
    s = p.read_text(encoding="utf-8")
    assert "\nrelations:" not in s, ("已有 relations 段", rel)
    assert r["quote"] in LINES[r["line"] - 1], ("行号不符", rel, r["line"])
    block = "\n".join([
        "relations:",
        "  - relation_type: %s" % r["type"],
        "    target: %s" % r["target"],
        "    target_type: %s" % r["tt"],
        "    role: %s" % yq(r["role"]),
        "    note: %s" % yq(r["note"]),
        "    confidence: %s" % r["conf"],
        "    relation_source: %s" % r["src"],
        "    review_status: %s" % r["review"],
        "    evidence_ref:",
        "      doc_id: %s" % DOC,
        "      source_file: %s" % yq(SRC),
        "      line: %d" % r["line"],
        "      quote: %s" % yq(r["quote"]),
    ])
    marker = "\nprimary_domain: design-history"
    assert marker in s, rel
    s = s.replace(marker, "\n" + block + marker, 1)
    p.write_text(s, encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---", s, re.S).group(1)
    yaml.safe_load(fm)
    print("加边", rel, "→", r["target"])

# ---------- 6. Topic 成员双向 ----------
tp = BASE / "04-knowledge" / "structure" / "topics" / "iron-age-and-byzantium.md"
s = tp.read_text(encoding="utf-8")
old = "- [君士坦丁堡](../../units/places/constantinople.md)（更名后的都城）"
new = (old + "\n- [拜占斯](../../units/persons/byzas.md)（传说中城名所自出的国王）"
             + "\n- [康斯坦丁](../../units/persons/constantine.md)（330 年在此重建皇宫的罗马皇帝）")
assert old in s
s = s.replace(old, new, 1)
s = s.replace(
    "**成员角色**：两个「文化」是考古学分类（`term_anchor`），大锅是其中唯一具名器物；拜占庭与君士坦丁堡是同一座城的前后两个名字，分卡记录（得名与更名是两个事件），不合并。",
    "**成员角色**：两个「文化」是考古学分类（`term_anchor`），大锅是其中唯一具名器物；拜占庭与君士坦丁堡是同一座城的前后两个名字，分卡记录（得名与更名是两个事件），不合并；拜占斯、康斯坦丁为两次命名的施动者（`key_person`），建卡只为承载 `named_after` 端点，本 Topic 不据此作人物评价。",
    1)
tp.write_text(s, encoding="utf-8")
print("iron-age topic 补 2 名成员")

tp = BASE / "04-knowledge" / "structure" / "topics" / "greek-craft-and-invention.md"
s = tp.read_text(encoding="utf-8")
old = "- [《理想国》](../../units/publications/republic.md)（柏拉图论体力劳动者）"
new = (old + "\n- [《气体力学》](../../units/publications/pneumatics.md)（菲隆记水磨）"
             + "\n- [《力学》](../../units/publications/mechanics.md)（希罗记螺旋压榨机）")
assert old in s
s = s.replace(old, new, 1)
s = s.replace(
    "《理想国》为观念来源而非设计物。",
    "《理想国》为观念来源而非设计物；《气体力学》《力学》为记载来源（`source_publication`），与所记器物、工艺分卡——书与物不是同一对象。",
    1)
tp.write_text(s, encoding="utf-8")
print("greek topic 补 2 名成员")
