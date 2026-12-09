# -*- coding: utf-8 -*-
"""第二十七章建卡、证据、判读、关系、话题。引文逐字取自 ch27 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch27-italy-germany-ussr-portugal-1922-1940.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch27-italy-germany-ussr-portugal-1922-1940.md"
CHAPTER = "ch27-italy-germany-ussr-portugal-1922-1940"
DATE = "2026-12-09"

# 意大利
T0 = "italy-fascism-mussolini"
T1 = "italy-fascist-exhibitions"
T2 = "italy-futurism-crafts"
T3 = "italy-futurist-graphic"
T4 = "italy-novecento-craft-debate"
T5 = "italy-rationalism-triennale"
T6 = "italy-industry-autarky"
T7 = "italy-consumer-products"
T8 = "italy-olivetti-design"
T9 = "italy-transport-automotive"
T10 = "italy-commercial-graphic"
T11 = "italy-typography-book-design"
T12 = "italy-modernist-graphic"
T13 = "italy-advertising-technique"
# 德国
T14 = "germany-nazi-propaganda"
T15 = "germany-nazi-graphic-exhibitions"
T16 = "germany-type-foundries"
T17 = "germany-industrial-rearmament"
T18 = "germany-autobahn-vehicles"
T19 = "germany-furniture-uniform"
T20 = "germany-d-orland-bayer"
# 苏联
T21 = "ussr-five-year-plan-socialist-realism"
T22 = "ussr-exhibitions-lissitzky"
T23 = "ussr-publications-construction"
T24 = "ussr-consumer-heavy-transport"
# 葡萄牙
T25 = "portugal-first-republic-advertising"
T26 = "portugal-estado-novo-propaganda"
T27 = "portugal-exhibitions-1940"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("意大利法西斯主义与墨索里尼", "Italian Fascism and Mussolini", D4,
         "墨索里尼如何以罗马符号、领袖形象与宣传机构建构法西斯政权的视觉权威？", "defining-design", "法西斯主义"),
    T1: ("意大利法西斯展览", "Italian Fascist Exhibitions", D3,
         "1932年法西斯革命展及其后续展览如何以现代主义与先锋手法服务政治宣传？", "artefact-form", "法西斯主义"),
    T2: ("意大利未来主义与手工艺", "Italian Futurism and Crafts", D3,
         "巴拉与德佩罗的未来主义物品如何在机器迷恋与手工制作之间形成张力？", "artefact-form", "未来主义"),
    T3: ("意大利未来主义平面设计", "Italian Futurist Graphic Design", D1,
         "未来主义的书籍、海报与字体建筑如何把速度与现代性转化为视觉语言？", "writing-and-lettering", "未来主义"),
    T4: ("20世纪艺术运动与手工艺论战", "Novecento and the Craft Debate", D4,
         "马瑞高尼、ISIA与蒙扎双年展如何呈现意大利从手工艺到工业艺术的转向？", "defining-design", "20世纪艺术运动与手工艺论战"),
    T5: ("意大利理性主义与三年展", "Italian Rationalism and the Triennale", D3,
         "七人组、电屋与第5—6届三年展如何确立意大利现代主义建筑与家具？", "artefact-form", "20世纪艺术运动与手工艺论战"),
    T6: ("法西斯政权下的工业与自给自足", "Fascist Industry and Autarky", D4,
         "IRI、ENAPI与自给自足政策如何重塑意大利的工业与小手工艺结构？", "defining-design", "法西斯政权下的工业"),
    T7: ("意大利消费产品", "Italian Consumer Products", D3,
         "咖啡机、收音机与家用电器的设计如何回应法西斯时代的国内市场？", "engineering-systems", "消费产品"),
    T8: ("奥利维蒂设计项目", "The Olivetti Design Program", D3,
         "奥利维蒂如何把建筑、产品、广告整合为统一的公司设计策略？", "engineering-systems", "奥利维蒂设计项目"),
    T9: ("意大利交通工具", "Italian Transport and Vehicles", D3,
         "菲亚特、兰吉雅、飞艇与远洋客轮如何体现意大利的流线型与现代交通？", "engineering-systems", "交通工具"),
    T10: ("意大利商业平面与海报", "Italian Commercial Graphic and Posters", D1,
         "卡皮耶罗、杜多维奇与尼佐里如何形成意大利商业海报的多元语言？", "writing-and-lettering", "商业平面设计、版式和书籍设计"),
    T11: ("意大利版式与书籍设计", "Italian Typography and Book Design", D1,
         "贝蒂瑞、内比奥罗铸字厂与书籍学院如何支撑意大利的印刷与字体传统？", "writing-and-lettering", "版式和书籍设计"),
    T12: ("意大利现代主义平面设计", "Italian Modernist Graphic Design", D1,
         "佩西科、Casabella与《坎普画报》如何把新版式引入意大利平面设计？", "writing-and-lettering", "现代主义平面设计"),
    T13: ("意大利广告技师与理论", "Italian Advertising Technicians and Theory", D4,
         "雷默与广告技师如何以科学说服策略重塑现代广告观念？", "defining-design", "商业平面设计、版式和书籍设计"),
    T14: ("纳粹宣传与希特勒", "Nazi Propaganda and Hitler", D4,
         "希特勒与戈培尔如何以口号、标志与宣传部构造纳粹的视觉统治？", "defining-design", "宣传的重要性"),
    T15: ("纳粹平面设计与展览", "Nazi Graphic Design and Exhibitions", D1,
         "《人民观察报》、摩吉尼尔海报与拜耶的展览如何服务纳粹政权？", "writing-and-lettering", "平面设计、版式和展览"),
    T16: ("德国铸字厂与黑白字体之争", "German Type Foundries and Type Debates", D1,
         "纳粹如何在哥特体与无衬线体之间选择性吸纳传统字体？", "writing-and-lettering", "平面设计、版式和展览"),
    T17: ("德国工业与重整军备", "German Industry and Rearmament", D4,
         "纳粹政权的重整军备如何改变小手工艺承诺与工业优先次序？", "defining-design", "工业机器"),
    T18: ("德国高速公路与车辆", "German Autobahn and Vehicles", D3,
         "高速公路、KdF轿车与兴登堡飞艇如何体现纳粹的交通与宣传目标？", "engineering-systems", "工业机器"),
    T19: ("德国家具与制服", "German Furniture and Uniforms", D3,
         "德国劳工总会的家具、图斯特的室内与雨果·波士制服如何呈现政权日常生活？", "artefact-form", "工业机器"),
    T20: ("多兰德工作室与赫伯特·拜耶", "Studio Dorland and Herbert Bayer", D1,
         "拜耶如何在多兰德工作室以现代主义手法为纳粹展览与杂志做设计？", "writing-and-lettering", "平面设计、版式和展览"),
    T21: ("苏联五年计划与社会主义现实主义", "Soviet Five-Year Plan and Socialist Realism", D4,
         "斯大林如何以五年计划与社会主义现实主义取代先锋派现代主义？", "defining-design", "1928—1941五年计划"),
    T22: ("苏联展览与李茨斯基", "Soviet Exhibitions and Lissitzky", D3,
         "李茨斯基如何在科隆出版国际展等项目中把先锋手法转为国家展览语言？", "artefact-form", "1928—1941五年计划"),
    T23: ("苏联出版物与《建设中的苏联》", "Soviet Publications and USSR in Construction", D1,
         "《建设中的苏联》如何以照片蒙太奇与多语种发行服务国家叙事？", "writing-and-lettering", "出版"),
    T24: ("苏联消费品重工业与交通", "Soviet Consumer Goods, Heavy Industry and Transport", D3,
         "莫斯科地铁、ZIS与GAZ汽车、拖拉机与机车如何体现苏联工业化？", "engineering-systems", "消费商品、重工业和交通"),
    T25: ("葡萄牙第一共和国与广告", "Portuguese First Republic and Advertising", D1,
         "波尔图红酒广告、桑德曼·唐与早期漫画如何支撑第一共和国的商业艺术？", "writing-and-lettering", "第一共和国"),
    T26: ("葡萄牙新国家体制与宣传", "Portuguese Estado Novo and Propaganda", D4,
         "萨拉查与费罗如何通过国家宣传秘书处把现代主义纳入威权国家叙事？", "defining-design", "新国家体制"),
    T27: ("葡萄牙大型展览与1940年世博会", "Portuguese Exhibitions and the 1940 Expo", D3,
         "1934—1940年的殖民展与世界博览会如何以纪念式设计呈现国家想象？", "artefact-form", "新国家体制"),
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

for _chunk in ("gen_ch27_cards_1.py", "gen_ch27_cards_2.py", "gen_ch27_cards_3.py",
               "gen_ch27_cards_4.py", "gen_ch27_cards_5.py", "gen_ch27_cards_6.py",
               "gen_ch27_cards_7.py", "gen_ch27_cards_8.py", "gen_ch27_cards_9.py",
               "gen_ch27_cards_10.py", "gen_ch27_cards_11.py", "gen_ch27_cards_12.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch27_tail.py").read_text(encoding="utf-8"),
             "gen_ch27_tail.py", "exec"), globals())
