# -*- coding: utf-8 -*-
"""回填知识卡片的层级字段（primary_domain / primary_dimension / topic_memberships）。
幂等：已含 primary_domain 的卡片会跳过，不会重复插入。
映射来自知识发现报告 discovery-ch01-02.md。
"""
import pathlib

BASE = pathlib.Path(r"e:\知识库\my-agent\04-knowledge\units")

# rel_path -> (dimension_slug, [(topic_slug, role, primary)])
MAPPING = {
    # D1 视觉信息与符号系统
    "terms/cuneiform.md": ("visual-information-symbols", [("writing-systems", "term_anchor", True)]),
    "terms/hieroglyphs.md": ("visual-information-symbols", [("writing-systems", "term_anchor", True)]),
    "terms/phoenician-alphabet.md": ("visual-information-symbols", [("writing-systems", "term_anchor", True)]),
    "terms/oracle-bone-script.md": ("visual-information-symbols", [("writing-systems", "term_anchor", True)]),
    "terms/chinese-script.md": ("visual-information-symbols", [("writing-systems", "term_anchor", True)]),
    "terms/papyrus.md": ("visual-information-symbols", [("writing-systems", "term_anchor", True)]),
    "works/cylinder-seal.md": ("visual-information-symbols", [("symbols-authority-value", "representative_work", True)]),
    "works/lydian-coin.md": ("visual-information-symbols", [("symbols-authority-value", "representative_work", True)]),
    # D2 材料、工艺与制造技术
    "terms/oldowan.md": ("materials-craft-manufacture", [("stone-tool-making", "term_anchor", True)]),
    "terms/acheulean.md": ("materials-craft-manufacture", [("stone-tool-making", "term_anchor", True)]),
    "procedures/levallois-technique.md": ("materials-craft-manufacture", [("stone-tool-making", "procedure", True)]),
    "places/olduvai-gorge.md": ("materials-craft-manufacture", [("stone-tool-making", "geographical_context", True)]),
    "places/saint-acheul.md": ("materials-craft-manufacture", [("stone-tool-making", "geographical_context", True)]),
    "works/jomon-pottery.md": ("materials-craft-manufacture", [
        ("pottery-and-wheel", "representative_work", True),
        ("furniture-and-objects", "representative_work", False),
    ]),
    "procedures/potters-wheel.md": ("materials-craft-manufacture", [("pottery-and-wheel", "procedure", True)]),
    "procedures/piece-mold-casting.md": ("materials-craft-manufacture", [("bronze-casting", "procedure", True)]),
    "works/bronze-ding.md": ("materials-craft-manufacture", [
        ("bronze-casting", "representative_work", True),
        ("furniture-and-objects", "representative_work", False),
    ]),
    # D3 器物、功能与复杂系统
    "works/egyptian-folding-chair.md": ("objects-systems-design", [("furniture-and-objects", "representative_work", True)]),
    "works/holmgaard-bow.md": ("objects-systems-design", [
        ("furniture-and-objects", "representative_work", True),
        ("stone-tool-making", "representative_work", False),
    ]),
    "terms/trireme.md": ("objects-systems-design", [("ships-and-cities", "term_anchor", True)]),
    "places/uruk.md": ("objects-systems-design", [("ships-and-cities", "geographical_context", True)]),
    "places/mohenjo-daro.md": ("objects-systems-design", [("ships-and-cities", "geographical_context", True)]),
    # D4 设计概念与知识制度
    "terms/design.md": ("design-knowledge-concepts", [("concept-of-design", "term_anchor", True)]),
    "terms/prehistory.md": ("design-knowledge-concepts", [("concept-of-design", "term_anchor", True)]),
    "terms/civilization.md": ("design-knowledge-concepts", [("concept-of-design", "term_anchor", True)]),
    "terms/three-age-system.md": ("design-knowledge-concepts", [("systematization-of-design-knowledge", "term_anchor", True)]),
    "publications/kao-gong-ji.md": ("design-knowledge-concepts", [("systematization-of-design-knowledge", "source_publication", True)]),
    "persons/christian-jurgensen-thomsen.md": ("design-knowledge-concepts", [("systematization-of-design-knowledge", "key_person", True)]),
    "persons/daniel-wilson.md": ("design-knowledge-concepts", [("systematization-of-design-knowledge", "key_person", True)]),
    "persons/louis-leakey.md": ("design-knowledge-concepts", [("systematization-of-design-knowledge", "key_person", True)]),
}


def hier_block(dim, memberships):
    lines = ["primary_domain: design-history", "primary_dimension: %s" % dim, "topic_memberships:"]
    for slug, role, prim in memberships:
        lines.append("  - topic: ../../structure/topics/%s.md" % slug)
        lines.append("    role: %s" % role)
        lines.append("    primary: %s" % ("true" if prim else "false"))
    return lines


def main():
    done, skipped, missing = 0, 0, []
    for rel, (dim, memberships) in MAPPING.items():
        p = BASE / rel
        if not p.exists():
            missing.append(rel)
            continue
        text = p.read_text(encoding="utf-8")
        if "primary_domain:" in text:
            skipped += 1
            continue
        lines = text.split("\n")
        # 定位第二个 ---（frontmatter 结束）
        count = 0
        idx = None
        for i, ln in enumerate(lines):
            if ln.strip() == "---":
                count += 1
                if count == 2:
                    idx = i
                    break
        if idx is None:
            missing.append(rel + " (no closing ---)")
            continue
        insert = hier_block(dim, memberships)
        lines[idx:idx] = insert
        p.write_text("\n".join(lines), encoding="utf-8")
        done += 1
    print("done=%d skipped=%d missing=%d" % (done, skipped, len(missing)))
    if missing:
        print("missing:", missing)


if __name__ == "__main__":
    main()
