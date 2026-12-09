# -*- coding: utf-8 -*-
"""第三十四章建卡、证据、判读、关系、话题。引文逐字取自 ch34 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch34-asia-india-burma-others-1900-1945.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch34-asia-india-burma-others-1900-1945.md"
CHAPTER = "ch34-asia-india-burma-others-1900-1945"
DATE = "2026-12-09"

# 一、殖民工业化背景与手工业
T0 = "india-industrialization-overview"
T1 = "swadeshi-movement"
T2 = "indian-handicraft-role"
T3 = "railway-retail-cart"
T4 = "gandhi-workshop-four-steps"
# 二、东方学专家与手工浪漫主义
T5 = "orientalist-handcraft-romanticism"
T6 = "havell-art-education"
T7 = "coomaraswamy-indian-craftsman"
T8 = "flying-shuttle-loom"
# 三、国外设计师与印度消费者
T9 = "european-luxury-india-market"
T10 = "manik-bagh-palace"
T11 = "art-deco-india-furniture"
# 四、甘地与印度土布
T12 = "gandhi-khadi-politics"
T13 = "gandhi-charkha"
T14 = "gandhi-symbolism-balaram"
# 五、工业化：英国政策
T15 = "british-industrial-policy-india"
T16 = "chatterton-madras-industry"
T17 = "india-industrial-commission"
# 六、工业化：印度的回应
T18 = "indian-nationalist-industry"
T19 = "paisa-fund-glass-works"
T20 = "tata-steel-company"
T21 = "indian-industrial-entrepreneurs"
T22 = "hindustan-aircraft"
# 七、版式、印刷与广告
T23 = "indian-print-culture"
T24 = "modern-review-journal"
T25 = "indian-advertising-religion"
T26 = "kali-cigarette-calendar"
T27 = "foreign-brands-india-campaign"
T28 = "dhurandhar-advertising"
T29 = "indian-state-railway-posters"
# 八、电影海报
T30 = "indian-film-advertising"
T31 = "bide-viswanathan"
T32 = "art-deco-indian-film-posters"
# 九、缅甸与虎标万金油
T33 = "aw-boon-haw-tiger-balm"
# 十、其他地区：中国香港
T34 = "hong-kong-manufacturing"
T35 = "kwan-wai-nung-calendar"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("印度与东南亚工业化背景", "Industrialization Context in India and Southeast Asia", D4,
         "20世纪初印度与东南亚如何在殖民统治下就工业化路径展开争论？", "defining-design", "·简介"),
    T1: ("抵制英国货运动", "The Swadeshi Movement", D4,
         "抵制英国货运动如何推动经济自主与政治对抗，其策略与成效如何？", "defining-design", "抵制英国货运动"),
    T2: ("印度手工业角色", "The Role of Handicrafts in India", D2,
         "曼彻斯特棉布与英国工厂如何冲击印度本土手工业，手工艺人如何应对？", "casting-and-craftsmen", "手工业角色"),
    T3: ("火车站零售车", "The Railway Station Retail Cart", D2,
         "火车站摊贩小车如何集合木、金属与玻璃裁切工艺于小作坊生产？", "casting-and-craftsmen", "手工业角色"),
    T4: ("甘地城市作坊四阶段", "Gandhi's Four Stages of Urban Workshops", D3,
         "甘地描述的新型企业四阶段如何为工匠提供资金与原料？", "engineering-systems", "手工业角色"),
    T5: ("东方学专家与手工浪漫主义", "Orientalists and Handcraft Romanticism", D4,
         "哈弗尔与库马拉斯瓦米的手工浪漫主义如何批判工业化又纵容帝国政策？", "defining-design", "东方学专家和手工浪漫主义"),
    T6: ("哈弗尔的艺术教育改革", "Havell's Art Education Reforms", D2,
         "哈弗尔如何在马德拉斯与加尔各答艺术学校复兴印度传统手工业？", "casting-and-craftsmen", "东方学专家和手工浪漫主义"),
    T7: ("库马拉斯瓦米与《印度工匠》", "Coomaraswamy and The Indian Craftsman", D4,
         "库马拉斯瓦米如何借《印度工匠》《艺术与抵制英国货运动》批判机器生产？", "defining-design", "东方学专家和手工浪漫主义"),
    T8: ("飞梭织布机推广", "The Flying Shuttle Loom Promotion", D3,
         "哈弗尔推广的飞梭织布机与中央纺织学院为何未获预期成功？", "engineering-systems", "东方学专家和手工浪漫主义"),
    T9: ("欧洲奢侈品与印度消费者", "European Luxury Goods and Indian Consumers", D3,
         "英籍印度人与王公贵族如何消费欧洲奢侈品与定制宫殿陈设？", "artefact-form", "国外设计师和印度消费者"),
    T10: ("马尼克花园宫殿", "The Manik Bagh Palace", D3,
         "埃卡特·穆特修斯如何在马尼克花园引入现代主义建筑与家具？", "artefact-form", "国外设计师和印度消费者"),
    T11: ("印度艺术装饰风格家具", "Art Deco Furniture in India", D3,
         "英国家具公司如何推动艺术装饰风格进入孟买现代住宅？", "artefact-form", "国外设计师和印度消费者"),
    T12: ("甘地与印度土布的政治", "Gandhi and the Politics of Khadi", D4,
         "甘地如何把印度土布从抵抗象征转化为政治策略？", "defining-design", "甘地与“印度土布”的政治"),
    T13: ("甘地纺车", "Gandhi's Charkha", D3,
         "甘地推广的木质手摇纺车如何成为非暴力抵抗与穷人资助的工具？", "artefact-form", "甘地与“印度土布”的政治"),
    T14: ("土布象征与巴拉拉姆", "Khadi Symbolism and Balaram", D4,
         "design学者巴拉拉姆如何解读甘地纺纱的神话象征意义？", "defining-design", "甘地与“印度土布”的政治"),
    T15: ("英国殖民工业政策", "British Colonial Industrial Policy in India", D4,
         "柯曾爵士的工商部与政府采购如何优先英国商品而非本土产品？", "defining-design", "工业化：英国政策"),
    T16: ("查特顿与马德拉斯工业部", "Chatterton and the Madras Industrial Department", D3,
         "查特顿如何通过铝制容器项目与中小型企业推动印度工业化？", "engineering-systems", "工业化：英国政策"),
    T17: ("印度工业委员会", "The India Industrial Commission", D4,
         "1916年成立的印度工业委员会及其1918年报告为何未能落实？", "defining-design", "工业化：英国政策"),
    T18: ("印度民族主义工业化回应", "Indian Nationalist Response to Industrialization", D4,
         "印度国民大会党与科学工业教育促进协会如何培育本土工业人才？", "defining-design", "工业化：印度的回应"),
    T19: ("派萨基金玻璃工坊", "The Paisa Fund Glass Works", D3,
         "派萨基金玻璃工坊如何以本地集资与麻省理工工程师结合扩大生产？", "engineering-systems", "工业化：印度的回应"),
    T20: ("塔塔钢铁公司", "The Tata Iron and Steel Company", D3,
         "塔塔钢铁如何以印度资金、德国机器与美国专家建立垂直整合企业？", "engineering-systems", "工业化：印度的回应"),
    T21: ("印度工业企业家", "Indian Industrial Entrepreneurs", D4,
         "沃尔昌德、柏拉等企业家如何以大生产视作社会进步？", "defining-design", "工业化：印度的回应"),
    T22: ("印度斯坦飞机公司", "Hindustan Aircraft", D3,
         "沃尔昌德在迈索尔协助下成立的飞机公司如何走向国有化？", "engineering-systems", "工业化：印度的回应"),
    T23: ("印度印刷文化与字体", "Indian Print Culture and Typefaces", D1,
         "平版印刷、天城文字体与莱诺铸排机如何塑造印度印刷文化？", "writing-and-lettering", "版式、印刷以及广告"),
    T24: ("《现代评论》画报", "The Modern Review Journal", D1,
         "拉玛南达·查特吉的《现代评论》如何以石印插画推动民族主义？", "writing-and-lettering", "版式、印刷以及广告"),
    T25: ("印度广告与神话图像", "Indian Advertising and Mythological Imagery", D1,
         "英国及印度商人如何将产品与宗教神话故事结合？", "writing-and-lettering", "广告"),
    T26: ("卡莉香烟月份牌", "The Kali Cigarette Calendar", D1,
         "1908年石印卡莉香烟月份牌如何把灵性与政治反抗结合？", "writing-and-lettering", "广告"),
    T27: ("外资品牌印度营销", "Foreign Brand Campaigns in India", D1,
         "联合利华、巴塔、邓禄普、柯达等如何进入印度中产市场？", "writing-and-lettering", "广告"),
    T28: ("杜兰代与广告插画", "Dhurandhar and Advertising Illustration", D1,
         "杜兰代如何以J.J.艺校现实主义风格影响商业广告与电影海报？", "writing-and-lettering", "广告"),
    T29: ("印度国家铁路旅游海报", "Indian State Railway Tourism Posters", D1,
         "印度国家铁路如何用异国情调图像与英国海报画家推销旅游？", "writing-and-lettering", "广告"),
    T30: ("印度电影广告与海报", "Indian Film Advertising and Posters", D1,
         "从1896年电影广告到帕克电影公司，印刷广告如何伴随印度电影业兴起？", "writing-and-lettering", "印度的电影海报"),
    T31: ("拜德·维斯瓦纳坦", "Bide Viswanathan", D1,
         "未受专业训练的海报设计师如何以现实主义风格影响印度电影海报？", "writing-and-lettering", "印度的电影海报"),
    T32: ("艺术装饰与印度电影海报", "Art Deco and Indian Film Posters", D1,
         "艺术装饰风格如何通过电影海报进入印度并应用于天城文字体？", "writing-and-lettering", "印度的电影海报"),
    T33: ("胡文虎与虎标万金油", "Aw Boon Haw and Tiger Balm", D1,
         "胡文虎如何以跃虎商标与多语言广告建立区域性产品？", "writing-and-lettering", "·缅甸"),
    T34: ("中国香港制造文化", "Manufacturing Culture in Hong Kong, China", D3,
         "中国香港小型工厂如何在英国与日本设计影响下发展制造与出口？", "artefact-form", "· 其他地区"),
    T35: ("关蕙农与月份牌", "Kwan Wai Nung and Calendar Posters", D1,
         "关蕙农如何以亚洲石印局、双姝商标与中药包装塑造香港平面设计？", "writing-and-lettering", "· 其他地区"),
}

ROLE = {"term": "term_anchor", "work": "representative_work", "person": "key_person",
        "procedure": "procedure", "publication": "source_publication", "place": "geographical_context",
        "institution": "key_institution", "event": "key_event"}


def ln(quote):
    hits = [i + 1 for i, line in enumerate(LINES) if quote in line]
    assert len(hits) == 1, "引文定位不唯一（%d 处）：%s" % (len(hits), quote[:90])
    return hits[0]


def q(line_no, text):
    line = LINES[line_no - 1]
    assert text in line, "第%d行找不到引文：%s" % (line_no, text[:90])
    return text


def rel(pred, target, target_type, role, quote, note, confidence="high",
        source="explicit", status="evidence_backed_relation"):
    line = ln(quote)
    return dict(relation_type=pred, target=target, target_type=target_type, role=role,
                note=note, confidence=confidence, relation_source=source,
                review_status=status,
                evidence_ref=dict(doc_id=DOC, source_file=SRCFILE, line=line,
                                  quote=q(line, quote)))


def C(slug, typ, sub, title, en, dim, topic, section, zh, endesc, fields, ev,
      limits, related, relations=None, claims=None):
    return dict(slug=slug, type=typ, sub_type=sub, title=title, name_en=en, dim=dim,
                topic=topic, section=section, desc_zh=zh, desc_en=endesc, fields=fields,
                ev=ev, claims=claims or [], limits=limits, related=related,
                relations=relations or [])


def CK(slug, typ, sub, title, en, dim, topic, section, zh, endesc, rows,
       limits, related, relations=None, claims=None):
    expanded = [(field, ln(quote), quote) for field, quote in rows]
    fields = [(field, quote) for field, _line, quote in expanded]
    ev = [(field, line, quote, "source_claim") for field, line, quote in expanded]
    return C(slug, typ, sub, title, en, dim, topic, section, zh, endesc, fields,
             ev, limits, related, relations, claims)


def PK(slug, typ, sub, title, en, topic, zh, endesc, rows, limits, related,
       relations=None, claims=None):
    """按 Topic 元数据补 dim 与 section 的紧凑构造器。"""
    _t, _e, dim, _q, _theme, section = TOPIC_META[topic]
    return CK(slug, typ, sub, title, en, dim, topic, section, zh, endesc,
              rows, limits, related, relations, claims)


CARDS = []

for _chunk in ("gen_ch34_cards_1.py", "gen_ch34_cards_2.py", "gen_ch34_cards_3.py",
               "gen_ch34_cards_4.py", "gen_ch34_cards_5.py", "gen_ch34_cards_6.py",
               "gen_ch34_cards_7.py", "gen_ch34_cards_8.py", "gen_ch34_cards_9.py",
               "gen_ch34_cards_10.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch34_relations.py").read_text(encoding="utf-8"),
             "gen_ch34_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch34_tail.py").read_text(encoding="utf-8"),
             "gen_ch34_tail.py", "exec"), globals())
