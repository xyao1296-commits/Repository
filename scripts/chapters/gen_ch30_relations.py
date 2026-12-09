# -*- coding: utf-8 -*-
"""第30章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。
端点统一用 ../<type_dir>/<slug>.md 相对路径；目标均为本章已建卡，避免裸 slug。
只保留证据明确、方向合规、domain/range 匹配的关系；其余旁证只留 related，不建边。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# founder_of: person → institution
add("luis-recabarren", rel("founder_of", "../institutions/chile-worker-parties.md", "institution", "founder",
    "由排字工人和政治活动家路易斯·埃米利奥·雷卡瓦伦（Luis Emilio Recabarren, 1876—1924）创办", "雷卡瓦伦创办社会主义工人党"))
add("pedro-aguirre-cerda", rel("founder_of", "../institutions/corfo.md", "institution", "founder",
    "因为他在1939年创立了智利经济发展局", "塞尔达创立CORFO", confidence="medium"))

# member_of: person → institution
add("jose-perotti", rel("member_of", "../institutions/escuela-artes-oficios-chile.md", "institution", "member",
    "成为应用艺术学院的院长，并任职长达20 多年", "佩罗蒂任应用艺术学院院长"))

# directed_by: institution → person
add("escuela-artes-caracas", rel("directed_by", "../persons/antonio-monsanto.md", "person", "director",
    "该校的新校长是安东尼奥·埃多蒙·孟山都", "孟山都任加拉加斯艺术学院校长"))

# created_by: work → person
add("la-gloria-de-don-ramiro-illustrations", rel("created_by", "../persons/alejandro-sirio.md", "person", "creator",
    "西里奥最让人记忆犹新的作品是为恩里克·拉雷塔", "西里奥创作《唐拉米罗的荣耀》插画"))
add("donas-barbara-cover", rel("created_by", "../persons/rafael-rivero-oramas.md", "person", "creator",
    "里奥罗·奥拉马斯为加列戈斯经典小说《芭芭拉夫人》", "里奥罗设计《芭芭拉夫人》封面"))
add("mauzan-geniol-posters", rel("created_by", "../persons/achille-mauzan-ch30.md", "person", "creator",
    "马泽西为季里奥公司创造了一系列表现产品镇痛能力的海报", "马泽西创作季里奥海报"))

# manufactured_by: work → institution
add("colectivo", rel("manufactured_by", "../institutions/argentina-industrial-union-gm.md", "institution", "manufacturer",
    "1928年，雪佛兰双辉腾的底盘被用于阿根廷本土设计", "集体巴士用通用雪佛兰底盘", confidence="medium"))

# participated_in: person → event
add("carlos-ibanez", rel("participated_in", "../events/chile-ibero-american-exposition.md", "event", "participant",
    "伊瓦涅斯政权为1929年在西班牙塞维利亚举行的伊比利亚美洲博览会", "伊瓦涅斯政权主办塞维利亚展馆", confidence="medium"))

# part_of_movement: person → term
add("fernando-marcos-poster", rel("part_of_movement", "../terms/chile-leftist-graphics-publications.md", "term", "movement",
    "为社会主义青年联合会服务的活跃设计师", "马科斯属左翼图形", confidence="medium"))
