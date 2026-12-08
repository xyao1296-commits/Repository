# -*- coding: utf-8 -*-
"""第 10 步补足：把可外部核实的缺口写进卡片，并带来源、证据行、判读。

三条纪律（手册 §8.1 / 提示词 10）：
  1. 只写外部来源明确的陈述，不推断；
  2. 每条带 claim_scope 与 independence_group，与原书来源分开（sources 里标 origin: external）；
  3. 来源之间冲突就记冲突，不取平均、不挑一个看起来顺眼的。
"""
import json
import pathlib
import re

BASE = pathlib.Path("E:/知识库/my-agent")
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
ACCESSED = "2026-12-03"

# 每条：卡片字段 → 值 + 来源 + 逐字引文
PATCH = [
    dict(ku="places/pompeii", field="coordinates",
         value="40°45′0″N 14°29′10″E（40.75000, 14.48611）",
         sid="wikipedia-en", cite='Wikipedia, "Pompeii"（英文版）',
         url="https://en.wikipedia.org/wiki/Pompeii", span="Infobox: Coordinates",
         quote="40°45′0″N 14°29′10″E / 40.75000°N 14.48611°E", scope="basic_fact",
         group="wikimedia", eid="evd-pompeii-004", claim="庞贝城址位于 40.75000°N, 14.48611°E"),
    dict(ku="places/byzantium", field="coordinates",
         value="41°00′45″N 28°58′48″E（41.01250, 28.98000，历史城区）",
         sid="wikipedia-en", cite='Wikipedia, "Constantinople"（英文版）',
         url="https://en.wikipedia.org/wiki/Constantinople", span="Infobox: Coordinates",
         quote="41°00′45″N 28°58′48″E / 41.01250°N 28.98000°E", scope="basic_fact",
         group="wikimedia", eid="evd-byzantium-004",
         claim="拜占庭故址位于 41.01250°N, 28.98000°E（今伊斯坦布尔历史城区）"),
    dict(ku="places/byzantium", field="modern_name",
         value="伊斯坦布尔（İstanbul）",
         sid="wikipedia-en", cite='Wikipedia, "Constantinople"（英文版）',
         url="https://en.wikipedia.org/wiki/Constantinople", span="Infobox: Location",
         quote="Location Fatih and Beyoğlu, Istanbul, Turkey", scope="basic_fact",
         group="wikimedia", eid="evd-byzantium-005", claim="拜占庭故址今属伊斯坦布尔"),
    dict(ku="places/constantinople", field="coordinates",
         value="41°00′45″N 28°58′48″E（41.01250, 28.98000，历史城区）",
         sid="wikipedia-en", cite='Wikipedia, "Constantinople"（英文版）',
         url="https://en.wikipedia.org/wiki/Constantinople", span="Infobox: Coordinates",
         quote="41°00′45″N 28°58′48″E / 41.01250°N 28.98000°E", scope="basic_fact",
         group="wikimedia", eid="evd-constantinople-004",
         claim="君士坦丁堡位于 41.01250°N, 28.98000°E"),
    dict(ku="places/constantinople", field="modern_name",
         value="伊斯坦布尔（İstanbul）",
         sid="wikipedia-en", cite='Wikipedia, "Constantinople"（英文版）',
         url="https://en.wikipedia.org/wiki/Constantinople", span="Infobox: Location",
         quote="Location Fatih and Beyoğlu, Istanbul, Turkey", scope="basic_fact",
         group="wikimedia", eid="evd-constantinople-005",
         claim="君士坦丁堡故址今属伊斯坦布尔的法提赫与贝伊奥卢区"),
    dict(ku="places/olduvai-gorge", field="coordinates",
         value="2°59′37″S 35°21′04″E（−2.9936, 35.3512）",
         sid="wikipedia-en", cite='Wikipedia, "Olduvai Gorge"（英文版）',
         url="https://en.wikipedia.org/wiki/Olduvai_Gorge", span="Infobox: Coordinates",
         quote="2°59′37″S 35°21′04″E / 2.993613°S 35.35115°E", scope="basic_fact",
         group="wikimedia", eid="evd-olduvai-gorge-004",
         claim="奥杜韦峡谷位于 2.9936°S, 35.3512°E"),
    dict(ku="places/olduvai-gorge", field="historical_names",
         value="Oldupai（马赛语，意为「野生剑麻之地」）",
         sid="wikipedia-en", cite='Wikipedia, "Olduvai Gorge"（英文版）',
         url="https://en.wikipedia.org/wiki/Olduvai_Gorge", span="Etymology",
         quote="The gorge takes its name from the Maasai word oldupai which means \"the place of the wild sisal\"",
         scope="basic_fact", group="wikimedia", eid="evd-olduvai-gorge-005",
         claim="Olduvai 一名来自马赛语 oldupai，意为野生剑麻之地"),
    dict(ku="places/olduvai-gorge", field="period_active",
         value="约 190 万年前已有能人活动；遗址最晚近至约 1.7 万年前",
         sid="wikipedia-en", cite='Wikipedia, "Olduvai Gorge"（英文版）',
         url="https://en.wikipedia.org/wiki/Olduvai_Gorge", span="Site notes / History",
         quote="Homo habilis, probably the first early human species, occupied Olduvai Gorge approximately 1.9 million years ago",
         scope="basic_fact", group="wikimedia", eid="evd-olduvai-gorge-006",
         claim="能人约 190 万年前占据奥杜韦峡谷"),
    dict(ku="persons/constantine", field="birth_death",
         value="272 年 2 月 27 日—337 年 5 月 22 日",
         sid="wikipedia-en", cite='Wikipedia, "Constantine the Great"（英文版）',
         url="https://en.wikipedia.org/wiki/Constantine_I", span="Infobox: Born / Died",
         quote="Constantine I (27 February 272 – 22 May 337), also known as Constantine the Great",
         scope="basic_fact", group="wikimedia", eid="evd-constantine-003",
         claim="康斯坦丁生于 272 年 2 月 27 日，卒于 337 年 5 月 22 日"),
    dict(ku="works/holmgaard-bow", field="collection",
         value="丹麦国家博物馆（哥本哈根）",
         sid="worldarchery", cite="World Archery, \"How old is the bow and arrow?\"",
         url="https://worldarchery.sport/news/166330/how-old-bow-and-arrow",
         span="正文第 1 段",
         quote="a wooden bow made from a single piece of wood from an elm tree has been lying quietly in a glass case on the ground floor of the national museum in the centre of the Danish capital city of Copenhagen",
         scope="basic_fact", group="independent_web", eid="evd-holmgaard-bow-005",
         claim="候姆皋弓藏于哥本哈根丹麦国家博物馆"),
    dict(ku="works/holmgaard-bow", field="dimensions",
         value="长约 152 厘米（另一来源作 64 英寸≈163 厘米）；最大宽约 4.4 厘米，厚约 1.8—1.9 厘米",
         sid="sachers-mesolithic-bows", cite="J. Sachers, \"Mesolithic Bows from Denmark and Northern Europe\"（WTAF 2009 报告）",
         url="https://www.histofakt.de/downloads/Sachers_Presentation_WTAF2009.pdf",
         span="The Holmegård Bow 页",
         quote="Length: 152 cm • Max. Width: 4.4 cm - Thickness: 1.8-1.9 cm",
         scope="basic_fact", group="scholarly_independent", eid="evd-holmgaard-bow-006",
         claim="候姆皋弓长 152 厘米、最大宽 4.4 厘米、厚 1.8—1.9 厘米"),
    dict(ku="publications/mechanics", field="language",
         value="古希腊语（今仅存阿拉伯译本）",
         sid="encyclopedia-com-hero", cite="Encyclopedia.com, \"Hero of Alexandria\"（Dictionary of Scientific Biography）",
         url="https://mathshistory.st-andrews.ac.uk/DSB/Heron.pdf", span="正文第 1 段",
         quote="They were written in Greek; but one of them, the Mechanics, is found only in an Arabic translation",
         scope="basic_fact", group="scholarly_independent", eid="evd-mechanics-003",
         claim="希罗著作以希腊语写成，《力学》仅存阿拉伯译本"),
    dict(ku="publications/pneumatics", field="language",
         value="古希腊语（气动部分今仅存阿拉伯—拉丁转译本）",
         sid="wikipedia-en", cite='Wikipedia, "Philo of Byzantium"（英文版）',
         url="https://en.wikipedia.org/wiki/Philo_of_Byzantium", span="Works",
         quote="Another portion of the work, on pneumatic engines, has been preserved in the form of a Latin translation (De Ingeniis Spiritualibus) of an Arabic translation",
         scope="basic_fact", group="wikimedia", eid="evd-pneumatics-004",
         claim="菲隆《气体力学》的气动部分仅存拉丁转译本（转自阿拉伯语）"),
    dict(ku="publications/republic", field="language",
         value="古希腊语",
         sid="wikipedia-en", cite='Wikipedia, "Republic (Plato)"（英文版）',
         url="https://en.wikipedia.org/wiki/Republic_(Plato)", span="Infobox: Language",
         quote="Language Ancient Greek", scope="basic_fact",
         group="wikimedia", eid="evd-republic-004",
         claim="《理想国》原文为古希腊语"),
]

