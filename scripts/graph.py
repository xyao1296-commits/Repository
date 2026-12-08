# -*- coding: utf-8 -*-
"""关系规范化与图谱：relations.json + graph.json（派生文件）。

只收 source_backed 卡：草稿卡（tags 含 model_draft）仍在 04-knowledge/units/ 与
_index.json 里，但不进图谱。理由是一份叫"知识图谱"的产物里混着未核实的卡，
读的人无法从结构上分辨哪些边站得住——topic 层早就隔离了草稿，图谱层不能例外。
"""
import json
import datetime
import kds_lib


def main():
    nodes, edges, relations = [], [], []
    n_draft = 0
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        if kds_lib.is_draft(fm):
            n_draft += 1
            continue
        path = kds_lib.rel(p)
        nodes.append({
            "id": path,
            "kind": "ku",
            "type": fm.get("type"),
            "title": fm.get("title"),
        })
        for r in (fm.get("relations") or []):
            rel = {
                "subject": path,
                "predicate": r.get("relation_type"),
                "object": r.get("target"),
                "role": r.get("role"),
                "note": r.get("note"),
            }
            relations.append(rel)
            edges.append({"subject": path, "predicate": r.get("relation_type"), "object": r.get("target")})
        for m in (fm.get("topic_memberships") or []):
            edges.append({"subject": path, "predicate": "topic_member", "object": m.get("topic")})

    # 结构节点：domain → dimension → theme → topic 四级链，边只走一层，
    # 不额外加 topic→dimension 的捷径——两条路径并存时，一致性就没法只靠一处保证。
    dim_path = {}
    for sp in sorted((kds_lib.STRUCTURE / "dimensions").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp)
        if fm:
            did = kds_lib.rel(sp)
            dim_path[sp.stem] = did
            nodes.append({"id": did, "kind": "dimension", "title": fm.get("title"), "code": fm.get("code")})
    for sp in sorted((kds_lib.STRUCTURE / "themes").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp)
        if not fm:
            continue
        thid = kds_lib.rel(sp)
        nodes.append({"id": thid, "kind": "theme", "title": fm.get("title"),
                      "code": fm.get("code"), "dimension": fm.get("dimension")})
        d = dim_path.get(str(fm.get("dimension")))
        if d:
            edges.append({"subject": thid, "predicate": "part_of_dimension", "object": d})
        for t in (fm.get("topics") or []):
            target = (sp.parent / t).resolve()
            try:
                tid = target.relative_to(kds_lib.BASE).as_posix()
            except ValueError:
                tid = t
            edges.append({"subject": tid, "predicate": "part_of_theme", "object": thid})
    for sp in sorted((kds_lib.STRUCTURE / "topics").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp)
        if fm:
            tid = kds_lib.rel(sp)
            nodes.append({"id": tid, "kind": "topic", "title": fm.get("title"), "dimension": fm.get("dimension")})

    graph = {
        "generated": datetime.date.today().isoformat(),
        "scope": "仅 source_backed 卡；model_draft 草稿卡不进图谱",
        "draft_cards_excluded": n_draft,
        "nodes": nodes,
        "edges": edges,
    }
    (kds_lib.BASE / "04-knowledge" / "graph.json").write_text(
        json.dumps(graph, ensure_ascii=False, indent=2), encoding="utf-8")
    (kds_lib.BASE / "04-knowledge" / "relations.json").write_text(
        json.dumps({"generated": datetime.date.today().isoformat(), "relations": relations},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    print("已生成 relations.json（%d 条正式关系）与 graph.json（%d 节点 / %d 边，已剔除 %d 张草稿卡）"
          % (len(relations), len(nodes), len(edges), n_draft))
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
