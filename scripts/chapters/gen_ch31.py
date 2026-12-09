# -*- coding: utf-8 -*-
"""第三十一章建卡、证据、判读、关系、话题。引文逐字取自 ch31 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch31-commonwealth-canada-australia-new-zealand-1900-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch31-commonwealth-canada-australia-new-zealand-1900-1939.md"
CHAPTER = "ch31-commonwealth-canada-australia-new-zealand-1900-1939"
DATE = "2026-12-09"

# 一、英联邦与加拿大政治经济
T0 = "commonwealth-dominion-status-westminster"
T1 = "canada-laurier-nationalism-conscription"
T2 = "canada-us-economic-raw-materials"
T3 = "canada-wartime-production licensing"
# 二、加拿大现代家具
T4 = "canada-furniture-centre-ontario-quebec"
T5 = "canada-institutional-metal-furniture"
T6 = "canada-licensed-modern-furniture-rohde-wright"
T7 = "canada-metalsmiths-noxon"
T8 = "canada-department-stores-art-moderne"
T9 = "canada-radio-batteryless-rogers"
T10 = "canada-industrial-design-late-emergence"
T11 = "canada-industrial-arts-exhibition-1938"
# 三、魁北克工艺与家具学院
T12 = "quebec-craft-revival-small-production"
T13 = "gauvreau-ecole-du-meuble"
T14 = "ecole-du-meuble-curriculum-quebec"
T15 = "quebec-crafts-revival-school"
T16 = "quebec-handicraft-paysana-tremblay"
T17 = "quebec-craft-economic-strategy"
T18 = "bombardier-snowmobile-quebec-exception"
# 四、加拿大农具与交通
T19 = "canada-agricultural-machinery"
T20 = "canada-automobile-early-inventors"
T21 = "canada-transport-rail-air"
# 五、加拿大展示与平面
T22 = "canada-display-design-exhibitions"
T23 = "canada-graphic-design-poster"
T24 = "canada-commercial-art-book-design"
T25 = "canada-quebec-poster-cartier"
# 六、澳大利亚政治经济与政府推广
T26 = "australia-federation-nation-identity"
T27 = "australia-government-industry-promotion"
T28 = "australia-design-museums-schools"
# 七、澳大利亚运输与家居
T29 = "australia-transport-automotive"
T30 = "australia-home-design-womens-work"
T31 = "australia-arts-crafts-textiles"
# 八、澳大利亚平面设计
T32 = "australia-graphic-design-commercial-art"
T33 = "australia-trademarks-packaging"
T34 = "australia-tourism-imagery-walkabout"
T35 = "australia-magazines-books"
T36 = "australia-emergence-graphic-design"
T37 = "australia-exhibition-pavilions-1939"
# 九、新西兰
T38 = "new-zealand-arts-crafts-primary-industry"
T39 = "new-zealand-graphic-design-magazines"
T40 = "new-zealand-posters-advertising"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("英联邦自治领与威斯敏斯特法令", "Commonwealth Dominion Status and the Statute of Westminster", D4,
         "英联邦成立与威斯敏斯特法令如何确立加拿大、澳大利亚、新西兰的自治领地位？", "defining-design", "·简介"),
    T1: ("劳雷尔民族主义与征兵制危机", "Laurier Nationalism and the Conscription Crisis", D4,
         "劳雷尔的民族主义与一战义务兵役制如何激化加拿大英法裔分裂？", "defining-design", "· 加拿大"),
    T2: ("加拿大对美经济与原材料", "Canadian Economic Ties with the US and Raw Materials", D4,
         "加拿大如何从英国转向以美国为最大贸易伙伴并依赖原材料出口？", "defining-design", "· 加拿大"),
    T3: ("加拿大战时生产与专利授权", "Wartime Production and Patent Licensing in Canada", D3,
         "加拿大战时批量生产为何未形成纵向整合而倾向获得美国专利授权？", "engineering-systems", "· 加拿大"),
    T4: ("加拿大家具产业中心", "Canadian Furniture Industry Centres", D3,
         "安大略与魁北克如何成为加拿大家具产业中心并追随国外风格？", "artefact-form", "家具和国内商品"),
    T5: ("加拿大机构金属家具", "Canadian Institutional Metal Furniture", D3,
         "金属工艺公司等如何为学校医院制造钢板钢管家具？", "artefact-form", "家具和国内商品"),
    T6: ("加拿大授权现代家具", "Licensed Modern Furniture in Canada", D3,
         "加拿大厂商如何以密斯的悬臂椅与罗德、赖特的设计为基础生产现代家具？", "artefact-form", "家具和国内商品"),
    T7: ("金工公司与诺克森", "Metalsmiths and Kenneth Noxon", D3,
         "诺克森如何在金工有限公司创作风格多变的铸铁藤玻璃家具？", "artefact-form", "家具和国内商品"),
    T8: ("百货商店与法国现代风格", "Department Stores and Art Moderne in Canada", D1,
         "伊顿与辛普森等百货如何借橱窗、巴黎采购与法国设计师塑造大众品位？", "writing-and-lettering", "家具和国内商品"),
    T9: ("罗杰斯无电池收音机", "Rogers Batteryless Radio", D3,
         "泰德·罗杰斯如何发明家用电流收音机并取得加拿大市场极大份额？", "engineering-systems", "家具和国内商品"),
    T10: ("加拿大工业设计滞后", "Late Emergence of Industrial Design in Canada", D4,
         "加拿大制造商为何极少雇用工业设计师而依赖内部员工与仿制？", "defining-design", "家具和国内商品"),
    T11: ("1938年加拿大工业艺术展", "Canadian Industrial Arts Exhibition 1938", D3,
         "1938年工业艺术展如何试图推广工业设计与提升公众对设计质量的需求？", "artefact-form", "家具和国内商品"),
    T12: ("魁北克工艺复兴与小生产", "Quebec Craft Revival and Small-Scale Production", D2,
         "魁北克为何倡导手工业与小规模生产而反对批量生产与美国模式？", "casting-and-craftsmen", "魁北克：家具、装饰艺术和工艺"),
    T13: ("高夫雷与家具学院", "Gauvreau and the École du Meuble", D4,
         "高夫雷如何把法国装饰艺术精神引入魁北克并创办家具学院？", "defining-design", "让·马利·高夫雷和家具学院"),
    T14: ("家具学院课程与魁北克", "École du Meuble Curriculum and Quebec", D2,
         "家具学院如何以布勒学校为模板设置室内装潢与应用艺术课程？", "casting-and-craftsmen", "让·马利·高夫雷和家具学院"),
    T15: ("魁北克家居艺术学院", "École Provinciale des Arts Domestiques", D2,
         "1930年魁北克家居艺术学院如何培训妇女以标准化方式生产工艺品？", "casting-and-craftsmen", "魁北克工艺品复兴"),
    T16: ("《风景》杂志与钩针挂毯", "Paysana Magazine and Hooked Rugs", D1,
         "德特-迪斯与特伦布莱如何倡导农村妇女手工艺与钩针挂毯工作室？", "writing-and-lettering", "魁北克工艺品复兴"),
    T17: ("高夫雷工艺经济战略", "Gauvreau's Craft Economic Strategy", D4,
         "高夫雷为何倡导小型工艺企业与区域专业化作为魁北克经济战略？", "defining-design", "魁北克工艺品复兴"),
    T18: ("庞巴迪雪地车", "Bombardier Snowmobile", D3,
         "约瑟夫-阿曼德·庞巴迪的雪地车如何成为魁北克工业化的稀有特例？", "engineering-systems", "魁北克工艺品复兴"),
    T19: ("加拿大农具设备", "Canadian Agricultural Equipment", D3,
         "加拿大农具设备制造如何体现本土企业与美国专利授权的关系？", "engineering-systems", "农具设备"),
    T20: ("加拿大早期汽车发明家", "Canadian Early Automobile Inventors", D3,
         "蒙哥马利与福斯等独立发明家如何打造加拿大第一款汽车设计？", "engineering-systems", "交通工具"),
    T21: ("加拿大铁路与航空运输", "Canadian Rail and Air Transport", D3,
         "加拿大太平洋铁路与航空运输如何塑造国家的交通与现代视觉？", "engineering-systems", "交通工具"),
    T22: ("加拿大展示设计", "Canadian Display Design", D1,
         "加拿大零售商与展览如何通过橱窗与陈列推广现代风格？", "writing-and-lettering", "展示设计"),
    T23: ("加拿大平面设计与海报", "Canadian Graphic Design and Posters", D1,
         "加拿大太平洋铁路海报与商业艺术家如何塑造本土平面视觉？", "writing-and-lettering", "平面设计"),
    T24: ("加拿大商业艺术与书籍设计", "Canadian Commercial Art and Book Design", D1,
         "加拿大商业艺术家如何以插画与书籍设计服务于期刊与出版？", "writing-and-lettering", "商业艺术和书籍设计"),
    T25: ("魁北克海报与卡蒂耶", "Quebec Posters and Cartier", D1,
         "魁北克海报如何融合法国传统与本土主题形成独特视觉？", "writing-and-lettering", "商业艺术和书籍设计"),
    T26: ("澳大利亚联邦与国家身份", "Australian Federation and National Identity", D4,
         "澳大利亚联邦化进程如何催生对独特国家艺术身份的追寻？", "defining-design", "·澳大利亚"),
    T27: ("澳大利亚政府行业推广", "Australian Government Industry Promotion", D3,
         "澳大利亚政府如何通过推广机构与贸易展览推动本土制造业？", "engineering-systems", "政府行业推广"),
    T28: ("澳大利亚设计博物馆与学校", "Australian Design Museums and Schools", D4,
         "澳大利亚的博物馆与艺术学校如何培养设计与工艺人才？", "defining-design", "政府行业推广"),
    T29: ("澳大利亚运输与汽车设计", "Australian Transport and Automotive Design", D3,
         "澳大利亚本土汽车与拖拉机制造如何体现工程与国家标准？", "engineering-systems", "运输"),
    T30: ("澳大利亚妇女作品展与家居", "Australian Women's Work Exhibition and Home Design", D2,
         "1907年妇女作品展如何展示女性在设计与手工艺领域的创造？", "casting-and-craftsmen", "家居空间设计/艺术与工艺"),
    T31: ("澳大利亚纺织与工艺", "Australian Textiles and Crafts", D2,
         "伯克等设计师如何把土著母题与本土主题引入纺织品设计？", "casting-and-craftsmen", "艺术与工艺/家用设计"),
    T32: ("澳大利亚商业艺术兴起", "Rise of Australian Commercial Art", D1,
         "韦斯顿、史密斯与朱利叶斯等工作室如何开创澳大利亚商业艺术？", "writing-and-lettering", "平面设计"),
    T33: ("澳大利亚商标与包装", "Australian Trademarks and Packaging", D1,
         "澳大利亚商标与包装如何反映商业视觉与对原住民形象的挪用？", "writing-and-lettering", "商标和包装"),
    T34: ("《徒步旅行》与旅游图像", "Walkabout and Tourism Imagery", D1,
         "《徒步旅行》杂志如何以摄影构建澳大利亚旅游与国家形象？", "writing-and-lettering", "旅游图片"),
    T35: ("澳大利亚杂志与书籍", "Australian Magazines and Books", D1,
         "澳大利亚杂志与书籍出版如何支撑插画与设计文化的传播？", "writing-and-lettering", "杂志和书籍"),
    T36: ("澳大利亚平面设计的出现", "Emergence of Australian Graphic Design", D1,
         "澳大利亚第一代平面设计师如何引入现代主义与构成主义？", "writing-and-lettering", "平面设计的出现"),
    T37: ("1939年澳大利亚展馆", "Australian Pavilion at the 1939 World's Fair", D3,
         "1939年纽约世博澳大利亚馆如何用照片蒙太奇与灯光塑造国家形象？", "artefact-form", "展览馆"),
    T38: ("新西兰艺术手工业与原始工业", "NZ Arts Crafts and Primary Industry", D2,
         "新西兰如何从艺术手工业走向以初级产品为基础的民族工业？", "casting-and-craftsmen", "从艺术和手工业到原始工业"),
    T39: ("新西兰平面设计与出版", "NZ Graphic Design and Publishing", D1,
         "新西兰杂志、报纸与图书出版如何孕育本土平面设计？", "writing-and-lettering", "杂志、报纸和图书出版"),
    T40: ("新西兰海报广告与动画形象", "NZ Posters Advertising and Tiki Imagery", D1,
         "新西兰海报与广告如何用提基等本土形象塑造商业视觉？", "writing-and-lettering", "海报、广告和宣传活动"),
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

for _chunk in ("gen_ch31_cards_1.py", "gen_ch31_cards_2.py", "gen_ch31_cards_3.py",
               "gen_ch31_cards_4.py", "gen_ch31_cards_5.py", "gen_ch31_cards_6.py",
               "gen_ch31_cards_7.py", "gen_ch31_cards_8.py", "gen_ch31_cards_9.py",
               "gen_ch31_cards_10.py", "gen_ch31_cards_11.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch31_relations.py").read_text(encoding="utf-8"),
             "gen_ch31_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch31_tail.py").read_text(encoding="utf-8"),
             "gen_ch31_tail.py", "exec"), globals())
