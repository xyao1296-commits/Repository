# -*- coding: utf-8 -*-
"""第二十四章建卡、证据、判读、关系、话题。引文逐字取自 ch24 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch24-western-southern-europe-1900-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch24-western-southern-europe-1900-1939.md"
CHAPTER = "ch24-western-southern-europe-1900-1939"
DATE = "2026-12-09"

# 荷兰
T0 = "dutch-craft-industry-organisations"
T1 = "amsterdam-school-and-wendingen"
T2 = "hague-school-and-pander"
T3 = "de-stijl-and-rietveld"
T4 = "dutch-functionalism"
T5 = "dutch-home-and-appliances"
T6 = "philips-and-fokker"
T7 = "dutch-graphic-design-advertising"
T8 = "dutch-type-and-book-design"
T9 = "new-typography-and-ptt"
T10 = "other-dutch-modernists"
# 比利时
T11 = "van-de-velde-and-belgian-institutions"
T12 = "seven-arts-movement"
T13 = "belgium-1930s-design-exhibitions"
T14 = "belgian-graphic-design-posters"
# 瑞士
T15 = "swiss-applied-art-reform"
T16 = "swiss-modern-home-landi-chair"
T17 = "swiss-precision-products-industry"
T18 = "swiss-commercial-posters"
T19 = "swiss-avant-garde-new-typography"
T20 = "swiss-constructivist-advertising-education"
# 西班牙
T21 = "spain-industrialisation-catalonia"
T22 = "spain-1929-exhibition-modern-architecture"
T23 = "spanish-industrial-products"
T24 = "spanish-commercial-art-posters"
T25 = "spanish-civil-war-posters"
# 希腊
T26 = "greece-politics-industrialisation"
T27 = "greek-advertising-commercial-art"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("荷兰工艺与工业组织", "Dutch Craft and Industry Organisations", D4,
         "VANK、BKI 与荷兰工业博览会如何推动艺术与工业结合？", "defining-design", "荷兰"),
    T1: ("阿姆斯特丹学派与《曲折》", "Amsterdam School and Wendingen", D3,
         "德克勒克、克雷莫与韦德维尔德如何以手工艺与装饰对抗理性主义？", "artefact-form", "阿姆斯特丹学派"),
    T2: ("海牙学派与潘德尔", "Hague School and Pander", D3,
         "沃达与潘德尔如何把赖特式简洁家具引入荷兰并转向装饰艺术？", "artefact-form", "海牙学派"),
    T3: ("风格派与里特维德", "De Stijl and Rietveld", D3,
         "风格派的原色几何如何经里特维德落到红蓝椅与施罗德住宅？", "artefact-form", "风格派"),
    T4: ("荷兰功能主义", "Dutch Functionalism", D3,
         "吉斯本、马特·斯坦与“基建”如何以标准化和钢管家具推动功能主义？", "artefact-form", "荷兰功能主义"),
    T5: ("荷兰家居与电器", "Dutch Home and Appliances", D3,
         "莱尔丹玻璃、梅茨家具与 Bruynzeel 厨房如何把功能主义带入日用器物？", "engineering-systems", "荷兰功能主义"),
    T6: ("飞利浦与福克公司", "Philips and Fokker", D3,
         "飞利浦与福克如何以收音机、剃须刀与飞机塑造荷兰工业设计？", "engineering-systems", "飞利浦公司和福克公司"),
    T7: ("荷兰平面设计与广告", "Dutch Graphic Design and Advertising", D1,
         "琼戈特与范内尔如何把艺术与工业结合的方法带入商业平面设计？", "writing-and-lettering", "平面设计"),
    T8: ("荷兰字体与书籍设计", "Dutch Type and Book Design", D1,
         "德·鲁斯与凡·科里本如何塑造荷兰现代字体与书籍设计？", "writing-and-lettering", "字体和书籍设计"),
    T9: ("新版面与荷兰邮局", "New Typography and the Dutch PTT", D1,
         "兹瓦特、舒特马与凡·罗延如何用摄影与新版面更新荷兰邮政形象？", "writing-and-lettering", "荷兰邮局（PTT）"),
    T10: ("其他荷兰现代主义者", "Other Dutch Modernists", D1,
         "沃克曼、桑德伯格与埃尔夫如何以折中方法超越教条式功能主义？", "writing-and-lettering", "其他荷兰现代主义者"),
    T11: ("凡·德·威尔德与比利时设计机构", "Van de Velde and Belgian Institutions", D4,
         "凡·德·威尔德回国后如何借 ISAD 重塑比利时设计教育？", "defining-design", "比利时"),
    T12: ("“7艺术”运动", "The Seven Arts Movement", D4,
         "“7艺术”如何倡导标准化、工业材料与整体环境设计？", "defining-design", "7 艺术"),
    T13: ("比利时30年代设计与展览", "Belgian Design and Exhibitions in the 1930s", D3,
         "1935 布鲁塞尔世博会与 1937 巴黎展如何折射比利时的传统与现代之争？", "artefact-form", "20 世纪 30 年代的设计与展览"),
    T14: ("比利时平面设计与海报", "Belgian Graphic Design and Posters", D1,
         "马福特、德·洛克与马格利特如何以现代风格与超现实主义做海报？", "writing-and-lettering", "平面设计"),
    T15: ("瑞士应用艺术改革", "Swiss Applied Art Reform", D4,
         "森佩尔、拉绍德封与 L'Oeuvre 如何奠定瑞士应用艺术改革基础？", "defining-design", "瑞士"),
    T16: ("瑞士现代家居与兰迪椅", "Swiss Modern Home and the Landi Chair", D3,
         "吉迪翁的 wohnbedarf 与汉斯·科雷的兰迪椅如何推动瑞士现代家具？", "artefact-form", "瑞士"),
    T17: ("瑞士精密产品与工业", "Swiss Precision Products and Industry", D3,
         "指南针相机、Autophon 与红箭火车如何体现瑞士精密与流线型设计？", "engineering-systems", "瑞士"),
    T18: ("瑞士商业海报与平面设计", "Swiss Commercial Posters", D1,
         "鲍姆贝格尔、施特克林与 PKZ 海报如何形成瑞士 sachplakat 风格？", "writing-and-lettering", "从商业艺术到平面设计"),
    T19: ("瑞士先锋派与新版面", "Swiss Avant-Garde and New Typography", D1,
         "苏黎世达达、ABC 杂志与利西茨基如何把构成主义带入瑞士平面设计？", "writing-and-lettering", "欧洲先锋派和“新版面”运动"),
    T20: ("瑞士构成主义广告与设计教育", "Swiss Constructivist Advertising and Education", D1,
         "达兰公司、斯坦科夫斯基、洛斯、比尔与奇肖尔德如何建立瑞士构成主义广告？", "writing-and-lettering", "其他平面设计取向"),
    T21: ("西班牙工业化与加泰罗尼亚", "Spanish Industrialisation and Catalonia", D4,
         "FAD 与加泰罗尼亚工业复兴如何促成西班牙参加 1925 巴黎装饰艺术展？", "defining-design", "西班牙"),
    T22: ("1929 展与西班牙现代建筑", "The 1929 Exhibition and Spanish Modern Architecture", D3,
         "1929 巴塞罗那展、德国馆与 GATCPAC 如何引入现代建筑与家具？", "artefact-form", "传统主义和现代主义"),
    T23: ("西班牙工业产品", "Spanish Industrial Products", D3,
         "Rolaco-MAC、Solac 与希斯巴诺-苏莎如何形成西班牙现代产品？", "engineering-systems", "传统主义和现代主义"),
    T24: ("西班牙商业艺术与海报", "Spanish Commercial Art and Posters", D1,
         "里巴斯、莫雷尔与克拉夫如何把法国装饰风格带入西班牙海报？", "writing-and-lettering", "商业艺术、排版和编辑设计"),
    T25: ("西班牙内战海报", "Spanish Civil War Posters", D1,
         "共和党海报、雷诺与格尔尼卡如何成为政治视觉宣传的核心？", "writing-and-lettering", "西班牙内战"),
    T26: ("希腊政治与工业化", "Greek Politics and Industrialisation", D4,
         "韦尼泽洛斯、梅塔克萨斯与士麦那难民如何推动希腊工业化与设计教育？", "defining-design", "希腊"),
    T27: ("希腊广告与商业艺术", "Greek Advertising and Commercial Art", D1,
         "卡赞扎基斯工作室、GEO 与旅游海报如何建立希腊广告业？", "writing-and-lettering", "广告和商业艺术"),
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

for _chunk in ("gen_ch24_cards_1.py", "gen_ch24_cards_2.py", "gen_ch24_cards_3.py",
               "gen_ch24_cards_4.py", "gen_ch24_cards_5.py", "gen_ch24_cards_6.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch24_tail.py").read_text(encoding="utf-8"),
             "gen_ch24_tail.py", "exec"), globals())
