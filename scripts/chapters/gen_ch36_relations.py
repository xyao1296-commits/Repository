# -*- coding: utf-8 -*-
"""第36章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。
端点统一用 ../<type_dir>/<slug>.md 相对路径；目标均为本章已建卡，避免裸 slug。
只保留证据明确、方向合规、domain/range 匹配的关系；其余旁证只留 related，不建边。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# founder_of: person → institution
add("tsuda-shinobu", rel("founder_of", "../institutions/mukei-group.md", "institution", "founder",
    "当津田信夫返回日本后，他开始推广现代主义风格，由一些年轻的工艺师共同参与，在1926年成立了一个团体称之为无相（Mukei）",
    "津田信夫成立无相团体"))

add("yoshino-shinji-rationalization", rel("founder_of", "../institutions/iari-institute.md", "institution", "founder",
    "1928年3月，在吉野信次的大力支持下，商工部成立了工业艺术研究所（IARI），以提高出口产品质量，调整日本收支平衡",
    "吉野信次推动成立工业艺术研究所"))

# organized_by: event → person/institution
add("mitsukoshi-poster-contest-1911", rel("organized_by", "../institutions/mitsukoshi-early-furniture.md", "institution", "organizer",
    "感受到美人画的广告效应后，三越百货公司便在1911年举办了美人画海报比赛",
    "三越百货举办美人画海报比赛"))

# published_by: publication → institution
add("nippon-magazine-1934", rel("published_by", "../institutions/nippon-studio-natori.md", "institution", "publisher",
    "名取之助与其员工开始采用更加新颖时髦的技术，广泛运用新颖的排版和蒙太奇摄影方式",
    "《日本》杂志由日本工作室编辑出版"))

# participated_in: person → event
add("yanase-masamu-proletarian-posters", rel("participated_in", "../events/proletarian-art-league-1925.md", "event", "participant",
    "1925年，无产阶级文学艺术联盟成立，村山和柳濑正梦成为这个联盟的第一批成员",
    "柳濑正梦参与无产阶级文学艺术联盟"))

add("yanagi-soetsu-mingei", rel("participated_in", "../events/mingei-exhibition-1928.md", "event", "participant",
    "1928年，日本上野公园为国内促进委员会举行帝国博览会，柳宗悦为博览会设计了一个民间艺术的展馆，从而使民间艺术的物质作品面向公众",
    "柳宗悦为1928年帝国博览会设计民艺展馆"))

add("yanagi-soetsu-mingei", rel("participated_in", "../events/taiwan-mingei-movement.md", "event", "participant",
    "实际上，1943年，柳宗悦曾在台湾停留一个月，学习台湾民间艺术，他回到日本之后，便参加了日本民俗艺术博物馆举行的原始纺织展览",
    "柳宗悦1943年赴台学习民间艺术"))

# member_of: person → institution
add("yanase-masamu-proletarian-posters", rel("member_of", "../institutions/mavo-group.md", "institution", "member",
    "1925年，村山离开马沃时，他和村山放弃了艺术，而投身于新兴无产阶级艺术运动的宣传浪潮中",
    "柳濑正梦为马沃成员"))
