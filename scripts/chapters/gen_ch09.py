# -*- coding: utf-8 -*-
"""第九章建卡、证据、判读、关系、话题。引文一律逐字取自 ch09 清理件。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch09-exhibition-era.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch09-exhibition-era.md"
CHAPTER = "ch09-exhibition-era"
DATE = "2026-12-08"

T0 = "great-exhibition-era"
T1 = "design-reform-and-education"
T2 = "summerly-art-manufactures"
T3 = "pugin-gothic-revival"
T4 = "semper-jones-ornament-theory"
T5 = "dresser-industrial-design"
T6 = "bicycle-revolution"
T7 = "shipbuilding-and-armaments"
T8 = "mass-media-and-print"
T9 = "posters-and-advertising"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

ROLE = {"term": "term_anchor", "work": "representative_work", "person": "key_person",
        "procedure": "procedure", "publication": "source_publication", "place": "geographical_context",
        "institution": "key_institution", "event": "key_event"}


def q(line_no, text):
    line = LINES[line_no - 1]
    assert text in line, "第%d行找不到引文：%s" % (line_no, text[:70])
    return text


def rel(pred, target, target_type, role, line, quote, note, confidence="high",
        source="explicit", status="evidence_backed_relation"):
    return dict(relation_type=pred, target=target, target_type=target_type, role=role,
                note=note, confidence=confidence, relation_source=source,
                review_status=status,
                evidence_ref=dict(doc_id=DOC, source_file=SRCFILE, line=line,
                                  quote=q(line, quote)))


CARDS = [
    # ---------- T0 博览会时代 ----------
    dict(slug="great-exhibition-1851-source", type="event", sub_type="fair", title="万国工业博览会（1851，来源核实）",
         name_en="Great Exhibition of the Works of Industry of All Nations (1851)", dim=D3, topic=T0, section="简介",
         desc_zh="1851年5月在伦敦水晶宫开幕的首届万国工业博览会，英国以世界领先工业强国身份主办，意在把本国产品推入世界市场。",
         desc_en="The first Great Exhibition opened in May 1851 at the Crystal Palace in London; Britain, then the leading industrial power, used it to push its products into world markets.",
         fields=[("date", "1851年5月"),
                 ("venue", "伦敦水晶宫"),
                 ("motivation", "鉴于英国的经济增长主要依靠出口规模的扩大，他们将这次世博会看作将本国产品推入世界市场的一条渠道"),
                 ("organisers", "亨利·科尔与阿尔伯特亲王领衔")],
         ev=[("date", 9, "1851年5月，万国工业博览会（The Great Exhibition of the Works of Industry of All Nations）在位于伦敦的水晶宫开幕", "basic_fact"),
             ("venue", 9, "在位于伦敦的水晶宫开幕，这是一座设计前卫、采用玻璃和钢铁材质建成的建筑", "basic_fact"),
             ("motivation", 13, "鉴于英国的经济增长主要依靠出口规模的扩大，他们将这次世博会看作将本国产品推入世界市场的一条渠道", "source_claim"),
             ("organisers", 13, "领头人是英国官员亨利·科尔（Henry Cole）以及维多利亚女王的丈夫阿尔伯特（Albert）亲王", "source_claim")],
         claims=[("motivation", "世博会以扩大出口、把本国产品推入世界市场为目的", "supported", "原文逐字支持"),
                 ("organisers", "科尔与阿尔伯特亲王领衔策划", "supported", "原文逐字支持")],
         limits="本节为来源核实卡；早期模型草稿卡 great-exhibition-1851 保留不覆盖。参展规模与展品见同章其他卡。",
         related=[("水晶宫", "../works/crystal-palace.md"), ("亨利·科尔", "../persons/henry-cole.md")],
         relations=[rel("organized_by", "../persons/henry-cole.md", "person", "key_person", 13,
                        "领头人是英国官员亨利·科尔（Henry Cole）以及维多利亚女王的丈夫阿尔伯特（Albert）亲王",
                        "原文直书科尔与阿尔伯特亲王领头策划世博会，按 event→person 记组织者。", confidence="high")]),

    dict(slug="crystal-palace", type="work", sub_type="product", title="水晶宫（1851）",
         name_en="The Crystal Palace (1851)", dim=D3, topic=T0, section="水晶宫展览",
         desc_zh="1851年万国工业博览会主场馆，由造园师约瑟夫·帕克斯顿设计，铁与玻璃建造，名字源于《Punch》编辑对这座工业建筑的讽刺评论。",
         desc_en="The main hall of the 1851 Exhibition, designed by gardener Joseph Paxton in iron and glass; its name came from a Punch editor's satirical comment.",
         fields=[("object_name", "水晶宫"),
                 ("designer", "约瑟夫·帕克斯顿（1801—1865年）"),
                 ("material", "铁与玻璃"),
                 ("named_by", "英国幽默杂志《Punch》的一位编辑"),
                 ("purpose", "1851年万国工业博览会指定举办场所")],
         ev=[("designer", 13, "约瑟夫·帕克斯顿（Joseph Paxton）所设计的这座怪异工业建筑", "basic_fact"),
             ("named_by", 13, "它的名字源于英国幽默杂志《Punch》的一位编辑", "source_claim"),
             ("material", 59, "博览会在一幢铁与玻璃制造的建筑中举行（图9.03），这幢建筑是此次展会的指定举办场所", "basic_fact"),
             ("designer", 59, "由曾经设计过温室的造园师约瑟夫·帕克斯顿（1801—1865年）设计", "basic_fact")],
         claims=[("named_by", "名称出自《Punch》编辑的讽刺评论", "supported", "原文逐字支持"),
                 ("designer", "帕克斯顿以造园师身份设计，曾设计温室", "supported", "原文逐字支持")],
         limits="「怪异工业建筑」为原文讥评，照录不升格为事实判断；规模与参观人数另见相关卡。",
         related=[("万国工业博览会", "../events/great-exhibition-1851-source.md"), ("约瑟夫·帕克斯顿", "../persons/joseph-paxton.md")],
         relations=[rel("exhibited_at", "../events/great-exhibition-1851-source.md", "event", "key_event", 59,
                        "这幢建筑是此次展会的指定举办场所", "原文直书水晶宫为展会指定举办场所，按 work→event 记其在博览会出现。", confidence="high")]),

    dict(slug="joseph-paxton", type="person", sub_type="other", title="约瑟夫·帕克斯顿",
         name_en="Joseph Paxton", dim=D3, topic=T0, section="水晶宫展览",
         desc_zh="英国造园师，曾设计温室，1851年设计水晶宫博览会建筑。",
         desc_en="British gardener and greenhouse designer who designed the Crystal Palace for the 1851 Exhibition.",
         fields=[("birth_death", "1801—1865年"),
                 ("occupation", "造园师"),
                 ("achievement", "由曾经设计过温室的造园师约瑟夫·帕克斯顿（1801—1865年）设计")],
         ev=[("birth_death", 59, "约瑟夫·帕克斯顿（1801—1865年）", "basic_fact"),
             ("occupation", 59, "由曾经设计过温室的造园师", "basic_fact"),
             ("achievement", 59, "由曾经设计过温室的造园师约瑟夫·帕克斯顿（1801—1865年）设计", "source_claim")],
         claims=[("occupation", "以造园师身份设计水晶宫", "supported", "原文逐字支持")],
         limits="生卒年与身份均取自本节；未展开其温室设计细节。",
         related=[("水晶宫", "../works/crystal-palace.md")]),

    dict(slug="exhibition-1851-scale", type="work", sub_type="product", title="1851年博览会规模与展品",
         name_en="Scale and Exhibits of the 1851 Exhibition", dim=D3, topic=T0, section="水晶宫展览",
         desc_zh="约14,000名参展商、半数来自外国，八英里会场展出十万多件展品，涵盖机械、殖民地工艺与美国制造体系产品。",
         desc_en="About 14,000 exhibitors, half foreign; over 100,000 exhibits over eight miles, ranging from machinery to colonial craft and American manufactured goods.",
         fields=[("exhibitors", "约14,000名参展商，半数来自外国"),
                 ("exhibits", "在长达八英里的会场上展出了十万多件独立展品"),
                 ("range", "从机械院提供的大型机械装置到来自法国的装饰家居，从印度和其他殖民地运来的各种工艺品以及原材料"),
                 ("american_products", "固特异公司的橡胶产品、萨缪尔·柯尔特的左轮手枪以及赛勒斯·麦克尔米克的收割机")],
         ev=[("exhibitors", 61, "本次展览约有14,000名参展商，半数来自 外国", "basic_fact"),
             ("exhibits", 61, "在长达八英里的会场上展出了十万多件独立展品", "source_claim"),
             ("range", 61, "从机械院（Machine Court）提供的大型机械装置到来自法国的装饰家居，从印度和其他殖民地运来的各种工艺品以及原材料", "source_claim"),
             ("american_products", 65, "固特异（Goodyear）公司的橡胶产品、萨缪尔·柯尔特的左轮手枪以及赛勒斯·麦克尔米克的收割机", "source_claim")],
         claims=[("exhibitors", "约14,000名参展商、半数外国", "supported", "原文逐字支持"),
                 ("american_products", "美国制造体系产品引起英国公众关注", "supported", "原文逐字支持")],
         limits="「约」「十万多」为原文约数；麦克尔米克收割机被《泰晤士报》先嘲后赞的两说并列照录。",
         related=[("万国工业博览会", "../events/great-exhibition-1851-source.md")]),

    # ---------- T1 设计改革与教育 ----------
    dict(slug="select-committee-arts-manufactures-1835", type="institution", sub_type="professional_association", title="艺术与制造特选委员会（1835）",
         name_en="Select Committee on Arts and Manufactures (1835)", dim=D4, topic=T1, section="1835—1836 年特选委员会与设计学校",
         desc_zh="1835年英国政府因法国出口产品威胁而成立的委员会，调查英国设计问题，宗旨中用了「设计」一词，并催生设计学校。",
         desc_en="A committee set up in 1835 amid concern over French exports; it investigated British design problems, used the word 'design' in its stated purpose and led to design schools.",
         fields=[("founded", "1835年"),
                 ("cause", "当时的英国政府感受到法国出口产品对于本国经济的威胁"),
                 ("purpose", "希望“在本国的民众（特别是制造业群体）中征询传播艺术知识和设计原则的最佳方法”"),
                 ("achievement", "设计学校的成立也许是特选委员会调查与建议所能实现的最重要成就")],
         ev=[("founded", 17, "1849年提请召开世界博览会的决议实际要追溯到1835年", "basic_fact"),
             ("cause", 17, "当时的英国政府感受到法国出口产品对于本国经济的威胁", "source_claim"),
             ("purpose", 17, "希望“在本国的民众（特别是制造业群体）中征询传播艺术知识和设计原则的最佳方法”", "source_claim"),
             ("achievement", 21, "设计学校的成立也许是特选委员会调查与建议所能实现的最重要成就", "source_claim")],
         claims=[("purpose", "以传播艺术知识和设计原则为宗旨", "supported", "原文逐字支持"),
                 ("achievement", "原文称设计学校是「也许」最重要的成就，保留不确定语气", "partial", "原文含「也许」")],
         limits="「设计」一词在英国何时开始使用原文称不明确，照录不推断；委员会与特选委员会为同一机构的不同简称。",
         related=[("设计学校", "../institutions/british-design-schools.md")]),

    dict(slug="british-design-schools", type="institution", sub_type="design_school", title="英国设计学校体系",
         name_en="British Schools of Design", dim=D4, topic=T1, section="1835—1836 年特选委员会与设计学校",
         desc_zh="1837年第一所设计学校开班，重在培养设计师而非艺术家；至1840年设数所分校，1842—1852年间共建21家公办分校。",
         desc_en="The first design school opened in 1837 to train designers rather than artists; by 1840 several branches existed, and 21 public branches were founded 1842–1852.",
         fields=[("founded", "1837年，第一所设计学校建成开班"),
                 ("mission", "其目的在于培养设计师，而不是像传统艺术学院一样培养艺术家"),
                 ("curriculum", "主要教授绘画课程，老师们也尽量选取具有一定历史价值的产品代替传统的人体模特进行教学"),
                 ("branches", "1842 到 1852 年间，总共有 21 家公办分校在曼彻斯特（Manchester）、伯明翰（Birmingham）、谢菲尔德（Sheffield）、纽卡斯尔（Newcastle）、考文垂（Coventry）、利兹（Leeds）和其他城市创立或捐建成立")],
         ev=[("founded", 21, "1837年，第一所设计学校建成开班", "basic_fact"),
             ("mission", 21, "其目的在于培养设计师，而不是像传统艺术学院一样培养艺术家", "source_claim"),
             ("curriculum", 21, "主要教授绘画课程，老师们也尽量选取具有一定历史价值的产品代替传统的人体模特进行教学", "source_claim"),
             ("branches", 25, "1842 到 1852 年间，总共有 21 家公办分校", "basic_fact")],
         claims=[("mission", "培养设计师而非艺术家", "supported", "原文逐字支持"),
                 ("curriculum", "以历史产品代替人体模特教授绘画", "supported", "原文逐字支持")],
         limits="学生含夜校工人及其子女，年轻女性曾遭男性歧视，为原文叙述，未单列 KU。",
         related=[("艺术与制造特选委员会", "../institutions/select-committee-arts-manufactures-1835.md"), ("女子设计学校", "../institutions/female-school-of-design.md")]),

    dict(slug="female-school-of-design", type="institution", sub_type="design_school", title="女子设计学校（1843）",
         name_en="Female School of Design (1843)", dim=D4, topic=T1, section="1835—1836 年特选委员会与设计学校",
         desc_zh="1843年伦敦开办的政府下设女子设计学校，校长范尼·麦克兰，45位中上流社会年轻女性在一间教室工作学习。",
         desc_en="A government female design school opened in London in 1843, headed by Fanny Mclan, with 45 young women from the upper-middle classes.",
         fields=[("founded", "1843 年在伦敦开学"),
                 ("principal", "艺术家范尼·麦克兰（Fanny Mclan, 1814—1897 年）"),
                 ("students", "45 位来自英国中上流社会的年轻女性在一间教室中工作和学习"),
                 ("later", "此后两年，这里变成了中产及以上阶 层妇女的私立学校，教授未婚女子一些必要的“技能”")],
         ev=[("founded", 23, "一所政府下设的女子设计学校于 1843 年在伦敦开学", "basic_fact"),
             ("principal", 23, "校长是艺术家范尼·麦克兰（Fanny Mclan, 1814—1897 年）", "basic_fact"),
             ("students", 23, "45 位来自英国中上流社会的年轻女性在一间教室中工作和学习", "source_claim"),
             ("later", 23, "此后两年，这里变成了中产及以上阶 层妇女的私立学校", "source_claim")],
         claims=[("principal", "麦克兰任校长至1857年疑似被迫离职", "partial", "原文含「疑似」")],
         limits="「疑似被迫离职」照录，未写成确定事实。",
         related=[("英国设计学校体系", "../institutions/british-design-schools.md"), ("范尼·麦克兰", "../persons/fanny-mclan.md")]),

    dict(slug="fanny-mclan", type="person", sub_type="other", title="范尼·麦克兰",
         name_en="Fanny Mclan", dim=D4, topic=T1, section="1835—1836 年特选委员会与设计学校",
         desc_zh="艺术家，1843年起任伦敦女子设计学校校长，1857年疑似被迫离职。",
         desc_en="Artist and principal of the London Female School of Design from 1843, apparently forced to leave in 1857.",
         fields=[("birth_death", "1814—1897 年"),
                 ("occupation", "艺术家"),
                 ("role", "女子设计学校校长")],
         ev=[("birth_death", 23, "范尼·麦克兰（Fanny Mclan, 1814—1897 年）", "basic_fact"),
             ("occupation", 23, "校长是艺术家范尼·麦克兰", "basic_fact"),
             ("role", 23, "直到 1857 年疑似被迫离职之前，麦克兰一直担任校长职位", "source_claim")],
         claims=[("role", "原文用「疑似」述其离职，保留不确定", "partial", "原文含「疑似」")],
         limits="仅本节叙述，无更多传记。",
         related=[("女子设计学校", "../institutions/female-school-of-design.md")]),

    dict(slug="grammar-of-ornament-concept", type="term", sub_type="concept", title="装饰规则（grammar of ornament）",
         name_en="Grammar of Ornament", dim=D4, topic=T1, section="1835—1836 年特选委员会与设计学校",
         desc_zh="设计学校辩论中产生的概念，指一系列可用于产品设计的装饰性元素合集；在此概念下创造者被称为装饰设计师。",
         desc_en="A concept from design-school debates: a collection of ornamental elements applicable to product design; designers working under it were called ornamental designers.",
         fields=[("term_original", "装饰规则（grammar of ornament）"),
                 ("definition", "它指的是一系列可用于产品设计的装饰性元素的合集"),
                 ("designer_label", "如果设计师在这个概念下进行产品和艺术创造，那么就会被称作装饰设计师")],
         ev=[("term_original", 21, "“装饰规则”（grammar of ornament）的概念", "basic_fact"),
             ("definition", 21, "它指的是一系列可用于产品设计的装饰性元素的合集", "source_claim"),
             ("designer_label", 21, "那么就会被称作装饰设计师", "source_claim")],
         claims=[("definition", "装饰元素的合集，用于产品设计", "supported", "原文逐字支持")],
         limits="与欧文·琼斯1856年著作《装饰法则》同名概念，按上下文分卡，不合并。",
         related=[("设计学校", "../institutions/british-design-schools.md"), ("《装饰法则》", "../publications/grammar-of-ornament-book.md")]),

    dict(slug="william-dyce", type="person", sub_type="other", title="威廉·戴斯",
         name_en="William Dyce", dim=D4, topic=T1, section="1835—1836 年特选委员会与设计学校",
         desc_zh="著名教师与艺术家，明确强调其伦敦学校把重点放在装饰设计上，也是萨默利艺术产品公司联系的艺术家之一。",
         desc_en="Noted teacher and artist who stressed ornamental design at his London school and was among the artists linked to Summerly's Art Manufactures.",
         fields=[("birth_death", "1806—1864年"),
                 ("occupation", "著名教师和艺术家"),
                 ("stance", "他明确强调其位于伦敦的学校把重点放在装饰设计上，而非其他")],
         ev=[("birth_death", 21, "威廉·戴斯（William Dyce, 1806—1864年）是一位著名教师和艺术家", "basic_fact"),
             ("stance", 21, "他明确强调其位于伦敦的学校把重点放在装饰设计上，而非其他", "source_claim")],
         claims=[("stance", "主张学校以装饰设计为重点", "supported", "原文逐字支持")],
         limits="未单列其画作，仅取设计教育立场。",
         related=[("装饰规则", "../terms/grammar-of-ornament-concept.md"), ("萨默利艺术产品公司", "../institutions/summerly-art-manufactures.md")]),

    # ---------- T2 萨默利艺术产品公司 ----------
    dict(slug="henry-cole", type="person", sub_type="other", title="亨利·科尔",
         name_en="Henry Cole", dim=D4, topic=T2, section="费列克斯·萨默利的艺术产品公司",
         desc_zh="英国公务员与设计改革者，曾就职档案局，委任重启设计学校计划，创办《设计与制造学报》、倡议年度展览并策办1851年世博会。",
         desc_en="British civil servant and design reformer who revived the design schools, founded the Journal of Design and Manufactures and led the 1851 Exhibition.",
         fields=[("birth_death", "1808—1882年"),
                 ("occupation", "英国公务员、设计改革者"),
                 ("career", "曾就职于档案局，并在此开始他的行政生涯，因而对于改组计划方面很在行"),
                 ("role", "他被委任重启开办设计学校的计划"),
                 ("stance", "他希望保持现有体系并做出进一步的改善")],
         ev=[("birth_death", 29, "英国公务员亨利·科尔（1808—1882年）", "basic_fact"),
             ("career", 29, "曾就职于档案局，并在此开始他的行政生涯，因而对于改组计划方面很在行", "source_claim"),
             ("role", 29, "他被委任重启开办设计学校的计划", "source_claim"),
             ("stance", 29, "他希望保持现有体系并做出进一步的改善", "source_claim")],
         claims=[("role", "受命重启设计学校计划", "supported", "原文逐字支持"),
                 ("stance", "改革立场为保持体系并改进", "supported", "原文逐字支持")],
         limits="笔名费列克斯·萨默利另作人物卡，避免同一人多卡；此卡记其公务员与改革者身份。",
         related=[("费列克斯·萨默利", "../persons/felix-summerly.md"), ("万国工业博览会", "../events/great-exhibition-1851-source.md")]),

    dict(slug="felix-summerly", type="person", sub_type="other", title="费列克斯·萨默利（科尔笔名）",
         name_en="Felix Summerly (Cole's pseudonym)", dim=D4, topic=T2, section="费列克斯·萨默利的艺术产品公司",
         desc_zh="亨利·科尔的化名，用于创作含知名艺术家插图的幼儿图书与圣诞贺卡，并以此名创办萨默利艺术产品公司。",
         desc_en="Henry Cole's pseudonym for children's books with notable artists' illustrations, a Christmas card and the Art Manufactures company.",
         fields=[("identity", "他化名费列克斯·萨默利（Felix Summerly）"),
                 ("books", "创作了一系列包含知名艺术家绘制插图的幼儿图书"),
                 ("christmas_card", "他还制作了第一张圣诞节贺卡"),
                 ("card_artist", "并由艺术家约翰·考克特·霍斯利（John Callcott Horsley, 1817—1903年）设计插图")],
         ev=[("identity", 31, "他化名费列克斯·萨默利（Felix Summerly）创作了一系列包含知名艺术家绘制插图的幼儿图书", "basic_fact"),
             ("christmas_card", 31, "他还制作了第一张圣诞节贺卡", "source_claim"),
             ("card_artist", 31, "并由艺术家约翰·考克特·霍斯利（John Callcott Horsley, 1817—1903年）设计插图", "basic_fact")],
         claims=[("christmas_card", "第一张圣诞贺卡为科尔以笔名制作", "supported", "原文逐字支持")],
         limits="「第一张」为原文表述，照录；圣诞卡因饮酒画面引发争议，未单列。",
         related=[("亨利·科尔", "../persons/henry-cole.md"), ("萨默利艺术产品公司", "../institutions/summerly-art-manufactures.md")]),

    dict(slug="cole-tea-service", type="work", sub_type="product", title="科尔日用茶具（1846）",
         name_en="Cole's Domestic Tea Service (1846)", dim=D3, topic=T2, section="费列克斯·萨默利的艺术产品公司",
         desc_zh="科尔1846年为艺术协会竞赛设计的素白骨瓷茶具，无外在装饰，造型取希腊广口水壶，由明顿以科尔为名生产。",
         desc_en="Cole's 1846 plain white bone-china tea service for a Society of Arts competition, with Greek hydria-like jug and no applied ornament, made by Minton.",
         fields=[("object_name", "日用茶具"),
                 ("date", "1846年"),
                 ("medium", "素白色骨瓷"),
                 ("design_principle", "体现出他崇尚简约的理念和风格"),
                 ("ornament", "它们没有外在装饰"),
                 ("manufacturer", "明顿（Minton）")],
         ev=[("date", 35, "他在1846年为参加艺术协会（Society of Arts）举办的竞赛而设计的日用茶具", "basic_fact"),
             ("medium", 35, "在对茶壶、碗、杯子、碟子和奶壶的素白色骨瓷设计上", "basic_fact"),
             ("design_principle", 35, "体现出他崇尚简约的理念和风格", "source_claim"),
             ("ornament", 35, "但与博尔顿和威治伍德早期设计的不同之处在于它们没有外在装饰", "source_claim"),
             ("manufacturer", 35, "科尔说服了著名的瓷器制造商明顿（Minton）以他为名生产这套茶具", "basic_fact")],
         claims=[("design_principle", "以素白无装饰体现简约", "supported", "原文逐字支持"),
                 ("ornament", "与博尔顿、威治伍德早期设计不同：无外加装饰", "supported", "原文逐字支持")],
         limits="公羊头壶把与动物头壶嘴为原文描述；「销售非常理想」为叙述性评价，未作事实判。",
         related=[("亨利·科尔", "../persons/henry-cole.md"), ("明顿", "../institutions/minton.md")],
         relations=[rel("manufactured_by", "../institutions/minton.md", "institution", "key_institution", 35,
                        "科尔说服了著名的瓷器制造商明顿（Minton）以他为名生产这套茶具",
                        "原文直书明顿以科尔为名生产，按 work→institution 记制造商；年代为1846年。", confidence="high")]),

    dict(slug="minton", type="institution", sub_type="professional_association", title="明顿（Minton）",
         name_en="Minton", dim=D2, topic=T2, section="费列克斯·萨默利的艺术产品公司",
         desc_zh="英国瓷器制造商，1846年以科尔为名生产其素白骨瓷茶具。",
         desc_en="British porcelain manufacturer that produced Cole's white bone-china tea service in his name in 1846.",
         fields=[("type", "瓷器制造商"),
                 ("production", "科尔说服了著名的瓷器制造商明顿（Minton）以他为名生产这套茶具")],
         ev=[("type", 35, "著名的瓷器制造商明顿（Minton）", "basic_fact"),
             ("production", 35, "以他为名生产这套茶具，后来的销售情况非常理想", "source_claim")],
         claims=[("production", "为科尔生产茶具", "supported", "原文逐字支持")],
         limits="销售情况为原文评价，未作事实判。",
         related=[("科尔日用茶具", "../works/cole-tea-service.md")]),

    dict(slug="summerly-art-manufactures", type="institution", sub_type="professional_association", title="萨默利艺术产品公司（1847）",
         name_en="Summerly's Art Manufactures (1847)", dim=D4, topic=T2, section="费列克斯·萨默利的艺术产品公司",
         desc_zh="科尔1847年创建的英国最早设计公司之一，旨在重扬「将最好的艺术与日常用具结合」的传统，联系学院派画家与制造商共同生产。",
         desc_en="One of Britain's earliest design companies, founded by Cole in 1847 to join the best art to everyday objects, linking academicians with manufacturers.",
         fields=[("founded", "1847年"),
                 ("mission", "希望借此机会重扬“将最好的艺术与日常用具结合起来”的古老而优秀的传统"),
                 ("network", "联系了一批广受尊敬的学院派画家和雕塑家"),
                 ("model", "他很可能借鉴了约书亚·威治伍德早先与罗伯特·亚当和约翰·弗拉克斯曼的联合创作形式")],
         ev=[("founded", 37, "1847年，科尔创建了英国最早的设计公司之一——萨默利艺术产品公司", "basic_fact"),
             ("mission", 37, "希望借此机会重扬“将最好的艺术与日常用具结合起来”的古老而优秀的传统", "source_claim"),
             ("network", 37, "联系了一批广受尊敬的学院派画家和雕塑家", "source_claim"),
             ("model", 37, "他很可能借鉴了约书亚·威治伍德早先与罗伯特·亚当和约翰·弗拉克斯曼的联合创作形式", "source_claim")],
         claims=[("model", "原文用「很可能」推测借鉴威治伍德模式，保留不确定", "partial", "原文含「很可能」"),
                 ("mission", "以艺术与日常用具结合为宗旨", "supported", "原文逐字支持")],
         limits="「很可能借鉴」照录为推测，不写成确定的承袭关系。",
         related=[("费列克斯·萨默利", "../persons/felix-summerly.md"), ("威廉·戴斯", "../persons/william-dyce.md")]),

    dict(slug="redgrave-summerly-mug", type="work", sub_type="product", title="瑞德格瑞福马克杯（1848）",
         name_en="Redgrave's Summerly Mug (1848)", dim=D3, topic=T2, section="费列克斯·萨默利的艺术产品公司",
         desc_zh="瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯，1865年才投入生产，规避历史上已有的风格。",
         desc_en="A mug designed in 1848 for Summerly's Art Manufactures by Redgrave, put into production only in 1865, avoiding historicist styles.",
         fields=[("object_name", "马克杯"),
                 ("designer", "理查德·瑞德格瑞福（Richard Redgrave）"),
                 ("design_note", "它规避了历史上已经存在"),
                 ("designed_year", "1848年"),
                 ("produced_year", "1865年才投入生产")],
         ev=[("designer", 39, "瑞德格瑞福1848年为萨默利艺术产品公司设计的马克杯", "basic_fact"),
             ("produced_year", 39, "在1865年才投入生产", "basic_fact"),
             ("design_note", 39, "它规避了历史上已经存在", "source_claim")],
         claims=[("produced_year", "设计1848年、投产1865年，两时点并列", "supported", "原文逐字支持")],
         limits="L0039 句末「它规避了历史上已经存在」原文缺失，照录不补写。",
         related=[("萨默利艺术产品公司", "../institutions/summerly-art-manufactures.md"), ("理查德·瑞德格瑞福", "../persons/richard-redgrave.md")]),

    dict(slug="richard-redgrave", type="person", sub_type="other", title="理查德·瑞德格瑞福",
         name_en="Richard Redgrave", dim=D4, topic=T2, section="费列克斯·萨默利的艺术产品公司",
         desc_zh="英国艺术家，任《设计与制造学报》主编，为萨默利公司设计马克杯与洗礼仪式杯具图纸。",
         desc_en="British artist, editor of the Journal of Design and Manufactures, designer of a mug and baptismal cup drawings for Summerly's.",
         fields=[("birth_death", "1804—1888年"),
                 ("occupation", "艺术家、设计师"),
                 ("editor", "艺术家理查德·瑞德格瑞福作为杂志主编，在其有力领导下，杂志发行了三年"),
                 ("designs", "理查德·瑞德格瑞福负责原创图纸的绘制")],
         ev=[("birth_death", 37, "理查德·瑞德格瑞福（Richard Redgrave, 1804—1888年）", "basic_fact"),
             ("editor", 53, "艺术家理查德·瑞德格瑞福作为杂志主编，在其有力领导下，杂志发行了三年", "source_claim"),
             ("designs", 37, "理查德·瑞德格瑞福负责原创图纸的绘制", "source_claim")],
         claims=[("editor", "任《设计与制造学报》主编三年", "supported", "原文逐字支持")],
         limits="「有力领导」为原文评价。",
         related=[("《设计与制造学报》", "../publications/journal-of-design-and-manufactures.md"), ("萨默利艺术产品公司", "../institutions/summerly-art-manufactures.md")]),

    # ---------- T3 普金与哥特复兴 ----------
    dict(slug="augustus-pugin", type="person", sub_type="architect", title="奥古斯塔斯·威尔比·诺斯摩尔·普金",
         name_en="Augustus Welby Northmore Pugin", dim=D4, topic=T3, section="A. W. N. 普金与哥特风格的复兴",
         desc_zh="英国建筑师与设计师，提倡哥特风格的整体回归，强调建筑结构与装饰从属结构，1835年加入天主教。",
         desc_en="British architect and architect-designer who advocated the total return of Gothic, stressed structure over applied ornament, and converted to Catholicism in 1835.",
         fields=[("birth_death", "1812—1852年"),
                 ("occupation", "建筑师"),
                 ("stance", "却提倡哥特风格的整体回归，原因是他认为从高耸的哥特式天主教堂提炼出的建筑形式蕴藏着精神内涵"),
                 ("structure", "相反，普金强调的是建筑结构的重要性，并且主张装饰应被用来丰富结构而不是简单充当装饰的功能"),
                 ("religion", "1835年，普金加入天主教")],
         ev=[("birth_death", 43, "奥古斯塔斯·威尔比·诺斯摩尔·普金（Augustus Welby Northmore Pugin, 1812—1852年）", "basic_fact"),
             ("stance", 43, "却提倡哥特风格的整体回归，原因是他认为从高耸的哥特式天主教堂提炼出的建筑形式蕴藏着精神内涵", "source_claim"),
             ("structure", 43, "相反，普金强调的是建筑结构的重要性，并且主张装饰应被用来丰富结构而不是简单充当装饰的功能", "source_claim"),
             ("religion", 43, "1835年，普金加入天主教", "basic_fact")],
         claims=[("structure", "装饰应丰富结构而非充当装饰", "supported", "原文逐字支持"),
                 ("stance", "主张哥特风格整体回归", "supported", "原文逐字支持")],
         limits="「哥特 式风格」跨图注合并，L0052+L0059；未把其宗教立场与风格主张作因果推断。",
         related=[("《对照》", "../publications/contrasts-pugin.md"), ("议会大厦", "../works/houses-of-parliament.md")]),

    dict(slug="contrasts-pugin", type="publication", sub_type="monograph", title="《对照》（Contrasts, 1836）",
         name_en="Contrasts (1836)", dim=D4, topic=T3, section="A. W. N. 普金与哥特风格的复兴",
         desc_zh="普金1836年出版的蚀刻版画合集，对比中世纪城镇与现代工业城市的优点。",
         desc_en="A collection of etchings published by Pugin in 1836 contrasting medieval towns with modern industrial cities.",
         fields=[("title", "《对 照》（Contrasts）"),
                 ("year", "1836年"),
                 ("content", "对中世纪城镇与现代工业城市的优点进行了对比")],
         ev=[("title", 45, "1836年，普金出版了一本蚀刻版画合集《对 照》（Contrasts）", "basic_fact"),
             ("content", 45, "对中世纪城镇与现代工业城市的优点进行了对比", "source_claim")],
         claims=[("content", "以版画对比中世纪与现代工业城市", "supported", "原文逐字支持")],
         limits="书名中的空格「对 照」照录。",
         related=[("奥古斯塔斯·普金", "../persons/augustus-pugin.md")],
         relations=[rel("authored_by", "../persons/augustus-pugin.md", "person", "key_person", 45,
                        "1836年，普金出版了一本蚀刻版画合集《对 照》（Contrasts）",
                        "原文直书普金出版，按 publication→person 记作者。", confidence="high")]),

    dict(slug="true-principles-pointed-architecture", type="publication", sub_type="monograph",
         title="《尖顶或基督教建筑的真正原理》（1841）",
         name_en="The True Principles of Pointed or Christian Architecture (1841)", dim=D4, topic=T3,
         section="A. W. N. 普金与哥特风格的复兴",
         desc_zh="普金1841年著作，明确主张以中世纪形式为当代建筑和装饰艺术源泉，阐明材料本质与建筑细节结构关系。",
         desc_en="Pugin's 1841 book arguing for medieval forms as the source of contemporary architecture and ornament, clarifying material nature and structural detail.",
         fields=[("year", "1841年"),
                 ("claim", "他清楚地表明了将中世纪的形式作为当代建筑和装饰艺术源泉的主张"),
                 ("principles", "普金澄清了材料的本质，对于材料支撑的建筑细节和结构 之间的关系也做出了中肯的说明"),
                 ("scope", "他相信，建筑室内设计和外观形态应该与建筑的目的相一致")],
         ev=[("year", 45, "在普金1841年出版的《尖顶或基督教建筑的真正原理》", "basic_fact"),
             ("claim", 45, "他清楚地表明了将中世纪的形式作为当代建筑和装饰艺术源泉的主张", "source_claim"),
             ("principles", 45, "普金澄清了材料的本质", "source_claim"),
             ("scope", 45, "他相信，建筑室内设计和外观形态应该与建筑的目的相一致", "source_claim")],
         claims=[("claim", "以中世纪形式为当代设计源泉", "supported", "原文逐字支持")],
         limits="原文称该书「并没有明确地提倡哥特式建筑的回归」，与整体回归主张并列照录。",
         related=[("奥古斯塔斯·普金", "../persons/augustus-pugin.md")],
         relations=[rel("authored_by", "../persons/augustus-pugin.md", "person", "key_person", 45,
                        "在普金1841年出版的《尖顶或基督教建筑的真正原理》",
                        "原文直书普金出版，按 publication→person 记作者。", confidence="high")]),

    dict(slug="houses-of-parliament", type="work", sub_type="product", title="议会大厦（哥特复兴）",
         name_en="Houses of Parliament (Gothic Revival)", dim=D3, topic=T3, section="A. W. N. 普金与哥特风格的复兴",
         desc_zh="查尔斯·巴里爵士与普金合作设计的哥特复兴风格建筑，1837年始建、1860年完工，普金负责正面哥特式装潢与上议院室内。",
         desc_en="Gothic Revival building designed by Sir Charles Barry with Pugin; begun 1837, finished 1860, with Pugin's front ornament and Upper House interior.",
         fields=[("object_name", "议会大厦（Houses of Parliament）"),
                 ("designers", "查尔斯·巴里爵士（Sir Charles Barry）与普金合作设计"),
                 ("period", "始建于1837年，但直到1860年才完工"),
                 ("pugin_part", "当年普金所负责的部分很可能是建筑正面的哥特式装潢，以及上议院的室内装修部分")],
         ev=[("designers", 49, "查尔斯·巴里爵士（Sir Charles Barry）与普金合作设计了哥特复兴风格的议会大厦", "basic_fact"),
             ("period", 49, "议会大厦始建于1837年，但直到1860年才完工，即普金辞世之后", "basic_fact"),
             ("pugin_part", 49, "当年普金所负责的部分很可能是建筑正面的哥特式装潢", "source_claim")],
         claims=[("pugin_part", "原文用「很可能」述普金负责范围，保留不确定", "partial", "原文含「很可能」")],
         limits="未把巴里的设计 URL 建卡；普金负责范围照录推测语气。",
         related=[("奥古斯塔斯·普金", "../persons/augustus-pugin.md")],
         relations=[rel("created_by", "../persons/augustus-pugin.md", "person", "key_person", 49,
                        "查尔斯·巴里爵士（Sir Charles Barry）与普金合作设计了哥特复兴风格的议会大厦",
                        "原文直书普金合作设计，按 work→person 记创作者；巴里为共同设计者，未单列卡。", confidence="high")]),

    dict(slug="pugin-liturgical-craft", type="work", sub_type="product", title="普金礼拜仪式与金属工艺",
         name_en="Pugin's Liturgical and Metal Craft", dim=D2, topic=T3, section="A. W. N. 普金与哥特风格的复兴",
         desc_zh="普金设计的祭坛布、彩色玻璃、烛台、圣餐杯等弥撒用具，以及与约翰·哈德曼合办的金属工艺品加工厂产品。",
         desc_en="Pugin's mass vessels—altar cloths, stained glass, candlesticks, chalices—and metalwork from his partnership with John Hardman.",
         fields=[("object_name", "礼拜仪式用具与金属工艺"),
                 ("liturgical", "他设计了很多与弥撒有关的仪式用具，如祭坛布、教堂的彩色玻璃、烛台、圣餐杯等等"),
                 ("metalwork", "他与约翰·哈德曼（John Hardman）合伙开办了一家面向普通大众销售的金属工艺品加工厂"),
                 ("small_elements", "还包括许多建筑上的小型元素，比如锁、铰链和钉子")],
         ev=[("liturgical", 43, "他设计了很多与弥撒有关的仪式用具，如祭坛布、教堂的彩色玻璃、烛台、圣餐杯等等", "source_claim"),
             ("metalwork", 47, "他与约翰·哈德曼（John Hardman）合伙开办了一家面向普通大众销售的金属工艺品加工厂", "source_claim"),
             ("small_elements", 47, "还包括许多建筑上的小型元素，比如锁、铰链和钉子", "source_claim")],
         claims=[("metalwork", "与哈德曼合伙办金属工艺厂", "supported", "原文逐字支持")],
         limits="合作者哈德曼未单列人物卡。",
         related=[("奥古斯塔斯·普金", "../persons/augustus-pugin.md")]),

    # ---------- T4 森佩尔与琼斯理论 ----------
    dict(slug="gottfried-semper", type="person", sub_type="architect", title="戈特弗里德·森佩尔",
         name_en="Gottfried Semper", dim=D4, topic=T4, section="戈特弗里德·森佩尔的理论",
         desc_zh="德国建筑师与理论家，1849年因革命活动被驱离出德国，赴伦敦协助科尔设计教育，主张风格源于产品功能的基本原型。",
         desc_en="German architect and theorist expelled in 1849, who aided Cole in London and argued that style should evolve from functional prototypes.",
         fields=[("birth_death", "1803—1879年"),
                 ("occupation", "德国建筑师和理论家"),
                 ("exile", "森佩尔因为参与革命活动在1849年被驱离出德国"),
                 ("role", "在伦敦，他的兴趣从建筑转向应 用艺术，并与科尔的圈子有了交集"),
                 ("theory", "主张风格的来源并非历史，而应当由产品功能所需的基本原型演化 而来")],
         ev=[("birth_death", 79, "戈特弗里德·森佩尔（Gottfried Semper, 1803—1879年）", "basic_fact"),
             ("exile", 79, "森佩尔因为参与革命活动在1849年被驱离出德国", "basic_fact"),
             ("role", 79, "在伦敦，他的兴趣从建筑转向应 用艺术，并与科尔的圈子有了交集", "source_claim"),
             ("theory", 81, "主张风格的来源并非历史，而应当由产品功能所需的基本原型演化 而来", "source_claim")],
         claims=[("theory", "风格应自主功能原型演化而非取自历史", "supported", "原文逐字支持")],
         limits="「兴趣从建筑转向应用艺术」照录；1855年离英任苏黎世教职见原文。",
         related=[("亨利·科尔", "../persons/henry-cole.md"), ("克里斯托弗·德雷瑟", "../persons/christopher-dresser.md")]),

    dict(slug="owen-jones", type="person", sub_type="architect", title="欧文·琼斯",
         name_en="Owen Jones", dim=D4, topic=T4, section="欧文·琼斯与《装饰法则》",
         desc_zh="英国建筑师、设计师与理论家，科尔圈中好友，1856年出版《装饰法则》，主张装饰源自建筑、立足普世立场。",
         desc_en="British architect, designer and theorist in Cole's circle, author of The Grammar of Ornament (1856), who held ornament to derive from architecture.",
         fields=[("birth_death", "1809—1874年"),
                 ("occupation", "建筑师、设计师和理论家"),
                 ("relationship", "也是科尔的圈中好友"),
                 ("core_theory", "琼斯的首要观点是装饰源自建筑")],
         ev=[("birth_death", 87, "建筑师、设计师和理论家欧文·琼斯（1809—1874年）", "basic_fact"),
             ("relationship", 87, "也是科尔的圈中好友", "source_claim"),
             ("core_theory", 93, "琼斯的首要观点是装饰源自建筑", "source_claim")],
         claims=[("core_theory", "装饰源自建筑", "supported", "原文逐字支持")],
         limits="字段名保留原文「首要观点」语义；格罗皮乌斯赞同为原文叙述，未建跨章承袭。",
         related=[("《装饰法则》", "../publications/grammar-of-ornament-book.md"), ("戈特弗里德·森佩尔", "../persons/gottfried-semper.md")]),

    dict(slug="grammar-of-ornament-book", type="publication", sub_type="monograph", title="《装饰法则》（The Grammar of Ornament, 1856）",
         name_en="The Grammar of Ornament (1856)", dim=D1, topic=T4, section="欧文·琼斯与《装饰法则》",
         desc_zh="欧文·琼斯1856年著作，收录112幅平版彩页、逾2400幅装饰设计案例，含37项设计原则，主张普世装饰立场。",
         desc_en="Owen Jones's 1856 book: 112 lithographic colour plates, over 2,400 ornament examples and 37 principles, taking a universal view of ornament.",
         fields=[("year", "1856年"),
                 ("plates", "收纳了112幅平版印刷的彩页"),
                 ("examples", "其中有超过2,400幅装饰设计案例"),
                 ("principles", "你必须先读完书中的37项设计原则"),
                 ("stance", "他把装饰需求看作是一种所有社会都具备的属性特征")],
         ev=[("year", 87, "他在1856年《装饰法则》（The Grammar of Ornament）中的论述则更为温和", "basic_fact"),
             ("plates", 89, "《装饰法则》收纳了112幅平版印刷的彩页", "basic_fact"),
             ("examples", 89, "其中有超过2,400幅装饰设计案例", "source_claim"),
             ("principles", 91, "你必须先读完书中的37项设计原则", "source_claim"),
             ("stance", 91, "他把装饰需求看作是一种所有社会都具备的属性特征", "source_claim")],
         claims=[("stance", "以普世立场看待装饰，拒绝文化等级划分", "supported", "原文逐字支持"),
                 ("principles", "37项设计原则为进入插图前的必读", "supported", "原文逐字支持")],
         limits="原文称书中「野蛮部落」用语为琼斯武断称谓，照录不采纳该价值判断。",
         related=[("欧文·琼斯", "../persons/owen-jones.md"), ("装饰规则（概念）", "../terms/grammar-of-ornament-concept.md")],
         relations=[rel("authored_by", "../persons/owen-jones.md", "person", "key_person", 87,
                        "他在1856年《装饰法则》（The Grammar of Ornament）中的论述则更为温和",
                        "原文直书琼斯在书中论述，按 publication→person 记作者。", confidence="high")]),

    dict(slug="ornament-from-architecture-principle", type="term", sub_type="design_principle", title="装饰源自建筑原则",
         name_en="Ornament Derives from Architecture", dim=D4, topic=T4, section="欧文·琼斯与《装饰法则》",
         desc_zh="琼斯首要原则：装饰源自建筑；装饰应适宜、合比例、和谐，并与森佩尔「装饰不能脱离被装饰对象」相通。",
         desc_en="Jones's first principle: ornament derives from architecture and should be fit, proportional and harmonious, akin to Semper's view.",
         fields=[("term_original", "装饰源自建筑"),
                 ("criteria", "所有的装饰都应该“适宜、合乎比例、和谐，只有综合这些属性才能达到稳定状态”"),
                 ("semper_echo", "这一观点在某种程度上与森佩尔早先的观点“装饰品不能脱离被装饰对象而存在”有共通之处")],
         ev=[("term_original", 93, "琼斯的首要观点是装饰源自建筑", "basic_fact"),
             ("criteria", 93, "所有的装饰都应该“适宜、合乎比例、和谐，只有综合这些属性才能达到稳定状态”", "source_claim"),
             ("semper_echo", 93, "这一观点在某种程度上与森佩尔早先的观点“装饰品不能脱离被装饰对象而存在”有共通之处", "source_claim")],
         claims=[("criteria", "适宜、合比例、和谐三属性的综合", "supported", "原文逐字支持")],
         limits="格罗皮乌斯赞同与包豪斯宣言为原文跨时代叙述，照录不建承袭关系。",
         related=[("《装饰法则》", "../publications/grammar-of-ornament-book.md"), ("戈特弗里德·森佩尔", "../persons/gottfried-semper.md")]),

    # ---------- T5 德雷瑟 ----------
    dict(slug="christopher-dresser", type="person", sub_type="other", title="克里斯托弗·德雷瑟",
         name_en="Christopher Dresser", dim=D3, topic=T5, section="克里斯托弗 · 德雷瑟的艺术",
         desc_zh="英国19世纪晚期重要「艺术产品」设计师，兼具绘画技艺与植物学素养，为小型制造商设计中产阶层产品。",
         desc_en="Leading late-19th-century British 'art product' designer combining drawing skill with botany, designing for small manufacturers serving the middle class.",
         fields=[("birth_death", "1834—1904年"),
                 ("education", "1847年，13岁的德雷瑟进入伦敦的老艺术学校"),
                 ("botany", "而且获得德国耶拿（Jena）大学颁发的荣誉博士学位"),
                 ("nickname", "德雷瑟有时被称为是“艺术界的植物学家”（art-botanist）"),
                 ("clients", "他的客户群体是广大的小型制造商，他们为中产阶层提供富有美学价值的产品")],
         ev=[("birth_death", 99, "克里斯托弗·德雷瑟（1834—1904年）", "basic_fact"),
             ("education", 101, "1847年，13岁的德雷瑟进入伦敦的老艺术学校", "basic_fact"),
             ("botany", 101, "而且获得德国耶拿（Jena）大学颁发的荣誉博士学位", "basic_fact"),
             ("nickname", 101, "德雷瑟有时被称为是“艺术界的植物学家”（art-botanist）", "source_claim"),
             ("clients", 103, "他的客户群体是广大的小型制造商，他们为中产阶层提供富有美学价值的产品", "source_claim")],
         claims=[("nickname", "「艺术界的植物学家」为原文称谓", "supported", "原文逐字支持"),
                 ("clients", "面向小型制造商与中产市场", "supported", "原文逐字支持")],
         limits="其植物学图书与教学见原文，未逐条建卡；「现代风格鼻祖」为原文评价，另见相关卡。",
         related=[("德雷瑟镀镍银茶具", "../works/dresser-nickel-silver-tea-service.md"), ("戈特弗里德·森佩尔", "../persons/gottfried-semper.md")]),

    dict(slug="dresser-nickel-silver-tea-service", type="work", sub_type="product", title="德雷瑟镀镍银茶具（1880）",
         name_en="Dresser's Nickel-Silver Tea Service (1880)", dim=D2, topic=T5, section="克里斯托弗 · 德雷瑟的艺术",
         desc_zh="1880年詹姆斯·迪克森公司生产的电镀茶具，由圆润茶壶、奶壶、糖碗组成，壶嘴壶盖把手多样可选，把手角度从使用功能出发。",
         desc_en="An 1880 electroplated tea service by James Dixon & Sons, with rounded pieces and interchangeable parts, designed from functional use.",
         fields=[("object_name", "镀镍银茶具"),
                 ("year", "1880年"),
                 ("manufacturer", "詹姆斯·迪克森公司（James Dixon & Sons）"),
                 ("medium", "电镀（镀银工艺）"),
                 ("design_method", "更重要的是德雷瑟从使用功能出发对把手角度做出周全考虑的精神"),
                 ("theory", "产品的外形也是根据他在《装饰艺术》中所提及的顺应性理论设计而成")],
         ev=[("year", 109, "1880年，他们生产出一套电镀茶具（图9.04）", "basic_fact"),
             ("manufacturer", 109, "德雷瑟还为谢菲尔德的詹姆斯·迪克森公司（James Dixon & Sons）工作过", "basic_fact"),
             ("medium", 109, "这种工艺相比银质材料降低了产品价格", "source_claim"),
             ("design_method", 109, "更重要的是德雷瑟从使用功能出发对把手角度做出周全考虑的精神", "source_claim"),
             ("theory", 109, "产品的外形也是根据他在《装饰艺术》中所提及的顺应性理论设计而成", "source_claim")],
         claims=[("design_method", "从使用功能出发设计把手角度", "supported", "原文逐字支持"),
                 ("medium", "电镀工艺降低产品价格", "supported", "原文逐字支持")],
         limits="「顺应性理论」为原文表述，未展开定义。",
         related=[("克里斯托弗·德雷瑟", "../persons/christopher-dresser.md"), ("休金与希思葡萄酒壶", "../works/dresser-hukin-wine-jug.md")],
         relations=[rel("manufactured_by", "../institutions/james-dixon-and-sons.md", "institution", "key_institution", 109,
                        "德雷瑟还为谢菲尔德的詹姆斯·迪克森公司（James Dixon & Sons）工作过",
                        "原文直书1880年「他们生产出一套电镀茶具」，按 work→institution 记制造商；年代1880年。", confidence="high")]),

    dict(slug="dresser-hukin-wine-jug", type="work", sub_type="product", title="德雷瑟敞口葡萄酒壶（1879—1881）",
         name_en="Dresser's Open Wine Jug (1879–1881)", dim=D2, topic=T5, section="克里斯托弗 · 德雷瑟的艺术",
         desc_zh="德雷瑟为休金与希思公司设计的敞口葡萄酒壶，玻璃容器弧线与电镀金属壶嘴、手柄托和乌木手柄结合。",
         desc_en="Dresser's open wine jug for Hukin & Heath, combining glass curves with electroplated metal spout, handle mount and ebony grip.",
         fields=[("object_name", "敞口葡萄酒壶"),
                 ("period", "从1879年到1881年"),
                 ("manufacturer", "休金和希思公司（Hukin & Heath）"),
                 ("medium", "玻璃与电镀金属、乌木结合")],
         ev=[("period", 109, "从1879年到1881年，他为伯明翰玻璃制品生产商休金和希思公司（Hukin & Heath）设计了敞口葡萄酒壶", "basic_fact"),
             ("medium", 109, "酒壶将玻璃容器的优雅弧线与电镀处理的金属壶嘴、手柄托和乌木手柄完美结合为一体", "source_claim")],
         claims=[("medium", "玻璃与电镀金属、乌木结合", "supported", "原文逐字支持")],
         limits="「优雅」「完美结合」为原文评价，照录。",
         related=[("克里斯托弗·德雷瑟", "../persons/christopher-dresser.md"), ("德雷瑟镀镍银茶具", "../works/dresser-nickel-silver-tea-service.md")]),

    dict(slug="modern-ornamentation", type="publication", sub_type="monograph", title="《现代装饰品》（Modern Ornamentation）",
         name_en="Modern Ornamentation", dim=D4, topic=T5, section="克里斯托弗 · 德雷瑟的艺术",
         desc_zh="德雷瑟1886年著作，其中写明日本艺术、建筑和手工艺研究对其简洁设计风格的影响。",
         desc_en="Dresser's 1886 book in which he wrote of the influence of Japanese art, architecture and craft on his simpler style.",
         fields=[("year", "1886年"),
                 ("claim", "直到1886年，他才将此写于《现代装饰品》（Modern Ornamentation）中"),
                 ("japan", "他在1876年作为英国政府的代表出访日本")],
         ev=[("year", 111, "直到1886年，他才将此写于《现代装饰品》（Modern Ornamentation）中", "basic_fact"),
             ("japan", 111, "他在1876年作为英国政府的代表出访日本", "basic_fact")],
         claims=[("japan", "1876年以英国政府代表身份访日", "supported", "原文逐字支持")],
         limits="原文用「很可能影响了」述日本研究对其风格的作用，照录不写成确定因果。",
         related=[("克里斯托弗·德雷瑟", "../persons/christopher-dresser.md")],
         relations=[rel("authored_by", "../persons/christopher-dresser.md", "person", "key_person", 111,
                        "直到1886年，他才将此写于《现代装饰品》（Modern Ornamentation）中",
                        "原文直书德雷瑟写于该书，按 publication→person 记作者。", confidence="high")]),

    dict(slug="dresser-modern-pioneer-limit", type="term", sub_type="concept", title="德雷瑟「现代风格鼻祖」说之限定",
         name_en="Dresser as 'Proto-Modernist': A Qualification", dim=D4, topic=T5, section="克里斯托弗 · 德雷瑟的艺术",
         desc_zh="原文称德雷瑟常被誉现代风格鼻祖，但明言其作品不是新风格先驱，而是森佩尔、琼斯思想与功能形式思考的产物。",
         desc_en="Though often called a proto-modernist, the text says his work was not a new style's precursor but the product of Semper's and Jones's ideas.",
         fields=[("term_original", "现代风格的鼻祖"),
                 ("qualification", "它们并不能算做新设计风格的先驱"),
                 ("sources_of_style", "相反，它们是森佩尔和琼斯设计思想的产物，也是德雷瑟自己对产品功能和形式之间关系的思考结晶")],
         ev=[("term_original", 109, "常被誉为现代风格的鼻祖", "source_claim"),
             ("qualification", 113, "但它们并不能算做新设计风格的先驱", "source_claim"),
             ("sources_of_style", 113, "相反，它们是森佩尔和琼斯设计思想的产物", "source_claim")],
         claims=[("qualification", "原文明确否定「先驱」说，保留两面", "supported", "原文逐字支持")],
         limits="两种说法并列不调和，不将其升格为定论。",
         related=[("克里斯托弗·德雷瑟", "../persons/christopher-dresser.md"), ("戈特弗里德·森佩尔", "../persons/gottfried-semper.md")]),

    # ---------- T6 自行车革命 ----------
    dict(slug="rover-safety-bicycle", type="work", sub_type="product", title="安全漫游者自行车（1885）",
         name_en="Rover Safety Bicycle (1885)", dim=D3, topic=T6, section="自行车革命",
         desc_zh="斯塔里与萨顿公司1885年推出的安全自行车，以前后相似轮子、靠背座椅、车把与链传动取代便士法辛车。",
         desc_en="The 1885 safety bicycle by Starley & Sutton, with similar-sized wheels, back rest, handlebars and chain drive replacing the penny farthing.",
         fields=[("object_name", "“安全漫游者”自行车（the Rover Safety）"),
                 ("year", "1885 年"),
                 ("manufacturer", "坐落在考文垂的斯塔里与萨顿公司（Starley & Sutton）"),
                 ("designer", "约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）"),
                 ("key_features", "前后相似的轮子、靠背座椅、车把以及一根连接了前后轮的铰链"),
                 ("predecessor", "便士法辛车（penny farthing）")],
         ev=[("year", 117, "斯塔里与萨顿公司（Starley & Sutton）在 1885 年推出“安全漫游者”自行车（the Rover Safety）取代了“便士法辛车”", "basic_fact"),
             ("designer", 117, "现代自行车的原型，由约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）设计的“漫游者”（the Rover）", "source_claim"),
             ("key_features", 117, "新车的代表性特点主要有：前后相似的轮子、靠背座椅、车把以及一根连接了前后轮的铰链", "source_claim"),
             ("predecessor", 117, "在 1885 年推出“安全漫游者”自行车（the Rover Safety）取代了“便士法辛车”", "source_claim")],
         claims=[("key_features", "安全车以相似前后轮与链传动为特征", "supported", "原文逐字支持"),
                 ("designer", "原文称斯塔里设计「漫游者」为现代自行车原型", "supported", "原文逐字支持")],
         limits="L0117 开头「的标准」为原转写件断落，照录不补写；原文「铰链」指链条传动连接，未改写为「链条」；「取代便士法辛车」为跨 term/work 的叙述性演进，不建同质承袭边。",
         related=[("约翰·肯普·斯塔里", "../persons/john-kemp-starley.md"), ("充气轮胎", "../terms/pneumatic-tyre.md"), ("便士法辛车", "../terms/penny-farthing.md")]),

    dict(slug="penny-farthing", type="term", sub_type="concept", title="便士法辛车（penny farthing）",
         name_en="Penny Farthing", dim=D3, topic=T6, section="自行车革命",
         desc_zh="早期高轮车，前轮巨大、高座椅、骑行不安全，轮子像便士与法辛硬币并置，脚踏板焊在前轮上。",
         desc_en="The early high-wheel bicycle with a huge front wheel and high seat, unsafe to ride, pedals fixed to the front wheel.",
         fields=[("term_original", "便士法辛车（penny farthing）"),
                 ("design", "由于高轮车巨大的前轮和高座椅使得骑行非常不安全"),
                 ("name_origin", "它的轮子看起来就像是英国硬币“便士”（penny）和“法辛”（farthing）被放在一起"),
                 ("pedal", "脚踏板被焊在车子的前轮上")],
         ev=[("term_original", 117, "这就是人们所知的“便士法辛车”（penny farthing）", "basic_fact"),
             ("design", 117, "由于高轮车巨大的前轮和高座椅使得骑行非常不安全", "source_claim"),
             ("name_origin", 117, "顾名思义，它的轮子看起来就像是英国硬币“便士”（penny）和“法辛”（farthing）被放在一起", "source_claim"),
             ("pedal", 117, "脚踏板被焊在车子的前轮上", "source_claim")],
         claims=[("name_origin", "名称来自币值并置的视觉类比", "supported", "原文逐字支持"),
                 ("design", "高轮高座不安全", "supported", "原文逐字支持")],
         limits="「高轮车」与「便士法辛车」在原文中互用，按同一车型处理。",
         related=[("安全漫游者自行车", "../works/rover-safety-bicycle.md")]),

    dict(slug="john-kemp-starley", type="person", sub_type="other", title="约翰·肯普·斯塔里",
         name_en="John Kemp Starley", dim=D3, topic=T6, section="自行车革命",
         desc_zh="英国自行车设计者，设计「漫游者」原型与1885年安全漫游者自行车；其叔约翰·斯塔里1876年申请三轮车专利。",
         desc_en="British bicycle designer of the Rover prototype and the 1885 Rover Safety; his uncle John Starley patented a tricycle in 1876.",
         fields=[("birth_death", "1854—1901 年"),
                 ("achievement", "现代自行车的原型，由约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）设计的“漫游者”（the Rover）"),
                 ("uncle", "他的叔叔约翰·斯塔里（John Starley，生卒年不详）是一位纺织机械制造商")],
         ev=[("birth_death", 117, "约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）", "basic_fact"),
             ("achievement", 117, "由约翰·肯普·斯塔里（John Kemp Starley, 1854—1901 年）设计的“漫游者”（the Rover）", "source_claim"),
             ("uncle", 117, "他的叔叔约翰·斯塔里（John Starley，生卒年不详）是一位纺织机械制造商", "source_claim")],
         claims=[("achievement", "原文称其「漫游者」为现代自行车原型", "supported", "原文逐字支持")],
         limits="原文「在 18」为跨页断落（1876年三轮车专利），照录不补写。",
         related=[("安全漫游者自行车", "../works/rover-safety-bicycle.md")]),

    dict(slug="pneumatic-tyre", type="term", sub_type="concept", title="充气轮胎（1888）",
         name_en="Pneumatic Tyre", dim=D2, topic=T6, section="自行车革命",
         desc_zh="1888年贝尔法斯特的J. B. 邓禄普发明的自行车改进技术。",
         desc_en="A bicycle improvement invented in 1888 in Belfast by J. B. Dunlop.",
         fields=[("term_original", "充气轮胎"),
                 ("year", "1888 年"),
                 ("inventor", "J. B. 邓禄普（J. B. Dunlop, 1840—1921 年）"),
                 ("place", "贝尔法斯特（Belfast）")],
         ev=[("year", 117, "后来的改进还包括轻质车架以及 1888 年贝尔法斯特（Belfast）的 J. B. 邓禄普", "basic_fact"),
             ("inventor", 117, "J. B. 邓禄普（J. B. Dunlop, 1840—1921 年）发明的充气轮胎", "basic_fact")],
         claims=[("inventor", "邓禄普1888年发明充气轮胎", "supported", "原文逐字支持")],
         limits="原文并列「轻质车架」与充气轮胎为改进，未单列车架卡。",
         related=[("安全漫游者自行车", "../works/rover-safety-bicycle.md")]),

    # ---------- T7 造船与武器 ----------
    dict(slug="thames-ironworks", type="institution", sub_type="professional_association", title="泰晤士钢铁与造船公司",
         name_en="Thames Ironworks and Ship Building Company", dim=D3, topic=T7, section="造船与武器",
         desc_zh="成立于1857年，英国最大造船厂之一，设计建造商用船与皇家海军新式战船，分工细密。",
         desc_en="Founded 1857, one of Britain's largest shipyards, building merchant ships and new Royal Navy warships with a fine division of labour.",
         fields=[("founded", "成立于1857年"),
                 ("scale", "曾是英国最大的造船厂之一"),
                 ("division_of_labour", "军舰设计师完成设计后，由大批的木工、接合工、铁匠、画工和船帆索具装配工相互配合将船只制造出来")],
         ev=[("founded", 134, "泰晤士钢铁与造船公司（Thames Ironworks and Ship Building Company）成立于1857年", "basic_fact"),
             ("scale", 134, "曾是英国最大的造船厂之一", "source_claim"),
             ("division_of_labour", 134, "由大批的木工、接合工、铁匠、画工和船帆索具装配工相互配合将船只制造出来", "source_claim")],
         claims=[("division_of_labour", "军舰由设计师与多工种协作制造", "supported", "原文逐字支持")],
         limits="原文船厂组织细节未完整，照录不补写。",
         related=[("勇士号", "../works/hms-warrior.md"), ("阿姆斯特朗公司", "../institutions/wg-armstrong.md")]),

    dict(slug="hms-warrior", type="work", sub_type="product", title="英国皇家海军舰艇「勇士号」（1860）",
         name_en="HMS Warrior (1860)", dim=D3, topic=T7, section="造船与武器",
         desc_zh="1860年英国海军部下达的首项造船任务，铁制船身的三桅帆船；与「牛头人号」的成功引来各国海军订单。",
         desc_en="The Admiralty's first task to the yard in 1860: an iron-hulled three-masted sailing ship whose success brought foreign naval orders.",
         fields=[("object_name", "“勇士号”（HMS Warrior）"),
                 ("year", "1860年"),
                 ("material", "铁制船身的三桅帆船"),
                 ("orders", "“勇士号”和“牛头人号”的成功引来世界各地的海军舰船订单")],
         ev=[("year", 136, "英国海军部对造船厂下达的第一项生产任务是1860年的英国皇家海军舰艇“勇士号”（HMS Warrior）", "basic_fact"),
             ("material", 136, "这是一艘铁制船身的三桅帆船", "basic_fact"),
             ("orders", 136, "“勇士号”和“牛头人号”的成功引来世界各地的海军舰船订单", "source_claim")],
         claims=[("material", "以铁制船身为特征", "supported", "原文逐字支持")],
         limits="同段「牛头人号」「绝伦号」「敷岛号」为原文并列，未单列卡。",
         related=[("泰晤士钢铁与造船公司", "../institutions/thames-ironworks.md")],
         relations=[rel("manufactured_by", "../institutions/thames-ironworks.md", "institution", "key_institution", 136,
                        "英国海军部对造船厂下达的第一项生产任务是1860年的英国皇家海军舰艇“勇士号”（HMS Warrior）",
                        "原文直书海军部向造船厂下达任务，按 work→institution 记制造商；年代1860年。", confidence="high")]),

    dict(slug="wg-armstrong", type="institution", sub_type="professional_association", title="W. G. 阿姆斯特朗公司",
         name_en="W. G. Armstrong & Company", dim=D2, topic=T7, section="造船与武器",
         desc_zh="泰晤士钢铁公司的竞争对手，1847年成立，原产液压机器，1859年成功生产后膛装填野战加农炮。",
         desc_en="Rival of Thames Ironworks, founded 1847 as a hydraulic machinery maker; in 1859 produced a breech-loading field gun.",
         fields=[("founded", "成立于1847年"),
                 ("origin", "原先是一家生产液压机器的机械制造厂"),
                 ("gun", "到1859年，阿姆斯特朗公司成功生产出一门后膛装填野战加农炮"),
                 ("market", "从日本到美国，世界各处的军队竞相购买这种火炮")],
         ev=[("founded", 138, "该公司成立于1847年", "basic_fact"),
             ("origin", 138, "原先是一家生产液压机器的机械制造厂", "basic_fact"),
             ("gun", 138, "到1859年，阿姆斯特朗公司成功生产出一门后膛装填野战加农炮", "source_claim"),
             ("market", 138, "从日本到美国，世界各处的军队竞相购买这种火炮", "source_claim")],
         claims=[("gun", "1859年后膛装填野战炮成功生产", "supported", "原文逐字支持")],
         limits="原文称阿姆斯特朗为美国内战南北双方提供军火，照录不评论。",
         related=[("泰晤士钢铁与造船公司", "../institutions/thames-ironworks.md")]),

    # ---------- T8 大众传媒与印刷 ----------
    dict(slug="illustrated-london-news", type="publication", sub_type="monograph", title="《伦敦新闻画报》",
         name_en="The Illustrated London News", dim=D1, topic=T8, section="大众传媒的成长",
         desc_zh="自1842年开始每周发行的带插图周刊，伦敦第一份带插图周刊，推动木刻雕版组装线与艺术总监职位。",
         desc_en="A weekly illustrated paper from 1842, London's first of its kind, driving wood-engraving assembly lines and the art-director role.",
         fields=[("title", "《伦敦新闻画报》（The Illustrated London News）"),
                 ("start", "自1842年开始实现每周发行"),
                 ("status", "《伦敦新闻画报》却无疑是这座城市的第一份带插图周刊"),
                 ("impact", "这推动了木刻雕版制作组装线的诞生")],
         ev=[("title", 150, "《伦敦新闻画报》（The Illustrated London News）采用了一种更为激进的大规模发行方法", "basic_fact"),
             ("start", 150, "自1842年开始实现每周发行", "basic_fact"),
             ("status", 150, "《伦敦新闻画报》却无疑是这座城市的第一份带插图周刊", "source_claim"),
             ("impact", 152, "这推动了木刻雕版制作组装线的诞生", "source_claim")],
         claims=[("status", "原文称其为伦敦第一份带插图周刊", "supported", "原文逐字支持"),
                 ("impact", "图片需求推动木刻雕版组装线", "supported", "原文逐字支持")],
         limits="《便士杂志》（1832—1846）为伦敦更早周刊但不带插图，原文辨析照录。",
         related=[("艺术总监", "../terms/art-director.md"), ("木刻雕版组装线", "../procedures/wood-engraving-assembly-line.md")]),

    dict(slug="art-director", type="term", sub_type="concept", title="艺术总监（art director）",
         name_en="Art Director", dim=D4, topic=T8, section="大众传媒的成长",
         desc_zh="画报出版所需新职位，负责整个出版流程；1848年已有匿名英国出版商用此职位名招聘全职员工。",
         desc_en="A new position overseeing the whole publishing workflow; by 1848 an anonymous British publisher advertised the role full-time.",
         fields=[("term_original", "艺术总监"),
                 ("function", "这就引出了艺术总监这一需要 负责整个出版流程的新职位"),
                 ("origin", "只知道早在1848年，一位匿名英国出版商开始使用“艺术总监”的职位名来招聘全职员工"),
                 ("duties", "负责“监督指导出版社的图片准备工作，并可以为此工作投入全部精力”")],
         ev=[("term_original", 154, "这就引出了艺术总监这一需要 负责整个出版流程的新职位", "basic_fact"),
             ("function", 154, "负责整个出版流程的新职位", "source_claim"),
             ("origin", 154, "只知道早在1848年，一位匿名英国出版商开始使用“艺术总监”的职位名来招聘全职员工", "source_claim"),
             ("duties", 154, "负责“监督指导出版社的图片准备工作，并可以为此工作投入全部精力”", "source_claim")],
         claims=[("origin", "1848年已有该职位名的招聘记录", "supported", "原文逐字支持")],
         limits="原文称该职位如何演变为专业「目前仍不清楚」，照录不推断。",
         related=[("《伦敦新闻画报》", "../publications/illustrated-london-news.md"), ("《十九世纪工业艺术》", "../publications/industrial-art-nineteenth-century.md")]),

    dict(slug="wood-engraving-assembly-line", type="procedure", sub_type="manufacturing_process", title="木刻雕版制作组装线",
         name_en="Wood-Engraving Assembly Line", dim=D2, topic=T8, section="大众传媒的成长",
         desc_zh="画报图片需求推动的分工式木刻雕版生产，木刻工不再控制全工序，需与其他工匠合作。",
         desc_en="A divided wood-engraving workflow driven by illustrated-press demand; engravers no longer controlled the whole process.",
         fields=[("procedure_name", "木刻雕版制作组装线"),
                 ("cause", "大量的图画需要快速处理并赶在大众市场发行前完成所有工作"),
                 ("division", "木刻工再不能像托马斯·比威克当时那样控制整个绘画与雕刻工序，他们必须深化自己的专业技能")],
         ev=[("procedure_name", 152, "这推动了木刻雕版制作组装线的诞生", "basic_fact"),
             ("cause", 152, "大量的图画需要快速处理并赶在大众市场发行前完成所有工作", "source_claim"),
             ("division", 152, "木刻工再不能像托马斯·比威克当时那样控制整个绘画与雕刻工序", "source_claim")],
         claims=[("division", "木刻工从全工序控制转为分工协作", "supported", "原文逐字支持")],
         limits="与第 8 章比威克卡的分工史对照，按来源分卡不合并。",
         related=[("《伦敦新闻画报》", "../publications/illustrated-london-news.md"), ("托马斯·比威克", "../persons/thomas-bewick.md")]),

    dict(slug="industrial-art-nineteenth-century", type="publication", sub_type="monograph", title="《十九世纪工业艺术》",
         name_en="The Industrial Art of the Nineteenth Century", dim=D1, topic=T8, section="大众传媒的成长",
         desc_zh="马修·迪格比·怀亚特的两卷本作品集，收录水晶宫博览会产品图片，1851—1853年分部出版。",
         desc_en="Matthew Digby Wyatt's two-volume portfolio of Crystal Palace exhibits, issued in parts 1851–1853.",
         fields=[("title", "《十九世纪工业艺术》（The Industrial Art of the Nineteenth Century）"),
                 ("author", "马修·迪格比·怀亚特（Matthew Digby Wyatt）"),
                 ("format", "这是一套两卷的作品集，收录了水晶宫博览会的产品图片"),
                 ("period", "这套书在1851年到1853年被分部出版"),
                 ("production", "20名艺术家组成的队伍在博览会上绘出展品")],
         ev=[("title", 156, "马修·迪格比·怀亚特（Matthew Digby Wyatt）的《十九世纪工业艺术》", "basic_fact"),
             ("format", 156, "这是一套两卷的作品集，收录了水晶宫博览会的产品图片", "basic_fact"),
             ("period", 156, "这套书在1851年到1853年被分部出版", "basic_fact"),
             ("production", 156, "20名艺术家组成的队伍在博览会上绘出展品", "source_claim")],
         claims=[("format", "两卷本、收录水晶宫展品图片", "supported", "原文逐字支持")],
         limits="「无价宝库」为原文评价；彩色雕版较木刻更生动为原文比较。",
         related=[("艺术总监", "../terms/art-director.md"), ("万国工业博览会", "../events/great-exhibition-1851-source.md")],
         relations=[rel("authored_by", "../persons/matthew-digby-wyatt.md", "person", "key_person", 156,
                        "马修·迪格比·怀亚特（Matthew Digby Wyatt）的《十九世纪工业艺术》",
                        "原文直书为怀亚特的作品集，按 publication→person 记作者。", confidence="high")]),

    dict(slug="printing-industry-1830-1900", type="procedure", sub_type="manufacturing_process", title="印刷业工业化（1830—1900）",
         name_en="Industrialisation of Printing (1830–1900)", dim=D2, topic=T8, section="大众传媒的成长",
         desc_zh="工业革命下印刷业双重变革：新式设备（斯坦霍普印刷机、柯尼希团队蒸汽平版印刷机）与印刷品需求膨胀。",
         desc_en="Printing changed through new presses (Stanhope, Koenig steam) and surging demand for newspapers, periodicals and posters.",
         fields=[("procedure_name", "印刷业工业化"),
                 ("machines", "特别是斯坦霍普印刷机以及后来柯尼希（Koenig）团队发明的蒸汽平版印刷机"),
                 ("demand", "当时对于印刷品的需求巨大，如报纸和期刊、传单和大型墙体海报等"),
                 ("cause", "消费文化 在社会服务和制造业商品总量的成熟推动了印刷需求的膨胀")],
         ev=[("machines", 142, "特别是斯坦霍普印刷机以及后来柯尼希（Koenig）团队发明的蒸汽平版印刷机", "basic_fact"),
             ("demand", 142, "当时对于印刷品的需求巨大，如报纸和期刊、传单和大型墙体海报等", "source_claim"),
             ("cause", 142, "消费文化 在社会服务和制造业商品总量的成熟推动了印刷需求的膨胀", "source_claim")],
         claims=[("machines", "新印刷设备缩短印刷周期", "supported", "原文逐字支持")],
         limits="斯坦霍普印刷机已有第 8 章卡，本卡记其在第 9 章印刷业变革中的位置，不重复建机卡。",
         related=[("斯坦霍普印刷机", "../works/stanhope-press.md"), ("《伦敦新闻画报》", "../publications/illustrated-london-news.md")]),

    # ---------- T9 海报与广告 ----------
    dict(slug="wall-poster-advertising", type="term", sub_type="concept", title="墙体海报广告",
         name_en="Wall Poster Advertising", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="19世纪末成为消费文化组成部分的广告形式，以木刻版、木刻雕版或平版印刷的海报占据城市建筑墙体。",
         desc_en="Advertising on city walls using woodcut, wood-engraved or lithographic posters, part of late-19th-century consumer culture.",
         fields=[("term_original", "墙体海报广告"),
                 ("context", "在英国新闻报纸继续抵制图片合成广告 的背景下，城市建筑的墙体成为新的公共展示空间"),
                 ("techniques", "上面放置了木刻版、木刻雕版或平版印刷的广告海报来吸引公众购买产品或服务"),
                 ("scale", "其中一些海报达到了36张单开纸的幅度，人们不得不分块印制，再在墙上拼接组成一幅巨大的图像")],
         ev=[("context", 158, "城市建筑的墙体成为新的公共展示空间", "source_claim"),
             ("techniques", 158, "上面放置了木刻版、木刻雕版或平版印刷的广告海报来吸引公众购买产品或服务", "source_claim"),
             ("scale", 158, "其中一些海报达到了36张单开纸的幅度", "source_claim")],
         claims=[("scale", "大幅海报需分块印制再拼接", "supported", "原文逐字支持")],
         limits="原文「抵制图片合成广告 的背景下」有空格，照录。",
         related=[("展示字体", "../terms/display-typography-1850.md"), ("海报拼贴版式", "../works/poster-patchwork-layout.md")]),

    dict(slug="display-typography-1850", type="term", sub_type="concept", title="新奇字体与展示排版（1850后）",
         name_en="Display Typography after 1850", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="1850年后英国字体铸造师转向新奇字体设计，牺牲字母原有属性以换取装饰效果，1881年纹章字型借鉴中世纪。",
         desc_en="After 1850 British typefounders favoured novel display faces, sacrificing letterform integrity; the 1881 Heraldic face borrowed from medieval types.",
         fields=[("term_original", "新奇字体"),
                 ("period", "在1850年之后的一段时期内将精力集中投入到了对新奇字体的设计上"),
                 ("tradeoff", "字体铸造师甚至牺牲字母的原有属性，制作出的字型虽然装饰效果更好，但却难以被印刷出来"),
                 ("example", "如1881年卡斯隆铸造厂生产的纹章（Heraldic）字型即借鉴了中世纪的字型设计")],
         ev=[("period", 144, "在1850年之后的一段时期内将精力集中投入到了对新奇字体的设计上", "source_claim"),
             ("tradeoff", 144, "字体铸造师甚至牺牲字母的原有属性", "source_claim"),
             ("example", 146, "如1881年卡斯隆铸造厂生产的纹章（Heraldic）字型即借鉴了中世纪的字型设计", "source_claim")],
         claims=[("tradeoff", "装饰效果与印刷可用性之间的取舍为原文评价", "partial", "原文含「虽然…但…」权衡")],
         limits="1881年纹章字型为原文举例，未单列卡。",
         related=[("墙体海报广告", "../terms/wall-poster-advertising.md"), ("卡斯隆古体字复兴", "../terms/caslon-revival-1840s.md")]),

    dict(slug="caslon-revival-1840s", type="term", sub_type="concept", title="卡斯隆古体字复兴（1840年代）",
         name_en="Caslon Old Face Revival (1840s)", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="出版商威廉·皮克林1840年代策动的卡斯隆古体字复兴，广泛用于宗教书籍与篇章标题。",
         desc_en="William Pickering's 1840s revival of Caslon old face, widely used in religious books and chapter headings.",
         fields=[("term_original", "卡斯隆古体字的复兴运动"),
                 ("proposer", "出版商威廉·皮克林（William Pickering, 1796—1854年）"),
                 ("period", "19世纪40年代中"),
                 ("application", "并将其广泛应用在宗教书籍中")],
         ev=[("proposer", 148, "出版商威廉·皮克林（William Pickering, 1796—1854年）策动了卡斯隆古体字的复兴运动", "basic_fact"),
             ("period", 148, "19世纪40年代中", "basic_fact"),
             ("application", 148, "并将其广泛应用在宗教书籍中", "source_claim")],
         claims=[("proposer", "皮克林策动复兴", "supported", "原文逐字支持")],
         limits="原文句末「米勒和理查德（Miller & Richa」断落，照录不补写。",
         related=[("展示字体", "../terms/display-typography-1850.md")]),

    dict(slug="frederick-walker-poster", type="work", sub_type="product", title="《白衣女郎》海报（1871）",
         name_en="The Woman in White Poster (1871)", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="弗雷德里克·沃克为威尔基·柯林斯《白衣女郎》改编剧绘制的宣传画，第一份由皇家学院艺术家创作的海报。",
         desc_en="Frederick Walker's poster for the stage version of Wilkie Collins's The Woman in White, the first poster by a Royal Academy artist.",
         fields=[("object_name", "《白衣女郎》，木刻雕版海报"),
                 ("year", "1871 年"),
                 ("creator", "弗雷德里克·沃克（Frederick Walker, 1840—1875年）"),
                 ("status", "这是第一份由皇家学院（Royal Academy）艺术家创作的海报"),
                 ("style", "画面呈现出典型的19世纪海报风格，即在叙事情景中突出戏剧化的场景")],
         ev=[("year", 204, "《白衣女郎》，木刻雕版海报，1871 年", "basic_fact"),
             ("creator", 200, "传统学院派画家弗雷德里 克·沃克（Frederick Walker, 1840—1875年）是一个例外", "source_claim"),
             ("status", 200, "这是第一份由皇家学院（Royal Academy）艺术家创作的海报", "source_claim"),
             ("style", 200, "画面呈现出典型的19世纪海报风格，即在叙事情景中突出戏剧化的场景", "source_claim")],
         claims=[("status", "原文称其为第一份皇家学院艺术家创作的海报", "supported", "原文逐字支持")],
         limits="「第一份」为原文表述，照录。",
         related=[("墙体海报广告", "../terms/wall-poster-advertising.md")],
         relations=[rel("created_by", "../persons/frederick-walker.md", "person", "key_person", 200,
                        "传统学院派画家弗雷德里 克·沃克（Frederick Walker, 1840—1875年）是一个例外",
                        "原文直书沃克绘制宣传画，按 work→person 记创作者。", confidence="high")]),

    dict(slug="beggarstaff-brothers", type="person", sub_type="other", title="贝格斯塔夫兄弟",
         name_en="Beggarstaff Brothers", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="威廉·尼古尔森与詹姆斯·普莱德两位学院派画家，1894—1899年合作，以剪裁彩色形状粘贴平板创立简约海报风格。",
         desc_en="William Nicholson and James Pryde, two academicians who from 1894–1899 made simplified posters from cut coloured shapes.",
         fields=[("members", "威廉·尼古尔森（William Nicholson, 1872—1949年）和他的内弟詹姆斯·普莱德（James Pryde, 1866—1941年）"),
                 ("method", "剪裁出各种 彩色形状并将其粘贴到平板上，创立了一种新型简约风格的海报"),
                 ("period", "从1894年到1899年的合作期间"),
                 ("clients", "他们为剧场、博览会和商业产品制作各种海报")],
         ev=[("members", 210, "威廉·尼古尔森（William Nicholson, 1872—1949年）和他的内弟詹姆斯·普莱德（James Pryde, 1866—1941年）", "basic_fact"),
             ("method", 210, "剪裁出各种 彩色形状并将其粘贴到平板上，创立了一种新型简约风格的海报", "source_claim"),
             ("period", 210, "从1894年到1899年的合作期间", "basic_fact")],
         claims=[("method", "以剪贴彩色形状形成简约风格", "supported", "原文逐字支持")],
         limits="原文称其海报「总量不大」但影响巨大，照录不量化。",
         related=[("沃特·凯恩", "../persons/walter-crane.md")]),

    dict(slug="rowntree-cocoa-poster", type="work", sub_type="product", title="朗特里可可海报（1895）",
         name_en="Rowntree Cocoa Poster (1895)", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="贝格斯塔夫兄弟1895年为朗特里可可公司设计的海报，一杯热可可与三个人形简图预示下世纪海报简洁趋势。",
         desc_en="The Beggarstaff Brothers' 1895 Rowntree Cocoa poster, reducing figures to graphic fragments on a plain ground.",
         fields=[("object_name", "朗特里可可公司（Rowntree Cocoa）海报"),
                 ("year", "1895年"),
                 ("creator", "贝格斯塔夫兄弟"),
                 ("content", "其内容是一杯浓热的可可和三位具有上层阶级特征的人形简图"),
                 ("significance", "贝格斯塔夫兄弟将人物简化为图形碎片以及素白色背景等设计特征预示着下个世纪海报设计的简洁趋势")],
         ev=[("year", 210, "后者的代表作是1895年贝格斯塔夫兄弟为朗特里可可公司（Rowntree Cocoa）设计的海报", "basic_fact"),
             ("content", 210, "其内容是一杯浓热的可可和三位具有上层阶级特征的人形简图", "source_claim"),
             ("significance", 210, "预示着下个世纪海报设计的简洁趋势", "source_claim")],
         claims=[("significance", "原文以「预示」表述影响，保留预测语气", "partial", "原文含「预示」")],
         limits="「商业艺术的一个标志」为原文评价，照录不升格。",
         related=[("贝格斯塔夫兄弟", "../persons/beggarstaff-brothers.md")]),

    dict(slug="pears-soap-poster", type="work", sub_type="product", title="《皮尔斯公司的肥皂》海报（1888）",
         name_en="Pears' Soap Poster (1888)", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="米莱斯1888年为皮尔斯肥皂公司所作画作的海报版，英国广告商保守做法的典型：先买学院派画作再添加文字。",
         desc_en="Millais's painting turned into a Pears Soap poster, typical of British advertisers buying academic paintings then adding text.",
         fields=[("object_name", "《皮尔斯公司的肥皂》，海报"),
                 ("year", "1888 年"),
                 ("creator", "约翰·埃弗雷特·米莱斯"),
                 ("practice", "他们更喜欢从声名卓著的学院派画家那里购买绘画后添加上文字了事")],
         ev=[("year", 212, "《皮尔斯公司的肥皂》，海报，1888 年", "basic_fact"),
             ("creator", 206, "他们从约翰·埃弗雷特·米莱斯爵士（Sir John", "basic_fact"),
             ("practice", 206, "他们更喜欢从声名卓著的学院派画家那里购买绘画后添加上文字了事", "source_claim")],
         claims=[("practice", "原文以该海报为保守做法的典型", "supported", "原文逐字支持")],
         limits="原文人名跨页断落（L0206 至图注），照录不补写。",
         related=[("墙体海报广告", "../terms/wall-poster-advertising.md")]),

    dict(slug="walter-crane-poster-view", type="term", sub_type="concept", title="凯恩的海报偏见说",
         name_en="Walter Crane's Prejudice against Posters", dim=D4, topic=T9, section="大众传媒的成长",
         desc_zh="图书插画师沃特·凯恩评述：除非形式简单或经指导，海报本身带庸俗特征，可能代表艺术家的普遍观念。",
         desc_en="Walter Crane's remark that posters are vulgar unless simple or guided, probably reflecting a common artistic view.",
         fields=[("term_original", "海报带有庸俗的特征"),
                 ("proposer", "沃特·凯恩（Walter Crane）是一名活跃的图书插画师"),
                 ("claim", "除非是形式简单的广告或者经过指导，海报这种事物本身就带有庸俗的特征")],
         ev=[("proposer", 210, "沃特·凯恩（Walter Crane）是一名活跃的图书插画师", "basic_fact"),
             ("claim", 210, "海报这种事物本身就带有庸俗的特征", "source_claim")],
         claims=[("claim", "原文用「可能代表了其他艺术家的普遍观念」表述，保留推测", "partial", "原文含「可能」")],
         limits="原文用「蔑视」描述凯恩态度，照录为立场，不作事实判。",
         related=[("贝格斯塔夫兄弟", "../persons/beggarstaff-brothers.md")]),

    # ---------- 补：被引用的机构/人物（避免悬空） ----------
    dict(slug="journal-of-design-and-manufactures", type="publication", sub_type="monograph",
         title="《设计与制造学报》（Journal of Design and Manufactures）",
         name_en="Journal of Design and Manufactures", dim=D4, topic=T1, section="水晶宫展览",
         desc_zh="科尔1849年创办的设计杂志，瑞德格瑞福任主编，发行三年，倡导扭转历史折中与视觉夸张的美学。",
         desc_en="A design journal founded by Cole in 1849, edited by Redgrave for three years, advocating against historicist eclecticism.",
         fields=[("founded", "他在1849年创办了一份设计杂志《设计与制造学报》（Journal of Design and Manufactures）"),
                 ("editor", "艺术家理查德·瑞德格瑞福作为杂志主编"),
                 ("stance", "目的是扭转当时英国大多数产品呈现出的历史折中主义以及视觉夸张混乱的状态"),
                 ("role", "《设计与制造学报》实际上是一份艺术评论期刊")],
         ev=[("founded", 53, "他在1849年创办了一份设计杂志《设计与制造学报》（Journal of Design and Manufactures）", "basic_fact"),
             ("editor", 53, "艺术家理查德·瑞德格瑞福作为杂志主编，在其有力领导下，杂志发行了三年", "source_claim"),
             ("stance", 53, "目的是扭转当时英国大多数产品呈现出的历史折中主义以及视觉夸张混乱的状态", "source_claim"),
             ("role", 53, "《设计与制造学报》实际上是一份艺术评论期刊", "source_claim")],
         claims=[("stance", "以扭转历史折中与视觉混乱为宗旨", "supported", "原文逐字支持")],
         limits="普金哥特风格遭该刊批评的断句 L0055+L0081 已合并；「有力领导」为原文评价。",
         related=[("理查德·瑞德格瑞福", "../persons/richard-redgrave.md"), ("亨利·科尔", "../persons/henry-cole.md")],
         relations=[rel("authored_by", "../persons/henry-cole.md", "person", "key_person", 53,
                        "他在1849年创办了一份设计杂志《设计与制造学报》", "原文直书科尔创办该刊，按 publication→person 记作者。", confidence="high")]),

    dict(slug="james-dixon-and-sons", type="institution", sub_type="professional_association", title="詹姆斯·迪克森公司",
         name_en="James Dixon & Sons", dim=D2, topic=T5, section="克里斯托弗 · 德雷瑟的艺术",
         desc_zh="谢菲尔德制造商，设实验室进行镀银工艺和合金材料试验，1880年生产德雷瑟电镀茶具。",
         desc_en="Sheffield manufacturer with laboratories for silver-plating and alloy experiments; produced Dresser's 1880 electroplated tea service.",
         fields=[("location", "谢菲尔德"),
                 ("laboratory", "这些公司都设有实验室，用来进行镀银工艺和合金材料生产的试验"),
                 ("production", "1880年，他们生产出一套电镀茶具（图9.04）")],
         ev=[("location", 109, "德雷瑟还为谢菲尔德的詹姆斯·迪克森公司（James Dixon & Sons）工作过", "basic_fact"),
             ("laboratory", 109, "这些公司都设有实验室，用来进行镀银工艺和合金材料生产的试验", "source_claim"),
             ("production", 109, "1880年，他们生产出一套电镀茶具", "basic_fact")],
         claims=[("laboratory", "设实验室试验镀银与合金", "supported", "原文逐字支持")],
         limits="原文「这些公司」兼指休金与希思，实验室描述并及两家。",
         related=[("德雷瑟镀镍银茶具", "../works/dresser-nickel-silver-tea-service.md")]),

    dict(slug="matthew-digby-wyatt", type="person", sub_type="other", title="马修·迪格比·怀亚特",
         name_en="Matthew Digby Wyatt", dim=D4, topic=T8, section="大众传媒的成长",
         desc_zh="英国设计师，著《十九世纪工业艺术》，在大型插画图书制作中维持整个生产流程并处理绘图、印刷与排版细节。",
         desc_en="British designer who managed the whole production process and drawing, printing and layout details for an illustrated portfolio.",
         fields=[("occupation", "设计师（著《十九世纪工业艺术》）"),
                 ("role", "怀亚特维持着整个生产流程的正常运转，同时也要自己处理绘图、印刷和排版的细节问题")],
         ev=[("role", 156, "怀亚特维持着整个生产流程的正常运转，同时也要自己处理绘图、印刷和排版的细节问题", "source_claim"),
             ("occupation", 156, "马修·迪格比·怀亚特（Matthew Digby Wyatt）的《十九世纪工业艺术》", "basic_fact")],
         claims=[("role", "原文以怀亚特为艺术总监职能的案例", "supported", "原文逐字支持")],
         limits="原文未给生卒年，不补写。",
         related=[("《十九世纪工业艺术》", "../publications/industrial-art-nineteenth-century.md")]),

    dict(slug="frederick-walker", type="person", sub_type="other", title="弗雷德里克·沃克",
         name_en="Frederick Walker", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="英国学院派画家，1840—1875年，为《白衣女郎》改编剧绘制海报，唯一海报贡献。",
         desc_en="British academic painter (1840–1875) who made a single poster for the stage version of The Woman in White.",
         fields=[("birth_death", "1840—1875年"),
                 ("occupation", "传统学院派画家"),
                 ("view", "他认为海报可能发展成为一种新的艺术形式"),
                 ("contribution", "然而沃克在这个领域的唯一贡献是为威尔基·柯林斯(Wilkie Collins)的《白衣女郎》(The Woman in White)改编剧绘制的宣传画")],
         ev=[("birth_death", 200, "弗雷德里 克·沃克（Frederick Walker, 1840—1875年）", "basic_fact"),
             ("occupation", 200, "传统学院派画家", "basic_fact"),
             ("view", 200, "他认为海报可能发展成为一种新的艺术形式", "source_claim"),
             ("contribution", 200, "然而沃克在这个领域的唯一贡献是为威尔基·柯林斯", "source_claim")],
         claims=[("view", "原文用「可能」述其对海报的看法，保留不确定", "partial", "原文含「可能」")],
         limits="人名跨页断落「弗雷德里 克·沃克」照录不补写为连写。",
         related=[("《白衣女郎》海报", "../works/frederick-walker-poster.md")]),

    dict(slug="walter-crane", type="person", sub_type="other", title="沃特·凯恩",
         name_en="Walter Crane", dim=D1, topic=T9, section="大众传媒的成长",
         desc_zh="活跃的图书插画师，评述海报带庸俗特征，但同为学院派画家的贝格斯塔夫兄弟却以海报创立简约风格。",
         desc_en="An active book illustrator who called posters vulgar, while the academic Beggarstaff Brothers made simplified posters.",
         fields=[("occupation", "一名活跃的图书插画师"),
                 ("view", "海报这种事物本身就带有庸俗的特征")],
         ev=[("occupation", 210, "沃特·凯恩（Walter Crane）是一名活跃的图书插画师", "basic_fact"),
             ("view", 210, "海报这种事物本身就带有庸俗的特征", "source_claim")],
         claims=[("view", "以其对海报的批评为代表观点", "supported", "原文逐字支持")],
         limits="原文「蔑视」为其态度描述；「可能代表普遍观念」保留推测。",
         related=[("贝格斯塔夫兄弟", "../persons/beggarstaff-brothers.md")]),

]


TOPIC_META = {
    T0: ("博览会时代与水晶宫", "Exhibition Era and Crystal Palace", D3,
         "1851年万国工业博览会与水晶宫怎样把工业产能转化为国家展示与设计讨论？", "engineering-systems"),
    T1: ("设计改革与教育机构", "Design Reform and Education", D4,
         "特选委员会、设计学校与女子设计学校怎样把「设计」确立为可教授的学科？", "defining-design"),
    T2: ("萨默利艺术产品公司", "Summerly's Art Manufactures", D4,
         "科尔的笔名出版、茶具与公司怎样实践「艺术与日常用具结合」？", "defining-design"),
    T3: ("普金与哥特复兴", "Pugin and Gothic Revival", D4,
         "普金怎样以结构、材料与中世纪形式重塑设计与装饰的关系？", "defining-design"),
    T4: ("森佩尔与琼斯的理论", "Semper and Jones on Ornament", D4,
         "森佩尔的功能原型与琼斯的普世装饰法则怎样构成维多利亚设计理论？", "defining-design"),
    T5: ("德雷瑟的工业设计", "Dresser's Industrial Design", D3,
         "德雷瑟的植物学、电镀茶具与跨文化装饰怎样指向工业设计师角色？", "artefact-form"),
    T6: ("自行车革命", "Bicycle Revolution", D3,
         "从便士法辛车到安全漫游者，交通工具怎样体现工业产品的人机与传动设计？", "engineering-systems"),
    T7: ("造船与武器", "Shipbuilding and Armaments", D3,
         "铁甲舰、后膛炮与船厂分工怎样体现英国的工程与军备生产？", "engineering-systems"),
    T8: ("大众传媒与印刷", "Mass Media and Printing", D1,
         "画报、印刷设备与艺术总监怎样重组图像生产与出版流程？", "writing-and-lettering"),
    T9: ("海报与广告", "Posters and Advertising", D1,
         "墙体海报、展示字体与学院派画家怎样塑造大众视觉传播与简约图形？", "writing-and-lettering"),
}


HEAD = """---
title: "{title}"
name_en: "{name_en}"
type: {type}
sub_type: {sub_type}
evidence_status: source_backed
consensus: tentative
confidence: medium
sources:
  - citation: "设计史教材（书名、作者待补），第 9 章「博览会时代：英国（1830—1900）」"
    location: "「{section}」一节"
    evidence_ref:
      doc_id: {doc}
      source_file: "{srcfile}"
      chapter_id: {chapter}
      source_span: "「{section}」"
