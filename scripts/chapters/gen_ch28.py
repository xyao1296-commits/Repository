# -*- coding: utf-8 -*-
"""第二十八章建卡、证据、判读、关系、话题。引文逐字取自 ch28 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch28-united-states-1917-1941.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch28-united-states-1917-1941.md"
CHAPTER = "ch28-united-states-1917-1941"
DATE = "2026-12-09"

# 一、工业崛起与新政
T0 = "us-postwar-industrial-rise"
T1 = "us-new-deal"
T2 = "us-consumer-engineering-debate"
# 二、设计推广与现代主义第一波
T3 = "us-design-promotion-museums"
T4 = "us-first-wave-modernists-immigrants"
T5 = "us-american-designers-gallery-audac"
T6 = "us-radio-city-modern-interior"
T7 = "us-moma-modernist-criticism"
# 三、大批量制造与应用艺术
T8 = "us-mass-produced-modern-furniture"
T9 = "us-tableware-ceramics"
T10 = "us-glassware"
T11 = "us-textiles"
# 四、工业设计先驱与实践
T12 = "us-industrial-design-origins"
T13 = "us-bel-geddes"
T14 = "us-dreyfuss"
T15 = "us-loewy"
T16 = "us-teague"
T17 = "us-industrial-design-outside-new-york"
# 五、富勒
T18 = "us-fuller"
# 六、女性与有色人种设计师
T19 = "us-women-designers"
T20 = "us-african-american-designers"
# 七、设计职业与教育
T21 = "us-design-profession"
T22 = "us-design-education-professional"
T23 = "us-cranbrook-black-mountain"
T24 = "us-new-bauhaus-chicago"
# 八、世博会
T25 = "us-century-of-progress-fair"
T26 = "us-new-york-worlds-fair"
# 九、广告、杂志、书籍、平面
T27 = "us-advertising"
T28 = "us-magazines"
T29 = "us-book-design"
T30 = "us-typography"
T31 = "us-graphic-design"
# 十、交通与政府项目
T32 = "us-automobile-design"
T33 = "us-streamlined-trains"
T34 = "us-aircraft-design"
T35 = "us-government-poster-projects"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("一战后美国工业崛起", "US Postwar Industrial Rise", D4,
         "一战后美国的工业实验室、合成材料与全球扩张如何奠定消费社会基础？", "defining-design", "简介"),
    T1: ("大萧条与新政", "The Great Depression and the New Deal", D4,
         "罗斯福新政如何通过公共事业振兴署等机构把设计纳入就业与公共服务？", "defining-design", "大萧条和新政"),
    T2: ("消费者工程与废止制论战", "Consumer Engineering and Planned Obsolescence", D4,
         "蔡斯的节约资源主张与谢尔顿、阿伦斯的消费者工程如何构成设计伦理之争？", "defining-design", "简介"),
    T3: ("设计推广与博物馆展览", "Design Promotion and Museum Exhibitions", D4,
         "理查兹、巴赫、达纳与百货公司展览如何向美国公众推广现代设计？", "defining-design", "设计推广"),
    T4: ("欧洲移民现代主义者", "European Immigrant Modernists", D3,
         "卡拉兹、弗兰克尔、韦伯等欧洲移民设计师如何把手工艺传统转为美国现代形式？", "artefact-form", "现代设计：第一波"),
    T5: ("美国设计师画廊与AUDAC", "American Designers Gallery and AUDAC", D4,
         "美国设计师画廊与AUDAC如何通过展览与出版建构美国设计的原创学派？", "defining-design", "现代设计：第一波"),
    T6: ("无线城音乐厅室内", "Radio City Music Hall Interior", D3,
         "戴斯凯如何用现代材料与壁画把无线城音乐厅打造为大众现代主义室内？", "artefact-form", "现代设计：第一波"),
    T7: ("现代艺术博物馆的现代主义批评", "MoMA and Modernist Criticism", D4,
         "巴瑞、约翰逊与诺伊斯如何通过展览和有机设计竞赛确立纯粹主义设计标准？", "defining-design", "现代艺术博物馆的“现代主义”设计批评"),
    T8: ("大批量制造的现代家具", "Mass-Produced Modern Furniture", D3,
         "戴斯凯、罗德、赖特如何推动钢管、模块与软边家具的大批量制造？", "engineering-systems", "大批量制造产品的现代设计"),
    T9: ("餐具与陶瓷设计", "Tableware and Ceramics", D2,
         "赖特“美国现代”餐具与菲斯塔餐具如何以混搭颜色重塑大众餐桌？", "casting-and-craftsmen", "其他应用艺术：家居用品和纺织品"),
    T10: ("玻璃器皿设计", "Glassware Design", D2,
         "史都本、利贝玻璃工厂如何借助工业设计师重塑现代玻璃器皿？", "casting-and-craftsmen", "其他应用艺术：家居用品和纺织品"),
    T11: ("纺织与地毯设计", "Textile and Rug Design", D3,
         "李维斯、斯坦奇等设计师如何把现代图像引入美国纺织品与地毯？", "artefact-form", "其他应用艺术：家居用品和纺织品"),
    T12: ("美国工业设计的起源", "Origins of American Industrial Design", D4,
         "卡尔金斯与西奈尔如何把广告、插画与产品造型结合成工业设计职业？", "defining-design", "美国工业设计的起源"),
    T13: ("贝尔·盖迪斯", "Norman Bel Geddes", D3,
         "贝尔·盖迪斯如何以标准电炉与流线型愿景塑造工业设计师的公共形象？", "engineering-systems", "工业设计实践"),
    T14: ("亨利·德雷夫斯", "Henry Dreyfuss", D3,
         "德雷夫斯如何通过托普瑞特洗衣机与贝尔302电话实践功能与造型结合？", "engineering-systems", "工业设计实践"),
    T15: ("雷蒙德·罗维", "Raymond Loewy", D3,
         "罗维如何通过盖斯特纳复印机与冷点冰箱建立从唇膏到轮船的顾问事务所？", "engineering-systems", "工业设计实践"),
    T16: ("沃尔特·道文·提革", "Walter Dorwin Teague", D3,
         "提革如何以基于事实的设计方法与柯达、福特展览定义现代商人设计师？", "engineering-systems", "工业设计实践"),
    T17: ("纽约之外的工业设计", "Industrial Design Beyond New York", D4,
         "西尔斯、蒙哥马利·沃德、通用电气等公司的驻厂设计部如何推动设计职业扩散？", "defining-design", "纽约之外的工业设计"),
    T18: ("巴克敏斯特·富勒", "R. Buckminster Fuller", D3,
         "富勒如何以节能住宅、节能汽车与部署单元实践资源高效的设计理念？", "engineering-systems", "R. 巴克敏斯特·富勒：一个特立独行的设计师"),
    T19: ("女性设计师", "Women Designers", D4,
         "斯文森、科根等女性设计师如何在男性主导的工业设计领域争取位置？", "defining-design", "女性和有色人种设计师"),
    T20: ("有色人种设计师与发明家", "African American Designers and Inventors", D4,
         "温斯洛对工业化翻译缺失的批评与黑人发明家的实践如何揭示机会壁垒？", "defining-design", "女性和有色人种设计师"),
    T21: ("设计职业的成长", "Growth of the Design Profession", D4,
         "《地平线》与《工业设计：实用手册》如何把设计师从艺术家塑造为职业专家？", "defining-design", "设计职业的成长"),
    T22: ("专业设计教育", "Professional Design Education", D4,
         "卡耐基理工、普拉特与设计实验室如何建立面向产业的工业设计教育？", "defining-design", "设计教育"),
    T23: ("克兰布鲁克与黑山学院", "Cranbrook and Black Mountain College", D4,
         "克兰布鲁克与黑山学院如何以手工艺与包豪斯精神塑造美国设计教育？", "defining-design", "设计教育"),
    T24: ("芝加哥新包豪斯", "New Bauhaus in Chicago", D4,
         "莫霍利-纳吉与凯普斯如何在芝加哥新包豪斯移植并改造包豪斯基础课？", "defining-design", "设计教育"),
    T25: ("1933—1934世纪进程展", "Century of Progress Fair", D3,
         "芝加哥世博会如何以企业展厅、明日住宅与色彩规划展示科学与工业？", "artefact-form", "世界博览会"),
    T26: ("1939—1940纽约世博会", "New York World's Fair 1939—1940", D3,
         "纽约世博会如何以三角塔球体、演示厅与未来世界展现公司资本主义的未来？", "artefact-form", "世界博览会"),
    T27: ("广告与广告摄影师", "Advertising and Ad Photographers", D1,
         "华生的行为主义、美术总监制度与广告摄影如何重塑美国商业视觉？", "writing-and-lettering", "广告、杂志和书籍"),
    T28: ("杂志与报纸设计", "Magazine and Newspaper Design", D1,
         "《时代》《财富》《生活》《时尚》如何通过版式与摄影重塑美国出版？", "writing-and-lettering", "杂志和报纸"),
    T29: ("书籍设计", "Book Design", D1,
         "德威金斯、罗林斯、赖克尔如何定义美国商业书籍设计与自由设计师职业？", "writing-and-lettering", "书籍"),
    T30: ("字体与印刷设计", "Typeface and Printing Design", D1,
         "ATF、本顿、高迪、米德尔顿如何在铸字与整行铸排中回应欧洲现代字体？", "writing-and-lettering", "印刷和平面设计"),
    T31: ("平面设计与职业组织", "Graphic Design and Professional Organizations", D1,
         "德威金斯提出“平面设计”一词后，AIGA、STA与设计院校如何确立该职业？", "writing-and-lettering", "平面设计"),
    T32: ("汽车设计", "Automobile Design", D3,
         "福特A型车、通用艺术与色彩部与克莱斯勒气流如何塑造美国汽车造型？", "engineering-systems", "交通工具设计"),
    T33: ("流线型火车设计", "Streamlined Train Design", D3,
         "库勒、德雷夫斯与罗维如何通过流线型机车与整体内饰改造美国铁路？", "engineering-systems", "交通工具设计"),
    T34: ("飞机设计", "Aircraft Design", D3,
         "泛美航空、波音与道格拉斯如何通过飞艇与DC-3建立现代航空系统？", "engineering-systems", "交通工具设计"),
    T35: ("政府海报与图形项目", "Government Posters and Graphic Projects", D1,
         "联邦艺术项目海报部与NRA、REA委托如何把现代主义用于公共服务？", "writing-and-lettering", "美国政府项目"),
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

for _chunk in ("gen_ch28_cards_1.py", "gen_ch28_cards_2.py", "gen_ch28_cards_3.py",
               "gen_ch28_cards_4.py", "gen_ch28_cards_5.py", "gen_ch28_cards_6.py",
               "gen_ch28_cards_7.py", "gen_ch28_cards_8.py", "gen_ch28_cards_9.py",
               "gen_ch28_cards_10.py", "gen_ch28_cards_11.py", "gen_ch28_cards_12.py",
               "gen_ch28_cards_13.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch28_relations.py").read_text(encoding="utf-8"),
             "gen_ch28_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch28_tail.py").read_text(encoding="utf-8"),
             "gen_ch28_tail.py", "exec"), globals())
