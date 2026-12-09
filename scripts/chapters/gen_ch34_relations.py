# -*- coding: utf-8 -*-
"""第34章受控关系注入：按 slug 找到卡片，追加 relations。谓词遵循 relation-types.md。
端点统一用 ../<type_dir>/<slug>.md 相对路径；目标均为本章已建卡，避免裸 slug。
只保留证据明确、方向合规、domain/range 匹配的关系；其余旁证只留 related，不建边。"""

_BY_SLUG = {c["slug"]: c for c in CARDS}


def add(slug, relation):
    _BY_SLUG[slug]["relations"].append(relation)


# founder_of: person → institution
add("havell-art-education", rel("founder_of", "../institutions/central-weaving-institute.md", "institution", "founder",
    "哈弗尔也成立了这样一个训练中心，即中央纺织学院", "哈弗尔创办中央纺织学院"))

# authored_by: publication → person
add("the-indian-craftsman", rel("authored_by", "../persons/coomaraswamy-indian-craftsman.md", "person", "author",
    "库马拉斯瓦米出版于1909年的著作《印度工匠》（The Indian Craftsman）", "库马拉斯瓦米著《印度工匠》"))
add("art-and-swadeshi", rel("authored_by", "../persons/coomaraswamy-indian-craftsman.md", "person", "author",
    "在1911年出版的散文集《艺术与抵制英国货运动》（Art and Swadeshi）中，他批判了抵制英国货商店中的物品", "库马拉斯瓦米著《艺术与抵制英国货运动》"))
add("india-artistic-industrial-revival", rel("authored_by", "../persons/havell-art-education.md", "person", "author",
    "1912年，他出版了一本名为《印度之艺术基础与工业复兴》（The Basis for Artistic and Industrial Revivalin India）的著作", "哈弗尔著《印度之艺术基础与工业复兴》"))

# taught_at: person → institution
add("dhurandhar-advertising", rel("taught_at", "../institutions/jj-school-of-art.md", "institution", "teacher",
    "他曾就读于孟买的J.J.艺校（J.J.School of Art），之后在这里执教并担任校长", "杜兰代执教于J.J.艺校并任校长"))

# influenced_by: person → person
add("havell-art-education", rel("influenced_by", "../persons/coomaraswamy-indian-craftsman.md", "person", "influencer",
    "哈弗尔的反工业观点来自研究南亚艺术的锡兰籍英国学者阿南达·肯特·库马拉斯瓦米", "哈弗尔反工业观点受库马拉斯瓦米影响"))
