# -*- coding: utf-8 -*-
"""第32章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。
端点统一用 ../<type_dir>/<slug>.md 相对路径；目标均为本章已建卡，避免裸 slug。
只保留证据明确、方向合规、domain/range 匹配的关系；其余旁证只留 related，不建边。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# founder_of: person → institution
add("kemal-ataturk", rel("founder_of", "../institutions/revolutionary-peoples-party.md", "institution", "founder",
    "阿塔图尔克与一群拥护西方文化的知识分子创建了自己的政党，即革命人民党（Revolutionary People's Party，RPP）", "阿塔图尔克创建革命人民党"))
add("boris-schatz", rel("founder_of", "../institutions/bezalel-school-founding.md", "institution", "founder",
    "鲍里斯·斯科特兹（Boris Schatz）于1906年在巴勒斯坦开设了贝扎雷艺术与手工艺学校", "斯科特兹创办贝扎雷学校"))

# member_of: person → institution
add("ze-ev-raban", rel("member_of", "../institutions/bezalel-school-founding.md", "institution", "member",
    "他于1912年加入贝扎雷学院，直到1929年学校关闭", "拉班任职贝扎雷学院"))

# taught_at: person → institution
add("ephraim-moshe-lilien", rel("taught_at", "../institutions/bezalel-school-founding.md", "institution", "teacher",
    "利林来到巴勒斯坦并在贝扎雷学校教授艺术", "利林在贝扎雷教授艺术"))

# created_by: work → person
add("kulup-rakisi-label", rel("created_by", "../persons/ihap-hulusi-gorey.md", "person", "creator",
    "伊哈珀·胡鲁斯·戈里（Ihap Hulusi Gorey）以自己为模特（图32.02）设计了两位身着考究晚礼服的英俊绅士", "戈里设计拉克俱乐部标签"))
add("turkish-state-bank-posters", rel("created_by", "../persons/ihap-hulusi-gorey.md", "person", "creator",
    "在为土耳其实业银行（Is Bankasi）所设计的海报中，强有力地支持阿塔图尔克鼓励储蓄的政策", "戈里设计银行海报"))
add("turkish-airline-poster", rel("created_by", "../persons/ihap-hulusi-gorey.md", "person", "creator",
    "伊哈珀·胡鲁斯·戈里（Ihap Hulusi Gorey）在新土耳其国家航空公司的海报设计中", "戈里设计航空公司海报"))
add("pachter-hoffmann-logo", rel("created_by", "../persons/pesach-irshay.md", "person", "creator",
    "为帕切特和霍夫曼·艾恩工作室（Pachter and Hoffmann Iron Works）设计的标记就是这种图像与字母相结合的实例", "埃沙设计工作室标志"))
