# -*- coding: utf-8 -*-
"""第三十三章建卡、证据、判读、关系、话题。引文逐字取自 ch33 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch33-africa-1900-1945.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch33-africa-1900-1945.md"
CHAPTER = "ch33-africa-1900-1945"
DATE = "2026-12-09"

# 一、殖民主义与工业化
T0 = "colonial-africa-overview"
T1 = "africa-colonial-industrialization"
T2 = "peripheral-capitalism-amin"
# 二、东非西非手工业
T3 = "east-west-africa-handicrafts"
T4 = "nupe-handicraft-bida"
T5 = "tourism-art-graburn"
T6 = "indian-artisans-east-africa"
T7 = "african-blacksmithing-boatbuilding"
# 三、手工艺学校
T8 = "african-handcraft-schools"
T9 = "achimota-college"
T10 = "trowell-african-art-education"
T11 = "mayerowitz-ibadan-craft"
# 四、制造业与本土企业
T12 = "african-entrepreneurs-east-africa"
T13 = "palm-oil-processing-machines"
T14 = "garveyism-african-business"
T15 = "african-economic-nationalism"
# 五、法属北非
T16 = "french-north-africa-craft-policy"
T17 = "jonnart-algeria-crafts"
T18 = "ricard-moroccan-carpets"
T19 = "lyabti-morocco-protectorate"
T20 = "moroccan-vocational-schools"
# 六、意大利属北非
T21 = "italian-north-africa-colonialism"
T22 = "tripoli-trade-fair"
T23 = "libyan-indigenous-art-office"
T24 = "balbo-muslim-art-school"
T25 = "rava-colonial-design"
# 七、南非
T26 = "south-africa-industrialization"
T27 = "dube-ohange-institute"
T28 = "zulu-handicrafts"
T29 = "cape-furniture-silverware"
T30 = "johannesburg-empire-exhibition"
# 八、书写、印刷与出版
T31 = "african-printing-mission-press"
T32 = "ethiopian-printing-menelik"
T33 = "african-syllabaries"
T34 = "bamum-script-njoya"
T35 = "black-press-south-africa"
T36 = "bantu-world-newspaper"
# 九、广告、标志与旅游图形
T37 = "african-trademarks-labels"
T38 = "colonial-tourism-posters"
T39 = "orientalism-north-africa-poster"
T40 = "european-ads-african-images"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("非洲殖民统治与经济结构", "Colonial Rule and Economic Structure in Africa", D4,
         "1884年柏林会议以来欧洲列强如何瓜分非洲并建立殖民统治体系？", "defining-design", "· 简介"),
    T1: ("非洲殖民工业化争议", "Debates over Industrialization in Colonial Africa", D3,
         "殖民政府为何抑制非洲制造业，原料出口导向如何塑造基础设施？", "engineering-systems", "· 简介"),
    T2: ("外围资本主义与殖民城市化", "Peripheral Capitalism and Colonial Urbanization", D4,
         "萨米尔·阿明提出的外围资本主义如何解释非洲经济，殖民城市化呈现何种形态？", "defining-design", "· 简介"),
    T3: ("东非西非传统手工业", "Traditional Handicrafts in East and West Africa", D2,
         "殖民前的东非西非手工业如何以部落文化与亲属网络组织生产？", "casting-and-craftsmen", "手工业的实践"),
    T4: ("努佩手工业与比达行会", "Nupe Handicrafts and the Bida Guilds", D2,
         "纳德尔笔下的努佩行会如何组织锻造、玻璃、陶器与个体手工业？", "casting-and-craftsmen", "手工业的实践"),
    T5: ("旅游艺术与手工制品贸易", "Tourist Art and the Handicraft Trade", D4,
         "面向国际市场与游客的生产如何改变非洲手工制品的质量标准？", "defining-design", "手工业的实践"),
    T6: ("印度工匠与中间技术", "Indian Artisans and Intermediate Technology in East Africa", D2,
         "肯尼亚印度移民工匠如何引入介于传统与机械化之间的技术？", "casting-and-craftsmen", "手工业的实践"),
    T7: ("非洲锻造与制船工艺", "African Blacksmithing and Boatbuilding", D2,
         "进口铁与欧洲竞争如何改变非洲锻造业，独木舟与制船业有何地域特色？", "casting-and-craftsmen", "手工业的实践"),
    T8: ("传教士与殖民手工艺教育", "Missionary and Colonial Craft Education", D2,
         "传教士与殖民政府如何通过手工艺学校培训非洲青年？", "casting-and-craftsmen", "手工艺学校"),
    T9: ("阿奇莫塔学院", "Achimota College", D4,
         "阿奇莫塔学院如何结合西方价值观与传统非洲文化教育精英？", "defining-design", "手工艺学校"),
    T10: ("特罗韦尔的非洲艺术教育", "Margaret Trowell's African Art Education", D4,
         "特罗韦尔如何主张以传统学徒制延续乡村精神并反对欧洲技术培训？", "defining-design", "手工艺学校"),
    T11: ("迈耶罗维茨与西非工艺研究所", "Meyerowitz and the West African Craft Research Institute", D3,
         "迈耶罗维茨如何筹建结合传统手艺与现代技术孵化企业的研究所？", "engineering-systems", "手工艺学校"),
    T12: ("东非印度商人企业家", "Indian Merchant Entrepreneurs in East Africa", D3,
         "阿里迪纳·卫斯兰等印度商人如何建立横跨乌干达与肯尼亚的企业网络？", "engineering-systems", "制造业的努力"),
    T13: ("棕榈油加工机与本土发明", "Palm-Oil Processing Machines and Local Invention", D3,
         "安苏明·维拉、duchscher 压油机与米勒手动压油机如何体现技术与本土发明的张力？", "engineering-systems", "制造业的努力"),
    T14: ("加维主义与非洲商业", "Garveyism and African Business", D4,
         "马库斯·加维的黑人之星航线与黑人制造公司如何推动经济自决？", "defining-design", "制造业的努力"),
    T15: ("非洲经济独立倡导者", "Advocates of African Economic Independence", D4,
         "丹卡、特特-恩萨等如何以合作社与本土工业倡导经济解放？", "defining-design", "制造业的努力"),
    T16: ("法属北非工艺政策", "French Craft Policy in North Africa", D4,
         "法国如何将阿尔及利亚、突尼斯、摩洛哥手工业整合进帝国经济？", "defining-design", "· 法属北非：工艺品和商业"),
    T17: ("杰拉德与阿尔及利亚艺术产业", "Jonnart and the Algerian Art Industries", D2,
         "杰拉德如何通过调查、图案书籍与本土艺术办公室保护阿尔及利亚工艺？", "casting-and-craftsmen", "· 法属北非：工艺品和商业"),
    T18: ("里卡德与摩洛哥地毯", "Ricard and Moroccan Carpets", D2,
         "里卡德如何通过地毯目录、博物馆与国家工作坊重塑摩洛哥地毯生产？", "casting-and-craftsmen", "· 法属北非：工艺品和商业"),
    T19: ("利奥泰与摩洛哥保护政策", "Lyautey and the Moroccan Protectorate", D4,
         "利奥泰如何以会员制理论保护本土工艺并将其纳入法国生产系统？", "defining-design", "· 法属北非：工艺品和商业"),
    T20: ("摩洛哥职业学校", "Vocational Schools in Morocco", D2,
         "卡萨布兰卡美术学院与14所职业学校如何培养应用艺术人才？", "casting-and-craftsmen", "· 法属北非：工艺品和商业"),
    T21: ("意大利北非殖民扩张", "Italian Colonial Expansion in North Africa", D4,
         "意大利如何侵占厄立特里亚、索马里、的黎波里塔尼亚与埃塞俄比亚？", "defining-design", "·意大利属北非：殖民者和殖民化"),
    T22: ("的黎波里贸易展览会", "The Tripoli Trade Fair", D3,
         "1927—1939年的黎波里贸易展览会如何以展馆与图像系统宣扬殖民宣传？", "artefact-form", "·意大利属北非：殖民者和殖民化"),
    T23: ("利比亚本土应用艺术政府办公室", "Libyan Indigenous Applied Arts Office", D2,
         "沃尔皮成立的本土应用艺术政府办公室如何推动珠宝、金属与织毯？", "casting-and-craftsmen", "·意大利属北非：殖民者和殖民化"),
    T24: ("巴尔博穆斯林艺术学校", "Balbo's Muslim Art School", D2,
         "巴尔博创立的穆斯林本土艺术和手工艺学校如何为旅游市场生产瓷砖？", "casting-and-craftsmen", "·意大利属北非：殖民者和殖民化"),
    T25: ("拉瓦与殖民地现代设计", "Rava and Colonial Modern Design", D3,
         "拉瓦如何在1940年米兰三年展以游牧家具与新材料试验表达殖民现代性？", "artefact-form", "·意大利属北非：殖民者和殖民化"),
    T26: ("南非工业化", "Industrialization in South Africa", D3,
         "南非与南罗得西亚如何形成成熟制造业文化，黑人如何被边缘化？", "engineering-systems", "704 · 南非"),
    T27: ("杜比与欧兰芝研究所", "Dube and the Ohlange Institute", D2,
         "约翰·杜比如何模仿塔斯克基学院创办祖鲁基督教工业学校？", "casting-and-craftsmen", "704 · 南非"),
    T28: ("祖鲁传统手工艺", "Zulu Traditional Handicrafts", D2,
         "祖鲁蜂箱木屋、编织、木雕、珠饰与阿姆萨姆帕装饰如何延续日常生活？", "casting-and-craftsmen", "704 · 南非"),
    T29: ("开普家具与金属器皿", "Cape Furniture and Metalware", D2,
         "开普敦荷兰式家具与法尔克咖啡壶如何体现殖民地的独特审美？", "casting-and-craftsmen", "704 · 南非"),
    T30: ("约翰内斯堡帝国展览", "The Johannesburg Empire Exhibition", D3,
         "1936年帝国展览如何以灯塔、无衬线字体与新旧对比歌颂约翰内斯堡现代化？", "artefact-form", "704 · 南非"),
    T31: ("传教出版社与非洲印刷", "Mission Presses and Printing in Africa", D1,
         "传教协会、外国企业与殖民政府如何建立出版社并传播基督教与欧洲语言？", "writing-and-lettering", "脚本和音节"),
    T32: ("埃塞俄比亚印刷出版", "Printing and Publishing in Ethiopia", D1,
         "孟尼利克二世与海尔·塞拉西的政府出版社如何推动埃塞俄比亚现代化？", "writing-and-lettering", "脚本和音节"),
    T33: ("非洲音节文字", "African Syllabaries", D1,
         "班图文字与索马里语音节表如何体现非洲人自发创建书写系统的努力？", "writing-and-lettering", "脚本和音节"),
    T34: ("巴姆穆文字与恩乔亚", "The Bamum Script and King Njoya", D1,
         "恩乔亚国王如何发明 SHü-mom 文字并记录历史手稿？", "writing-and-lettering", "脚本和音节"),
    T35: ("南非黑人报纸", "The Black Press in South Africa", D1,
         "《非洲的观点》与普拉特耶等人如何开创并经营黑人报纸？", "writing-and-lettering", "报纸和杂志"),
    T36: ("《班图世界》周报", "The Bantu World Newspaper", D1,
         "《班图世界》如何以摄影、选美、妇女版面与专业编辑部塑造黑人中产读者？", "writing-and-lettering", "报纸和杂志"),
    T37: ("非洲商标与面料标签", "African Trademarks and Fabric Labels", D1,
         "欧洲贸易公司如何借用非洲徽章与面料标签塑造商品形象？", "writing-and-lettering", "广告、标志和包装"),
    T38: ("殖民旅游海报", "Colonial Tourism Posters", D1,
         "法国殖民地政府、铁路与轮船公司如何用海报推销殖民地旅游？", "writing-and-lettering", "旅游图形"),
    T39: ("东方主义北非海报", "Orientalist Posters of North Africa", D1,
         "德拉克罗瓦以降的东方主义如何塑造北非旅游海报的异国情调形象？", "writing-and-lettering", "旅游图形"),
    T40: ("欧洲广告中的非洲人形象", "Images of Africans in European Advertising", D1,
         "欧洲产品广告如何以刻板化、种族化的黑人与阿拉伯人形象推销商品？", "writing-and-lettering", "欧洲广告中的非洲人形象"),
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

for _chunk in ("gen_ch33_cards_1.py", "gen_ch33_cards_2.py", "gen_ch33_cards_3.py",
               "gen_ch33_cards_4.py", "gen_ch33_cards_5.py", "gen_ch33_cards_6.py",
               "gen_ch33_cards_7.py", "gen_ch33_cards_8.py", "gen_ch33_cards_9.py",
               "gen_ch33_cards_10.py", "gen_ch33_cards_11.py", "gen_ch33_cards_12.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch33_relations.py").read_text(encoding="utf-8"),
             "gen_ch33_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch33_tail.py").read_text(encoding="utf-8"),
             "gen_ch33_tail.py", "exec"), globals())
