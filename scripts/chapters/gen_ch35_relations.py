# -*- coding: utf-8 -*-
"""第35章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。
端点统一用 ../<type_dir>/<slug>.md 相对路径；目标均为本章已建卡，避免裸 slug。
只保留证据明确、方向合规、domain/range 匹配的关系；其余旁证只留 related，不建边。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# founder_of: person → institution
add("huang-chuju-human-elixir", rel("founder_of", "../institutions/great-world-entertainment.md", "institution", "founder",
    "1917年，他在上海的法租界开办了“大世界”（Great World）", "黄楚九开办大世界娱乐场"))

# created_by: work → person
add("zheng-mantuo-modern-women", rel("created_by", "../persons/zheng-mantuo-rub-paint.md", "person", "creator",
    "1927年左右，郑曼陀为无锡茂伦丝缎厂（Wuxi Maolun Silk and Satin Factory）绘制的月份牌中刻画了两位身着丝质旗袍、脚蹬高跟鞋正在跳探戈的女郎", "郑曼陀绘制现代女性月份牌"))

# influenced_by: person → person
add("qian-jun-tao-designer", rel("influenced_by", "../persons/feng-zikai-cartoon.md", "person", "influencer",
    "他在上海艺术师范学校学习期间受教于漫画家丰子恺（Feng Zikai, 1898—1975），受到了深刻的影响", "钱君匋受教于丰子恺"))

add("feng-zikai-cartoon", rel("influenced_by", "../persons/li-shutong-commercial-art.md", "person", "influencer",
    "丰子恺的老师李叔同（Li Shutong, 1880—1942）曾在东京艺术大学追随黑田清辉（Kuroda Seiki）学习西方油画", "丰子恺师从李叔同"))

# part_of_movement: person → term
add("lu-xun-book-design", rel("part_of_movement", "../terms/woodcut-movement-luxun.md", "term", "member",
    "鲁迅所倡导的木刻版画成为了描绘社会生活和传输政治主题的理想媒介", "鲁迅倡导新兴版画运动"))
