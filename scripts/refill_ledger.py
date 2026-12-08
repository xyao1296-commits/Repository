# -*- coding: utf-8 -*-
"""补足台账（对应搭建手册 §8.1「补足」与第 10 步）。

扫描所有 `- **字段**: 未载`，按能不能补、该找谁补分成三类，输出可重建的台账。
台账不写「补什么内容」，只写「这一格为什么空、下一步该做哪件事」——
内容必须逐行读来源后才写，不能在台账阶段先编好。

分类口径：
  N/A       该类对象在语义上没有这个属性（史前器物的设计者、单件实物的型号），
            补了是伪造，应保持「未载」并在台账留档
  EXT       有客观值、可从外部权威源核实（坐标、馆藏、生卒、出版项）
  SRC       属原书覆盖范围但原文没写；补它等于扩大来源，须先回原文确认
"""
import collections
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts"))
import kds_lib  # noqa: E402

# 语义上无值的字段：保持未载是正确的，不必补
NOT_APPLICABLE = {
    ("work", "designer"): "史前或无名工匠制作，来源与外部均无署名者",
    ("work", "manufacturer"): "前工业单件制作，无制造商标识",
    ("work", "version_or_model"): "单件实物，无型号/版本概念",
    ("work", "production_nature"): "原文未言量产与否，外部亦无据可改判",
    ("work", "medium"): "原文只述形制未述材质",
    ("person", "nationality"): "史前或族属不明人物，现代国籍概念不适用",
    ("place", "administrative_context"): "古代城址，现代行政区划不构成其属性",
    ("procedure", "developed_by"): "技术为长期累积，无单一发明者可归（得名地≠发明者）",
}

# 领域文献才能定的，通用网络源不可用（写了也是二手转述）
DOMAIN_ONLY = {
    ("publication", "publisher"): "古籍无现代出版项；书目字段不参与核验（手册 §6.4）",
    ("publication", "publication_year"): "成书年代须专业文献，通用网络源不可靠",
    ("publication", "author"): "作者归属有争议或佚名，须专业文献",
    ("publication", "methodology"): "属文本内容判断，须读原书，非外部事实",
}

# 单卡特判：同一字段在不同卡上能不能补并不一样
SPECIAL = {
    "units/persons/byzas": {"birth_death": "传说人物，无可靠生卒年"},
    "units/persons/exekias": {"birth_death": "生卒不详，仅有活跃期（见 period_active）"},
    "units/persons/polykleitos": {"birth_death": "生卒不详，仅有活跃期（见 period_active）"},
    "units/places/saint-acheul": {"period_active": "该字段指地点使用期；阿舍利文化年代是文化年代，填此不成立"},
}

# 有客观值、可外部核实
EXTERNAL = {
    "coordinates", "collection", "birth_death", "period_active", "nationality",
    "publisher", "publication_year", "language", "author", "historical_names",
    "dimensions", "developed_by", "modern_name", "methodology",
}


def classify(t, field, ku=""):
    f = field.strip()
    if f in (SPECIAL.get(ku) or {}):
        return "N/A", SPECIAL[ku][f]
    if (t, f) in NOT_APPLICABLE:
        return "N/A", NOT_APPLICABLE[(t, f)]
    if (t, f) in DOMAIN_ONLY:
        return "SRC", DOMAIN_ONLY[(t, f)]
    if f in EXTERNAL:
        return "EXT", "可查权威源"
    return "SRC", "属原书范围但原文未写，须回原文确认"


def main():
    rows = []
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None or kds_lib.is_draft(fm):
            continue
        t = fm.get("type")
        body = p.read_text(encoding="utf-8")
        ku = "units/" + p.relative_to(kds_lib.UNITS).as_posix().rsplit(".", 1)[0]
        for line in body.splitlines():
            s = line.strip()
            if not s.startswith("- **") or "未载" not in s:
                continue
            head, _, val = s[4:].partition("**:")
            if not val.strip().startswith("未载"):
                continue
            field = head.strip()
            kind, why = classify(t, field, ku)
            rows.append((ku, t, field, kind, why))

    by_kind = collections.Counter(r[3] for r in rows)
    by_type = collections.Counter((r[1], r[3]) for r in rows)

    out = ["# 补足台账 — 未载字段清单", "",
           "> 由 `scripts/refill_ledger.py` 生成，可重建。当前 %d 处未载（真实卡 %d 张）。" % (
               len(rows), len({r[0] for r in rows})),
           "> 分类：**N/A** 语义上无此属性（保持未载即正确）／**EXT** 可外部核实／**SRC** 属原书范围但原文未写。",
           "> 台账只定「该做哪件事」，不预写内容——内容须逐行读来源后写入，并带证据行与 `origin: external`。", ""]
    out.append("## 一、总量")
    out.append("")
    out.append("| 类别 | 条数 | 含义 |")
    out.append("|---|---|---|")
    label = {"N/A": "语义无值，不补", "EXT": "待外部核实", "SRC": "待回原文确认"}
    for k in ("EXT", "SRC", "N/A"):
        out.append("| %s | %d | %s |" % (k, by_kind.get(k, 0), label[k]))
    out.append("")

    out.append("## 二、按类型 × 类别")
    out.append("")
    out.append("| 类型 | EXT | SRC | N/A |")
    out.append("|---|---|---|---|")
    for t in sorted({r[1] for r in rows}):
        out.append("| %s | %d | %d | %d |" % (
            t, by_type.get((t, "EXT"), 0), by_type.get((t, "SRC"), 0), by_type.get((t, "N/A"), 0)))
    out.append("")

    out.append("## 三、逐条清单")
    out.append("")
    out.append("| 卡片 | 类型 | 字段 | 类别 | 处理建议 |")
    out.append("|---|---|---|---|---|")
    order = {"EXT": 0, "SRC": 1, "N/A": 2}
    for ku, t, field, kind, why in sorted(rows, key=lambda r: (order[r[3]], r[0], r[2])):
        out.append("| `%s` | %s | %s | %s | %s |" % (ku, t, field, kind, why))
    out.append("")

    dest = BASE / "03-processing" / "reports" / "refill-ledger.md"
    dest.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("已生成 %s：%d 处未载（EXT %d / SRC %d / N/A %d）" % (
        kds_lib.rel(dest), len(rows), by_kind.get("EXT", 0),
        by_kind.get("SRC", 0), by_kind.get("N/A", 0)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
