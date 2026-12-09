# -*- coding: utf-8 -*-
"""第二十三章建卡、证据、判读、关系、话题。引文逐字取自 ch23 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch23-britain-1918-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch23-britain-1918-1939.md"
CHAPTER = "ch23-britain-1918-1939"
DATE = "2026-12-09"

T0 = "empire-marketing-board-posters"
T1 = "british-industrial-design-survey"
T2 = "london-transport-design-system"
T3 = "british-modern-furniture-transition"
T4 = "bbc-broadcasting-house-design"
T5 = "gorrell-report-design-promotion"
T6 = "isokon-and-british-modern-furniture"
T7 = "british-ceramics-textiles-carpets"
T8 = "british-appliances-and-lighting"
T9 = "british-design-criticism"
T10 = "british-automobile-design"
T11 = "british-railway-design"
T12 = "british-ocean-liners"
T13 = "imperial-airways-design"
T14 = "monotype-and-british-typography"
T15 = "british-advertising-graphic-design"
T16 = "british-commercial-illustration-humour"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("帝国营销管理局与海报", "Empire Marketing Board Posters", D1,
         "帝国营销管理局如何用海报、广播与展览塑造殖民地商品意象？", "writing-and-lettering", "简介"),
    T1: ("英国工业设计调查与设计组织", "British Industrial Design Survey and Organisations", D4,
         "佩夫斯纳的调查如何揭示英国设计的缺席，SIA 与工业设计公司如何回应？", "defining-design", "室内设计的状况"),
    T2: ("伦敦交通设计体系", "London Transport Design System", D1,
         "皮克如何把海报、车站、车辆与地图整合成公共交通设计体系？", "writing-and-lettering", "室内设计的状况"),
    T3: ("英国家具的现代主义转型", "British Furniture's Modernist Transition", D3,
         "希尔、华林&吉洛、希玛耶夫与 P.E.L. 如何把法国与德国现代家具引入英国？", "artefact-form", "英国现代主义设计的开端"),
    T4: ("BBC 广播大厦设计", "BBC Broadcasting House Design", D3,
         "广播大厦如何成为英国现代主义室内与家具设计的实验场？", "artefact-form", "英国现代主义设计的开端"),
    T5: ("戈雷尔报告与设计促进", "Gorrell Report and Design Promotion", D4,
         "戈雷尔报告如何推动政府设计机构、展览与“功能适用性”话语？", "defining-design", "戈雷尔报告及其影响"),
    T6: ("Isokon 与英国现代家具", "Isokon and British Modern Furniture", D3,
         "普里查德、科茨与布鲁尔如何通过 Isokon 把现代家具推向市场？", "artefact-form", "现代主义运动继续"),
    T7: ("陶瓷、玻璃、地毯与纺织", "Ceramics, Glass, Carpets and Textiles", D2,
         "莫里、库珀、克利夫、多恩与马克思如何把现代形式带入英国日用器物？", "casting-and-craftsmen", "现代主义和工业艺术传统"),
    T8: ("电器与灯具设计", "Appliances and Lighting", D3,
         "收音机、电熨斗与安格泡灯如何体现英国电器设计的流线型与标准化？", "engineering-systems", "现代主义和工业艺术传统"),
    T9: ("英国设计评论与理论", "British Design Criticism and Theory", D4,
         "莱瑟比、格劳克、卡林顿、伯特伦、里德与佩夫斯纳如何建构“优秀设计”话语？", "defining-design", "现代主义和工业艺术传统"),
    T10: ("英国汽车设计", "British Automobile Design", D3,
         "劳斯莱斯、宾利、捷豹、莫里斯与奥斯丁如何形成英国汽车设计的奢侈与大众两条线？", "engineering-systems", "汽车"),
    T11: ("英国铁路设计", "British Railway Design", D3,
         "四大铁路公司如何以流线型机车、招贴与 Gill Sans 塑造现代铁路形象？", "engineering-systems", "铁路"),
    T12: ("英国大型客轮", "British Ocean Liners", D3,
         "“玛丽女王”与“俄里翁”号如何呈现折中主义与现代主义室内设计？", "artefact-form", "英国大型客轮"),
    T13: ("帝国航空设计", "Imperial Airways Design", D3,
         "帝国航空如何以飞船、舱内服务、展览与鸟形标志建构帝国旅行体验？", "engineering-systems", "帝国航空"),
    T14: ("蒙纳公司与英国排版", "Monotype and British Typography", D1,
         "莫里森、吉尔与沃德如何塑造 Gill Sans、Times New Roman 与现代英国印刷文化？", "writing-and-lettering", "排版印刷"),
    T15: ("英国广告与平面设计", "British Advertising and Graphic Design", D1,
         "克劳福德、哈文登、考福尔与移民设计师如何推动英国现代平面设计？", "writing-and-lettering", "广告与平面设计"),
    T16: ("商业插画与幽默广告", "Commercial Illustration and Humorous Advertising", D1,
         "哈索尔、惠斯勒、哈里斯与罗伊如何以幽默插画塑造英国商业广告？", "writing-and-lettering", "广告与平面设计"),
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

for _chunk in ("gen_ch23_cards_1.py", "gen_ch23_cards_2.py", "gen_ch23_cards_3.py",
               "gen_ch23_cards_4.py", "gen_ch23_cards_5.py", "gen_ch23_cards_6.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch23_tail.py").read_text(encoding="utf-8"),
             "gen_ch23_tail.py", "exec"), globals())
