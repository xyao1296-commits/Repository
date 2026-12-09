# -*- coding: utf-8 -*-
"""第二十五章建卡、证据、判读、关系、话题。引文逐字取自 ch25 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch25-central-eastern-europe-1900-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch25-central-eastern-europe-1900-1939.md"
CHAPTER = "ch25-central-eastern-europe-1900-1939"
DATE = "2026-12-09"

# 捷克斯洛伐克
T0 = "czech-applied-arts-mucha"
T1 = "czech-cubism-artel-pud"
T2 = "czech-national-style-1925"
T3 = "plesnik-prague-castle"
T4 = "teige-devetsil"
T5 = "czech-functionalism-furniture"
T6 = "sutar-krasnajizba-bata"
T7 = "bata-shoes-zlin"
T8 = "sutar-functionalist-graphic"
T9 = "teige-avantgarde-graphic"
T10 = "czech-type-book-design"
T11 = "czech-commercial-art-posters"
# 波兰
T12 = "poland-national-style-zakopane"
T13 = "krakow-workshops-paris-1925"
T14 = "poland-constructivism-blok"
T15 = "poland-functionalism-praesens"
T16 = "poland-industrial-design"
T17 = "poland-poster-commercial"
T18 = "poland-futurism-typography"
T19 = "poland-photomontage-avantgarde"
# 奥地利
T20 = "red-vienna-socialist-housing"
T21 = "neurath-isotype"
T22 = "vienna-workshops-luxury"
T23 = "austrian-werkbund"
T24 = "austrian-commercial-art"
# 匈牙利
T25 = "hungary-art-industry-associations"
T26 = "hungary-bauhaus-muhely"
T27 = "hungary-industrial-design"
T28 = "hungary-graphic-avantgarde"
# 南斯拉夫
T29 = "yugoslavia-craft-modernism"
T30 = "yugoslavia-commercial-art"
T31 = "yugoslavia-avantgarde-press"
# 罗马尼亚
T32 = "romanian-avantgarde"
# 爱沙尼亚与拉脱维亚
T33 = "baltars-luther-furniture"
T34 = "baltic-graphic-art"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("捷克应用艺术与慕恰", "Czech Applied Arts and Mucha", D4,
         "慕恰、科特拉与艾泰尔如何推动捷克应用艺术摆脱历史主义？", "defining-design", "捷克斯洛伐克"),
    T1: ("捷克立体主义与布拉格工作坊", "Czech Cubism and Prague Art Workshops", D3,
         "亚那科与戈恰尔如何把立体主义的多平面理论做成陶瓷与家具？", "artefact-form", "捷克斯洛伐克"),
    T2: ("捷克民族风格与1925巴黎展", "Czech National Style and the 1925 Paris Expo", D3,
         "回旋立体主义如何成为捷克民族风格并在1925巴黎博览会上达到顶峰？", "artefact-form", "捷克斯洛伐克"),
    T3: ("普尔克尼克与布拉格城堡", "Plečnik and Prague Castle", D3,
         "普尔克尼克如何把古典主义转化为体现共和国愿景的新设计风格？", "artefact-form", "捷克斯洛伐克"),
    T4: ("泰格与德夫采勒", "Teige and Devětsil", D4,
         "泰格如何通过德夫采勒与《生活》杂志引入国际前卫思想？", "defining-design", "捷克斯洛伐克"),
    T5: ("捷克功能主义家具", "Czech Functionalist Furniture", D3,
         "瓦涅克、奈忍与扎克如何把功能主义落到连续生产与钢管家具？", "artefact-form", "功能主义"),
    T6: ("苏特纳尔与美丽家装", "Sutnar and Krásná Jizba", D3,
         "苏特纳尔如何通过美丽家装把功能性家居用品推向中产市场？", "engineering-systems", "功能主义"),
    T7: ("巴塔鞋业与兹林", "Bata Shoes and Zlín", D3,
         "巴塔如何把流水线、福利与城镇规划整合成设计驱动的企业系统？", "engineering-systems", "功能主义"),
    T8: ("苏特纳尔的现代平面设计", "Sutnar's Modern Graphic Design", D1,
         "苏特纳尔如何通过国家平面艺术学院与展览设计创立捷克现代平面设计？", "writing-and-lettering", "功能主义平面设计"),
    T9: ("泰格的先锋平面设计", "Teige's Avant-Garde Graphic Design", D1,
         "泰格如何用图片诗、诗学主义与版饰图像革新书籍封面？", "writing-and-lettering", "先锋平面设计"),
    T10: ("捷克字体与书籍设计", "Czech Type and Book Design", D1,
         "派西与门哈特如何为捷克语设计获国际认可的字体？", "writing-and-lettering", "平面设计"),
    T11: ("捷克商业艺术与海报", "Czech Commercial Art and Posters", D1,
         "慕恰、恰佩克与格塞拉如何塑造捷克商业海报与设计？", "writing-and-lettering", "商业艺术和版面设计"),
    T12: ("波兰民族风格与扎科帕内", "Polish National Style and Zakopane", D4,
         "维特凯维奇如何以高山族文化建构波兰民族风格？", "defining-design", "波兰"),
    T13: ("克拉科夫工作坊与1925巴黎展", "Kraków Workshops and the 1925 Paris Expo", D3,
         "克拉科夫学派如何在1925巴黎世博会上呈现波兰民族工艺？", "artefact-form", "波兰"),
    T14: ("波兰构成主义与《方块》", "Polish Constructivism and Blok", D1,
         "斯杜卡、斯塔夫斯基与《方块》如何在波兰推广构成主义？", "writing-and-lettering", "波兰"),
    T15: ("波兰功能主义与《现在》", "Polish Functionalism and Praesens", D3,
         "西库斯与布鲁卡尔斯基如何以钢管家具与最小住宅推动波兰功能主义？", "artefact-form", "波兰"),
    T16: ("波兰工业设计", "Polish Industrial Design", D3,
         "电力收音机、Pm36机车与远洋轮如何体现波兰工业设计？", "engineering-systems", "波兰"),
    T17: ("波兰海报与商业艺术", "Polish Posters and Commercial Art", D1,
         "格诺夫斯基与卡米斯基如何把波兰海报从描绘转向概念？", "writing-and-lettering", "波兰"),
    T18: ("波兰未来主义与排版", "Polish Futurism and Typography", D1,
         "沃特、贝勒维与博达夫斯基如何革新波兰书籍与字体设计？", "writing-and-lettering", "波兰"),
    T19: ("波兰摄影蒙太奇与先锋排版", "Polish Photomontage and Avant-Garde Typography", D1,
         "斯杜卡、阿诺尔与斯塔夫斯基如何用照片蒙太奇与实验排版服务左翼政治？", "writing-and-lettering", "波兰"),
    T20: ("红色维也纳与社会主义住房", "Red Vienna and Socialist Housing", D4,
         "卡尔·马克思大院与维也纳家居用品公司如何体现红色维也纳的文化实验？", "defining-design", "奥地利"),
    T21: ("纽拉特与图像化统计", "Neurath and Isotype", D1,
         "纽拉特如何用统一的图像统计系统让工人阶级掌握社会现象？", "writing-and-lettering", "奥地利"),
    T22: ("维也纳工作室与中产设计", "Vienna Workshops and Middle-Class Design", D3,
         "贝奇、弗兰克与索耐特如何延续维也纳的工艺与奢侈品传统？", "artefact-form", "奥地利"),
    T23: ("奥地利制造联盟", "Austrian Werkbund", D4,
         "奥地利制造联盟如何在工艺与工业化之间定位？", "defining-design", "奥地利"),
    T24: ("奥地利商业艺术", "Austrian Commercial Art", D1,
         "克林格尔与宾德尔如何建立维也纳现代商业海报语言？", "writing-and-lettering", "奥地利"),
    T25: ("匈牙利艺术与工业机构", "Hungarian Art and Industry Institutions", D4,
         "匈牙利质量工作协会与匈牙利制造联盟如何提升工业产品质量？", "defining-design", "匈牙利"),
    T26: ("匈牙利包豪斯人与慕黑学校", "Hungarian Bauhaus People and Mühely", D4,
         "波特尼克的慕黑学校如何传播包豪斯与前卫设计思想？", "defining-design", "匈牙利"),
    T27: ("匈牙利工业设计", "Hungarian Industrial Design", D3,
         "Orion收音机、Ganz电力机车与Árpád轨道车如何体现匈牙利工业设计？", "engineering-systems", "匈牙利"),
    T28: ("匈牙利平面先锋与商业", "Hungarian Graphic Avant-Garde and Commerce", D1,
         "卡萨克与《今天》如何把构成主义带入匈牙利平面设计？", "writing-and-lettering", "匈牙利"),
    T29: ("南斯拉夫手工艺与现代主义", "Yugoslav Craft and Modernism", D3,
         "普尔克尼克与斯宾切奇如何体现南斯拉夫的传统与现代之争？", "artefact-form", "南斯拉夫"),
    T30: ("南斯拉夫商业艺术", "Yugoslav Commercial Art", D1,
         "安东尼尼与嘉弗雷尼克如何建立萨格勒布的商业平面设计？", "writing-and-lettering", "南斯拉夫"),
    T31: ("南斯拉夫先锋出版物", "Yugoslav Avant-Garde Press", D1,
         "《顶点》《坦克》与《新文学》如何引入前卫排版与摄影封面？", "writing-and-lettering", "南斯拉夫"),
    T32: ("罗马尼亚前卫艺术", "Romanian Avant-Garde", D1,
         "詹科、布劳纳与《现代》《75 HP》如何推动罗马尼亚前卫出版？", "writing-and-lettering", "罗马尼亚"),
    T33: ("波罗的海陶瓷与家具", "Baltic Ceramics and Furniture", D3,
         "Baltars瓷器与路德胶合板家具如何体现波罗的海现代设计？", "artefact-form", "爱沙尼亚和拉脱维亚"),
    T34: ("波罗的海平面艺术", "Baltic Graphic Art", D1,
         "皮特·阿伦如何把现代刻字与插图用于商业海报？", "writing-and-lettering", "爱沙尼亚和拉脱维亚"),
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

for _chunk in ("gen_ch25_cards_1.py", "gen_ch25_cards_2.py", "gen_ch25_cards_3.py",
               "gen_ch25_cards_4.py", "gen_ch25_cards_5.py", "gen_ch25_cards_6.py",
               "gen_ch25_cards_7.py", "gen_ch25_cards_8.py", "gen_ch25_cards_9.py",
               "gen_ch25_cards_10.py", "gen_ch25_cards_11.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch25_tail.py").read_text(encoding="utf-8"),
             "gen_ch25_tail.py", "exec"), globals())
