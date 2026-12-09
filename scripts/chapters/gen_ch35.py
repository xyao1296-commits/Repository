# -*- coding: utf-8 -*-
"""第三十五章建卡、证据、判读、关系、话题。引文逐字取自 ch35 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch35-asia-china-siam-1900-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch35-asia-china-siam-1900-1939.md"
CHAPTER = "ch35-asia-china-siam-1900-1939"
DATE = "2026-12-09"

# 一、工业化与政治背景
T0 = "china-industrialization-overview"
T1 = "sun-yat-sen-revolution"
T2 = "may-fourth-movement"
# 二、手工业与早期工业化
T3 = "handicraft-dominant-production"
T4 = "ta-lung-machinery-works"
T5 = "shanghai-engineering-industry"
T6 = "urban-transport-rickshaw-sampan"
T7 = "china-consumer-goods-industry"
T8 = "warlord-arsenals"
# 三、艺术教育
T9 = "cai-yuanpei-art-education"
T10 = "lin-fengmian-national-academy"
T11 = "liu-haisu-shanghai-art"
# 四、摩登上海
T12 = "modern-shanghai-overview"
T13 = "shanghai-department-stores"
T14 = "qipai-modern-dress"
# 五、国货运动
T15 = "national-products-association"
T16 = "national-products-standards"
T17 = "new-life-movement-patronage"
# 六、月份牌与广告
T18 = "yuefenpai-calendar-poster"
T19 = "bat-art-department"
T20 = "zhou-muqiao-calendar"
T21 = "zheng-mantuo-rub-paint"
T22 = "nanyang-brothers-tobacco"
T23 = "commercial-press-calendar"
T24 = "hang-zhiying-studio"
T25 = "huang-chuju-human-elixir"
T26 = "shanghai-foreign-ad-agencies"
T27 = "xie-zhiguang-newspaper-ad"
# 七、出版与期刊
T28 = "shanghai-publishing-industry"
T29 = "true-record-pictorial"
T30 = "liangyou-pictorial"
T31 = "pictorial-constructivism-ark"
# 八、五四与新文化书籍封面
T32 = "xin-qing-nian-new-culture"
T33 = "lu-xun-book-design"
T34 = "tao-yuanqing-chen-zhifo-covers"
T35 = "qian-jun-tao-designer"
# 九、版式与字体
T36 = "chinese-typeface-modernization"
# 十、漫画与版画
T37 = "shanghai-manga-society"
T38 = "woodcut-movement-luxun"
# 十一、暹罗
T39 = "siam-craft-revival"
T40 = "siamese-graphic-design"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

# topic -> (标题, 英文名, 维度, 研究问题, Theme, 小节)
TOPIC_META = {
    T0: ("中国工业化与通商口岸", "Industrialization and Treaty Ports in China", D4,
         "清末至民国的工业化如何在通商口岸展开，上海为何成为现代化中心？", "defining-design", "·简介"),
    T1: ("孙中山革命与民国政局", "Sun Yat-sen's Revolution and Republican Politics", D4,
         "辛亥革命、三民主义与国民党的重组如何塑造民国的政治与设计语境？", "defining-design", "·简介"),
    T2: ("五四运动与新文化", "The May Fourth Movement and New Culture", D4,
         "五四运动、华盛顿会议与《凡尔赛条约》如何激化中国的现代化争论？", "defining-design", "·简介"),
    T3: ("手工业主导的生产方式", "Handicraft-Dominated Production in Republican China", D2,
         "费惟恺如何论证手工业在共和时期仍占主导，农村与城市作坊各扮演何种角色？", "casting-and-craftsmen", "手工艺、早期工业化及早期设计"),
    T4: ("大隆铁工厂与严裕棠", "Ta-lung Machinery Works and Yan Yutang", D3,
         "大隆铁工厂如何从维修蒸汽轮船转向自产纺织机器并建立设计部门？", "engineering-systems", "手工艺、早期工业化及早期设计"),
    T5: ("上海机械工业", "Shanghai's Engineering Industry", D3,
         "罗斯基如何描述集中于上海的萌芽工程业及其价格优势？", "engineering-systems", "手工艺、早期工业化及早期设计"),
    T6: ("人力车与内河航运", "Rickshaws and Inland Waterways", D3,
         "人力车与舢舨等交通工具如何由中国工匠改良并支撑城市与内河运输？", "artefact-form", "手工艺、早期工业化及早期设计"),
    T7: ("消费品工业与三大件", "Consumer Goods Industry and the Three Big Items", D3,
         "搪瓷、自行车、缝纫机与手表等消费品如何进入中国家庭并成为彩礼？", "artefact-form", "手工艺、早期工业化及早期设计"),
    T8: ("军阀兵工厂", "Warlord Arsenals", D3,
         "军阀混乱下的兵工厂如何生产武器、装甲火车甚至飞机？", "engineering-systems", "手工艺、早期工业化及早期设计"),
    T9: ("蔡元培与美育", "Cai Yuanpei and Aesthetic Education", D4,
         "蔡元培如何以美育取代宗教并推动现代艺术教育？", "defining-design", "艺术教育及 1925 年国际装饰艺术博览会"),
    T10: ("林风眠与杭州国立艺术院", "Lin Fengmian and the National Academy of Art", D4,
         "林风眠如何在杭州国立艺术院引入装饰艺术风格与现代表达方式？", "defining-design", "艺术教育及 1925 年国际装饰艺术博览会"),
    T11: ("刘海粟与上海美专", "Liu Haisu and the Shanghai Academy of Art", D4,
         "上海美专如何成为商业美术与平面设计师最重要的培养基地？", "defining-design", "艺术教育及 1925 年国际装饰艺术博览会"),
    T12: ("摩登上海", "Modern Shanghai", D4,
         "被称为东方巴黎的上海如何成为贸易、生产、印刷与西方商品进入中国的门户？", "defining-design", "摩登上海"),
    T13: ("上海四大百货公司", "Shanghai's Four Great Department Stores", D3,
         "先施、永安、新新与大新百货如何引入自动扶梯、橱窗展示与娱乐中心模式？", "artefact-form", "摩登上海"),
    T14: ("旗袍与中西融合", "The Qipao and Chinese-Western Hybridity", D3,
         "旗袍如何体现中国传统意象与西方现代性的交融？", "artefact-form", "摩登上海"),
    T15: ("中华国货维持会", "The National Products Association", D4,
         "国货运动如何起源于抵制美日商品并界定国货的含义？", "defining-design", "国货运动"),
    T16: ("国货标准与陈列馆", "National Products Standards and Museums", D4,
         "1928年国货标准与上海市国货陈列馆如何推动国货消费？", "defining-design", "国货运动"),
    T17: ("新生活运动与购买国货", "The New Life Movement and Buying Chinese", D4,
         "蒋介石的新生活运动如何将购买国货上升为公民义务？", "defining-design", "国货运动"),
    T18: ("月份牌广告", "Yuefenpai Calendar Posters", D1,
         "月份牌如何成为民国主要广告媒体并映射从传统到现代的价值变迁？", "writing-and-lettering", "广告"),
    T19: ("英美烟草艺术部", "BAT Art Department", D1,
         "英美烟草如何建立艺术部与学校并聘请中国艺术家设计月份牌与包装？", "writing-and-lettering", "广告"),
    T20: ("周慕桥月份牌", "Zhou Muqiao's Calendar Posters", D1,
         "周慕桥如何以墨线勾边手工填彩确立早期月份牌风格？", "writing-and-lettering", "广告"),
    T21: ("郑曼陀擦笔水彩", "Zheng Mantuo's Rub-and-Paint Technique", D1,
         "郑曼陀如何以擦笔水彩画法与半身人像革新月份牌并加入情色元素？", "writing-and-lettering", "广告"),
    T22: ("南洋兄弟烟草", "Nanyang Brothers Tobacco", D1,
         "南洋兄弟烟草如何用艺术部与本土产品形象参与国货运动？", "writing-and-lettering", "广告"),
    T23: ("商务印书馆月份牌", "Commercial Press Calendar Posters", D1,
         "商务印书馆如何成为月份牌与上海商业艺术家的重要实训基地？", "writing-and-lettering", "广告"),
    T24: ("杭穉英工作室", "Hang Zhiying Studio", D1,
         "杭穉英工作室如何以团队方式创作月份牌并形成灿烂笑容的风格？", "writing-and-lettering", "广告"),
    T25: ("黄楚九与人丹", "Huang Chiuju and Human Elixir", D1,
         "黄楚九如何借抵制日货把仁丹改名为人丹并以龙虎商标做国货营销？", "writing-and-lettering", "广告"),
    T26: ("上海外资广告公司", "Foreign Advertising Agencies in Shanghai", D4,
         "维罗与克劳广告公司如何把美国营销诀窍与中国视觉语言习惯融合？", "defining-design", "广告"),
    T27: ("谢之光与报纸广告", "Xie Zhiguang and Newspaper Advertising", D1,
         "谢之光如何吸收美国广告视觉策略并以色情图像背离传统？", "writing-and-lettering", "广告"),
    T28: ("上海出版业", "Shanghai Publishing Industry", D1,
         "商务印书馆等大型出版社如何掌控从字体到期刊印刷的整个出版过程？", "writing-and-lettering", "出版业"),
    T29: ("《真相画报》", "The True Record Pictorial", D1,
         "高奇峰兄弟如何创办《真相画报》并开创画报与政治漫画先河？", "writing-and-lettering", "期刊杂志"),
    T30: ("《良友画报》", "Liangyou Pictorial", D1,
         "《良友画报》如何以美女照片与蒙太奇展现上海现代生活？", "writing-and-lettering", "期刊杂志"),
    T31: ("画报与构成主义", "Pictorials and Constructivism", D1,
         "《华中月报》《方舟》等画报如何吸收俄罗斯构成主义与德国新字体？", "writing-and-lettering", "期刊杂志"),
    T32: ("《新青年》与新文化", "New Youth and the New Culture", D4,
         "《新青年》如何从反袁工具转向推广马克思主义并支持中国共产党？", "defining-design", "出版业和五四运动"),
    T33: ("鲁迅的书籍设计", "Lu Xun's Book Design", D1,
         "鲁迅如何把欧洲新艺术风格与中国传统纹样、书法融入封面设计？", "writing-and-lettering", "出版业和五四运动"),
    T34: ("陶元庆与陈之佛", "Tao Yuanqing and Chen Zhifo", D1,
         "陶元庆与陈之佛如何为鲁迅与商务印书馆设计融合古今的书籍封面？", "writing-and-lettering", "出版业和五四运动"),
    T35: ("钱君匋的封面设计", "Qian Juntao's Cover Design", D1,
         "钱君匋如何从自然程式化图像转向俄罗斯构成派的几何字体设计？", "writing-and-lettering", "出版业和五四运动"),
    T36: ("中文印刷字体现代化", "Modernization of Chinese Print Typefaces", D1,
         "姜别利宋体、仿宋体与黑体如何塑造民国印刷字体与视觉传达？", "writing-and-lettering", "版式与字体"),
    T37: ("上海漫画会", "The Shanghai Manga Society", D1,
         "丰子恺、叶浅予与张光宇如何推动中国漫画与《上海漫画》讽刺周刊？", "writing-and-lettering", "漫画和讽刺期刊"),
    T38: ("鲁迅与新兴版画运动", "Lu Xun and the New Woodcut Movement", D1,
         "鲁迅如何倡导木刻版画并将其转化为传输政治主题的媒介？", "writing-and-lettering", "新兴版画运动和宣传画"),
    T39: ("拉玛六世与暹罗工艺复兴", "Rama VI and the Siamese Craft Revival", D2,
         "拉玛六世如何创办艺术部、学校与展览会以复兴暹罗手工艺？", "casting-and-craftsmen", "手工艺与经济"),
    T40: ("暹罗平面设计", "Graphic Design in Siam", D1,
         "暹罗的邮票、皇室印刷品、小说封面与广告如何体现自主设计与西方影响？", "writing-and-lettering", "平面设计"),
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

for _chunk in ("gen_ch35_cards_1.py", "gen_ch35_cards_2.py", "gen_ch35_cards_3.py",
               "gen_ch35_cards_4.py", "gen_ch35_cards_5.py", "gen_ch35_cards_6.py",
               "gen_ch35_cards_7.py", "gen_ch35_cards_8.py", "gen_ch35_cards_9.py",
               "gen_ch35_cards_10.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch35_relations.py").read_text(encoding="utf-8"),
             "gen_ch35_relations.py", "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch35_tail.py").read_text(encoding="utf-8"),
             "gen_ch35_tail.py", "exec"), globals())
