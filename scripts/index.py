# -*- coding: utf-8 -*-
"""生成知识元索引 units/_index.json（派生文件）。"""
import json
import datetime
import kds_lib


def main():
    cards = []
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        topics = [m.get("topic", "").rsplit("/", 1)[-1].replace(".md", "")
                  for m in (fm.get("topic_memberships") or [])]
        cards.append({
            "path": kds_lib.rel(p),
            "type": fm.get("type"),
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
            "evidence_status": fm.get("evidence_status"),
            "draft": kds_lib.is_draft(fm),
            "primary_dimension": fm.get("primary_dimension"),
            "topics": topics,
        })
    out = {
        "generated": datetime.date.today().isoformat(),
        "count": len(cards),
        "source_backed": sum(1 for c in cards if not c["draft"]),
        "draft": sum(1 for c in cards if c["draft"]),
        "cards": cards,
    }
    dest = kds_lib.UNITS / "_index.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("已生成 %s（%d 张卡）" % (kds_lib.rel(dest), len(cards)))
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
