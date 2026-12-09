# -*- coding: utf-8 -*-
"""第二十六章建卡、证据、判读、关系、话题。引文逐字取自 ch26 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch26-scandinavia-1917-1945.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch26-scandinavia-1917-1945.md"
CHAPTER = "ch26-scandinavia-1917-1945"
DATE = "2026-12-09"

# 瑞典
T0 = "sweden-werkbund-craft-reform"
T1 = "sweden-1917-exhibition-glass"
T2 = "sweden-1925-paris-pavilion"
T3 = "sweden-functionalism-funkis"
T4 = "sweden-industrial-products"
T5 = "sweden-furniture-textiles"
# 丹麦
T6 = "denmark-craft-institutions-klint"
T7 = "denmark-furniture-henningsen"
T8 = "denmark-silver-ceramics-glass"
T9 = "denmark-industrial-products"
T10 = "denmark-retail-showrooms"
# 挪威
T11 = "norway-craft-association"
T12 = "norway-industrial-design"
# 芬兰
T13 = "finland-craft-ideology-ornamo"
T14 = "finland-glass-industry"
T15 = "finland-ceramics-arabia"
T16 = "finland-metalwork-taito"
T17 = "finland-furniture-stockmann"
T18 = "aalto-artek-paimio"
# 平面设计
T19 = "nordic-graphic-design-overview"
T20 = "sweden-graphic-design-kumlien"
T21 = "sweden-poster-beckman"
T22 = "denmark-graphic-design"
T23 = "norway-graphic-design"
T24 = "finland-graphic-design"
T25 = "nordic-book-design"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("瑞典制造联盟与工艺改革", "Swedish Werkbund and Craft Reform", D4,
         "波尔森与瑞典手工艺与设计协会如何以制造联盟观念推动工业与设计的合作？", "defining-design", "简介"),
    T1: ("瑞典1917年展览与玻璃器皿", "Swedish 1917 Exhibition and Glassware", D3,
         "1917年斯德哥尔摩展览与奥列佛玻璃厂如何把良好设计带向工人阶级与出口市场？", "artefact-form", "简介"),
    T2: ("瑞典1925年巴黎展馆", "Swedish Pavilion at the 1925 Paris Expo", D3,
         "瑞典政府为何选择新古典主义展馆，波尔森又如何评价这一传统呈现？", "artefact-form", "简介"),
    T3: ("瑞典功能主义之争", "Swedish Functionalism Debate (funkis/tradis)", D4,
         "funkis 与 tradis 之争如何经由1930年斯德哥尔摩展与宣言书确立功能主义？", "defining-design", "简介"),
    T4: ("瑞典工业产品", "Swedish Industrial Products", D3,
         "AGA炉、伊莱克斯、富世华摩托车与爱立信电话如何体现瑞典工业设计？", "engineering-systems", "简介"),
    T5: ("瑞典家具与纺织品", "Swedish Furniture and Textiles", D3,
         "瑞典锡公司与约瑟夫·弗兰克如何形成有别于严格功能主义的家具与纺织语言？", "artefact-form", "简介"),
    T6: ("丹麦工艺机构与克林特", "Danish Craft Institutions and Kaare Klint", D4,
         "克林特如何以人体数据与工艺研究重塑丹麦家具设计教育？", "defining-design", "丹麦"),
    T7: ("丹麦家具与亨明森灯具", "Danish Furniture and Henningsen Lamps", D3,
         "亨明森的PH灯具与丹麦家具制造商如何把社会意识带入大批量生产？", "artefact-form", "丹麦"),
    T8: ("丹麦银器陶瓷与玻璃", "Danish Silver, Ceramics and Glass", D3,
         "乔治·詹森、霍姆加德与费舍尔如何形成丹麦金属与玻璃的简约语言？", "artefact-form", "丹麦"),
    T9: ("丹麦工业产品", "Danish Industrial Products", D3,
         "Nilfisk吸尘器、尼巴斯摩托与邦&奥拉夫森收音机如何体现丹麦工业设计？", "engineering-systems", "丹麦"),
    T10: ("丹麦商店与展厅", "Danish Shops and Showrooms", D3,
         "登·普尔莫特与BO商店如何成为丹麦现代设计的分销与展示工具？", "engineering-systems", "丹麦"),
    T11: ("挪威工艺与设计协会", "Norwegian Craft and Design Association", D4,
         "挪威工艺和设计协会如何在社会计划与民族传统之间定位？", "defining-design", "挪威"),
    T12: ("挪威工业设计", "Norwegian Industrial Design", D3,
         "Luxo灯、爱立信电话与挪威陶瓷如何体现挪威的现代主义？", "engineering-systems", "挪威"),
    T13: ("芬兰工艺意识形态与阿多诺", "Finnish Craft Ideology and Ornamo", D4,
         "布鲁诺与阿多诺如何把工艺传统延续为芬兰的设计意识形态？", "defining-design", "芬兰"),
    T14: ("芬兰玻璃工业", "Finnish Glass Industry", D3,
         "卡尔胡拉-伊塔拉与德利玛基如何通过设计竞赛走向功能主义玻璃器皿？", "artefact-form", "芬兰"),
    T15: ("芬兰阿拉伯陶瓷公司", "Finnish Arabia Ceramics", D3,
         "阿拉伯公司如何通过艺术总监与量产体系成为欧洲最大的瓷器工厂？", "artefact-form", "芬兰"),
    T16: ("芬兰金属制品与塔伊托", "Finnish Metalwork and Taito Oy", D3,
         "塔伊托·奥伊与帕沃·泰内尔如何把金属工艺扩展到照明与公共建筑？", "artefact-form", "芬兰"),
    T17: ("芬兰家具与斯多克曼", "Finnish Furniture and Stockmann", D3,
         "韦斯特、阿斯克与斯多克曼设计室如何推动芬兰家具的批量化生产？", "artefact-form", "芬兰"),
    T18: ("阿尔托夫妇与阿尔泰克", "The Aaltos and Artek", D3,
         "阿尔托夫妇如何以弯曲木技术与阿尔泰克公司把芬兰设计推向国际？", "artefact-form", "芬兰"),
    T19: ("北欧平面设计总览", "Nordic Graphic Design Overview", D1,
         "北欧各国如何借鉴德法海报传统并发展出自身的印刷与广告设计？", "writing-and-lettering", "平面设计"),
    T20: ("瑞典字体与书籍设计", "Swedish Type and Book Design", D1,
         "科穆丽亚与福斯贝格如何形成瑞典新古典主义与功能主义并存的书籍设计？", "writing-and-lettering", "平面设计"),
    T21: ("瑞典海报与贝克曼", "Swedish Posters and Anders Beckman", D1,
         "贝克曼如何以喷枪与无衬线字体确立瑞典现代海报风格？", "writing-and-lettering", "平面设计"),
    T22: ("丹麦平面设计", "Danish Graphic Design", D1,
         "宾斯保尔、因格哈特与彼得森如何奠定丹麦商业艺术的实用传统？", "writing-and-lettering", "平面设计"),
    T23: ("挪威与丹麦海报", "Norwegian and Danish Posters", D1,
         "比特森、克隆格与博拉西如何以插画传统回应现代海报？", "writing-and-lettering", "平面设计"),
    T24: ("芬兰平面设计", "Finnish Graphic Design", D1,
         "维克斯特与萨霍勒如何推动芬兰广告与海报的现代转型？", "writing-and-lettering", "平面设计"),
    T25: ("北欧书籍设计", "Nordic Book Design", D1,
         "莫勒与阿斯穆森如何在传统印刷与新排版之间为北欧书籍定位？", "writing-and-lettering", "平面设计"),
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

for _chunk in ("gen_ch26_cards_1.py", "gen_ch26_cards_2.py", "gen_ch26_cards_3.py",
               "gen_ch26_cards_4.py", "gen_ch26_cards_5.py", "gen_ch26_cards_6.py",
               "gen_ch26_cards_7.py", "gen_ch26_cards_8.py", "gen_ch26_cards_9.py",
               "gen_ch26_cards_10.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch26_tail.py").read_text(encoding="utf-8"),
             "gen_ch26_tail.py", "exec"), globals())
