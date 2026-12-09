# -*- coding: utf-8 -*-
"""第28章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# designer_of: person → work（加在 person 卡）
add("raymond-loewy", rel("designer_of", "../works/coldspot-refrigerator.md", "work", "designer",
    "罗维将他在汽车行业的新经验带入这个项目，制造了一款新产品", "罗维设计西尔斯冷点冰箱"))
add("raymond-loewy", rel("designer_of", "../works/gestetner-duplicator.md", "work", "designer",
    "西玛德·盖斯特纳（Sigmund Gestetner）在一次伦敦晚宴上遇到罗维，委托他5天内重新设计他的油印机", "罗维重新设计盖斯特纳复印机"))
add("henry-dreyfuss", rel("designer_of", "../works/toperator-washer.md", "work", "designer",
    "德雷夫斯设计了一款新的“清洁风”的产品，他称之为“托普瑞特”", "德雷夫斯设计托普瑞特洗衣机"))
add("henry-dreyfuss", rel("designer_of", "../works/dreyfuss-20th-century-limited.md", "work", "designer",
    "德雷夫斯为这辆火车所做的设计具有顶部覆盖金属裙板的突出的子弹头形锅炉", "德雷夫斯设计20世纪特快列车"))

# authored_by: publication → person
add("horizons-streamlining", rel("authored_by", "../persons/norman-bel-geddes.md", "person", "author",
    "他最先在1932年出版的著作《地平线》中提出这个概念", "《地平线》作者为贝尔·盖迪斯"))

# published_by: publication → institution
add("modern-american-design-book", rel("published_by", "../institutions/audac.md", "institution", "publisher",
    "展览之后，组织者出版了一本名为《现代美国设计》的书", "《现代美国设计》由AUDAC组织者出版"))

# part_of_movement: person/work → term
add("paul-frankl", rel("part_of_movement", "../terms/skyscraper-furniture.md", "term", "movement",
    "1925年创作了他第一款署名的“摩天大楼书架”", "弗兰克尔属摩天大楼家具风格代表"))

# designed_for: work → institution
add("toperator-washer", rel("designed_for", "../institutions/sears-design-department.md", "institution", "client",
    "西尔斯·罗巴克（Sears Roebuck）聘请德雷夫斯事务所设计一款新的高端洗衣机", "托普瑞特为西尔斯设计"))

# trained_by: person → person
add("henry-dreyfuss", rel("trained_by", "../persons/norman-bel-geddes.md", "person", "teacher",
    "尽管亨利·德雷夫斯（Henry Dreyfuss, 1904—1972）曾作为一名舞台设计师在贝尔·盖迪斯手下工作", "德雷夫斯曾在盖迪斯手下工作",
    confidence="medium"))

# participated_in: person → event
add("norman-bel-geddes", rel("participated_in", "../events/new-york-worlds-fair-1939.md", "event", "participant",
    "通用公司与克莱斯勒和福特不同，主题选择的不是最新的汽车或高效的生产流程，而是基础设施", "盖迪斯为纽约世博会通用汽车设计未来世界"))