source_count: 1
created: {date}
updated: {date}
last_verified: {date}
review_due: 2027-12-08
version: 1
primary_domain: design-history
primary_dimension: {dim}
topic_memberships:
  - topic: ../../structure/topics/{topic}.md
    role: {role}
    primary: true
{relations}---
"""

TOPIC_TPL = """---
title: {title}
name_en: {name_en}
node_type: topic
dimension: {dim}
status: proposed
---

# {title}

**研究问题**：{question}

**成员 KU**（第 9 章新入）：
{members}

**边界**：本 Topic 只收第 9 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch09-exhibition-era.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
"""


def yaml_relations(c):
    if not c.get("relations"):
        return ""
    import yaml
    raw = yaml.safe_dump(c["relations"], allow_unicode=True, sort_keys=False)
    return "relations:\n" + "".join("  " + line + "\n" for line in raw.splitlines())


def write_card(c, L):
    body = [HEAD.format(title=c["title"], name_en=c["name_en"], type=c["type"],
                        sub_type=c["sub_type"], section=c["section"], doc=DOC,
                        srcfile=SRCFILE, chapter=CHAPTER, date=DATE, dim=c["dim"],
                        topic=c["topic"], role=ROLE[c["type"]],
                        relations=yaml_relations(c))]
    body.append("## 定义" if c["type"] in ("term", "procedure", "publication") else "## 描述")
    body += ["", "**中文：** " + c["desc_zh"], "", "**English:** " + c["desc_en"],
             "", "## 核心内容", ""]
    for k, v in c["fields"]:
        body.append("- **%s**: %s" % (k, v))
    body += ["", "## 相关知识元", ""]
    body += ["- [%s](%s)" % (label, path) for label, path in c["related"]]
    body += ["", "## 验证状态", "", "- evidence_status: source_backed（单来源）",
             "- verification_level: 未填", "- limits: " + c["limits"]]
    path = UNITS / L.TYPE_DIRS[c["type"]] / (c["slug"] + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(body) + "\n", encoding="utf-8")
    return path


def write_evidence(c, L):
    ku = "units/%s/%s" % (L.TYPE_DIRS[c["type"]], c["slug"])
    rows = ["# 证据表 — %s" % c["title"], "",
            "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
            "|---|---|---|---|---|---|---|---|---|"]
    for i, (field, line, quote, scope) in enumerate(c["ev"], 1):
        rows.append("| evd-%s-%03d | %s | %s | %s | 「%s」 | %s | %s | book_%s | — |"
                    % (c["slug"], i, ku, field, DOC, c["section"],
                       q(line, quote), scope, DOC))
    path = EVID / (ku.split("/", 1)[1] + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def build_claims(existing_n, TYPE_DIRS):
    out, seq = [], existing_n
    for c in CARDS:
        ku = "units/%s/%s" % (TYPE_DIRS[c["type"]], c["slug"])
        values = dict(c["fields"])
        explicit = {f: (claim, outcome, reason) for f, claim, outcome, reason in c["claims"]}
        for field, _line, quote, _scope in c["ev"]:
            seq += 1
            if field in explicit:
                claim, outcome, reason = explicit[field]
            else:
                value = values.get(field, "")
                claim = value if value and value != "未载" else "原文记载：" + quote[:60]
                soft = ("可能", "推测", "疑", "约", "未载", "评价", "第一人", "最早")
                outcome = "partial" if any(x in claim for x in soft) else "supported"
                reason = "原文含不确定表述，按来源照录" if outcome == "partial" else "原文逐字支持"
            out.append({"claim_id": "claim-%s-%03d" % (c["slug"].replace("-", ""), seq),
                        "ku_id": ku, "field": field, "claim": claim, "outcome": outcome,
                        "source_reviews": [{"source_id": DOC, "verdict": outcome,
                                            "reason": reason}],
                        "reviewed": True, "review_method": "LLM_semantic_reading"})
    return out


def write_topics(TYPE_DIRS):
    for tid, (title, en, dim, question, _theme) in TOPIC_META.items():
        members = ["- [%s](../../units/%s/%s.md)（%s）"
                   % (c["title"], TYPE_DIRS[c["type"]], c["slug"], c["section"])
                   for c in CARDS if c["topic"] == tid]
        (STRUCT / "topics" / (tid + ".md")).write_text(
            TOPIC_TPL.format(title=title, name_en=en, dim=dim, question=question,
                             members="\n".join(members)), encoding="utf-8")


def attach_themes():
    theme_map = {}
    for tid, (_t, _e, _d, _q, theme) in TOPIC_META.items():
        theme_map.setdefault(theme, []).append(tid)
    for theme, tids in theme_map.items():
        p = STRUCT / "themes" / (theme + ".md")
        text = p.read_text(encoding="utf-8")
        for tid in tids:
            needle = "  - ../topics/%s.md" % tid
            if needle not in text:
                text = text.replace("topics:\n", "topics:\n" + needle + "\n", 1)
        p.write_text(text.rstrip() + "\n\n**第 9 章增补**：接入 " +
                     "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) +
                     "；新话题按来源分卡，不合并既有章节内容。\n", encoding="utf-8")




def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第九章「博览会时代：英国（1830—1900）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 自行车广告、《伦敦新闻画报》创刊号社论、汉堡火灾报道 | L0152-L0159/L0206-L0238 | 影印页转写，非教材叙述，不建卡 |",
              "| 科尼利厄斯燃气吊灯、艾哈德仿古产品、敷岛号、牛头人号、绝伦号 | L0063/L0136 | 原文列举性提及，未展开，不单独立卡 |",
              "| 参考文献与著作目录 | L0214 起 | 书目信息，不作知识元 |",
              "", "## 三、reject（不建卡）", "",
              "- 引述的学者、君主与评论家（拉斯金、莫里斯、格罗皮乌斯、阿尔伯特亲王、巴里等）：作为字段或人物卡写入，其余不作 KU。",
              "- 图片与版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 早期模型草稿卡 great-exhibition-1851（unverified）：保留不覆盖，另建来源核实卡。",
              ]
    (CAT / "ch09-exhibition-era.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第九章「博览会时代：英国（1830—1900）」", "",
         "> 数据口径：`source_backed` 卡 %d 张；新话题 %d 个；关系写在卡片 frontmatter。" % (len(CARDS), len(TOPIC_META)),
         "", "## 一、章节结构", ""]
    for tid, (title, _en, dim, question, _theme) in TOPIC_META.items():
        ids = [c["slug"] for c in CARDS if c["topic"] == tid]
        d.append("### %s（%s，%d KU）" % (title, dim, len(ids)))
        d.append("")
        d.append("**研究问题**：" + question)
        d.append("")
        d.append("成员：" + "、".join(ids) + "。")
        d.append("")
    d += ["## 二、跨话题与跨章", "",
          "- 《对照》《真正原理》《装饰法则》《现代装饰品》《设计与制造学报》《十九世纪工业艺术》按 `authored_by` 记作者。",
          "- 水晶宫按 `designed_for` 记其为1851博览会而建；茶具与电镀茶具按 `manufactured_by` 记明顿、迪克森公司。",
          "- 世博会按 `organized_by` 记科尔组织者；议会大厦、沃克海报按 `created_by` 记创作者。",
          "- 安全漫游者自行车按 predecessor 链记取代便士法辛车；不同主题按来源分卡，不跨章合并。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0009 | 「法国和」句末断落 | 照录不补写 |",
          "| L0048/L0083/L0087/L0089/L0099 | 多处句末断落（「它规避了历史上已经存在」「设计了议会大厦的建」等） | 照录不补写 |",
          "| L0117 | 自行车段开头「的标准」跨页断落 | 照录不补写 |",
          "| L0147/L0189/L0191 | 「在 18」「Miller & Richa」「逐」等跨页断落 | 照录不补写 |",
          "| L0218+L0290 | 文献综述英文书名被正文 L0288 隔断 | 照录不调和 |",
          "| L0052+L0059/L0173+L0179/L0199+L0249/L0251+L0267 | 跨图注/影印页断句 | 已合并，不补内容 |",
          "| L0200 | 「弗雷德里 克·沃克」人名含跨页空格 | 照录不连写 |",
          "| L0206-L0238 | 画报创刊号社论、汉堡火灾报道影印页转写 | 照录不建卡 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实。判读中的 partial 保留，不为变绿改判。"]
    (REPORTS / "discovery-ch09.md").write_text("\n".join(d) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    for c in CARDS:
        seen = set()
        for field, line, quote, _scope in c["ev"]:
            q(line, quote)
            assert field in dict(c["fields"]), "%s 的证据字段 %s 未在卡片声明" % (c["slug"], field)
            seen.add(field)
        for claim_field, _claim, _outcome, _reason in c["claims"]:
            assert claim_field in seen, "%s 的判读字段 %s 没有证据行" % (c["slug"], claim_field)
    jp = EVID / "_claim_reviews.jsonl"
    existing = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
    have = {(x["ku_id"], x["field"]) for x in existing}
    new = [x for x in build_claims(0, TYPE_DIRS) if (x["ku_id"], x["field"]) not in have]
    for c in CARDS:
        write_card(c, L)
        write_evidence(c, L)
    jp.write_text("\n".join(json.dumps(x, ensure_ascii=False)
                            for x in existing + new) + "\n", encoding="utf-8")
    write_topics(TYPE_DIRS)
    attach_themes()
    write_reports(TYPE_DIRS)
    print("第九章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))
