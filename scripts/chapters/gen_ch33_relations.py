# -*- coding: utf-8 -*-
"""第33章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。
端点统一用 ../<type_dir>/<slug>.md 相对路径；目标均为本章已建卡，避免裸 slug。
只保留证据明确、方向合规、domain/range 匹配的关系；其余旁证只留 related，不建边。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# founder_of: person → institution
add("john-dube-ohlange", rel("founder_of", "../institutions/zulu-christian-industrial-school.md", "institution", "founder",
    "也是祖鲁基督教工业学校（Zulu Christian Industrial School）的创始人，这所学校在1901年更名为欧兰芝研究所（Ohlange Institute）", "杜比创办祖鲁基督教工业学校"))

# directed_by: institution → person
add("native-art-office-algeria", rel("directed_by", "../persons/prosper-ricard.md", "person", "director",
    "聘请普洛斯珀·里卡德（Prosper Ricard, 1874—1952）经营本土艺术办公室的陈列室", "里卡德主持本土艺术办公室陈列室"))

# authored_by: publication → person
add("trowell-african-art-book-1937", rel("authored_by", "../persons/margaret-trowell.md", "person", "author",
    "1937年，特罗韦尔（Trowell）出版了一本重要著作——《非洲艺术与手工艺：在学校的发展》", "特罗韦尔著《非洲艺术与手工艺》"))

# founder_of: person → institution
add("charles-jonnart-algeria", rel("founder_of", "../institutions/native-art-office-algeria.md", "institution", "founder",
    "1908年，杰拉德（Jonnart）成立了本土艺术办公室", "杰拉德成立阿尔及利亚本土艺术办公室"))
add("louis-hubert-lyautey", rel("founder_of", "../institutions/lyautey-native-crafts-office-1918.md", "institution", "founder",
    "利奥泰（Lyautey）建立了一个本土工艺工业办事处", "利奥泰建立摩洛哥本土工艺工业办事处"))

# taught_at: person → institution
add("margaret-trowell", rel("taught_at", "../institutions/makerere-college.md", "institution", "teacher",
    "1937年左右，特罗韦尔（Trowell）开始在马凯雷雷学院（Makerere College）教授一个艺术实验班", "特罗韦尔在马凯雷雷学院任教"))
