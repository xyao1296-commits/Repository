# -*- coding: utf-8 -*-
"""第三十章建卡、证据、判读、关系、话题。引文逐字取自 ch30 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch30-chile-argentina-colombia-venezuela-uruguay-1900-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch30-chile-argentina-colombia-venezuela-uruguay-1900-1939.md"
CHAPTER = "ch30-chile-argentina-colombia-venezuela-uruguay-1900-1939"
DATE = "2026-12-09"

# 一、智利政治与经济
T0 = "chile-parliamentary-democracy-popular-front"
T1 = "chile-ibanez-authoritarianism-national-socialism"
T2 = "chile-corporfo-state-capitalism"
T3 = "chile-export-economy-import-substitution"
# 二、智利工业与教育
T4 = "chile-private-enterprise-industrial-association"
T5 = "chile-us-corporations-local-assembly"
T6 = "chile-state-industry-support-exhibitions"
T7 = "chile-art-industry-education-schools"
T8 = "chile-applied-arts-native-identity"
# 三、智利平面与海报
T9 = "chile-printing-typography-labor-unions"
T10 = "chile-illustrated-press-magazines"
T11 = "chile-zigzag-publishing-empire"
T12 = "chile-advertising-trademarks"
T13 = "chile-poster-golden-age"
T14 = "chile-leftist-graphics"
# 四、阿根廷工业与家具
T15 = "argentina-middle-class-british-investment"
T16 = "argentina-import-substitution-industry"
T17 = "argentina-colectivo-urban-transit"
T18 = "argentina-modern-furniture-bauhaus"
T19 = "argentina-bkf-chair-austral-group"
T20 = "argentina-worker-housing-coop"
T21 = "argentina-1939-worlds-fair-pavilion"
# 五、阿根廷平面与出版
T22 = "argentina-illustrated-press-caras-y-caretas"
T23 = "argentina-sirio-commercial-art"
T24 = "argentina-advertising-mauzan"
T25 = "argentina-book-design-immigrant-designers"
# 六、哥伦比亚
T26 = "colombia-coffee-economy-industrialization"
T27 = "colombia-panama-hat-craft"
T28 = "colombia-centenary-industrial-exhibition"
T29 = "colombia-graphic-design-advertising"
T30 = "colombia-posters-trujillo-magnenat"
# 七、委内瑞拉
T31 = "venezuela-caudillos-oil-economy"
T32 = "venezuela-art-schools-reform"
T33 = "venezuela-illustrated-press-magazines"
T34 = "venezuela-rivero-oramas-graphic-design"
T35 = "venezuela-advertising-agencies"
# 八、乌拉圭
T36 = "uruguay-battle-ordonez-reforms"
T37 = "uruguay-circulo-bellas-artes"
T38 = "uruguay-regionalism-figari"
T39 = "uruguay-industrial-schools-university-work"
T40 = "uruguay-graphic-design-magazines"
T41 = "uruguay-torres-garcia-constructivism"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("智利议会民主与人民阵线", "Chilean Parliamentary Democracy and the Popular Front", D4,
         "智利工人政党与人民阵线如何在议会民主框架内推动社会福利与工业化？", "defining-design", "·智利"),
    T1: ("伊瓦涅斯独裁与本土法西斯", "Ibanez Authoritarianism and Native Fascism", D4,
         "伊瓦涅斯的独裁统治与1930年代智利本土法西斯运动如何体现政治张力？", "defining-design", "·智利"),
    T2: ("智利经济发展局与国家资本主义", "CORFO and State Capitalism in Chile", D3,
         "CORFO 如何通过贷款和国家公司推动智利进口替代与重工业发展？", "engineering-systems", "·智利"),
    T3: ("智利出口经济与进口替代", "Chilean Export Economy and Import Substitution", D4,
         "硝酸盐出口依赖的终结如何促使智利转向进口替代工业化？", "defining-design", "·智利"),
    T4: ("智利私营企业与工业促进协会", "Chilean Private Enterprise and SFF", D3,
         "工业促进协会与早期制造企业如何奠定智利工业基础？", "engineering-systems", "私营企业的出现"),
    T5: ("美国公司在智利与本地装配", "US Corporations and Local Assembly in Chile", D3,
         "福特、通用等美国公司如何在智利设厂装配并塑造本地消费市场？", "engineering-systems", "私营企业的出现"),
    T6: ("智利政府工业支持与博览展馆", "State Support for Industry and Exhibition Pavilions in Chile", D3,
         "政府如何通过博览会与展馆塑造智利矿业与本土遗产的国家形象？", "artefact-form", "政府对工业的支持"),
    T7: ("智利工业与应用艺术教育", "Industrial and Applied Arts Education in Chile", D4,
         "艺术贸易学院到应用艺术学院的演变如何回应工业与民族身份的双重需求？", "defining-design", "行业和应用艺术教育"),
    T8: ("智利应用艺术与本土身份", "Applied Arts and National Identity in Chile", D2,
         "伊斯米特与古铁雷斯如何把马普切土著母题引入应用艺术教育？", "casting-and-craftsmen", "行业和应用艺术教育"),
    T9: ("智利印刷排版与工人组织", "Printing, Typography and Labor Unions in Chile", D1,
         "印刷厂、字体与排字工人组织如何构成智利图形文化的技术基础？", "writing-and-lettering", "印刷和排版"),
    T10: ("智利画报与首批商业艺术家", "Chilean Illustrated Press and First Commercial Artists", D1,
         "弗雷与罗哈斯等首批商业艺术家如何塑造智利插图杂志与封面？", "writing-and-lettering", "期刊和书籍"),
    T11: ("蜿蜒出版社与出版帝国", "Editorial Zig-Zag and the Publishing Empire", D1,
         "爱德华兹的蜿蜒出版社如何汇聚画家、漫画家构建现代出版视觉？", "writing-and-lettering", "期刊和书籍"),
    T12: ("智利广告与商标文化", "Advertising and Trademark Culture in Chile", D1,
         "广告公司、商标与外国广告如何共同塑造智利的商业视觉文化？", "writing-and-lettering", "广告、标识、海报"),
    T13: ("智利海报黄金时代", "The Golden Age of the Chilean Poster", D1,
         "卡韦松、莫里与移民设计师如何把智利海报推向现代主义高峰？", "writing-and-lettering", "广告、标识、海报"),
    T14: ("智利左翼政治图形", "Leftist Political Graphics in Chile", D1,
         "马科斯与莫里等设计师如何用海报与刊物服务社会主义与共产党？", "writing-and-lettering", "左翼图形"),
    T15: ("阿根廷中产与英国资本", "Argentine Middle Class and British Capital", D4,
         "英国资本与中产阶级消费如何塑造阿根廷20世纪初的经济与社会？", "defining-design", "· 阿根廷"),
    T16: ("阿根廷进口替代工业", "Import Substitution Industry in Argentina", D3,
         "通用汽车等企业在阿根廷的本地装配如何推动进口替代？", "engineering-systems", "· 阿根廷"),
    T17: ("集体巴士与城市交通", "The Colectivo and Urban Transit", D3,
         "考斯与莫里斯等建筑师如何用雪佛兰底盘设计集体巴士？", "engineering-systems", "· 阿根廷"),
    T18: ("阿根廷现代家具与建筑师", "Modern Furniture and Architects in Argentina", D3,
         "布斯蒂略、阿科斯塔与弗兰克如何把现代与新古典带入阿根廷家具？", "artefact-form", "· 阿根廷"),
    T19: ("BKF 蝴蝶椅与南方集团", "The BKF Butterfly Chair and Grupo Austral", D3,
         "南方集团如何设计出获国际认可的 BKF 椅并就地取材？", "artefact-form", "· 阿根廷"),
    T20: ("工人住房合作社", "Worker Housing Cooperative in Argentina", D3,
         "工人住房合作社如何用低成本住宅与家具实践社会改良？", "artefact-form", "· 阿根廷"),
    T21: ("阿根廷1939年世博展馆", "Argentine Pavilion at the 1939 World's Fair", D3,
         "1939年纽约世博阿根廷馆如何用展陈把国家定位为工业领导者？", "artefact-form", "· 阿根廷"),
    T22: ("阿根廷插图杂志与面孔面具", "Argentine Illustrated Press and Caras y Caretas", D1,
         "《面孔与面具》等刊物如何形成阿根廷政治文化新闻与漫画传统？", "writing-and-lettering", "插图杂志和报纸"),
    T23: ("西里奥与全能商业艺术家", "Sirio and the All-Round Commercial Artist", D1,
         "西里奥如何以黑白线条成为阿根廷第一位全能商业艺术家？", "writing-and-lettering", "插图杂志和报纸"),
    T24: ("阿根廷广告与马泽西", "Argentine Advertising and Achille Mauzan", D1,
         "马泽西如何以平版套色与手绘字体革新阿根廷广告视觉？", "writing-and-lettering", "广告"),
    T25: ("阿根廷书籍设计与移民设计师", "Argentine Book Design and Immigrant Designers", D1,
         "萨莫拉、罗西与塞亚内等移民如何提升阿根廷书籍设计质量？", "writing-and-lettering", "书籍设计"),
    T26: ("哥伦比亚咖啡经济与工业化", "Coffee Economy and Industrialization in Colombia", D4,
         "雷耶斯总统如何推动哥伦比亚从咖啡农业转向工业发展？", "defining-design", "工业化的初步努力"),
    T27: ("巴拿马帽子与手工艺", "Panama Hats and Craft Production in Colombia", D2,
         "巴拿马帽子产业如何体现哥伦比亚的女性手工艺与家庭作坊经济？", "casting-and-craftsmen", "工业化的初步努力"),
    T28: ("哥伦比亚百年工业展览", "Colombian Centenary Industrial Exhibition", D3,
         "1910年百年展的工业馆与机械馆如何展示哥伦比亚现代化形象？", "artefact-form", "1910 年独立百年"),
    T29: ("哥伦比亚平面设计与广告", "Graphic Design and Advertising in Colombia", D1,
         "伦多、墨西亚与波萨达如何开创哥伦比亚广告与插画艺术？", "writing-and-lettering", "平面设计"),
    T30: ("玻利瓦尔运动会海报", "Bolivarian Games Posters", D1,
         "特鲁希略如何以运动员形象与刚劲字体设计玻利瓦尔运动会海报？", "writing-and-lettering", "平面设计"),
    T31: ("委内瑞拉军阀与石油经济", "Caudillos and Oil Economy in Venezuela", D4,
         "卡斯特罗与戈麦斯的军阀统治与石油财富如何影响委内瑞拉工业？", "defining-design", "政治经济发展"),
    T32: ("委内瑞拉艺术学院改革", "Reform of Venezuelan Art Schools", D4,
         "孟山都主导的加拉加斯艺术学院重组如何引入应用艺术教育？", "defining-design", "政治经济发展"),
    T33: ("委内瑞拉画报与杂志", "Venezuelan Illustrated Press and Magazines", D1,
         "《插图跛子》《精英》等刊物如何支撑委内瑞拉的插画文化？", "writing-and-lettering", "杂志、报纸和书籍"),
    T34: ("里奥罗·奥拉马斯与平面设计", "Rivero Oramas and Venezuelan Graphic Design", D1,
         "里奥罗·奥拉马斯如何以抽象封面被视为委内瑞拉首位平面设计师？", "writing-and-lettering", "杂志、报纸和书籍"),
    T35: ("委内瑞拉广告公司", "Advertising Agencies in Venezuela", D1,
         "桑塔纳工作室与 ARS 广告如何把广告塑造成现代文化活动？", "writing-and-lettering", "广告"),
    T36: ("巴特列改革与乌拉圭工业", "Batlle Reforms and Uruguayan Industry", D4,
         "巴特列·奥多涅斯的改革如何推动乌拉圭工业艺术教育？", "defining-design", "·乌拉圭"),
    T37: ("乌拉圭美术圈与装饰艺术", "Uruguayan Circulo de Bellas Artes and Decorative Arts", D4,
         "美术圈如何兼顾纯艺术与工业艺术培训并孕育普兰西莫运动？", "defining-design", "548 美术圈"),
    T38: ("地域主义与菲加里", "Regionalism and Pedro Figari in Uruguay", D2,
         "菲加里如何把土著图案引入工艺教育以建构国家认同？", "casting-and-craftsmen", "地域主义及其反对意见"),
    T39: ("乌拉圭工业学校与工作大学", "Industrial Schools and Universidad del Trabajo", D4,
         "高等工业教育委员会与工作大学如何建立乌拉圭技术教育体系？", "defining-design", "工业学校"),
    T40: ("乌拉圭平面设计与杂志", "Uruguayan Graphic Design and Magazines", D1,
         "《乌拉圭世界》等杂志如何以摄影与现代设计呈现都市生活？", "writing-and-lettering", "杂志"),
    T41: ("托雷斯-加西亚与构成主义", "Torres-Garcia and Constructivism in Uruguay", D1,
         "托雷斯-加西亚如何把构成主义理论转化为书籍与杂志设计？", "writing-and-lettering", "书籍和文学刊物"),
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

for _chunk in ("gen_ch30_cards_1.py", "gen_ch30_cards_2.py", "gen_ch30_cards_3.py",
               "gen_ch30_cards_4.py", "gen_ch30_cards_5.py", "gen_ch30_cards_6.py",
               "gen_ch30_cards_7.py", "gen_ch30_cards_8.py", "gen_ch30_cards_9.py",
               "gen_ch30_cards_10.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch30_relations.py").read_text(encoding="utf-8"),
             "gen_ch30_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch30_tail.py").read_text(encoding="utf-8"),
             "gen_ch30_tail.py", "exec"), globals())
