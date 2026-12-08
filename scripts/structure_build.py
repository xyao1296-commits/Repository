# -*- coding: utf-8 -*-
"""重建结构索引 structure/_index.json（派生文件）：维度与 Topic 及其成员 KU。"""
import json
import datetime
import kds_lib


def main():
    # 收集 topic_memberships：topic 相对路径 -> [(card_path, role, primary)]
    members = {}
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        card = kds_lib.rel(p)
        for m in (fm.get("topic_memberships") or []):
            topic_raw = m.get("topic", "")
            resolved = (p.parent / topic_raw).resolve()
            try:
                topic_rel = resolved.relative_to(kds_lib.BASE).as_posix()
            except ValueError:
                topic_rel = topic_raw
            members.setdefault(topic_rel, []).append({
                "card": card, "role": m.get("role"), "primary": m.get("primary"),
            })

    dimensions = []
    for sp in sorted((kds_lib.STRUCTURE / "dimensions").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp)
        if not fm:
            continue
        dimensions.append({
            "path": kds_lib.rel(sp),
            "code": fm.get("code"),
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
            "status": fm.get("status"),
        })

    # Theme 层：theme 文件持有 topics 列表（单一真源），topic 侧反查由本脚本生成，
    # 不让两边各写一份——两份手写清单迟早会不一致。
    themes = []
    topic_to_themes = {}
    for sp in sorted((kds_lib.STRUCTURE / "themes").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp)
        if not fm:
            continue
        rel_topics = []
        for t in (fm.get("topics") or []):
            resolved = (sp.parent / t).resolve()
            try:
                rel_t = resolved.relative_to(kds_lib.BASE).as_posix()
            except ValueError:
                rel_t = t
            rel_topics.append(rel_t)
            topic_to_themes.setdefault(rel_t, []).append(kds_lib.rel(sp))
        themes.append({
            "path": kds_lib.rel(sp),
            "code": fm.get("code"),
            "title": fm.get("title"),
            "name_en": fm.get("name_en"),
            "dimension": fm.get("dimension"),
            "status": fm.get("status"),
            "topic_count": len(rel_topics),
            "topics": rel_topics,
        })

    topics = []
    for sp in sorted((kds_lib.STRUCTURE / "topics").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp)
        if not fm:
            continue
        topic_rel = kds_lib.rel(sp)
        m = members.get(topic_rel, [])
        topics.append({
            "path": topic_rel,
            "title": fm.get("title"),
            "dimension": fm.get("dimension"),
            "status": fm.get("status"),
            "themes": topic_to_themes.get(topic_rel, []),
            "member_count": len(m),
            "members": m,
        })

    out = {
        "generated": datetime.date.today().isoformat(),
        "dimension_count": len(dimensions),
        "theme_count": len(themes),
        "topic_count": len(topics),
        "dimensions": dimensions,
        "themes": themes,
        "topics": topics,
    }
    dest = kds_lib.STRUCTURE / "_index.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("已生成 %s（%d 维度 / %d Theme / %d Topic）"
          % (kds_lib.rel(dest), len(dimensions), len(themes), len(topics)))
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
