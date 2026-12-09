# -*- coding: utf-8 -*-
"""第二十九章建卡、证据、判读、关系、话题。引文逐字取自 ch29 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch29-latin-america-cuba-mexico-brazil-1900-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch29-latin-america-cuba-mexico-brazil-1900-1939.md"
CHAPTER = "ch29-latin-america-cuba-mexico-brazil-1900-1939"
DATE = "2026-12-09"

# 一、拉美总体与简介
T0 = "latam-export-economy"
T1 = "latam-industrialization-import-substitution"
T2 = "latam-us-good-neighbor-policy"
T3 = "latam-us-products-marketing-types"
T4 = "latam-art-deco-product-design"
T5 = "latam-moma-1940-design-competition"
T6 = "latam-commercial-artists-publishing"
T7 = "latam-foreign-modernism-national-identity"
# 二、古巴
T8 = "cuba-platt-amendment-politics"
T9 = "cuba-us-consumer-market"
T10 = "cuba-tourism-tropical-image"
T11 = "cuba-art-deco-craft-schools"
T12 = "cuba-art-deco-architecture-metalwork"
T13 = "clara-porset-interior-design"
T14 = "cuba-advertising-magazines"
T15 = "cuba-cinema-posters-silkscreen"
# 三、墨西哥政治与设计
T16 = "mexico-porfiriato-revolution"
T17 = "mexico-vasconcelos-education-muralism"
T18 = "mexico-cardenas-reforms"
T19 = "mexico-deco-nationalism-craft"
T20 = "mexico-agricultural-equipment-automobiles"
T21 = "mexico-tnca-aircraft-industry"
# 四、墨西哥平面设计
T22 = "mexico-porfirian-illustrated-press"
T23 = "mexico-postrevolution-magazines-caricature"
T24 = "mexico-advertising-calendar-art"
T25 = "mexico-film-posters-golden-age"
T26 = "mexico-book-design-estridentismo"
T27 = "mexico-sep-government-graphic-design"
T28 = "mexico-leftist-political-graphics-tgp"
# 五、巴西
T29 = "brazil-republic-vargas-industrialization"
T30 = "brazil-art-deco-native-ceramics"
T31 = "brazil-modern-furniture-interiors"
T32 = "brazil-industrial-products-transport"
T33 = "brazil-1930s-exhibitions-state-image"
T34 = "brazil-modern-art-week-avant-garde-typography"
T35 = "brazil-printing-publishing-magazines-advertising"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("拉美出口经济", "Latin American Export Economy", D4,
         "一战前拉美统治阶级为何倾向出口农矿资源而非发展工业经济？", "defining-design", "简介"),
    T1: ("进口替代与零散工业化", "Import Substitution and Patchy Industrialization", D4,
         "一战切断欧洲供应后拉美进口替代与零散工业化如何展开？", "defining-design", "简介"),
    T2: ("睦邻政策与泛美联盟", "Good Neighbor Policy and Pan American Union", D4,
         "泛美联盟与罗斯福睦邻政策如何重构美国与拉美的经济文化关系？", "defining-design", "简介"),
    T3: ("美国产品在拉美的营销六型", "Six Types of US Product Marketing in Latin America", D3,
         "费尔普斯归纳的美国公司在拉美制造营销六种类型反映了怎样的产业分工？", "engineering-systems", "简介"),
    T4: ("拉美装饰艺术产品设计", "Art Deco Product Design in Latin America", D3,
         "为何二战前拉美产品设计以装饰艺术为主、工业设计职业几近缺席？", "artefact-form", "简介"),
    T5: ("1940年MOMA拉美工业设计竞赛", "1940 MoMA Latin American Industrial Design Competition", D4,
         "纽约现代艺术博物馆的拉美工业设计竞赛如何甄别移民设计师的获奖家具？", "defining-design", "简介"),
    T6: ("拉美商业艺术家与出版繁荣", "Commercial Artists and Publishing Boom in Latin America", D1,
         "中产阶级增长与识字率提高如何催生拉美报纸期刊书籍与商业视觉文化？", "writing-and-lettering", "简介"),
    T7: ("外来现代潮流与民族身份", "Foreign Modernism and National Identity in Latin America", D4,
         "拉美艺术家如何将欧洲现代潮流过滤改造为本土国家身份表达？", "defining-design", "简介"),
    T8: ("普拉特修正案与古巴政治", "Platt Amendment and Cuban Politics", D4,
         "普拉特修正案与马查多、巴蒂斯塔政权如何塑造古巴的政治动荡？", "defining-design", "古巴"),
    T9: ("古巴美国消费市场", "Cuban Market for US Goods", D3,
         "美国商品如何在古巴市场趋于饱和并渗透家电、汽车与百货业？", "engineering-systems", "古巴"),
    T10: ("古巴旅游与热带天堂形象", "Cuban Tourism and the Tropical Paradise Image", D1,
         "古巴旅游包装的热带天堂形象如何成为广告、电影与纪念品的基调？", "writing-and-lettering", "古巴"),
    T11: ("古巴职业学校与装饰艺术教育", "Cuban Trade Schools and Art Deco Education", D4,
         "阿瓜多的艺术及贸易预科学校如何开启古巴与拉美的职业教育？", "defining-design", "装饰艺术"),
    T12: ("古巴装饰艺术建筑与金属工艺", "Cuban Art Deco Architecture and Metalwork", D3,
         "百加得大厦与洛佩兹塞拉诺大厦如何集成装饰石雕、铁艺与金属板？", "artefact-form", "装饰艺术"),
    T13: ("克拉拉·波塞特与室内设计", "Clara Porset and Interior Design", D4,
         "波塞特如何用室内设计新概念替代室内装饰并推动女性设计教育？", "defining-design", "装饰艺术"),
    T14: ("古巴广告与画报杂志", "Cuban Advertising and Illustrated Magazines", D1,
         "《波希米亚》《社交》《海报》三本杂志如何构成古巴商业视觉文化核心？", "writing-and-lettering", "广告和杂志"),
    T15: ("古巴电影海报与丝网印刷", "Cuban Film Posters and Silkscreen", D1,
         "里瓦达拉的低成本丝网印刷如何开创古巴电影海报设计先例？", "writing-and-lettering", "电影海报"),
    T16: ("波费里奥时代与墨西哥革命", "Porfiriato and the Mexican Revolution", D4,
         "迪亚斯的现代化与独裁如何引发1910年墨西哥革命与社会改革？", "defining-design", "墨西哥"),
    T17: ("瓦斯康塞洛斯教育与墨西哥壁画运动", "Vasconcelos Education and Mexican Muralism", D4,
         "瓦斯康塞洛斯的大众教育工程与壁画运动如何建构民族身份？", "defining-design", "墨西哥"),
    T18: ("卡德纳斯改革", "Cardenas Reforms", D4,
         "卡德纳斯村社土地改革、石油国有化与对斯大林模式的差异如何体现？", "defining-design", "墨西哥"),
    T19: ("墨西哥装饰艺术与民族主义工艺", "Mexican Art Deco and Nationalist Craft", D2,
         "墨西哥设计师如何将玛雅阿兹特克母题与装饰艺术及民族主义结合？", "casting-and-craftsmen", "制造、装饰艺术与设计"),
    T20: ("墨西哥农业设备与汽车装配", "Mexican Agricultural Equipment and Automobile Assembly", D3,
         "墨西哥传统犁具、农机制造与美国汽车公司装配厂反映怎样的工业水平？", "engineering-systems", "农业设备"),
    T21: ("墨西哥国家航空工业TNCA", "Mexican National Aviation Workshops TNCA", D3,
         "TNCA如何从维修店发展为自主设计阿纳瓦克螺旋桨与系列飞机的工厂？", "engineering-systems", "汽车与飞机"),
    T22: ("波费里奥时期画报出版", "Porfirian Illustrated Press", D1,
         "《世界画报》《现代评论》等刊物如何表现迪亚斯时代的现代性？", "writing-and-lettering", "杂志、期刊和报纸"),
    T23: ("革命后杂志与幽默漫画", "Postrevolution Magazines and Comic Caricature", D1,
         "革命后新一代周刊与连环画如何为墨西哥漫画家提供发展空间？", "writing-and-lettering", "杂志、期刊和报纸"),
    T24: ("墨西哥广告与日历艺术", "Mexican Advertising and Calendar Art", D1,
         "墨西哥广告与克罗姆日历如何把民族主义意象注入商业图像？", "writing-and-lettering", "广告"),
    T25: ("墨西哥电影海报黄金时代", "Mexican Film Posters and the Golden Age", D1,
         "有声电影兴起与瓦加斯广告如何推动墨西哥电影海报繁荣？", "writing-and-lettering", "电影海报"),
    T26: ("墨西哥书籍设计与先锋排版", "Mexican Book Design and Avant-garde Typography", D1,
         "迪亚斯·德·莱昂、Estridentistas与编辑文化如何革新墨西哥书籍设计？", "writing-and-lettering", "书籍出版"),
    T27: ("墨西哥公共教育部平面设计", "Mexican SEP Government Graphic Design", D1,
         "瓦斯康塞洛斯任内的公共教育部如何提升政府出版物与海报设计水平？", "writing-and-lettering", "为政府进行的平面设计"),
    T28: ("墨西哥左派政治图形与TGP", "Mexican Leftist Political Graphics and TGP", D1,
         "《开山刀》《前线对前线》与大众图形工作室如何形成政治木刻传统？", "writing-and-lettering", "左派政治图形"),
    T29: ("巴西共和国与瓦加斯工业化", "Brazilian Republic and Vargas Industrialization", D4,
         "1889年共和政变与1930年瓦加斯上台如何加速巴西工业化与国家体制？", "defining-design", "巴西"),
    T30: ("巴西装饰艺术与本土陶瓷", "Brazilian Art Deco and Native Ceramics", D2,
         "罗布拉加、帕斯塔纳与科里亚·迪亚士如何以马拉加拉母题做本土陶瓷？", "casting-and-craftsmen", "装饰艺术与家具"),
    T31: ("巴西现代家具与室内设计", "Brazilian Modern Furniture and Interiors", D3,
         "格拉茨、沃彻维奇克、塞加尔等如何把现代主义引入巴西家具室内？", "artefact-form", "装饰艺术与家具"),
    T32: ("巴西工业产品与交通", "Brazilian Industrial Products and Transport", D3,
         "飞利浦胶木收音机、格拉西巴士与莫吉亚铁路如何体现巴西工业设计？", "engineering-systems", "工业产品"),
    T33: ("巴西1930年代展览与国家形象", "Brazilian 1930s Exhibitions and State Image", D3,
         "新国家展览与纽约世博巴西馆如何用现代主义塑造国家形象？", "artefact-form", "20 世纪 30 年代的各类展览"),
    T34: ("巴西现代艺术周与先锋排版", "Brazilian Modern Art Week and Avant-garde Typography", D1,
         "1922现代艺术周与《号角》等刊物如何引入先锋视觉语言？", "writing-and-lettering", "现代艺术周（Semana de Arte Moderna）的影响"),
    T35: ("巴西印刷出版与广告", "Brazilian Printing Publishing and Advertising", D1,
         "巴西印刷商、书籍设计、画报杂志与广告公司如何构成商业视觉体系？", "writing-and-lettering", "印刷商和排版商"),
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

for _chunk in ("gen_ch29_cards_1.py", "gen_ch29_cards_2.py", "gen_ch29_cards_3.py",
               "gen_ch29_cards_4.py", "gen_ch29_cards_5.py", "gen_ch29_cards_6.py",
               "gen_ch29_cards_7.py", "gen_ch29_cards_8.py", "gen_ch29_cards_9.py",
               "gen_ch29_cards_10.py", "gen_ch29_cards_11.py", "gen_ch29_cards_12.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch29_relations.py").read_text(encoding="utf-8"),
             "gen_ch29_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch29_tail.py").read_text(encoding="utf-8"),
             "gen_ch29_tail.py", "exec"), globals())
