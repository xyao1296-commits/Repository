# -*- coding: utf-8 -*-
"""第三十二章建卡、证据、判读、关系、话题。引文逐字取自 ch32 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch32-near-east-middle-east-1900-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch32-near-east-middle-east-1900-1939.md"
CHAPTER = "ch32-near-east-middle-east-1900-1939"
DATE = "2026-12-09"

# 一、奥斯曼帝国
T0 = "ottoman-late-industrialization"
T1 = "ottoman-carpet-export-industry"
# 二、土耳其
T2 = "kemal-ataturk-secular-reforms"
T3 = "turkish-language-latin-alphabet"
T4 = "turkey-six-arrows-statism"
T5 = "turkey-state-exhibitions-consumption"
T6 = "turkey-graphic-design-national-image"
T7 = "ihap-hulusi-gorey-commercial-art"
T8 = "turkey-magazines-publishing"
T9 = "turkey-modern-furniture-kitchen"
# 三、埃及
T10 = "egypt-colonial-industrialization"
T11 = "egypt-department-stores-consumer-culture"
T12 = "egypt-arabic-printing-calligraphy"
T13 = "egypt-press-magazines-books"
T14 = "egypt-advertising-agencies"
T15 = "egypt-film-posters"
T16 = "egypt-tourism-posters"
# 四、伊拉克与外约旦
T17 = "iraq-midhat-pasha-modernization"
T18 = "iraq-crafts-shipbuilding-oil"
T19 = "transjordan-crafts-school"
# 五、巴勒斯坦：贝扎雷与托管
T20 = "bezalel-school-origin"
T21 = "bezalel-jewish-style-crafts"
T22 = "palestine-british-mandate-balfour"
T23 = "ashbee-arab-crafts-jerusalem"
T24 = "palestine-arab-craftsmen-badran"
T25 = "palestine-industrialization"
T26 = "palestine-arabic-printing-culture"
T27 = "palestine-zionist-graphic-biblical-style"
T28 = "levant-fair-zionist-exhibitions"
T29 = "tel-aviv-commercial-graphic-design"
T30 = "tel-aviv-film-posters"
T31 = "hebrew-typography-modernization"
# 六、叙利亚与黎巴嫩
T32 = "syria-lebanon-french-mandate-industry"
T33 = "lebanon-printing-publishing"
T34 = "syria-lebanon-magazines-advertising"
T35 = "syria-lebanon-tourism-posters"
# 七、阿拉伯半岛与也门
T36 = "arabia-yemen-shipbuilding-crafts"
# 八、波斯与伊朗
T37 = "persia-qajar-early-industrialization"
T38 = "iran-reza-shah-industrialization"
T39 = "iran-printing-publishing"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("奥斯曼帝国晚期工业化", "Late Ottoman Industrialization", D3,
         "奥斯曼帝国晚期如何以铁路、军工与手工作坊推动有限的近代工业化？", "engineering-systems", "· 奥斯曼帝国"),
    T1: ("东方地毯出口产业", "Oriental Carpet Export Industry", D2,
         "东方地毯制造公司如何以西方技术、设计部门与非技能化劳工占领出口市场？", "casting-and-craftsmen", "· 奥斯曼帝国"),
    T2: ("凯末尔世俗改革", "Kemal Ataturk's Secular Reforms", D4,
         "凯末尔如何以政党、着装与家庭法改革把土耳其改造为世俗现代国家？", "defining-design", "20世纪20年代的起步"),
    T3: ("土耳其文字拉丁化", "Turkish Latin-Alphabet Reform", D1,
         "1928年土耳其以拉丁字母取代阿拉伯字母如何重塑书写、印刷与国民教育？", "writing-and-lettering", "20世纪20年代的起步"),
    T4: ("土耳其六支箭与国家主义", "Turkey's Six Arrows and Statism", D4,
         "六支箭原则与国家主义如何确立政府在土耳其经济发展中的主导责任？", "defining-design", "20 世纪 30 年代的六支箭"),
    T5: ("土耳其国家展览与消费", "Turkish State Exhibitions and Consumption", D3,
         "国民经济与储蓄协会如何通过博览会、国货周与展览海报塑造现代消费？", "artefact-form", "20 世纪 30 年代的六支箭"),
    T6: ("土耳其平面设计与国家形象", "Turkish Graphic Design and National Image", D1,
         "土耳其海报与出版物如何以图文对比新旧、宣传现代化国家形象？", "writing-and-lettering", "平面设计及国家"),
    T7: ("戈里与土耳其商业艺术", "Ihap Hulusi Gorey and Turkish Commercial Art", D1,
         "戈里如何以拉克酒标签、银行与政府海报奠定共和国的整体平面形象？", "writing-and-lettering", "海报艺术家"),
    T8: ("土耳其杂志与出版", "Turkish Magazines and Publishing", D1,
         "拉丁化后土耳其插图杂志与摄影宣传刊物如何传播现代生活方式？", "writing-and-lettering", "杂志"),
    T9: ("土耳其现代家具与厨房", "Turkish Modern Furniture and Kitchen", D2,
         "土耳其建筑师与女子学院如何回应现代住宅中的家具、厨房与室内需求？", "casting-and-craftsmen", "20 世纪 30 年代的六支箭"),
    T10: ("埃及殖民工业化", "Egyptian Colonial Industrialization", D3,
         "埃及在英殖民统治下如何通过本土银行与民族资本艰难推进工业化？", "engineering-systems", "·埃及"),
    T11: ("埃及百货与消费文化", "Egyptian Department Stores and Consumer Culture", D1,
         "开罗百货公司如何以欧式建筑与橱窗塑造城市消费与本土审美？", "writing-and-lettering", "·埃及"),
    T12: ("埃及阿拉伯印刷与书法", "Egyptian Arabic Printing and Calligraphy", D1,
         "阿拉伯语言研究院与印刷改革如何推动阿拉伯语适应现代用法与易读化？", "writing-and-lettering", "书法与印刷"),
    T13: ("埃及报刊书籍出版", "Egyptian Press, Magazines and Books", D1,
         "叙利亚出版商与本土杂志如何使埃及成为阿拉伯世界繁荣的出版中心？", "writing-and-lettering", "报纸、杂志、书籍"),
    T14: ("埃及广告业", "Egyptian Advertising Industry", D1,
         "埃及广告代理商与杂志广告如何把商品与西方现代生活方式相联系？", "writing-and-lettering", "广告"),
    T15: ("埃及电影海报", "Egyptian Film Posters", D1,
         "埃及电影业与海报如何突出演员明星形象并走向彩色石印？", "writing-and-lettering", "电影海报"),
    T16: ("埃及旅游海报", "Egyptian Tourism Posters", D1,
         "埃及国家铁路海报如何以尼罗河、金字塔与东方主义想象吸引游客？", "writing-and-lettering", "旅游业推广"),
    T17: ("伊拉克早期现代化", "Iraq's Early Modernization under Midhat Pasha", D4,
         "米德哈特·帕沙如何通过城市规划、教育与现代设施推进伊拉克现代化？", "defining-design", "·伊拉克"),
    T18: ("伊拉克手工业与石油", "Iraqi Crafts, Shipbuilding and Oil", D2,
         "伊拉克传统作坊、造船业与石油发现如何塑造其经济与工业前景？", "casting-and-craftsmen", "·伊拉克"),
    T19: ("外约旦工艺美术学校", "Transjordan Crafts School", D2,
         "安曼工艺美术学校如何以木工、皮革、编织与装饰课程促进本土工艺？", "casting-and-craftsmen", "·外约旦"),
    T20: ("贝扎雷工艺美术学校起源", "Origins of the Bezalel School", D4,
         "犹太复国主义运动与斯科特兹如何创立贝扎雷学校并塑造犹太工艺理想？", "defining-design", "贝扎雷工艺美术学校的起源"),
    T21: ("贝扎雷犹太风格手工艺", "Bezalel Jewish-Style Crafts", D2,
         "贝扎雷工作坊如何以犹太符号图像系统生产纪念品与仪式用品？", "casting-and-craftsmen", "贝扎雷工艺美术学校的起源"),
    T22: ("英国托管与贝尔福宣言", "British Mandate and the Balfour Declaration", D4,
         "英国托管与贝尔福宣言如何使巴勒斯坦的族群、语言与工业发展复杂化？", "defining-design", "英国控制下的巴勒斯坦"),
    T23: ("阿什比与耶路撒冷工艺复兴", "Ashbee and the Jerusalem Crafts Revival", D2,
         "阿什比如何以纺织厂、玻璃与政府大厦装修推动阿拉伯手工艺复兴？", "casting-and-craftsmen", "英国的管理和阿拉伯的手工艺"),
    T24: ("阿拉伯工匠与巴德朗", "Arab Craftsmen and Jamal Badran", D2,
         "巴德朗与伊斯兰孤儿院如何以现代工艺教育延续阿拉伯手工艺传统？", "casting-and-craftsmen", "英国的管理和阿拉伯的手工艺"),
    T25: ("巴勒斯坦工业化", "Industrialization in Palestine", D3,
         "圣殿骑士、犹太移民与斯泰因公司如何推动巴勒斯坦从农业走向工业？", "engineering-systems", "奥斯曼时期至20世纪30年代期间的工业"),
    T26: ("巴勒斯坦阿拉伯印刷文化", "Palestinian Arabic Print Culture", D1,
         "阿拉伯报纸、政治告示与路标如何在巴勒斯坦构建公共阅读与视觉秩序？", "writing-and-lettering", "阿拉伯的印刷文化"),
    T27: ("犹太复国主义图形与圣经风格", "Zionist Graphics and the Biblical Style", D1,
         "利林与罗宾如何以圣经人物和阿拉伯式花纹开创犹太复国主义视觉风格？", "writing-and-lettering", "犹太复国主义图形"),
    T28: ("黎凡特展会与犹太展览", "Levant Fairs and Zionist Exhibitions", D3,
         "黎凡特展会与纽约世博巴勒斯坦馆如何以现代展馆与标志推广犹太工业成就？", "artefact-form", "犹太复国主义图形"),
    T29: ("特拉维夫商业图形设计", "Tel Aviv Commercial Graphic Design", D1,
         "埃沙、克劳兹与沙米尔兄弟等移民设计师如何塑造特拉维夫现代商业视觉？", "writing-and-lettering", "特拉维夫的商业图形设计"),
    T30: ("特拉维夫电影海报", "Tel Aviv Film Posters", D1,
         "特拉维夫电影院海报如何以彩色图像与新浪潮视觉推广电影？", "writing-and-lettering", "特拉维夫市的电影海报"),
    T31: ("希伯来字体现代化", "Modernization of Hebrew Typography", D1,
         "Frank-Rühl、哈伊姆与无衬线字体如何推动希伯来印刷术走向现代？", "writing-and-lettering", "希伯来印刷术"),
    T32: ("叙利亚黎巴嫩托管与工业", "Syria-Lebanon Mandate and Industry", D3,
         "法国托管下的基础设施、贸易学校与工厂如何塑造叙利亚黎巴嫩的工业？", "engineering-systems", "原始工业化和基础设施"),
    T33: ("黎巴嫩印刷出版", "Lebanese Printing and Publishing", D1,
         "宗教出版社与铸字厂如何使黎巴嫩成为阿拉伯印刷与新闻业中心？", "writing-and-lettering", "印刷、出版和广告"),
    T34: ("叙利亚黎巴嫩杂志", "Syrian and Lebanese Magazines", D1,
         "讽刺周刊、女性杂志与政治漫画如何反映托管期的社会与出版生态？", "writing-and-lettering", "印刷、出版和广告"),
    T35: ("叙利亚黎巴嫩旅游海报", "Syria-Lebanon Tourism Posters", D1,
         "法国铁路 PLM 海报如何以考古遗迹与东方主义风景吸引游客？", "writing-and-lettering", "印刷、出版和广告"),
    T36: ("阿拉伯半岛与也门造船工艺", "Arabian Peninsula and Yemeni Shipbuilding", D2,
         "也门单桅三角帆船与犹太金匠如何体现阿拉伯半岛的传统工艺？", "casting-and-craftsmen", "阿拉伯半岛和也门"),
    T37: ("波斯卡加王朝早期工业化", "Qajar Persia's Early Industrialization", D3,
         "卡加王朝如何以新式大学、工艺学校与外国资本开启波斯近代化？", "engineering-systems", "早期的工业化尝试"),
    T38: ("伊朗礼萨国王工业化", "Reza Shah's Industrialization of Iran", D3,
         "礼萨国王如何以国家银行、铁路、航空与军工厂推动伊朗自给自足？", "engineering-systems", "礼萨·帕列维（Reza Shah Pahlavi）政权"),
    T39: ("伊朗印刷出版与杂志", "Iranian Printing, Publishing and Magazines", D1,
         "波斯纸币、官方公报与宣传杂志如何呈现伊朗的现代化与国家形象？", "writing-and-lettering", "卡加王朝（Qajar）"),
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

for _chunk in ("gen_ch32_cards_1.py", "gen_ch32_cards_2.py", "gen_ch32_cards_3.py",
               "gen_ch32_cards_4.py", "gen_ch32_cards_5.py", "gen_ch32_cards_6.py",
               "gen_ch32_cards_7.py", "gen_ch32_cards_8.py", "gen_ch32_cards_9.py",
               "gen_ch32_cards_10.py", "gen_ch32_cards_11.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch32_relations.py").read_text(encoding="utf-8"),
             "gen_ch32_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch32_tail.py").read_text(encoding="utf-8"),
             "gen_ch32_tail.py", "exec"), globals())