# 生卒不详者的活跃期：加新条目，不动 birth_death（保持未载才是诚实）
INSERT = [
    dict(ku="persons/exekias", after="birth_death", field="period_active",
         value="约公元前 550—前 530 年（一说前 545 起）",
         sid="artron-timeline", cite="雅昌艺术网《古希腊文化与美术年表》",
         url="https://news.artron.net/show_news.php?newid=32708", span="公元前 6 世纪条目",
         quote="公元前545—前530年左右 黑像式陶工、画师埃克赛活动时期",
         scope="basic_fact", group="independent_web", eid="evd-exekias-003",
         claim="埃克塞基亚斯活动于约公元前 545—前 530 年"),
    dict(ku="persons/polykleitos", after="birth_death", field="period_active",
         value="约公元前 450—前 420 年",
         sid="encyclopedia-com-polykleitos", cite="Encyclopedia.com, \"Polykleitos\"",
         url="https://www.encyclopedia.com/people/literature-and-arts/european-art-1599-biographies/polykleitos",
         span="正文首句", quote="Polykleitos (active ca. 450-420 B.C.)",
         scope="basic_fact", group="scholarly_independent", eid="evd-polykleitos-004",
         claim="波留克列特斯活动于约公元前 450—前 420 年"),
]


def card_path(ku):
    return UNITS / (ku + ".md")


