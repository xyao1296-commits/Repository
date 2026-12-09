# -*- coding: utf-8 -*-
"""第三十六章建卡、证据、判读、关系、话题。引文逐字取自 ch36 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch36-asia-japan-1900-1937.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch36-asia-japan-1900-1937.md"
CHAPTER = "ch36-asia-japan-1900-1937"
DATE = "2026-12-09"

# 一、政治经济背景与出口策略
T0 = "japan-meiji-taisho-showa-overview"
T1 = "japan-zaibatsu"
T2 = "japan-export-strategy"
T3 = "japan-noten-exhibition"
# 二、法国影响与工艺现代主义
T4 = "french-influence-japan-craft"
T5 = "mukei-group"
T6 = "namiki-pilot-pen"
T7 = "art-deco-japan-mitsukoshi"
# 三、工业合理化运动
T8 = "japan-industrial-rationalization"
T9 = "iari-institute"
T10 = "bruno-taut-japan"
T11 = "japanese-furniture-reform"
T12 = "keiji-kobo"
T13 = "bauhaus-reception-japan"
# 四、生活方式改革与家电
T14 = "japanese-home-life-reform"
T15 = "sharp-radio-hayakawa"
T16 = "seikatsu-kaizen-alliance"
# 五、民艺运动
T17 = "yanagi-mingei-theory"
T18 = "mingei-craft-works"
T19 = "new-mingei"
# 六、重工业与交通
T20 = "japan-shipbuilding"
T21 = "japan-railways-steam"
T22 = "japan-automobile-industry"
T23 = "japan-aviation-industry"
T24 = "asia-express-train"
# 七、平面设计基础
T25 = "japan-printing-typography"
T26 = "tokyo-puck-comics"
T27 = "bijin-ga-poster"
T28 = "shiseido-graphic-design"
T29 = "commercial-art-japan"
T30 = "film-poster-japan"
T31 = "mavo-group"
T32 = "proletarian-art-japan"
T33 = "photography-japan-advertising"
T34 = "nihon-magazine-studio"
# 八、海外扩张与殖民地
T35 = "japan-manchuria-industry"
T36 = "japan-colonial-taiwan"
T37 = "taiwan-craft-movement"
T38 = "taiwan-graphic-design-exhibitions"
T39 = "japan-colonial-korea"
T40 = "korean-press-publishing"
T41 = "korean-industry-enterprise"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("日本明治大正昭和时期概览", "Meiji, Taisho and Showa Japan", D4,
         "明治维新至昭和初期日本如何成为亚洲经济军事强国，大正与现代男孩女孩意味着什么？", "defining-design", "·简介"),
    T1: ("日本财阀", "Japanese Zaibatsu", D4,
         "四大财阀与新财阀如何控制重工业、军工与家族式企业体系？", "defining-design", "·简介"),
    T2: ("日本出口导向的工业化策略", "Japan's Export-Oriented Industrialization", D4,
         "明治政府如何通过提高出口产品质量与重工业而非消费品来推进工业化？", "defining-design", "· 发展设计的策略"),
    T3: ("诺滕展览与工艺出口", "Noten Exhibition and Craft Export", D3,
         "农商部如何创办年度工艺展览并支持出口设计？", "artefact-form", "· 发展设计的策略"),
    T4: ("法国影响与日本工艺", "French Influence on Japanese Crafts", D2,
         "板古波山、福田正一与菅原如何把法国新艺术和漆艺引入日本？", "casting-and-craftsmen", "· 法国的影响"),
    T5: ("无相团体", "The Mukei Group", D1,
         "津田信夫与高村丰周等工艺师如何以现代风格结合日本工艺技术？", "writing-and-lettering", "· 法国的影响"),
    T6: ("并木漆艺钢笔", "Namiki Lacquer Fountain Pens", D2,
         "并木如何以莳绘和 titanium 笔体把日本漆艺推向西方小众市场？", "casting-and-craftsmen", "· 法国的影响"),
    T7: ("日本艺术装饰与三越百货", "Art Deco and Mitsukoshi in Japan", D1,
         "三越百货如何通过法国艺术展和新式家具把装饰艺术带给中产阶级？", "writing-and-lettering", "· 法国的影响"),
    T8: ("日本工业合理化运动", "Japan's Industrial Rationalization Movement", D4,
         "吉野信次与商工部如何引入泰勒、福特与德国合理化概念？", "defining-design", "·工业合理化运动"),
    T9: ("工业艺术研究所", "The Industrial Arts Research Institute", D2,
         "IARI 如何通过工艺研究、展览与出版物提高出口产品质量？", "casting-and-craftsmen", "·工业合理化运动"),
    T10: ("布鲁诺·陶特在日本", "Bruno Taut in Japan", D4,
         "陶特如何批评日本仿制西方产品并主张本土精神与技术工艺？", "defining-design", "·工业合理化运动"),
    T11: ("日本家具改革与西式生活方式", "Furniture Reform and Western Living in Japan", D3,
         "小暮穰一与森谷延雄如何通过家具和室内设计倡导西式生活方式？", "artefact-form", "·工业合理化运动"),
    T12: ("形而工坊", "Keiji Kobo", D3,
         "藏田周忠与丰口克平如何通过邮购目录推广标准化现代家具？", "artefact-form", "·工业合理化运动"),
    T13: ("包豪斯在日本的接受", "Bauhaus Reception in Japan", D4,
         "山胁夫妇、川喜田七郎与《基础设计教育》如何传播包豪斯理念？", "defining-design", "·工业合理化运动"),
    T14: ("日本家庭生活改革", "Japanese Home Life Reform", D3,
         "燃气灶、冰箱与厨房工作台如何改变日本家庭日常实践？", "artefact-form", "·生活方式改革和西式产品"),
    T15: ("夏普收音机与早川德次", "Sharp Radios and Hayakawa Tokuji", D3,
         "早川德次如何从矿石收音机到夏普达因建立日本家电品牌？", "artefact-form", "·生活方式改革和西式产品"),
    T16: ("生活方式促进同盟", "Lifestyle Improvement Alliance", D4,
         "教育部与生活方式促进同盟如何以展览和报告推动居家改革？", "defining-design", "·生活方式改革和西式产品"),
    T17: ("柳宗悦与民艺理论", "Yanagi Soetsu and Mingei Theory", D4,
         "柳宗悦如何把无名工匠的日常用品提升为民间艺术并融合佛学？", "defining-design", "·民间艺术和新兴民间艺术"),
    T18: ("民艺工坊与工艺家", "Mingei Workshops and Craftspeople", D2,
         "松本健一、滨田庄司与民间艺术工会如何实现莫里斯式工艺理想？", "casting-and-craftsmen", "·民间艺术和新兴民间艺术"),
    T19: ("新兴民艺", "New Mingei", D3,
         "新兴民间艺术品如何在城市商场销售并被赋予民族凝聚力？", "artefact-form", "·民间艺术和新兴民间艺术"),
    T20: ("日本造船业", "Japanese Shipbuilding", D3,
         "日本如何从购买外国模型到成为世界第三大造船国？", "engineering-systems", "·重工业和交通"),
    T21: ("日本铁路与蒸汽机车", "Japanese Railways and Steam Locomotives", D3,
         "铁路国有化、太平洋C51与流线型试验如何塑造日本铁路设计？", "engineering-systems", "·重工业和交通"),
    T22: ("日本汽车工业", "The Japanese Automobile Industry", D3,
         "DAT、达特之子与丰田AA如何在美国竞争和军用补贴中成长？", "engineering-systems", "·重工业和交通"),
    T23: ("日本航空工业", "The Japanese Aviation Industry", D3,
         "逆向研究、海军技术厂与三菱A5M如何让日本航空业赶上世界水平？", "engineering-systems", "·重工业和交通"),
    T24: ("亚洲特快列车", "Asia Express Train", D3,
         "流线型亚洲列车如何把中国东北包装为日本现代化展示窗口？", "artefact-form", "·重工业和交通"),
    T25: ("日本印刷与字体", "Japanese Printing and Typefaces", D1,
         "明朝体、哥特体、打字机与水平排版如何塑造日本现代视觉传达？", "writing-and-lettering", "·平面设计"),
    T26: ("《东京小精灵》与日本漫画", "Tokyo Puck and Japanese Comics", D1,
         "北泽乐天如何开创日本专业漫画与连环画？", "writing-and-lettering", "平面设计的诞生"),
    T27: ("美人画海报", "Bijin-ga Posters", D1,
         "三越百货如何通过美人画海报和彩色平版印刷塑造现代商业艺术？", "writing-and-lettering", "美人画海报"),
    T28: ("资生堂平面设计", "Shiseido Graphic Design", D1,
         "福原信三、山明清贵如何建立资生堂的法国式现代品牌形象？", "writing-and-lettering", "美术设计的成熟期"),
    T29: ("日本商业艺术机构", "Japanese Commercial Art Institutions", D4,
         "七人帮、商业艺术家协会与《商业艺术》如何确立美术设计的专业地位？", "defining-design", "美术设计的成熟期"),
    T30: ("日本电影海报", "Japanese Film Posters", D1,
         "山田信一与河野贵至如何创造现代日本电影海报风格？", "writing-and-lettering", "美术设计的成熟期"),
    T31: ("马沃与前卫艺术", "Mavo and the Avant-Garde", D1,
         "村山知义与马沃如何用达达和构成主义创造日本原创前卫视觉文化？", "writing-and-lettering", "前卫和无产阶级美术"),
    T32: ("日本无产阶级美术", "Proletarian Art in Japan", D1,
         "柳濑正梦等如何把苏联结构主义转化为日本无产阶级政治海报？", "writing-and-lettering", "前卫和无产阶级美术"),
    T33: ("广告与出版物中的摄影", "Photography in Advertising and Publishing", D1,
         "德国新摄影术、花王肥皂广告与《古贺》如何改变日本视觉文化？", "writing-and-lettering", "广告和出版物中的摄影"),
    T34: ("《日本》杂志与日本工作室", "NIPPON and Nippon Studio", D1,
         "名取之助与龟仓雄策如何用蒙太奇摄影为日本国家宣传服务？", "writing-and-lettering", "广告和出版物中的摄影"),
    T35: ("日本在中国东北的工业", "Japanese Industry in Manchuria", D3,
         "日本如何把侵占的中国东北作为产品出口市场和重工业基地？", "engineering-systems", "· 海外的日本人"),
    T36: ("日本殖民台湾", "Japanese Colonial Taiwan", D4,
         "日本殖民台湾的三个阶段、同化政策与自上而下的改革如何展开？", "defining-design", "· 海外的日本人"),
    T37: ("台湾工艺与民艺运动", "Taiwan Crafts and Mingei Movement", D2,
         "颜水龙、山本鼎与《台湾民俗》如何推动台湾工艺产业？", "casting-and-craftsmen", "· 海外的日本人"),
    T38: ("台湾平面设计与展会", "Taiwan Graphic Design and Exhibitions", D1,
         "1935年台湾展会与工业设计展览如何推广现代平面设计？", "writing-and-lettering", "· 海外的日本人"),
    T39: ("日本殖民韩国", "Japanese Colonial Korea", D4,
         "殖民地商业主义、重工业投资与韩国民族企业如何在压迫中发展？", "defining-design", "· 海外的日本人"),
    T40: ("韩国报刊与出版", "Korean Press and Publishing", D1,
         "韩文字符、爱国报刊与文学杂志如何塑造韩国现代公共舆论？", "writing-and-lettering", "· 海外的日本人"),
    T41: ("韩国工业与民族企业", "Korean Industry and Native Enterprises", D3,
         "纺织、橡胶鞋与白山贸易公司如何体现韩国企业家的民族抵抗？", "artefact-form", "· 海外的日本人"),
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

for _chunk in ("gen_ch36_cards_1.py", "gen_ch36_cards_2.py", "gen_ch36_cards_3.py",
               "gen_ch36_cards_4.py", "gen_ch36_cards_5.py", "gen_ch36_cards_6.py",
               "gen_ch36_cards_7.py", "gen_ch36_cards_8.py", "gen_ch36_cards_9.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch36_relations.py").read_text(encoding="utf-8"),
             "gen_ch36_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch36_tail.py").read_text(encoding="utf-8"),
             "gen_ch36_tail.py", "exec"), globals())
