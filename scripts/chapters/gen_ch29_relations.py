# -*- coding: utf-8 -*-
"""第29章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。"""
_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# designer_of: person → work（加在 person 卡）
add("clara-porset", rel("designer_of", "../works/clara-porset-guerrero-award-furniture.md", "work", "designer",
    "提交了一套非常出色的获奖家具", "波塞特与格雷罗提交获奖家具"))

# authored_by: publication → person（加在 publication 卡）
add("social-magazine-design", rel("authored_by", "../persons/conrado-massaguer.md", "person", "author",
    "除了亲自绘制绝大多数封面，马萨格尔还创作了商标", "《社交》封面由马萨格尔绘制"))
add("revista-moderna-ch29", rel("authored_by", "../persons/julio-ruelas-ch29.md", "person", "author",
    "而其首席艺术家是胡利奥·鲁拉斯", "《现代评论》首席艺术家鲁拉斯", confidence="medium"))

# member_of: person → institution
add("jose-vasconcelos", rel("member_of", "../institutions/sep-education-publishing.md", "institution", "member",
    "乔斯·瓦斯康塞洛斯成为墨西哥的第一任公共教育部部长", "瓦斯康塞洛斯任公共教育部长"))
add("francisco-diaz-de-leon", rel("member_of", "../institutions/editorial-cultura.md", "institution", "member",
    "部分该出版社的早期出版物主要是由弗朗西斯科·迪亚斯·德·莱昂（Francisco Diaz de León, 1897—1975）设计的", "迪亚斯为编辑文化设计书籍"))

# founder_of: person → institution
add("porfirio-diaz", rel("founder_of", "../institutions/ferrocarriles-nacionales.md", "institution", "founder",
    "1909年将不同的铁路线合并成一家统一的国营公司", "迪亚斯推动合并成立国家铁路", confidence="medium"))

# proposed_by: term → person（加在 term 卡）
add("mexican-muralism", rel("proposed_by", "../persons/jose-vasconcelos.md", "person", "proposer",
    "瓦斯康塞洛斯也是墨西哥壁画运动的发起人", "壁画运动由瓦斯康塞洛斯发起"))
add("ejido-collective-land", rel("proposed_by", "../persons/lazaro-cardenas.md", "person", "proposer",
    "他将4400万英亩的庄园土地划拨出来分给农民们，并主要通过一些被称为“村社”（ejidos）的集体组织实现", "村社制度由卡德纳斯推行", confidence="medium"))

# trained_by: person → person（师承）
add("manuel-pastana-designs", rel("trained_by", "../persons/teodoro-braga-ceramics.md", "person", "teacher",
    "及其学生马努尔·帕斯塔纳（Manocel Pastana, 1888—？）", "帕斯塔纳为罗布拉加学生"))

# participated_in: person → event
add("clara-porset", rel("participated_in", "../events/moma-1940-latin-american-competition.md", "event", "participant",
    "提交了一套非常出色的获奖家具", "波塞特参加1940年MOMA竞赛"))
add("oswald-de-andrade-manifesto", rel("participated_in", "../events/semana-de-arte-moderna-1922.md", "event", "participant",
    "还包括诗人和辩论家奥斯瓦尔德·德·安德拉德（Oswald de Andrade, 1890—1954）", "奥斯瓦尔德参加现代艺术周"))