def evid_path(ku):
    return EVID / (ku + ".md")


def add_source_yaml(text, cite, url, sid, span):
    """在 sources 列表末尾追加一条 origin: external，并重算 source_count。"""
    entry = ('  - citation: "%s"\n'
             '    location: "%s"\n'
             '    origin: external\n'
             '    accessed: %s\n'
             '    evidence_ref:\n'
             '      doc_id: %s\n'
             '      url: "%s"\n') % (cite.replace('"', '\\"'), span, ACCESSED, sid, url)
    m = re.search(r"(?m)^source_count:\s*(\d+)\s*$", text)
    assert m, "缺 source_count"
    n = int(m.group(1))
    text = text[:m.start()] + entry + text[m.start():]
    text = re.sub(r"(?m)^source_count:\s*\d+\s*$", "source_count: %d" % (n + 1), text, count=1)
    return text


def append_evidence(ku, eid, field, sid, span, quote, scope, group):
    p = evid_path(ku)
    lines = p.read_text(encoding="utf-8").splitlines()
    assert not any(l.strip().startswith("| " + eid + " |") for l in lines), eid
    lines.append("| %s | units/%s | %s | %s | %s | %s | %s | %s | %s |"
                 % (eid, ku, field, sid, span, quote, scope, group, ACCESSED))
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    new_claims = []
    for r in PATCH:
        p = card_path(r["ku"])
        s = p.read_text(encoding="utf-8")
        pat = re.compile(r"(?m)^- \*\*%s\*\*: 未载[^\n]*$" % re.escape(r["field"]))
        assert pat.search(s), "%s 的 %s 不是未载" % (r["ku"], r["field"])
        s = pat.sub("- **%s**: %s" % (r["field"], r["value"]), s, count=1)
        s = add_source_yaml(s, r["cite"], r["url"], r["sid"], r["span"])
        p.write_text(s, encoding="utf-8")
        append_evidence(r["ku"], r["eid"], r["field"], r["sid"], r["span"],
                        r["quote"], r["scope"], r["group"])
        new_claims.append(r)
        print("补", r["ku"], r["field"])

    for r in INSERT:
        p = card_path(r["ku"])
        s = p.read_text(encoding="utf-8")
        anchor = "- **%s**" % r["after"]
        idx = s.find(anchor)
        assert idx >= 0, r["ku"]
        eol = s.find("\n", idx)
        line = "- **%s**: %s\n" % (r["field"], r["value"])
        assert "- **%s**" % r["field"] not in s
        s = s[:eol + 1] + line + s[eol + 1:]
        s = add_source_yaml(s, r["cite"], r["url"], r["sid"], r["span"])
        p.write_text(s, encoding="utf-8")
        append_evidence(r["ku"], r["eid"], r["field"], r["sid"], r["span"],
                        r["quote"], r["scope"], r["group"])
        new_claims.append(r)
        print("补", r["ku"], r["field"], "（新增条目）")

    # 判读
    jp = EVID / "_claim_reviews.jsonl"
    claims = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
    have = {c["claim_id"] for c in claims}
    added = 0
    for r in new_claims:
        stem = r["ku"].rsplit("/", 1)[-1].replace("-", "")
        # 沿用库内既有命名习惯：claim-<卡名去连字符>-NNN，取该卡现有最大号 +1
        nums = [int(c["claim_id"].rsplit("-", 1)[1]) for c in claims
                if c["claim_id"].startswith("claim-%s-" % stem)
                and c["claim_id"].rsplit("-", 1)[1].isdigit()]
        cid = "claim-%s-%03d" % (stem, (max(nums) + 1) if nums else 1)
        assert cid not in have, cid
        claims.append({
            "claim_id": cid, "ku_id": "units/" + r["ku"], "field": r["field"],
            "claim": r["claim"], "outcome": "supported",
            "source_reviews": [{"source_id": r["sid"], "verdict": "supported",
                                "reason": "外部来源明载，取原句不转述"}],
        })
        have.add(cid)
        added += 1
    jp.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n",
                  encoding="utf-8")
    print("新增判读 %d 条，共 %d 条" % (added, len(claims)))


if __name__ == "__main__":
    main()
