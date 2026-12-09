# -*- coding: utf-8 -*-
"""第31章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。
端点统一用 ../<type_dir>/<slug>.md 相对路径；目标均为本章已建卡，避免裸 slug。
只保留证据明确、方向合规、domain/range 匹配的关系；其余旁证只留 related，不建边。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# founder_of: person → institution
add("jean-marie-gauvreau", rel("founder_of", "../institutions/ecole-du-meuble.md", "institution", "founder",
    "一同创办了家具学院（École du Meuble），刚开始时作为技术学校的一个系，仅有三名学生", "高夫雷与基歇尔·大卫创办家具学院"))
add("sydney-ure-smith-magazines", rel("founder_of", "../institutions/smith-julius-studios.md", "institution", "founder",
    "它是1906年由悉尼·乌尔·史密斯（Sydney Ure Smith, 1887—1949）和哈利·朱利叶斯", "史密斯与朱利叶斯创办工作室"))

# member_of: person → institution
add("j-e-h-macdonald", rel("member_of", "../institutions/group-of-seven-grip.md", "institution", "member",
    "他于1895年加入，随后成为七人画派的成员", "麦克唐纳为七人画派成员"))
add("kenneth-noxon", rel("member_of", "../institutions/metalsmiths-co.md", "institution", "member",
    "该公司的董事长肯尼思·诺克森（Kenneth Noxon, 1900—1979）是一名建筑师", "诺克森任金工公司董事长"))
add("robert-lowry-fine-printing", rel("member_of", "../institutions/unicorn-press.md", "institution", "member",
    "随后，他俩离开了这所大学，成为了独角兽出版社（Unicorn Press）的合伙人", "罗瑞为独角兽出版社合伙人"))

# authored_by: publication → person
add("gauvreau-craft-strategy", rel("authored_by", "../persons/jean-marie-gauvreau.md", "person", "author",
    "第二年，高夫雷出版了另一本书——《魁北克工匠》（Artisans du Quebec）", "高夫雷著《魁北克工匠》"))

# organized_by: event → person
add("australian-womens-work-exhibition", rel("organized_by", "../persons/eirene-mort.md", "person", "organizer",
    "展览的组织者之一是艾丽妮·莫特（Eirene Mort, 1879—1977）", "莫特为妇女作品展组织者"))

# directed_by: institution → person
add("smith-julius-studios", rel("directed_by", "../persons/sydney-ure-smith-magazines.md", "person", "director",
    "这本杂志是由悉尼·乌尔·史密斯创办的", "史密斯主导工作室与杂志", confidence="medium"))

# trained_by / studied_at: 原文无明确师承语句，跳过。
