# -*- coding: utf-8 -*-
"""第六章建卡、证据、判读、关系、话题。引文一律逐字取自 ch06 清理件。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch06-renaissance-ottoman.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch06-renaissance-ottoman.md"
CHAPTER = "ch06-renaissance-ottoman"
DATE = "2026-12-08"

T1 = "renaissance-technique-and-labor"
T2 = "italian-workshop-and-disegno"
T3 = "maritime-trade-and-ships"
T4 = "french-royal-manufacture"
T5 = "english-market-furniture"
T6 = "printing-and-reformation"
T7 = "renaissance-type-design"
T8 = "printing-industry-and-media"
T9 = "ottoman-court-craft"
T10 = "ottoman-arms-and-ships"
T11 = "ottoman-calligraphy-and-print"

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
    # ---------- T1 技术、劳动与设计知识 ----------
    dict(slug="bacon-mechanical-arts", type="term", sub_type="concept", title="培根论机械艺术",
         name_en="Bacon on the mechanical arts", dim=D4, topic=T1, section="简介",
         desc_zh="培根在《伟大的复兴》中区分失效的科学理论应用与不断完善、有潜力达到完美的机械艺术；佩斯据此指出培根引导人们关注机械工具。",
         desc_en="Bacon's distinction between failed applications of theory and mechanical arts that steadily improve; Pacey reads this as a turn toward machines.",
         fields=[("term_original", "机械艺术"), ("proposed_by", "弗朗西斯·培根（Francis Bacon, 1561—1626年）"),
                 ("source", "1620年短篇文章《伟大的复兴》（The Great Instauration）"),
                 ("definition", "将科学理论应用到实践中却失效，与机械艺术“不断地得到发展，并变得愈加完善”相对"),
                 ("significance", "佩斯认为培根的著作引导人们关注机械工具，将其视为人类进程和生产活动的象征")],
         related=[("伽利略比例定律", "../terms/galileo-scaling-law.md")],
         limits="「引导人们关注机械工具」为佩斯的解释，原文以「认为」标出；《伟大的复兴》书名照原文。",
         ev=[("proposed_by", 23, "英国哲学家弗朗西斯·培根（Francis Bacon, 1561—1626年）", "basic_fact"),
             ("source", 25, "培根1620年著有短篇文章《伟大的复兴》（The Great Instauration），意为恢复人间乐园的愿景", "basic_fact"),
             ("definition", 25, "一种是机械艺术“不断地得到发展，并变得愈加完善”", "source_claim"),
             ("significance", 23, "阿诺德·佩斯（Anold Pacey）认为培根的著作引导人们关注机械工具，将其视为人类进程和生产活动的象征", "source_claim")],
         claims=[("definition", "培根把机械艺术描述为不断完善、有潜力达到完美的实践", "supported", "原文逐字支持"),
                 ("significance", "佩斯将培根著作解读为对机械工具的关注", "partial", "原文标明为佩斯的观点")]),

    dict(slug="galileo-scaling-law", type="term", sub_type="design_principle", title="伽利略比例定律",
         name_en="Galileo's law of scaling", dim=D4, topic=T1, section="简介",
         desc_zh="伽利略由木梁数学分析证明尺寸增大时自重相对承重增长更快，最终不能承载负荷；据此提出适用于任何机械和结构形式的平衡理论。",
         desc_en="Galileo showed by mathematical analysis of beams that self-weight grows faster than load-bearing capacity, and generalised this into a theory of equilibrium.",
         fields=[("term_original", "比例问题／平衡理论"), ("proposed_by", "伽利略·伽利莱（Galileo Galilei, 1564—1642年）"),
                 ("definition", "随着木梁规格的增大，其自身重量相对于其承重力的增长更快，最终不能承载任何负荷"),
                 ("scope", "适用于任何机械和结构形式的平衡理论"),
                 ("significance", "为机械设计提供坚实的理论基础，解决仅存于设计图纸或模型阶段的机械可行性评估问题")],
         related=[("培根论机械艺术", "../terms/bacon-mechanical-arts.md")],
         limits="原文记其批评拉梅利与荣卡的机械设想，并称比例问题「切中要害」，未给公式；不据此补写数学表达。",
         ev=[("proposed_by", 27, "伽利略·伽利莱（Galileo Galilei, 1564—1642年）", "basic_fact"),
             ("definition", 31, "随着木梁规格的增大，其自身重量相对于其承重力的增长更快，最终不能承载任何负荷", "source_claim"),
             ("scope", 31, "他将此发现总结为适用于任何机械和结构形式的平衡理论", "source_claim"),
             ("significance", 31, "它为机械设计提供了坚实的理论基础", "source_claim")],
         claims=[("definition", "木梁放大后自重相对承重增长更快，终至不能承载", "supported", "原文逐字支持"),
                 ("significance", "该理论使图纸与模型阶段的机械可行性可被评估", "supported", "原文逐字支持")]),

    dict(slug="petty-division-of-labor", type="procedure", sub_type="manufacturing_process", title="佩蒂的爱尔兰调查分工",
         name_en="Petty's Irish survey division of labour", dim=D4, topic=T1, section="简介",
         desc_zh="威廉·佩蒂在爱尔兰详细调查中按技术与专业分配工作，并把工坊生产工序拆分为多个由不同工匠专门负责的部分。",
         desc_en="William Petty allocated work by skill and profession in a survey of Ireland, splitting workshop processes among specialist craftsmen.",
         fields=[("action_name", "按技术与专业分配工作、拆分生产工序"), ("developed_by", "威廉·佩蒂（William Petty, 1623—1687年）"),
                 ("period_developed", "早于劳动分工在英国工厂系统广泛应用的一百多年"),
                 ("inputs", "调查员、调查工具与工坊生产工序"),
                 ("process_steps", "根据人们的技术和专业分配相应的工作；调查工具的生产；工坊中的生产工序被拆分为多个分别行动，每部分由不同工匠专门负责"),
                 ("operating_mechanism", "以专业分工与工序拆分组织工作")],
         related=[("威尼斯军械厂流水线", "../terms/venice-arsenal-line.md")],
         limits="原文未给该调查的具体年份、人数与产出数量；「先驱」为作者评价。",
         ev=[("developed_by", 33, "威廉·佩蒂（William Petty, 1623—1687年）作为爱尔兰奥利弗·克伦威尔军队中的随军医生，是这种劳动分工实践的先驱", "source_claim"),
             ("process_steps", 33, "他根据人们的技术和专业分配了相应的工作", "source_claim"),
             ("process_steps", 33, "工坊中的生产工序被拆分为多个分别行动，每部分由不同的工匠专门负责", "source_claim")],
         claims=[("process_steps", "佩蒂按技术专业分配工作并把工坊工序拆给不同工匠", "supported", "原文逐字支持")]),

    # ---------- T2 意大利工坊与 disegno ----------
    dict(slug="disegno", type="term", sub_type="concept", title="素描（disegno）",
         name_en="Disegno", dim=D2, topic=T2, section="意大利",
         desc_zh="文艺复兴艺术天赋概念的核心：瓦萨里认为它远非绘画能力所可涵盖，而是通过观察自然、人体和动植物的协调与比例获得的心智力；汉兰达扩为解释人类活动的判断力品质。",
         desc_en="The core of Renaissance artistic talent: a mental faculty gained by observing proportion and harmony in nature, expanded by de Hollanda into a judgement governing all human acts.",
         fields=[("term_original", "素描（意大利语，disegno）"),
                 ("definition", "通过对自然、人体和动植物的协调和比例进行观察而获得的心智力"),
                 ("proposed_by", "乔尔乔·瓦萨里（Giorgio Vasari, 1511—1574年）等艺术理论学家"),
                 ("extended_definition", "弗朗西斯科·德·汉兰达认为素描表达了一种判断力品质，从衣着的选择到田间的劳作，它展现出了所有的人类行为"),
                 ("application", "艺术家只有在精通素描的基础上，才可能收到绘画、雕塑、建筑或装饰品的委托")],
         related=[("韦罗基奥铜质灯台", "../works/verrocchio-candelabrum.md")],
         limits="瓦萨里、汉兰达的定义为原文转述，不合并为单一定义；阿尔贝蒂关于「难以直接察觉」的论述仅一句，留作背景。",
         ev=[("term_original", 43, "素描（意大利语，disegno）", "basic_fact"),
             ("definition", 43, "这是一种通过对自然、人体和动植物的协调和比例进行观察而获得的心智力", "source_claim"),
             ("extended_definition", 45, "他认为，素描表达了一种判断力品质，从衣着的选择到田间的劳作，它展现出了所有的人类行为", "source_claim"),
             ("application", 49, "这时的艺术家只有在精通素描的基础上，才可能收到一件绘画、雕塑、建筑或如烛台等装饰品的委托", "source_claim")],
         claims=[("definition", "disegno 是借观察自然比例获得的心智力", "supported", "原文逐字支持"),
                 ("extended_definition", "汉兰达把素描扩展为贯穿人类行为的判断力", "supported", "原文逐字支持")]),

    dict(slug="verrocchio-candelabrum", type="work", sub_type="bronze_vessel", title="韦罗基奥铜质灯台",
         name_en="Verrocchio's bronze candelabrum", dim=D2, topic=T2, section="意大利",
         desc_zh="1468 年为领主宫小教堂制造的铜质灯台：需了解经典同类设计、陶土模具、上蜡浮雕、蜡质文字、熔蜡浇铜、冷却打磨组装。",
         desc_en="A 1468 bronze candelabrum made by modelling in clay, wax relief and lettering, lost-wax casting, then fitting and polishing.",
         fields=[("title_original", "铜质灯台"), ("designer", "安德烈亚·韦罗基奥（Andrea del Verrocchio, 1435—1488年）"),
                 ("year", "1468年"), ("medium", "铜（陶土模具、外层上蜡、浇铸铜液）"),
                 ("function", "为领主宫小教堂制造，纪念「科莱奥尼战争」结束"),
                 ("production_method", "使用陶土制作成品模具，在外层上蜡后进行浮雕装饰，在底部用蜡质塑造文字，通过融化蜡质并浇铸铜液来铸造灯台的各个部分，铜液冷却之后打磨并组装"),
                 ("design_analysis", "多种技巧包括原创设计的图纸绘制，并要求对经典同类设计有全方位了解")],
         related=[("素描（disegno）", "../terms/disegno.md")],
         limits="原文只给 1468 年（图注作 1468—1469 年），不调和；「可能由字体专家完成」为原文推测，照录。",
         ev=[("year", 55, "1468年为领主宫的一个小教堂制造铜质灯台", "basic_fact"),
             ("medium", 57, "使用陶土制作出成品模具，在外层上蜡后进行浮雕装饰", "source_claim"),
             ("production_method", 57, "通过融化蜡质并浇铸铜液来铸造灯台的各个部分，在铜液冷却之后打磨并组装在一起", "source_claim"),
             ("design_analysis", 57, "制造灯台所运用的多种技巧包括了原创设计的图纸绘制", "source_claim")],
         claims=[("production_method", "灯台经陶模、上蜡、熔蜡浇铜、冷却打磨组装而成", "supported", "原文逐字支持"),
                 ("design_analysis", "制作要求原创图纸与对经典同类设计的全面了解", "supported", "原文逐字支持")]),

    dict(slug="leonardo-engineer", type="person", sub_type="craftsman", title="达·芬奇：画师与工程师",
         name_en="Leonardo da Vinci as painter-engineer", dim=D3, topic=T2, section="意大利",
         desc_zh="达·芬奇在韦罗基奥工坊受科技机械艺术训练，被注册为「公爵阁下的画师与工程师」；在米兰管理含灯台、弹簧、拴锁工匠的大型工坊，15 世纪 90 年代多数创新针对纺织机械。",
         desc_en="Trained in Verrocchio's workshop, registered as the duke's painter and engineer, managing a large workshop and turning to textile machinery in the 1490s.",
         fields=[("name_original", "李奥纳多·达·芬奇（1452—1519年）"),
                 ("training", "15岁左右进入韦罗基奥工坊，学习绘画、雕塑并接受科技机械艺术的训练；另在波拉约洛工坊当学徒并开始对解剖学产生兴趣"),
                 ("position", "在皇家王室的正式注册中被列为“公爵阁下的画师与工程师”（painter and engineer of the duke）"),
                 ("activities", "在米兰管理一间大型工坊，里面不仅有画师，还有制造灯台、弹簧和拴锁的工匠；担任建筑工程、防御工事和军事事务顾问"),
                 ("innovation_focus", "15世纪90年代的大部分技术创新针对的是纺织品制造的机器；预见了自动化制造的流程")],
         related=[("韦罗基奥铜质灯台", "../works/verrocchio-candelabrum.md")],
         relations=[],
         limits="原文只记在工坊受机械艺术训练，未点名其机械艺术教师，故不建师承关系；「领先第一批工业设计师几个世纪」为作者评价，未立判。",
         ev=[("training", 61, "在那里，达·芬奇不仅学习了绘画和雕塑，还接受了科技机械艺术的训练", "source_claim"),
             ("position", 63, "他被列为“公爵阁下的画师与工程师”（painter and engineer of the duke）", "basic_fact"),
             ("activities", 65, "他管理着一间大型工坊，里面不仅有画师，还有制造灯台、弹簧和拴锁的工匠", "source_claim"),
             ("innovation_focus", 67, "达·芬奇在15世纪90年代的大部分技术创新针对的是纺织品制造的机器", "source_claim")],
         claims=[("position", "达·芬奇被正式注册为公爵的画师与工程师", "supported", "原文逐字支持"),
                 ("innovation_focus", "1590 年代多数创新针对纺织机械", "supported", "原文逐字支持")]),

    dict(slug="venice-arsenal-line", type="term", sub_type="concept", title="威尼斯军械厂流水线",
         name_en="Venetian Arsenal assembly line", dim=D3, topic=T2, section="意大利",
         desc_zh="威尼斯军械厂以劳动力分配、标准件制造和水道移动生产线组织桨帆船建造；16 世纪早期雇用 16,000 名工人，三步工序代替先造船身。",
         desc_en="The Arsenal organised galley building with division of labour, standard parts and a moving waterline; by the early 1500s it employed 16,000 workers.",
         fields=[("term_original", "军械厂（Arsenal）／水道生产线"),
                 ("definition", "船只主体在水道中移动，依序完成各制造阶段的工作"),
                 ("period", "老厂建成于1104年左右，新军械厂于1320年建成；16世纪早期达到顶峰"),
                 ("production_method", "劳动力分配、采用标准件制造、水道生产线；三步工序：第一步建造框架，第二步用木板覆盖船身并建造船舱，第三步将各类部件送到各建造区域安装"),
                 ("scale", "雇用了16,000名工人在生产线上工作；最高效时期一天之内交付一艘建成的海军船只")],
         related=[("佩蒂的爱尔兰调查分工", "../procedures/petty-division-of-labor.md")],
         relations=[],
         limits="16,000 人、一天一艘、一百多艘在建均为原文叙述性数字，未给统计口径；「早于福特数个世纪」「最大工业综合体」为学者/作者评价。",
         ev=[("definition", 77, "船只主体在水道中移动，依序完成各制造阶段的工作", "source_claim"),
             ("production_method", 77, "军械厂采用了领先的工业化手段，例如劳动力分配、采用标准件制造", "source_claim"),
             ("production_method", 79, "第一步是建造框架；第二步是用木板覆盖船身，再建造船舱；第三步是将军械厂制造的各类部件送到各个建造区域中进行安装", "source_claim"),
             ("scale", 79, "雇用了16,000名工人在生产线上工作", "source_claim")],
         claims=[("definition", "船体沿水道移动并依次完成各制造阶段", "supported", "原文逐字支持"),
                 ("scale", "16 世纪早期军械厂雇用 16,000 名工人", "partial", "原文为叙述性数字，未给统计口径")]),

    dict(slug="cassone-chest", type="work", sub_type="furniture", title="卡索奈长箱",
         name_en="Cassone chest", dim=D2, topic=T2, section="意大利",
         desc_zh="成对出现、由上一辈传给下一辈的木质婚礼匣：专业工匠雕刻大量装饰花纹，多为新婚夫妻准备，绘有纹章与叙事画。",
         desc_en="Pairs of wooden marriage chests carved with ornament, painted with arms and a narrative scene for newlyweds.",
         fields=[("title_original", "卡索奈长箱（cassone）／木质婚礼匣子"), ("designer", "未载（专业工匠与一位艺术家）"),
                 ("medium", "木，雕刻花纹与绘画装饰"), ("function", "家庭储物与婚礼用，通常成对、代代相传"),
                 ("production_method", "箱体上由专业工匠雕刻出大量的装饰花纹"),
                 ("design_analysis", "绘着纹章和一幅叙事性的绘画，一般由一位艺术家完成以确保细节精准；绘画可能覆盖前面、侧面或盖子")],
         related=[("英国储藏箱", "../works/english-storage-chest.md")],
         limits="「常见」为原文叙述，未给数量；《十日谈》为例句所述题材，不据此推定具体箱件。",
         ev=[("function", 71, "卡索奈长箱一般成对出现，通常由上一辈流传给下一辈", "source_claim"),
             ("production_method", 71, "箱体上一般会由专业的工匠雕刻出大量的装饰花纹", "source_claim"),
             ("design_analysis", 71, "上面绘着他们的纹章和一幅叙事性的绘画——这一般是由一位艺术家来完成，以确保细节上的精准", "source_claim")],
         claims=[("design_analysis", "长箱由工匠雕刻、艺术家绘纹章与叙事画", "supported", "原文逐字支持")]),

    # ---------- T3 航海贸易与船型 ----------
    dict(slug="caravel", type="work", sub_type="product", title="卡拉维尔轻帆船",
         name_en="Caravel", dim=D3, topic=T3, section="葡萄牙和西班牙",
         desc_zh="葡萄牙亨利王子用于探索非洲海岸的原创设计：阔体、两到三根桅杆、三角形船帆，可高速航行。",
         desc_en="An original Portuguese design used by Henry the Navigator: broad hull, two or three masts, triangular sails, capable of high speed.",
         fields=[("title_original", "卡拉维尔（caravel）"), ("designer", "未载（葡萄牙王子及航海家亨利用来探索的原创发明）"),
                 ("year", "15 到 17 世纪期间"), ("medium", "未载"), ("function", "探索非洲海岸"),
                 ("design_analysis", "阔体船只，配有两到三根桅杆，采用了三角形船帆；它可以高速航行"),
                 ("predecessor_context", "中世纪划桨船发展到可以利用风力的桅杆船；腓尼基人带桅杆的船只仍保留划桨设计")],
         related=[("克拉克大帆船", "./carrack.md")],
         limits="「原创发明」「最重要创新之一」为原文及评价性表述；原文称 15—17 世纪，未给单船建造年份。",
         ev=[("designer", 89, "这是葡萄牙王子以及航海家亨利（Henry）用来探索非洲海岸的原创发明", "source_claim"),
             ("design_analysis", 89, "卡拉维尔轻帆船是一种阔体船只，配有两到三根桅杆，采用了三角形船帆", "source_claim"),
             ("function", 89, "葡萄牙人在探索非洲海岸时使用得非常频繁", "source_claim")],
         claims=[("design_analysis", "卡拉维尔为阔体、两三桅、三角帆的快速帆船", "supported", "原文逐字支持"),
                 ("designer", "亨利王子使用该原创设计探索非洲海岸", "partial", "原文称原创发明，未记具体设计者")]),

    dict(slug="carrack", type="work", sub_type="product", title="克拉克大帆船",
         name_en="Carrack", dim=D3, topic=T3, section="葡萄牙和西班牙",
         desc_zh="15 世纪末取代卡拉维尔的远航船：吨位更大、三到四根桅杆，融合已知船型并加入更先进帆索具以在大风大浪中保持稳定。",
         desc_en="A larger long-distance ship that replaced the caravel: three to four masts, combined known types and an improved rig for stability in heavy seas.",
         fields=[("title_original", "克拉克（carrack）大帆船"), ("designer", "未载（葡萄牙船舶设计师）"),
                 ("year", "到了15世纪末期"), ("medium", "未载"), ("function", "适应印度航线和横跨大西洋等远途航行"),
                 ("design_analysis", "吨位更大、操作更复杂，配备有三到四根桅杆"),
                 ("production_method", "融合了已知船只类型的各方面设计，加入了一种更先进的新式帆索具帮助船只在大风大浪中保持稳定")],
         related=[("卡拉维尔轻帆船", "./caravel.md"), ("快速平底船", "./fluitschip.md")],
         limits="未给载重吨数、船长与建造地；「取代」为原文叙述，不据此推定卡拉维尔立即停用。",
         ev=[("year", 91, "到了15世纪末期，卡拉维尔轻帆船被克拉克（carrack）大帆船所取代", "source_claim"),
             ("design_analysis", 91, "新型船只吨位更大、操作更复杂，配备有三到四根桅杆", "source_claim"),
             ("production_method", 91, "融合了已知船只类型的各方面设计，加入了一种更先进的新式帆索具", "source_claim")],
         claims=[("design_analysis", "克拉克帆船更大、更复杂、三四桅", "supported", "原文逐字支持"),
                 ("production_method", "以已知船型融合并加装新式帆索具保持稳定", "supported", "原文逐字支持")]),

    dict(slug="fluitschip", type="work", sub_type="product", title="快速平底船（fluitschip）",
         name_en="Fluitschip", dim=D3, topic=T3, section="荷兰",
         desc_zh="荷兰为大宗货物运输设计的船：长窄造型、三桅、单层甲板下设大型货仓，船员较少、组装简便，运输成本低于他国。",
         desc_en="A Dutch bulk carrier: long narrow hull, three masts, large hold below a single deck, small crew and cheap assembly.",
         fields=[("title_original", "快速平底船（fluitschip）"), ("designer", "未载"), ("year", "15世纪后期到19世纪间"),
                 ("medium", "未载"), ("function", "装货，运输谷物、木材等大宗货物"),
                 ("design_analysis", "长窄造型，安装有三根桅杆，单层甲板下面设计有大型货仓"),
                 ("production_method", "设计的简便性和高效的船只组装方法，使荷兰以更低廉价格制造船只")],
         related=[("克拉克大帆船", "./carrack.md")],
         limits="「最伟大的创新」为原文评价；与克拉克帆船用途差异为作者对比，不建承袭关系。",
         ev=[("designer", 99, "荷兰发明了快速平底船（fluitschip），这是15世纪后期到19世纪间船舶设计中最伟大的创新", "source_claim"),
             ("design_analysis", 99, "快速平底船采用了长窄造型，安装有三根桅杆，单层甲板下面设计有大型货仓", "source_claim"),
             ("function", 99, "相比于笨重的葡萄牙克拉克帆船兼具的贸易和战争双重用途，荷兰船只设计的主要用途就是装货", "source_claim")],
         claims=[("design_analysis", "长窄三桅、单甲板下大货仓", "supported", "原文逐字支持"),
                 ("function", "以装货为主要用途，不同于克拉克的贸易战争两用", "supported", "原文逐字支持")]),

    # ---------- T4 法国皇家制造 ----------
    dict(slug="cellini-salt-cellar", type="work", sub_type="product", title="塞里尼盐罐",
         name_en="Cellini's salt cellar", dim=D2, topic=T4, section="法国",
         desc_zh="塞里尼 1540—1543 年为国王完成的黄金珐琅盐罐：海神握三叉戟、下方船形无盖盛盐器，化为美妇的「土地」旁设带盖微型爱奥尼亚神殿盛胡椒。",
         desc_en="A gold and enamel salt cellar made 1540–1543: Neptune with trident over a boat-shaped salt dish, and a micro-Ionic temple holding pepper beside a female figure of Earth.",
         fields=[("title_original", "盐罐"), ("designer", "本韦努托·塞里尼（Benvenuto Cellini, 1500—1571年）"),
                 ("year", "1540到1543年间"), ("medium", "黄金珐琅"),
                 ("function", "取悦国王的实用物件"),
                 ("design_analysis", "最著名的两个形象：“海”（通常被称之为海神），象征着盐的发源地；化身为美妇的“土地”，代表了胡椒的发源"),
                 ("process_context", "随身带来原为红衣主教伊波利托·艾斯特设计盐罐的陶土模具")],
         related=[("布勒镶嵌家具", "../works/boulle-marquetry.md")],
         limits="「里程碑式的代表」「取悦国王」为原文评价；未给尺寸、现藏地。",
         ev=[("year", 107, "他在1540到1543年间为国王完成了这件黄金珐琅质地的作品", "basic_fact"),
             ("design_analysis", 107, "其中最著名的两个是：“海”（通常被称之为海神），象征着盐的发源地；化身为美妇的“土地”，代表了胡椒的发源", "source_claim"),
             ("process_context", 107, "他随身带了一只原为红衣主教伊波利托·艾斯特（Ippolito d'Este）设计盐罐的陶土模具", "source_claim")],
         claims=[("design_analysis", "盐罐以海神与化身美妇的土地分别象征盐与胡椒", "supported", "原文逐字支持"),
                 ("process_context", "制作依托先前为红衣主教设计的陶土模具", "supported", "原文逐字支持")]),

    dict(slug="colbert-system", type="term", sub_type="concept", title="科博特国家制造体系",
         name_en="Colbert's national manufacturing system", dim=D2, topic=T4, section="法国",
         desc_zh="科博特自 1661 年起任法国财政部长：延续皇家赞助工厂但以扩大国际贸易为目的，发布数百种产品的标准法规、扩大行会并设监察组织；产量与贸易提高，却难孵化创新。",
         desc_en="Colbert's state-led system: standards and regulations for hundreds of products, an enlarged guild system and inspectors; output and trade rose but innovation suffered.",
         fields=[("term_original", "国家经济主义／国家制造体系"),
                 ("proposed_by", "简·巴普蒂斯特·科博特（Jean-Baptiste Colbert, 1619—1683年）"),
                 ("period", "1661年起，路易十四统治期间"),
                 ("definition", "把生产体系当作一种扩大国际贸易的方式，其目的并不是满足王室的私欲"),
                 ("measures", "设立并发布了一系列标准和法规；扩大行会体系；针对数百种产品发布了精确而详细的指南，并成立专门的监察组织"),
                 ("outcome", "产量提高、贸易扩大、新的永久性产业成型了，但这一粗放的法国体系在孵化创新方面难有建树")],
         related=[("英国市场家具", "../terms/english-market-demand.md")],
         limits="「扼杀不依靠国家政策的企业」「中产阶级市场无益」为作者判断，原文照录，不推广为因果定律。",
         ev=[("proposed_by", 111, "简·巴普蒂斯特·科博特(Jean-Baptiste Colbert, 1619—1683年)就任财政部长", "basic_fact"),
             ("definition", 111, "他把生产体系当作一种扩大国际贸易的方式，其目的并不是满足王室的私欲", "source_claim"),
             ("measures", 115, "科博特针对数百种产品发布了精确而详细的指南，并且成立了专门的监察组织贯彻自己的规章制度", "source_claim"),
             ("outcome", 115, "结果是产量提高、贸易扩大、新的永久性产业成型了，但这一粗放的法国体系在孵化创新方面难有建树", "source_claim")],
         claims=[("definition", "科博特把生产体系用于扩大国际贸易而非王室私欲", "supported", "原文逐字支持"),
                 ("outcome", "体系提高产量与贸易但不利创新", "supported", "原文逐字支持（作者评价）")]),

    dict(slug="boulle-marquetry", type="work", sub_type="furniture", title="布勒镶嵌家具",
         name_en="Boulle marquetry furniture", dim=D2, topic=T4, section="法国",
         desc_zh="布勒为路易十四凡尔赛宫制作的家具风格：黄铜与玳瑁镶嵌，表层装饰精致，技艺源自 16 世纪意大利工匠；其图录含钟表、书桌、镜子等。",
         desc_en="Boulle's furniture for Versailles: brass and tortoiseshell marquetry derived from 16th-century Italian craftsmen, with a design catalogue of clocks, desks and mirrors.",
         fields=[("title_original", "布勒风格（boulle，或buhl）"), ("designer", "安德烈·查尔斯·布勒（André-Charles Boulle, 1642—1732年）"),
                 ("year", "1672年被路易十四挑选为凡尔赛宫细木工匠"), ("medium", "黄铜、玳瑁、异域木材与黄金装饰"),
                 ("function", "凡尔赛宫家具与室内物件"),
                 ("design_analysis", "布勒风格的特点是精致的表层装饰，使用黄铜和玳瑁镶嵌处理——这种技艺最早出自16世纪的意大利工匠"),
                 ("catalogue", "《家具和物品的铜质与镶嵌细工新设计》包含钟表、墨水池、衣柜、书桌、镜子、枝状大烛台")],
         related=[("塞里尼盐罐", "./cellini-salt-cellar.md"), ("镶嵌工艺", "../procedures/marquetry-inlay.md")],
         relations=[rel("produced_via", "../procedures/marquetry-inlay.md", "procedure", "制作工艺", 121,
                        "使用黄铜和玳瑁镶嵌处理", "原文直书布勒风格使用黄铜与玳瑁镶嵌；work → procedure 按 produced_via 记。")],
         limits="「席卷欧洲大陆」「受到广泛模仿」为原文评价；未给单件家具尺寸。",
         ev=[("designer", 121, "安德烈·查尔斯·布勒（André-Charles Boulle, 1642—1732年）的风格与之联系最紧密", "source_claim"),
             ("design_analysis", 121, "使用黄铜和玳瑁镶嵌处理——这种技艺最早出自16世纪的意大利工匠", "source_claim"),
             ("catalogue", 123, "里面的设计包括钟表、墨水池、衣柜、书桌、金属质橱柜、高脚蜡烛台、桌子、镜子、碳架和枝状大烛台", "basic_fact")],
         claims=[("design_analysis", "布勒风格以黄铜与玳瑁镶嵌为特征，技艺源自 16 世纪意大利", "supported", "原文逐字支持")]),

    dict(slug="marquetry-inlay", type="procedure", sub_type="manufacturing_process", title="镶嵌细工",
         name_en="Marquetry inlay", dim=D2, topic=T4, section="法国",
         desc_zh="以黄铜、玳瑁与异域木材嵌饰家具表面的工艺；原文记布勒用它形成表层装饰，技艺最早出自 16 世纪意大利工匠。",
         desc_en="Surface inlay of furniture with brass, tortoiseshell and exotic woods, traced by the text to 16th-century Italian craftsmen.",
         fields=[("action_name", "镶嵌细工／marqueterie"), ("period_developed", "16世纪意大利工匠已有此技艺；17世纪由布勒用于家具"),
                 ("developed_by", "未载（16世纪意大利工匠；安德烈·查尔斯·布勒）"),
                 ("inputs", "黄铜、玳瑁、锡、象牙、异域木材"),
                 ("outputs", "带表层装饰的家具与室内物件"),
                 ("operating_mechanism", "以不同材质嵌入家具外表形成装饰花纹")],
         related=[("布勒镶嵌家具", "../works/boulle-marquetry.md")],
         limits="原文未给具体工序步骤；「最早出自」为原文承袭语句，按来源照录，不补工艺细节。",
         ev=[("inputs", 121, "家具外表以玳瑁或异域木材镶饰，内嵌黄铜、锡和象牙", "source_claim"),
             ("period_developed", 121, "这种技艺最早出自16世纪的意大利工匠", "source_claim")],
         claims=[("period_developed", "该镶嵌技艺最早出自 16 世纪意大利工匠", "supported", "原文逐字支持")]),

    # ---------- T5 英国市场家具 ----------
    dict(slug="english-market-demand", type="term", sub_type="concept", title="英国家具的大众市场",
         name_en="English mass market for furniture", dim=D2, topic=T5, section="英国",
         desc_zh="与哥白林厂只服务王室不同，英国家具面向口味各异的广大个人市场；16 世纪下半叶起关注舒适，表现在家具改良、产品线完善和软垫应用。",
         desc_en="Unlike the Gobelins, English furniture addressed a broad individual market; from the later 1500s comfort drove improved furniture, wider ranges and upholstery.",
         fields=[("term_original", "广大个人市场／舒适"),
                 ("definition", "英国的家具制造面向的是口味各不相同的广大个人市场"),
                 ("period", "16世纪下半叶伊丽莎白一世统治时期起"),
                 ("manifestation", "人们特别关注舒适这个从贵族阶层彰显出来的概念。这体现在家具改良、产品线的完善以及软垫的应用中"),
                 ("contrast", "与哥白林厂只为路易十四、王室和政府生产家具不同")],
         related=[("科博特国家制造体系", "../terms/colbert-system.md")],
         limits="「社会流动性影响更深远」为作者判断；未给市场规模数字。",
         ev=[("definition", 141, "英国的家具制造面向的是口味各不相同的广大个人市场", "source_claim"),
             ("manifestation", 141, "人们特别关注舒适这个从贵族阶层彰显出来的概念", "source_claim"),
             ("contrast", 141, "与哥白林厂只为路易十四、王室和政府生产家具不同", "source_claim")],
         claims=[("definition", "英国家具面向广大个人市场", "supported", "原文逐字支持"),
                 ("manifestation", "舒适概念体现为家具改良、产品线完善与软垫", "supported", "原文逐字支持")]),

    dict(slug="english-fashionable-chair", type="work", sub_type="furniture", title="百褶裙式椅与软垫座椅",
         name_en="Farthingale chair and upholstered seating", dim=D2, topic=T5, section="英国",
         desc_zh="17 世纪早期为贵妇宽箍裙设计的椅子：软坐垫、自座位延伸的长方形低靠背；另有低矮软垫扶手椅与沙发，以及可抽拉板片的伸缩桌。",
         desc_en="An early-17th-century chair for the wide farthingale skirt, with cushion and low rectangular back, alongside low upholstered chairs and extensible tables.",
         fields=[("title_original", "百褶裙式椅"), ("designer", "未载"), ("year", "17世纪早期"),
                 ("medium", "软垫、鲸骨圆环（用于裙而非椅）"), ("function", "适应宽箍裙并提升乘坐舒适度"),
                 ("design_analysis", "加入了软坐垫，以及从座位延伸出来的长方形低靠背；还有带软垫的扶手椅和沙发，设计得离地面较低"),
                 ("related_innovation", "伸缩桌下方可以从桌面下方拉出两个板片，方便延长使用空间")],
         related=[("英国家具的大众市场", "../terms/english-market-demand.md")],
         limits="鲸骨圆环属于裙装而非椅子本体，卡内已注明；「标志设计师认识到需求不同」为原文评价。",
         ev=[("design_analysis", 143, "其设计适应了用鲸骨圆环扩大的宽箍裙", "source_claim"),
             ("design_analysis", 143, "为了更舒适，这些椅子加入了软坐垫，以及从座位延伸出来的长方形低靠背", "source_claim"),
             ("related_innovation", 143, "伸缩桌下方可以从桌面下方拉出两个板片，方便延长使用空间", "source_claim")],
         claims=[("design_analysis", "椅子以软垫和低靠背适应宽箍裙与舒适需求", "supported", "原文逐字支持"),
                 ("related_innovation", "伸缩桌以抽出板片延长使用空间", "supported", "原文逐字支持")]),

    dict(slug="tallboy-chest", type="work", sub_type="furniture", title="高脚橱柜（tallboys）",
         name_en="Tallboy chest", dim=D2, topic=T5, section="英国",
         desc_zh="1620 年出现的简洁抽屉柜：框架加高后插入带把手的长方形抽屉；到 17 世纪 80 年代整个橱柜空间换为抽屉，高度翻倍成双层衣柜。",
         desc_en="A 1620 drawer chest with a raised frame and long drawers; by the 1680s the whole carcass became drawers, doubled in height as a tallboy.",
         fields=[("title_original", "高脚橱柜（tallboys）／高脚抽屉柜（highbys）"), ("designer", "未载"),
                 ("year", "1620年；到本世纪80年代"), ("medium", "木（原文未详）"),
                 ("function", "扩大传统橱柜的储藏空间"),
                 ("production_method", "框架加高后插入带把手的长方形抽屉；后来整个橱柜空间全部换成了抽屉，并将橱柜的高度翻倍"),
                 ("design_analysis", "用轮子或其他形式的平台支撑起来")],
         related=[("英国家具的大众市场", "../terms/english-market-demand.md"), ("卡索奈长箱", "../works/cassone-chest.md")],
         limits="英/美两种称谓按原文并列，不合并；「另一项重要创新」为原文评价。",
         ev=[("year", 145, "1620年的另一项重要创新是简洁的抽屉柜", "basic_fact"),
             ("production_method", 145, "框架加高后插入带把手的长方形抽屉，扩大了传统橱柜的储藏空间", "source_claim"),
             ("design_analysis", 145, "橱柜用轮子或其他形式的平台支撑起来", "source_claim")],
         claims=[("production_method", "以加高框架插入长抽屉扩大储藏空间", "supported", "原文逐字支持")]),

    dict(slug="english-storage-chest", type="work", sub_type="furniture", title="英国无双柜式储藏箱",
         name_en="English 'nonesuch' storage chest", dim=D2, topic=T5, section="英国",
         desc_zh="模仿意大利原型、或从德国进口、或由旅英德国工人制造的储藏箱；因亨利八世 1541 年建成的「无双宫」得名，镶嵌形式模仿建筑。",
         desc_en="Storage chests copied from Italian prototypes or made by German craftsmen in England, named after Henry VIII's Nonesuch Palace, with architectural inlay.",
         fields=[("title_original", "无双柜（nonesuch chests）"), ("designer", "未载（旅英德国工人或德国进口）"),
                 ("year", "亨利八世1541年建成「无双宫」之后"), ("medium", "木，镶嵌装饰"),
                 ("function", "储物"),
                 ("design_analysis", "其镶嵌形式模仿了建筑；名称来自“无双宫”（Nonesuch Palace）"),
                 ("production_context", "模仿自意大利原型的储藏箱或是从德国进口，或是由居住在英国的德国工人制造")],
         related=[("卡索奈长箱", "../works/cassone-chest.md")],
         relations=[rel("derived_from", "./cassone-chest.md", "work", "形制承袭", 141,
                        "模仿自意大利原型的储藏箱或是从德国进口，或是由居住在英国的德国工人制造",
                        "原文直书「模仿自意大利原型」；work → work 按 derived_from 记，不推定具体箱件。")],
         limits="原文未给该类储藏箱的完整尺寸、纹样清单；「意大利原型」未点名卡索奈，本关系按同类原型记，置信度 medium。",
         ev=[("production_context", 141, "模仿自意大利原型的储藏箱或是从德国进口，或是由居住在英国的德国工人制造", "source_claim"),
             ("design_analysis", 141, "其镶嵌形式模仿了建筑", "source_claim"),
             ("design_analysis", 141, "因亨利八世1541年建成的“无双宫”（Nonesuch Palace）得名", "basic_fact")],
         claims=[("production_context", "英国储藏箱仿意大利原型，亦有德国进口或旅英德国工人制造", "supported", "原文逐字支持")]),

    # ---------- T6 印刷与宗教改革 ----------
    dict(slug="woodblock-printing-renaissance", type="procedure", sub_type="manufacturing_process", title="欧洲早期雕版印刷",
         name_en="Early European woodblock printing", dim=D1, topic=T6, section="德国",
         desc_zh="在木板雕出图画或文字后上墨印刷的凸版方法；最初产品为扑克牌和祷告画，木刻书籍通常含 30 到 50 张单页，文字雕刻缓慢且工具不能重复使用。",
         desc_en="Relief printing from carved wood blocks, first used for playing cards and devotional prints; block books ran to 30–50 leaves with slow, non-reusable text carving.",
         fields=[("action_name", "雕版印刷／凸版印刷"), ("period_developed", "15世纪之前已有；15世纪用于木刻书籍"),
                 ("developed_by", "未载（行会分类：绘图艺术家与木匠行会的雕版师）"),
                 ("inputs", "木板、墨水、纸张"), ("outputs", "扑克牌、祷告画、木刻宗教书籍"),
                 ("process_steps", "人们在木板上雕出图画或文字后用墨水涂抹"),
                 ("operating_mechanism", "以木板凸面转印图文；文字雕刻进展非常缓慢，且生产工具不能重复使用")],
         related=[("古腾堡活字体系", "../procedures/gutenberg-system.md")],
         relations=[rel("predecessor_of", "./gutenberg-system.md", "procedure", "工艺前身", 155,
                        "正如中国的活字印刷术由雕版印刷术改进而来，古腾堡也是受到了欧洲早期雕版印刷的影响",
                        "原文以中国情形类比并直书古腾堡受欧洲雕版印刷影响；procedure → procedure 按 predecessor_of 记。")],
         limits="「由雕版改进而来」在中国部分为原文类比；欧洲部分只说「受到影响」，不写成直接承袭。",
         ev=[("process_steps", 155, "人们在木板上雕出图画或文字后用墨水涂抹，因此这种方法也被称为凸版印刷", "source_claim"),
             ("outputs", 157, "扑克牌和祷告画是最初的雕版印刷作品", "source_claim"),
             ("outputs", 157, "这些书籍也被称为木刻书籍，通常包含30到50张单页", "source_claim"),
             ("operating_mechanism", 159, "文字雕刻工作进展非常缓慢，且生产工具不能重复使用", "source_claim")],
         claims=[("process_steps", "木板雕刻上墨后以凸版印刷", "supported", "原文逐字支持"),
                 ("operating_mechanism", "文字雕刻慢、工具不可复用", "supported", "原文逐字支持")]),

    dict(slug="gutenberg-system", type="procedure", sub_type="manufacturing_process", title="古腾堡活字体系",
         name_en="Gutenberg's movable-type system", dim=D1, topic=T6, section="德国",
         desc_zh="古腾堡把问题拆成可大量生产的耐用活字、均匀压纸的机械、稳定稠厚油墨三件；以钢凸模压铜凹模造字，用亚麻籽油与灯烟制墨，螺杆金属板印刷机源自挤压装置。",
         desc_en="Gutenberg's three-part solution: durable reusable type, a screw press for even impression, and a thick oil-and-soot ink.",
         fields=[("action_name", "活字印刷"), ("period_developed", "15世纪中期"), ("developed_by", "约翰·古腾堡（Johann Gutenberg, 1398—1468年）"),
                 ("inputs", "钢材凸模、铜或黄铜、亚麻籽油、灯烟、纸张"), ("outputs", "印本"),
                 ("process_steps", "雕刻每个字母的钢材凸模；凸模按压进入较软的铜或黄铜制作凹模；活字排版后用螺杆控制的金属板按压印刷"),
                 ("operating_mechanism", "将问题拆成耐用活字、均匀压纸的机械、稳定稠厚油墨三点；油墨取代木刻雕版印刷的稀薄水性墨水")],
         related=[("欧洲早期雕版印刷", "./woodblock-printing-renaissance.md"), ("四十二行圣经", "./forty-two-line-bible.md")],
         limits="原文称其「类似」中国活字，且「有人推测」他与古腾堡在法兰克福合作；均不写成确定承袭。",
         ev=[("developed_by", 155, "德国美因茨（Mainz）的约翰·古腾堡（Johann Gutenberg, 1398—1468年）在15世纪中期设计出了一种类似的、利用浮刻字母版进行印刷的方法", "basic_fact"),
             ("operating_mechanism", 163, "一是需要可大量生产的、非手工制造的耐用活字；二是需要一种强大的机械，可以将纸张均匀地按压到凸文活字上；三是需要一种稳定的稠厚油墨", "source_claim"),
             ("process_steps", 163, "古腾堡的金匠天赋被用来雕刻每个字母的钢材凸模。这些凸模之后被按压进入较为柔软的铜或黄铜中，制作出字母的凹模", "source_claim"),
             ("operating_mechanism", 165, "古腾堡发明了一种利用亚麻籽油和灯烟制作的浓墨水", "source_claim")],
         claims=[("operating_mechanism", "古腾堡把活字印刷拆为活字、压印机械、稠墨三件事", "supported", "原文逐字支持"),
                 ("process_steps", "钢凸模压入铜或黄铜制凹模以批量造字", "supported", "原文逐字支持")]),

    dict(slug="forty-two-line-bible", type="publication", sub_type="monograph", title="四十二行圣经",
         name_en="Forty-two-line Bible", dim=D1, topic=T6, section="德国",
         desc_zh="福斯特与舍弗 1455 年问世的《圣经》：每页两个 42 行分栏、栏边留白，共 1,282 页；古腾堡一副字型含 290 种活字，姓名缩写等仍靠手工红字印刷。",
         desc_en="The 1455 Bible: two 42-line columns per page, 1,282 pages, a font of 290 sorts, with rubrication still done by hand.",
         fields=[("title_original", "《圣经》"), ("author", "未载"), ("publication_year", "1455年"),
                 ("medium", "金属活字印刷，牛皮纸；红字印刷手工完成"),
                 ("content", "拉丁文圣经文本"),
                 ("design_analysis", "每页设计了两个42行的分栏，两个分栏在栏边留出了很大的空白；每页排版了2,500多字，共1,282页"),
                 ("production_context", "古腾堡的一副字型包括了290种活字；书中所有的姓名缩写和其他例外的元素都要靠手工印刷，这种技术被称为“红字印刷”（rubrication）")],
         related=[("古腾堡活字体系", "./gutenberg-system.md")],
         limits="原文未称「四十二行圣经」这一名称，本卡标题按每页 42 行分栏的描述命名；2,500 字、1,282 页为原文数字，未复核实物。",
         ev=[("publication_year", 173, "福斯特与皮特达成共同印刷《圣经》的协议，并使其于1455年问世", "basic_fact"),
             ("design_analysis", 175, "每页设计了两个42行的分栏，两个分栏在栏边留出了很大的空白", "source_claim"),
             ("production_context", 175, "古腾堡的一副字型包括了290种活字", "source_claim"),
             ("production_context", 175, "所有的姓名缩写和其他例外的元素都要靠手工印刷，这种技术被称为“红字印刷”（rubrication）", "source_claim")],
         claims=[("design_analysis", "每页两栏各 42 行并留宽边，共 1,282 页", "supported", "原文逐字支持"),
                 ("production_context", "290 种活字；例外元素仍手工红字印刷", "supported", "原文逐字支持")]),

    dict(slug="intaglio-engraving", type="procedure", sub_type="manufacturing_process", title="凹雕术（intaglio）",
         name_en="Intaglio engraving", dim=D1, topic=T6, section="德国",
         desc_zh="在铜版上研磨凹线、填入油烟墨水再以纸张拓印的方法，与凸面印刷相反；在德国莱茵兰和意大利北部独立出现，最初产品为纸牌。",
         desc_en="Printing from incised lines in copper plates, filled with soot ink and pressed onto paper; independent appearances in the Rhineland and northern Italy.",
         fields=[("action_name", "雕刻铜版印刷术／凹雕术（intaglio）"),
                 ("period_developed", "1400年前后条件成熟；15世纪后半期出现"), ("developed_by", "未载（德国金匠，只留缩写与假名）"),
                 ("inputs", "铜版、油烟墨水、纸张"), ("outputs", "纸牌、书籍细线图画"),
                 ("process_steps", "在铜版基础上研磨凹线来制作新式雕版，将油烟当作墨水涂抹上去，再用纸张拓下字迹"),
                 ("operating_mechanism", "以凹线储墨，与浮雕术用凸面印刷的方法正好相反")],
         related=[("古腾堡活字体系", "./gutenberg-system.md")],
         limits="原文称两地「独立出现」，不建跨地承袭；发明者真实姓名已不得而知，不据此建人物卡。",
         ev=[("developed_by", 179, "雕刻铜版印刷术在德国莱茵兰和意大利北部两地独立出现", "source_claim"),
             ("process_steps", 179, "他们开始在铜版基础上研磨凹线来制作新式雕版，将油烟当作墨水涂抹上去，再用纸张拓下字迹", "source_claim"),
             ("operating_mechanism", 179, "这项技术叫作“凹雕术”（intaglio），与浮雕术用凸面印刷的方法正好相反", "source_claim"),
             ("outputs", 181, "铜版印刷术的最初产品是纸牌，但是之后这项技术也被应用到了书籍制作里的细线图画上", "source_claim")],
         claims=[("process_steps", "铜版刻凹线、涂油烟墨、覆纸拓印", "supported", "原文逐字支持"),
                 ("operating_mechanism", "凹线储墨与凸版印刷相反", "supported", "原文逐字支持")]),

    dict(slug="nuremberg-chronicle", type="publication", sub_type="monograph", title="《纽伦堡纪事》",
         name_en="Nuremberg Chronicle", dim=D1, topic=T6, section="德国",
         desc_zh="1493 年出版、克伯格公司发行的插图书：24 家出版社、100 多名工匠；六百页、645 块原创雕版组成 1,800 多幅木刻插图，雕版可重复使用。",
         desc_en="A 1493 illustrated chronicle from Koberger's firm: 24 presses, over 100 craftsmen, 645 blocks for 1,800+ woodcuts, with reusable blocks.",
         fields=[("title_original", "《纽伦堡纪事》（Liber Chronicarium）"), ("author", "哈特曼·斯科德（Hartmann Schedel）"),
                 ("publication_year", "1493年"), ("medium", "木刻插图；645块原创雕版"),
                 ("content", "从创世纪开始的世界历史叙述"),
                 ("design_analysis", "六百页的书共使用645块原创雕版组成了1,800多幅木刻插图"),
                 ("production_context", "克伯格公司拥有24家出版社，雇用工匠数目超过100人，包括排字工人、校审、印刷工、彩饰工和装订工等；雕版都是可以重复利用的")],
         related=[("古腾堡活字体系", "./gutenberg-system.md")],
         limits="1,800 幅由 645 块雕版组成，原文未说明一版多图的具体机制；样本/模型一段另立判读，不外推为现代美术编辑制度。",
         ev=[("publication_year", 187, "15世纪晚期，最出名的一本插图书是1493年出版的《纽伦堡纪事》（Liber Chronicarium）", "source_claim"),
             ("production_context", 187, "克伯格公司拥有24家出版社，雇用工匠数目超过100人", "source_claim"),
             ("design_analysis", 187, "共使用645块原创雕版组成了1,800多幅木刻插图", "source_claim"),
             ("production_context", 187, "工匠们制作的雕版都是可以重复利用的", "source_claim")],
         claims=[("design_analysis", "645 块雕版排出 1,800 多幅插图", "supported", "原文逐字支持"),
                 ("production_context", "雕版可重复利用", "supported", "原文逐字支持")]),

    dict(slug="luther-cranach-pamphlets", type="term", sub_type="concept", title="路德—克拉纳赫宣传册",
         name_en="Luther–Cranach pamphlets", dim=D1, topic=T6, section="德国",
         desc_zh="路德 1517 年九十五条论纲被大量印刷传播；他认为绘画与文字同为反对教义的媒介，邀克拉纳赫管理印刷社并印制带视觉设计的宣传册。",
         desc_en="Luther's 1517 theses were widely printed; he treated images as a medium alongside text and asked Cranach to run a press producing illustrated pamphlets.",
         fields=[("term_original", "宣传册／视觉媒介"),
                 ("definition", "路德认为，绘画和文字一样，都是反对教堂教义强有力的媒介"),
                 ("trigger", "1517年，路德在维滕堡城堡教堂门上钉上了具有鼓动性的“九十五条论纲”；之后复印件被大量印刷并传播开来"),
                 ("production", "他邀请克拉纳赫来管理积极传播新教思想的印刷社；克拉纳赫为他印制了非常多的宣传册，一些还带有丰富的视觉效果设计"),
                 ("diffusion", "随着路德的文章和复印本传向各地，其他德国人也开始模仿复制这些设计")],
         related=[("《纽伦堡纪事》", "./nuremberg-chronicle.md")],
         limits="「一些学者认为印刷业传播助推宗教改革」为原文限定，未写成单因因果；克拉纳赫工坊为原文叙述，未建机构卡。",
         ev=[("trigger", 191, "1517年，路德在维滕堡城堡教堂（Castle Church in Wittenberg）门上钉上了具有鼓动性的“九十五条论纲”", "source_claim"),
             ("definition", 195, "路德认为，绘画和文字一样，都是反对教堂教义强有力的媒介", "source_claim"),
             ("production", 195, "他邀请克拉纳赫来管理积极传播新教思想的印刷社", "source_claim"),
             ("diffusion", 195, "随着路德的文章和复印本传向各地，其他德国人也开始模仿复制这些设计", "source_claim")],
         claims=[("definition", "路德把绘画与文字并列为反教义媒介", "supported", "原文逐字支持"),
                 ("production", "克拉纳赫管理印刷社并印制带视觉设计的宣传册", "supported", "原文逐字支持")]),

    # ---------- T7 文艺复兴字体设计 ----------
    dict(slug="jenson-roman-type", type="term", sub_type="concept", title="简森罗马字体",
         name_en="Jenson's roman type", dim=D1, topic=T7, section="意大利",
         desc_zh="简森 1470 年用自制凸模为尤西比乌斯《福音护教论》制作的字模：把字体设计构建于排版印刷原则而非早期手抄本，推动字体与排版脱离手抄传统。",
         desc_en="Jenson's 1470 roman type built on the principles of typography rather than manuscripts, a break that separated type design from scribal tradition.",
         fields=[("term_original", "罗马字模"), ("proposed_by", "尼古拉斯·简森（Nicolas Jenson, 1420—1480年）"),
                 ("year", "1470年"), ("medium", "金属活字（自制凸模）"),
                 ("definition", "将字体设计构建于排版印刷的原则上，而非基于早期的手抄本"),
                 ("significance", "这是对手抄传统的一次重要突破，最终推动了字体设计和印刷排版从手抄传统中独立出来"),
                 ("documented_in", "尤西比乌斯的罗马语文章《福音护教论》（De Evangelica Praeparatione）")],
         related=[("阿尔丁出版社", "../terms/aldine-press.md")],
         limits="「被认为是有史以来最为出众的字体」为学者评价，照录不立为事实；「可能与古腾堡合作」为推测。",
         ev=[("proposed_by", 273, "在威尼斯，法国人尼古拉斯·简森（Nicolas Jenson, 1420—1480年）用自己的凸模制作出了一种影响深远的罗马字模", "source_claim"),
             ("definition", 315, "简森将字体设计构建于排版印刷的原则上，而非基于早期的手抄本", "source_claim"),
             ("significance", 315, "最终推动了字体设计和印刷排版从手抄传统中独立出来", "source_claim")],
         claims=[("definition", "简森把字体设计建立在印刷原则而非手抄本上", "supported", "原文逐字支持"),
                 ("significance", "该做法推动字体与排版脱离手抄传统", "supported", "原文逐字支持")]),

    dict(slug="aldine-press", type="term", sub_type="classification", title="阿尔丁出版社",
         name_en="Aldine Press", dim=D1, topic=T7, section="意大利",
         desc_zh="阿尔都斯 1494 年在威尼斯成立，1502 年出版希腊与罗马经典系列；以罗马字体推广出版业规范，并以口袋书和《寻爱绮梦》的排版著称。",
         desc_en="Aldus Manutius's Venice press, founded 1494, which promoted roman type and published Greek and Latin classics from 1502.",
         fields=[("term_original", "阿尔丁（Aldine）出版社"), ("founded_by", "阿尔都斯·马努蒂乌斯（Aldus Manutius, 1450—1515年）"),
                 ("year", "1494年成立；1502年出版系列作品"),
                 ("definition", "成功应用印刷手段推广经典文学读物的威尼斯印刷大亨所设立的出版社"),
                 ("activities", "在将罗马字体作为出版业规范推广到德国之外地区的工作中投入了很大努力；1502年出版了一系列希腊和罗马著名作者的作品"),
                 ("type_designer", "排版设计师为博洛尼亚的弗兰西斯科·格里夫（Francesco Griffo, 1450—1518年）")],
         related=[("简森罗马字体", "./jenson-roman-type.md"), ("格里夫斜体字", "./griffo-italic.md")],
         limits="出版社作为机构，因 sub_type 枚举限制按 classification 记；原文未给出版总数，三万至三万五千种为全欧统计，不归给该社。",
         ev=[("founded_by", 317, "阿尔都斯·马努蒂乌斯（Aldus Manutius, 1450—1515年）在将罗马字体作为出 版业规范推广到德国之外地区的工作中投入了很大努力", "source_claim"),
             ("year", 317, "他在1494年成立了阿尔丁（Aldine）出版社，在1502年出版了一系列希腊和罗马著名作者的作品", "basic_fact"),
             ("type_designer", 324, "其设计师是博洛尼亚的弗兰西斯科·格里夫（Francesco Griffo, 1450—1518年）", "source_claim")],
         claims=[("year", "1494 年成立，1502 年出版希腊罗马经典系列", "supported", "原文逐字支持")]),

    dict(slug="chancery-cursive", type="term", sub_type="classification", title="尚书院草体",
         name_en="Cancelleresca corsiva / chancery cursive", dim=D1, topic=T7, section="意大利",
         desc_zh="教皇官邸或档案馆手写的草书体，是格里夫斜体字的来源；原文并列意大利语与英语名称。",
         desc_en="The cursive hand of the papal chancery and archives, source of Griffo's italic, named in both Italian and English.",
         fields=[("term_original", "尚书院草体（cancelleresca corsiva）／宫廷草体（chancery cursive）"),
                 ("definition", "由教皇官邸或档案馆手写的草体字"),
                 ("medium", "手写"),
                 ("descendant", "格里夫是斜体字字体设计与制作的第一人，这种字体由该草体发展而来")],
         related=[("格里夫斜体字", "./griffo-italic.md")],
         limits="原文只给来源一句，未给字形样本或年代；不据此推定其更早的书写谱系。",
         ev=[("term_original", 324, "尚书院草体（cancelleresca corsiva）或宫廷草体（chancery cursive）", "basic_fact"),
             ("descendant", 324, "格里夫是斜体字字体设计与制作的第一人，这种字体由教皇官邸或档案馆手写的", "source_claim")],
         claims=[("descendant", "格里夫斜体字由教皇官邸或档案馆手写草体发展而来", "supported", "原文逐字支持")]),

    dict(slug="griffo-italic", type="term", sub_type="classification", title="格里夫斜体字",
         name_en="Griffo's italic", dim=D1, topic=T7, section="意大利",
         desc_zh="格里夫为阿尔丁出版社设计、由宫廷草体发展而来的斜体字；当代只作罗马字体辅助，阿尔都斯可能用它印口袋书以在一页容纳更多内容。",
         desc_en="Griffo's italic, developed from chancery cursive, used as an auxiliary to roman and possibly for pocket books holding more text per page.",
         fields=[("term_original", "斜体字（italic）"), ("proposed_by", "弗兰西斯科·格里夫（Francesco Griffo, 1450—1518年）"),
                 ("year", "16世纪初（阿尔丁出版社时期）"), ("medium", "金属活字"),
                 ("definition", "格里夫是斜体字字体设计与制作的第一人"),
                 ("origin", "这种字体由教皇官邸或档案馆手写的尚书院草体（cancelleresca corsiva）或宫廷草体（chancery cursive）发展而来"),
                 ("use", "当代斜体字只会用来作为罗马字体的辅助，不会被用作印刷品的主要字体；阿尔都斯可能是口袋书的发明人，他曾印制了一系列完全用斜体字印刷的口袋书")],
         related=[("尚书院草体", "./chancery-cursive.md"), ("阿尔丁出版社", "./aldine-press.md")],
         relations=[rel("derived_from", "./chancery-cursive.md", "term", "字形承袭", 324,
                        "这种字体由教皇官邸或档案馆手写的尚书院草体（cancelleresca corsiva）或宫廷草体（chancery cursive）发展而来",
                        "原文直书「发展而来」；term → term 同质承袭，不写成 person → work。")],
         limits="「第一人」「可能」均为原文限定语；不据此断言此前不存在斜体书写。",
         ev=[("proposed_by", 324, "格里夫是斜体字字体设计与制作的第一人", "source_claim"),
             ("origin", 324, "这种字体由教皇官邸或档案馆手写的尚书院草体（cancelleresca corsiva）或宫廷草体（chancery cursive）发展而来", "source_claim"),
             ("use", 324, "阿尔都斯可能是口袋书的发明人，他曾印制了一系列完全用斜体字印刷的口袋书", "source_claim")],
         claims=[("origin", "斜体字源自教皇官邸/档案馆手写草体", "supported", "原文逐字支持"),
                 ("use", "阿尔都斯可能用斜体字印口袋书以容纳更多内容", "partial", "原文用「可能」")]),

    dict(slug="hypnerotomachia-layout", type="publication", sub_type="monograph", title="《寻爱绮梦》版面",
         name_en="Hypnerotomachia Poliphili layout", dim=D1, topic=T7, section="意大利",
         desc_zh="阿尔丁 1499 年插图本：薄轮廓木刻、充足留白、无图页标题全大写且主体首字用花体；海豚与锚缠绕的出版社徽章印在末页。",
         desc_en="The 1499 Aldine illustrated book: thin-outline woodcuts, generous white space, full-capital headings and an anchor-and-dolphin device.",
         fields=[("title_original", "《寻爱绮梦》（Hypnerotomachia Poliphili）"), ("author", "弗兰西斯科·克罗纳（Francesco Colonna）"),
                 ("publication_year", "1499年（图注）"), ("medium", "罗马字体排印、木刻插图"),
                 ("content", "普力菲罗在古代城市的游历，详记古城废墟与历史碑文"),
                 ("design_analysis", "木刻印版的轮廓很薄；文字和插图周围有充足的留白；在没有图片的页面上，标题全部使用大写字母，而且主体部分的开头使用优雅的花体字"),
                 ("publisher_mark", "阿尔都斯著名的“海豚与锚缠绕”图形被印在了书籍的末页上，作为出版社的徽章符号")],
         related=[("格里夫斜体字", "./griffo-italic.md"), ("阿尔丁出版社", "./aldine-press.md")],
         limits="1499 年来自图注，正文另处未给年份；「设定新优雅标准」「取代德国厚重设计」为原文评价。",
         ev=[("content", 326, "这本书讲述了普力菲罗（Poliphilus）在古代城市的游历，书中详实记录了古城废墟和历史碑文", "source_claim"),
             ("publisher_mark", 359, "阿尔都斯著名的“海豚与锚缠绕”图形被印在了书籍的末页上，作为出版社的徽章符号", "source_claim"),
             ("design_analysis", 361, "木刻印版的轮廓很薄，不同于大部分德国印刷的造型和阴影", "source_claim"),
             ("design_analysis", 361, "文字和插图周围有充足的留白", "source_claim")],
         claims=[("design_analysis", "该书以薄轮廓木刻、充足留白与大写标题排版", "supported", "原文逐字支持"),
                 ("publisher_mark", "末页印海豚与锚缠绕徽章", "supported", "原文逐字支持")]),

    dict(slug="tory-champ-fleury", type="publication", sub_type="monograph", title="《鲜花遍野》",
         name_en="Champ Fleury", dim=D1, topic=T7, section="法国",
         desc_zh="托里 1529 年的字体理论文本：提出法语重音/撇号/变音符号，按人体比例重审罗马字体史，并在 10×10 网格中构建 23 个字母。",
         desc_en="Tory's 1529 first theoretical text on type: French accents, Roman letter proportions measured against the body, and a 10×10 grid for 23 letters.",
         fields=[("title_original", "《鲜花遍野》（Champ Fleury）"), ("author", "杰弗里·托里（Geoffroy Tory, 1480—1533年）"),
                 ("publication_year", "1529年"), ("medium", "木刻印刷；打点版画白点花纹"),
                 ("content", "以字体为主题的第一份理论文本"),
                 ("design_principle", "第一，提出重音、撇号、变音符号以及简单的标点符号来促进法语更精确表示语言细微差别；第二，重新审视罗马字体发展历史，对比字体与人体比例；第三，建议对23个字母在10×10网格中构建并给出方法"),
                 ("recognition", "这很可能是促使弗朗西斯一世在1530年任命他为“国王印刷匠”的原因")],
         related=[("加拉蒙罗马字体", "./garamond-roman.md")],
         limits="原文在跨页处断开，前三项目标分处 L0371 与 L0433，按原句合并引用，未补写中间缺失的拉丁文影印页内容。",
         ev=[("publication_year", 371, "1529年，托里完成了一件重要的字体创作——《鲜花遍野》（Champ Fleury）", "basic_fact"),
             ("content", 371, "《鲜花遍野》是以字体为主题的第一份理论文本", "source_claim"),
             ("design_principle", 371, "第一，他提出了一些形象符号，如重音、", "source_claim"),
             ("design_principle", 433, "撇号、变音符号以及简单的标点符号来促进法语更加精确地表示语言的细微差别", "source_claim"),
             ("design_principle", 433, "他建议对彼时罗马字母表中的23个字母在 $10 \\times 10$ 的网格中进行构建并给出了方法", "source_claim"),
             ("recognition", 371, "这很可能是促使弗朗西斯一世在1530年任命他为“国王印刷匠”的原因", "source_claim")],
         claims=[("design_principle", "托里以标点、人体比例和 10×10 网格三事构建字体理论", "supported", "原文逐字支持"),
                 ("recognition", "1530 年任命「国王印刷匠」可能与该书有关", "partial", "原文用「很可能」")]),

    dict(slug="garamond-roman", type="term", sub_type="classification", title="加拉蒙罗马字体",
         name_en="Garamond's roman", dim=D1, topic=T7, section="法国",
         desc_zh="加拉蒙师从托里：先做「希腊皇家字体」，后为罗伯特·艾斯提艾尼设计罗马体和斜体；字母外形更贴近金属字模而非手写模仿，注重大小写协调。",
         desc_en="Garamond, trained by Tory, designed the Grec du Roi and later roman and italic for Estienne; his letterforms follow the metal punch rather than handwriting.",
         fields=[("term_original", "加拉蒙罗马字体"), ("proposed_by", "克劳德·加拉蒙蒂（Claude Garamond，约1490—1561年）"),
                 ("year", "1550年左右"), ("medium", "金属字模"),
                 ("definition", "其罗马字体，特别是1550年左右为印刷商罗伯特·艾斯提艾尼设计的罗马体和斜体"),
                 ("early_work", "第一份委托是被称为“希腊皇家字体”（Grec du Roi）的希腊字母表，为19世纪前的希腊字母设计奠定了基调"),
                 ("design_analysis", "字母的外形更加贴近于金属字模，而非对手写体的模仿；在大小写字母的设计上十分注重协调")],
         related=[("《鲜花遍野》", "./tory-champ-fleury.md")],
         relations=[],
         limits="原文记其师从托里，但本库 trained_by 限 person→person，未建人物卡故不建该边；「贡献于法国图书设计风格」为原文评价。",
         ev=[("proposed_by", 435, "克劳德·加拉蒙蒂（Claude", "basic_fact"),
             ("definition", 437, "特别是1550年左右为印刷商罗伯特·艾斯提艾尼（Robert Estienne, 1503—1559年）设计的罗马体和斜体", "source_claim"),
             ("early_work", 437, "加拉蒙蒂的第一份委托是被称为“希腊皇家字体”（Grec du Roi）的希腊字母表", "source_claim"),
             ("design_analysis", 439, "字母的外形更加贴近于金属字模，而非对手写体的模仿", "source_claim")],
         claims=[("definition", "1550 年前后为艾斯提艾尼设计罗马体与斜体", "supported", "原文逐字支持"),
                 ("design_analysis", "字形贴近金属字模而非手写体", "supported", "原文逐字支持")]),

    # ---------- T8 印刷业与媒体 ----------
    dict(slug="caxton-press", type="work", sub_type="product", title="卡克斯顿印刷所",
         name_en="Caxton's press", dim=D3, topic=T8, section="英国",
         desc_zh="卡克斯顿约 1474 年在布鲁日印第一本英文书并设计标题，后回威斯敏斯特设所；以「印刷匠与出版人」双重身份经营，出版近一百本图书。",
         desc_en="Caxton printed the first English book at Bruges c. 1474, then set up at Westminster, combining printer and publisher in one enterprise.",
         fields=[("title_original", "卡克斯顿印刷所"), ("designer", "威廉·卡克斯顿（William Caxton，约1422—1491年）"),
                 ("year", "1474年左右；后于威斯敏斯特设所"), ("medium", "金属活字印刷"),
                 ("function", "图书印刷与出版"),
                 ("design_analysis", "在比利时布鲁日印刷了第一本英文书籍并设计了标题"),
                 ("business_model", "他创造了一种在“印刷匠与出版人”双重身份下，综合学识、工艺和商业成功进行企业运作的模式；出版的近一百本图书包括乔叟的《坎特伯雷故事集》")],
         related=[("《纽伦堡纪事》", "../publications/nuremberg-chronicle.md")],
         limits="「对协调英国地方方言有指导意义」为原文评价；近一百本为原文叙述性数字。",
         ev=[("year", 478, "1474年左右，英国人威廉·卡克斯顿（William Caxton，约1422—1491年）在比利时布鲁日（Bruges）印刷了第一本英文书籍", "basic_fact"),
             ("business_model", 488, "他创造了一种在“印刷匠与出版人”双重身份下，综合学识、工艺和商业成功进行企业运作的模式", "source_claim"),
             ("business_model", 488, "他出版的近一百本图书包括英国中世纪文学中最优秀的作品", "source_claim")],
         claims=[("business_model", "卡克斯顿以印刷匠兼出版人的模式经营", "supported", "原文逐字支持")]),

    dict(slug="plantin-polyglot-bible", type="publication", sub_type="monograph", title="普拉丁多语种《圣经》",
         name_en="Plantin Polyglot Bible", dim=D3, topic=T8, section="低地国家",
         desc_zh="普拉丁 1555 年在安特卫普开设印刷社，1573 年完成历经五年的八卷多语种《圣经》；购买法国字模并雇用法国排版师与字模雕刻师。",
         desc_en="Plantin's Antwerp press, founded 1555, completed an eight-volume polyglot Bible in 1573 using French matrices and hired French punchcutters.",
         fields=[("title_original", "八卷多语种《圣经》"), ("author", "未载"),
                 ("publication_year", "1573年完成，历经五年"), ("medium", "活字印刷；希伯来语、拉丁语、荷兰语版本"),
                 ("content", "多语种《圣经》及拉丁和希腊经典文献"),
                 ("production_context", "普拉丁购买了很多法国字模，并雇用了排版师和字模雕刻师雅各布·塞邦、纪尧姆·乐贝和他的儿子，以及罗伯特·格兰荣"),
                 ("significance", "学者印刷匠如何在宏伟的工程目标中应用高标准印刷技术来实现传播知识的愿望")],
         related=[("卡克斯顿印刷所", "./caxton-press.md")],
         limits="「完美出版」「远高于阿姆斯特丹和安特卫普」为原文评价；普拉丁人名原文作 Plutin，照录不校。",
         ev=[("publication_year", 492, "历经五年并在1573年完成的八卷多语种《圣经》", "source_claim"),
             ("production_context", 494, "普拉丁购买了很多法国字模，并雇用了本国的排版师和字模雕刻师", "source_claim"),
             ("significance", 492, "学者印刷匠是如何应用 高标准印刷技术来实现自己传播知识的愿望", "source_claim")],
         claims=[("publication_year", "八卷多语种《圣经》于 1573 年完成", "supported", "原文逐字支持"),
                 ("production_context", "使用法国字模并雇用法国排版与雕版工匠", "supported", "原文逐字支持")]),

    dict(slug="newspaper-17c", type="term", sub_type="classification", title="17世纪报纸",
         name_en="Seventeenth-century newspaper", dim=D3, topic=T8, section="后续进展",
         desc_zh="17 世纪出现的新信息传播形式：最古老正式报纸《通告——报道或新闻报》可能在 1604 年发行；英国「库朗特」新闻传单演为 1622 年《新闻周报》。",
         desc_en="A new seventeenth-century medium: the Avisa (possibly 1604) and the English coranto developing into The Weekly News in 1622.",
         fields=[("term_original", "报纸／news newspaper"),
                 ("definition", "17世纪见证了信息传播新形式的出现，例如报纸这一文字传播媒介"),
                 ("early_examples", "最古老的正式报纸《通告——报道或新闻报》（Avisa Relation oder Zeitung）在德国的沃尔芬比特尔发行，时间可能要追溯到1604年；英国小幅新闻传单被称为“库朗特”（coranto）"),
                 ("publication_year", "《新闻周报》（The Weekly News）于1622年首次出现"),
                 ("social_effect", "报纸的传播与中产阶级的崛起和教育文化程度的提升相伴相生；大部分民众可以获知发生在自己身边的事件消息，并且更深入地参与到公众事务中去")],
         related=[("普拉丁多语种《圣经》", "./plantin-polyglot-bible.md")],
         limits="1604 年为「可能」，照录不锁定；「第一个大众媒体标志」为原文评价。",
         ev=[("definition", 518, "17世纪见证了信息传播新形式的出现，例如报纸这一文字传播媒介", "source_claim"),
             ("early_examples", 518, "时间可能要追溯到1604年", "source_claim"),
             ("publication_year", 518, "其第一个正规名称是“新闻周报”（The Weekly News），于1622年首次出现", "source_claim"),
             ("social_effect", 520, "报纸的传播与中产阶级的崛起和教育文化程度的提升相伴相生", "source_claim")],
         claims=[("early_examples", "最古老正式报纸可能在 1604 年发行", "partial", "原文用「可能」"),
                 ("publication_year", "《新闻周报》1622 年首次出现", "supported", "原文逐字支持")]),

    # ---------- T9 奥斯曼宫廷工艺 ----------
    dict(slug="ehl-i-hiref", type="term", sub_type="classification", title="才艺人协会（Ehl-i-Hiref）",
         name_en="Ehl-i-Hiref", dim=D2, topic=T9, section="奥斯曼帝国",
         desc_zh="苏莱曼资助的皇家艺人与工匠团体，与行会相互独立但都对苏丹直接负责；1526 年记录 40 个团体、600 多位成员，17 世纪达 2,000 人。",
         desc_en="Royal artists' and craftsmen's groups under Suleiman, independent of guilds but answerable to the sultan: 40 groups and 600+ members c. 1526.",
         fields=[("term_original", "才艺人协会／皇家艺人和工匠团体（Ehl-i-Hiref）"),
                 ("period", "苏莱曼统治时期（1520—1566年）"),
                 ("definition", "这些团体与工匠行会相互独立，但两者都对苏莱曼直接负责"),
                 ("members", "画师、图书装订师、毛皮制作工、鞋匠、书法家、珠宝工和金匠"),
                 ("outputs", "用黄金、白银、玉、象牙和镶嵌木制作武器装备、家具、挂毯以及陶瓷瓶和瓷砖"),
                 ("advancement", "在度过学徒期后，帝国最有天赋的艺人和工匠可以在各自的领域里从学徒进阶到大师，并按照季度获取工资")],
         related=[("saz风格", "../terms/saz-style.md")],
         limits="40 团体/600 人/2,000 人为原文记录性数字，未给统计口径；「直接负责」按原文，不推断行政制度细节。",
         ev=[("definition", 536, "这些团体与工匠行会相互独立，但两者都对苏莱曼直接负责", "source_claim"),
             ("members", 538, "有画师、图书装订师、毛皮制作工、鞋匠、书法家、珠宝工和金匠", "source_claim"),
             ("outputs", 538, "他们用黄金、白银、玉、象牙和镶嵌木制作出了丰富的产品，包括了武器装备、家具、挂毯以及陶瓷瓶和瓷砖", "source_claim"),
             ("advancement", 536, "在度过学徒期后，帝国最有天赋的艺人和工匠可以在各自的领域里从学徒进阶到大师，并按照季度获取工资", "source_claim")],
         claims=[("definition", "皇家艺人团体独立于行会，直接对苏丹负责", "supported", "原文逐字支持"),
                 ("outputs", "产品涵盖武器、家具、挂毯、陶瓷瓶与瓷砖", "supported", "原文逐字支持")]),

    dict(slug="saz-style", type="term", sub_type="design_principle", title="saz 风格",
         name_en="Saz style", dim=D2, topic=T9, section="奥斯曼帝国",
         desc_zh="沙阿·库鲁在皇家画室创造的 16 世纪早期装饰风格：神话鸟兽被大花朵长叶子的植物包裹，表现力逼真；受中国和亚洲内陆影响。",
         desc_en="An early-16th-century Ottoman decorative style created by Sah Kulu: mythical birds and beasts wrapped in large-flowered, long-leaved plants.",
         fields=[("term_original", "“saz”风格"), ("proposed_by", "沙阿·库鲁（Sah Kulu，生卒年不详）"),
                 ("period", "16世纪早期；1545年成为首席画师"),
                 ("definition", "其装饰表现的是神话鸟兽被一种大花朵长叶子的植物所包裹的内容，绘画表现力非常逼真"),
                 ("influence", "“saz”风格来自一类绘画作品，受中国和亚洲内陆的影响"),
                 ("transfer", "艺术家为手稿设计装饰主题，之后移植到其他物品上，如陶瓷水瓶、挂毯和纺织品等")],
         related=[("伊兹尼克瓷砖", "../works/iznik-tiles.md")],
         relations=[rel("exemplified_by", "../works/iznik-tiles.md", "work", "风格实例", 544,
                        "“saz”风格还是出现在了伊兹尼克瓷砖上",
                        "原文直书 saz 风格出现在伊兹尼克瓷砖上；term → work 按 exemplified_by 记。")],
         limits="「受中国和亚洲内陆影响」为原文表述，未给具体作品或路径；不据此建跨章承袭关系。",
         ev=[("proposed_by", 540, "这种风格由巴格达一位名叫沙阿·库鲁（Sah Kulu，生卒年不详）的 画家创造", "source_claim"),
             ("definition", 540, "其装饰表现的是神话鸟兽被一种大花朵长叶子的植物所包裹的内容，绘画表现力非常逼真", "source_claim"),
             ("influence", 540, "“saz”风格来自一类绘画作品，受中国和亚洲内陆的影响", "source_claim"),
             ("transfer", 540, "艺术家为手稿设计装饰主题，之后移植到其他物品上，如陶瓷水瓶、挂毯和纺织品等", "source_claim")],
         claims=[("definition", "saz 以神话鸟兽与大花长叶植物相包裹为特征", "supported", "原文逐字支持"),
                 ("transfer", "手稿装饰主题被移植到陶瓷、挂毯与纺织品", "supported", "原文逐字支持")]),

    dict(slug="iznik-tiles", type="work", sub_type="ceramic", title="伊兹尼克瓷砖与陶瓷",
         name_en="Iznik tiles and ceramics", dim=D2, topic=T9, section="伊兹尼克瓷砖与陶瓷",
         desc_zh="16 世纪伊兹尼克以陶瓷与搪瓷闻名；塞利姆一世送七百工匠开发本土陶瓷以与中国、波斯陶瓷竞争，瓷砖上出现 saz 风格与松绿到硬蓝的色系。",
         desc_en="Sixteenth-century Iznik ceramics and tiles, developed with 700 craftsmen sent by Selim I to compete with Chinese and Persian wares.",
         fields=[("title_original", "伊兹尼克瓷砖与陶瓷"), ("designer", "未载（伊兹尼克陶工）"),
                 ("year", "16世纪"), ("medium", "陶与搪瓷（釉）"),
                 ("function", "宫殿、清真寺等建筑装饰与日用器"),
                 ("production_context", "塞利姆一世将七百位工匠送往伊斯坦布尔和伊兹尼克去开发本土陶瓷，将其用来与皇室精英们喜爱的中国和波斯陶瓷竞争"),
                 ("design_analysis", "“saz”风格还是出现在了伊兹尼克瓷砖上；这种风格使用了几种华美亮丽的颜色，从开始的松绿色到后来的绿色，再到珊瑚红和硬蓝色")],
         related=[("saz风格", "../terms/saz-style.md")],
         relations=[],
         limits="原文称伊兹尼克陶工创造出与皇家装饰工「完全不同的风格」，同时又说 saz 出现在瓷砖上；两说并列，未调和；七百工匠为叙述性数字。",
         ev=[("year", 544, "到了16世纪，一座位于安纳托利亚的小镇伊兹尼克（Iznik）因其陶瓷和搪瓷产品而闻名于世", "source_claim"),
             ("production_context", 544, "他将七百位工匠送往伊斯坦布尔和伊兹尼克去开发本土陶瓷", "source_claim"),
             ("design_analysis", 544, "这种风格使用了几种华美亮丽的颜色，从开始的松绿色到后来的绿色，再到珊瑚红和硬蓝色", "source_claim")],
         claims=[("production_context", "塞利姆一世迁七百工匠开发本土陶瓷以竞争中国与波斯瓷器", "supported", "原文逐字支持"),
                 ("design_analysis", "瓷砖使用 saz 风格与松绿至硬蓝色系", "supported", "原文逐字支持")]),

    # ---------- T10 奥斯曼武器与船舶 ----------
    dict(slug="yatagan", type="work", sub_type="product", title="亚塔安弯刀",
         name_en="Yatagan", dim=D3, topic=T10, section="武器和船舶",
         desc_zh="轻弧线刀刃、骨或象牙刀柄的奥斯曼刀剑：经典外形形成于巴耶济德与苏莱曼一世时期，变得更短更直，刃上常题字或用时代图案装饰。",
         desc_en="An Ottoman sword with a lightly curved blade and bone or ivory hilt, its classic form fixed under Bayezid and Suleiman.",
         fields=[("title_original", "亚塔安弯刀（Yatagan）"), ("designer", "未载（奥斯曼工匠）"),
                 ("year", "15和16世纪；经典外形在巴耶济德和苏莱曼一世统治时期形成"),
                 ("medium", "金属刀刃；骨骼或象牙刀柄"), ("function", "武器"),
                 ("design_analysis", "具有一种轻弧线刀刃，其刀柄由骨骼或象牙制造；经典外形……变得更短、更直"),
                 ("decoration", "工匠们通常在刀刃上题字装饰，或者使用具有时代代表性的图案，这与“saz”风格的变迁类似")],
         related=[("saz风格", "../terms/saz-style.md")],
         limits="「和日本人一样出众」为原文类比；图注作「亚塔安湾刀」，按转写照录并在卡名用通行写法。",
         ev=[("design_analysis", 558, "亚塔安弯刀具有一种轻弧线刀刃，其刀柄由骨骼或象牙制造", "source_claim"),
             ("year", 558, "这种刀剑的经典外形在巴耶济德和苏莱 曼一世统治时期形成，并且变得更短、更直", "source_claim"),
             ("decoration", 558, "工匠们通常在刀刃上题字装饰，或者使用具有时代代表性的图案", "source_claim")],
         claims=[("design_analysis", "轻弧刃、骨/象牙柄，经典形制更短更直", "supported", "原文逐字支持"),
                 ("decoration", "刀刃常题字或用时代图案装饰", "supported", "原文逐字支持")]),

    dict(slug="great-turkish-bombard", type="work", sub_type="product", title="大土耳其射石炮",
         name_en="Great Turkish Bombard", dim=D3, topic=T10, section="武器和船舶",
         desc_zh="奥斯曼最大加农炮：长 27 英尺（约 8.23 米），可发射 1,000 磅（约 454 公斤）石弹；匈牙利工匠奥班为穆罕默德二世铸造，助其攻破君士但丁堡城墙。",
         desc_en="The largest Ottoman cannon: 27 feet long, firing a 1,000-pound stone shot, cast by Orban for Mehmed II.",
         fields=[("title_original", "“大土耳其射石炮”（Great Turkish Bombard）"), ("designer", "奥班（Orban，出生年不详—1453年），匈牙利加农炮工匠"),
                 ("year", "1453年前后"), ("medium", "铜质铸造"), ("function", "攻城战役"),
                 ("design_analysis", "长达27英尺（长约8.23米）的加农炮，可以发射1,000磅重（约454公斤）的石质炮弹"),
                 ("production_context", "穆罕默德建造了很多加农炮铸造厂，其中最著名的是伊斯坦布尔的托普哈内（Tophane）铸造厂；1562年制造了1,012支火枪")],
         related=[("威尼斯军械厂流水线", "../terms/venice-arsenal-line.md")],
         limits="原文作「君士但丁堡」与「康斯坦丁国王」混用，照录不校；27 英尺/1,000 磅为原文数值。",
         ev=[("design_analysis", 562, "这是一门长达27英尺（长约8.23米）的加农炮，可以发射1,000磅重（约454公斤）的石质炮弹", "source_claim"),
             ("designer", 562, "一位匈牙利加农炮工匠奥班（Orban，出生年不详一", "source_claim"),
             ("designer", 562, "1453年）铸造了这门大炮，他效忠于穆罕默德二世", "source_claim"),
             ("production_context", 562, "穆罕默德建造了很多加农炮铸造厂，其中最著名的是伊斯坦布尔的托普哈内（Tophane）铸造厂", "source_claim")],
         claims=[("design_analysis", "炮长 27 英尺、发射 1,000 磅石弹", "supported", "原文逐字支持"),
                 ("designer", "奥班为穆罕默德二世铸造该炮", "supported", "原文跨页合并后逐字支持")]),

    dict(slug="ottoman-shipyards", type="term", sub_type="concept", title="奥斯曼海军军械厂",
         name_en="Ottoman naval arsenals", dim=D3, topic=T10, section="武器和船舶",
         desc_zh="巴耶济德一世建首座重要军械厂，穆罕默德二世在君士坦丁堡战役后又建一座；苏莱曼将船坞扩展到二百座，并研习威尼斯、热那亚与西班牙船型。",
         desc_en="Ottoman arsenals founded by Bayezid I and Mehmed II, expanded by Suleiman to some two hundred dockyards, studying Venetian, Genoese and Spanish designs.",
         fields=[("term_original", "军械厂／船坞"),
                 ("period", "巴耶济德一世至苏莱曼一世时期；1463—1479年与威尼斯长期战争"),
                 ("definition", "为了建成这两处军械厂，木匠、造船工人和其他工匠被带到了海岸边"),
                 ("scale", "苏莱曼一世将穆罕默德的海军军备从数座船坞扩展到了二百座"),
                 ("design_analysis", "奥斯曼船舶设计师谨慎研习了威尼斯、热那亚和西班牙的船只之后，决定在自己的划桨战船和大帆船中采用威尼斯的设计方式，在另一种“gokeler”船上采用西班牙的设计方式")],
         related=[("威尼斯军械厂流水线", "../terms/venice-arsenal-line.md")],
         limits="「世界上生产量最大的军械厂」为原文评价；「研习」不等于承袭，不建 derived_from。",
         ev=[("definition", 568, "为了建成这两处军械厂，木匠、造船工人和其他工匠被带到了海岸边", "source_claim"),
             ("scale", 568, "苏莱曼一世将穆罕默德的海军军备从数座船坞扩展到了二百座", "source_claim"),
             ("design_analysis", 568, "奥斯曼船舶设计师谨慎研习了威尼斯、热那亚和西班牙的船只", "source_claim")],
         claims=[("scale", "苏莱曼把海军军备从数座船坞扩展到二百座", "partial", "原文为叙述性数字，未给统计口径"),
                 ("design_analysis", "设计师研习威尼斯、热那亚和西班牙船只并分别采用其方式", "supported", "原文逐字支持")]),

    # ---------- T11 奥斯曼书法与印刷 ----------
    dict(slug="diwani-script", type="term", sub_type="classification", title="迪瓦尼体",
         name_en="Diwani script", dim=D1, topic=T11, section="书法、图书装饰与印刷",
         desc_zh="15 世纪晚期到 17 世纪早期发展、苏莱曼时期流行的草体字，由胡萨姆·卢米发明；可能因苏丹内阁公文使用而得名。",
         desc_en="A cursive developed late 15th to early 17th century and popular under Suleiman, attributed to Husam Rumi and probably named after the divan.",
         fields=[("term_original", "“迪瓦尼”（Diwani）"),
                 ("proposed_by", "胡萨姆·卢米（Husam Rumi，生卒年不详）"),
                 ("period", "15世纪晚期到17世纪早期；苏莱曼大帝统治时期流行"),
                 ("definition", "奥斯曼帝国的手稿被称为“迪瓦尼”（Diwani）。这是……发展起来的一种草体字"),
                 ("naming", "该手稿很有可能是因为在苏丹的“迪瓦尼”（内阁、顾问）中广泛使用而得名，他们在所有的公文命令和决议中都使用这种字体")],
         related=[("图格拉", "../terms/tughra.md")],
         limits="得名原因原文用「很有可能」，判读 partial；雅谷特的传统影响一句作为背景，未立独立卡。",
         ev=[("proposed_by", 574, "由胡萨姆·卢米（Husam Rumi，生卒年不详）发明，并在苏莱曼大帝统治时期流行开来", "source_claim"),
             ("period", 574, "这是15世纪晚期到17世纪早期发展起来的一种草体字", "source_claim"),
             ("naming", 574, "该手稿很有可能是因为在苏丹的“迪瓦尼”（内阁、顾问）中广泛使用而得名", "source_claim")],
         claims=[("period", "迪瓦尼体发展于 15 世纪晚期至 17 世纪早期", "supported", "原文逐字支持"),
                 ("naming", "得名于苏丹内阁的广泛使用", "partial", "原文用「很有可能」")]),

    dict(slug="tughra", type="term", sub_type="concept", title="图格拉（Tughra）",
         name_en="Tughra", dim=D1, topic=T11, section="书法、图书装饰与印刷",
         desc_zh="等同玉玺或皇家印章的官员书法：阿拉伯语意为「封闭的花园」，发源于苏莱曼时期；皇室抄写员为每份公文设计新的图格拉，用于硬币、建筑与公文。",
         desc_en="A calligraphic royal cipher equivalent to a seal: 'enclosed garden' in Arabic, originating under Suleiman and redrawn for each document.",
         fields=[("term_original", "图格拉（Tughra）"),
                 ("definition", "官员使用的书法是社会传播的重要形式，图格拉（Tughra）等同于玉玺图章或皇家印章"),
                 ("etymology", "在阿拉伯语中，图格拉的意思是“封闭的花园”"),
                 ("period", "发源于苏莱曼统治时期"),
                 ("production", "仅为皇家服务的皇室抄写员被称为“tughrakesh”，他们为每个公文文件设计一种新的图格拉"),
                 ("use", "它标志着苏丹或其他受封徽章官员的权威。在硬币、建筑和官 方公文中都出现过图格拉"),
                 ("evolution", "第一个图格拉仅是书法的技艺展示，但经过一个世纪，花型和涡卷线状图案就将苏丹的名字环绕起来了")],
         related=[("迪瓦尼体", "./diwani-script.md")],
         limits="苏莱曼自己的图格拉「永恒的胜利者」取自图注与正文，未给实物尺寸；「宁愿装饰而非简化文字」为原文美学判断。",
         ev=[("definition", 576, "图格拉（Tughra）等同于玉玺图章或皇家印章", "source_claim"),
             ("etymology", 576, "在阿拉伯语中，图格拉的意思是“封闭的花园”", "source_claim"),
             ("production", 576, "他们为每个公文文件设计一种新的图格拉", "source_claim"),
             ("evolution", 580, "第一个图格拉仅是书法的技艺展示，但经过一个世纪，花型和涡卷线状图案就将苏丹的名字环绕起来了", "source_claim")],
         claims=[("definition", "图格拉是等同皇家印章的官员书法", "supported", "原文逐字支持"),
                 ("production", "皇室抄写员为每份公文设计新的图格拉", "supported", "原文逐字支持")]),

    dict(slug="muteferrika-press", type="term", sub_type="concept", title="穆特菲卡出版社",
         name_en="Muteferrika's press", dim=D1, topic=T11, section="书法、图书装饰与印刷",
         desc_zh="1729 年易卜拉欣·穆特菲卡在伊斯坦布尔设立、在伊斯兰政府资助下出第一份印刷品；请愿书《印刷的效用》主张保存文档与传播知识，获准只出非宗教书籍。",
         desc_en="Ibrahim Muteferrika's Istanbul press, printing from 1729 under Islamic government patronage with a ban on religious subjects.",
         fields=[("term_original", "穆特菲卡出版社"),
                 ("founded_by", "易卜拉欣·穆特菲卡（Ibrahim Muteferrika, 1674—1745年）"),
                 ("year", "1729年；到1743年已出版17种图书"),
                 ("definition", "在伊斯兰政府的资助下，第一份印刷品于1729年由易卜拉欣·穆特菲卡设立于伊斯坦布尔的出版社出版"),
                 ("constraint", "宗教领袖为印刷行业可能会排挤大量以抄写《古兰经》为生的抄写员而担忧，因此反对其设立出版社的提议；艾哈迈德三世允许了他的印刷活动，前提是只能出版非宗教内容的书籍"),
                 ("argument", "《印刷的效用》强调保存政府文档的必要性，以及艺术和科学类的知识需要通过图书来保存，以防战争对其的破坏；印刷书籍还可以向整个帝国传播知识"),
                 ("typeface", "穆特菲卡花费了很长时 间学习印刷技术，之后设计制作了自己的阿拉伯文字字体，类似于“纳什基字体”（nashki）")],
         related=[("图格拉", "./tughra.md")],
         limits="「原先被认为是蛮夷之地的欧洲」为原文转述的沃森观点，未立为事实；1743 年 17 种图书为原文数字。",
         ev=[("year", 588, "第一份印刷品于1729年由易卜拉欣·穆特菲卡（Ibrahim Muteferrika, 1674—1745年）设立于伊斯坦布尔的出版社出版", "source_claim"),
             ("constraint", 588, "艾哈迈德三世允许了他的印刷活动，前提是只能出版非宗教内容的书籍", "source_claim"),
             ("argument", 590, "印刷书籍还可以向整个帝国传播知识", "source_claim"),
             ("typeface", 594, "之后设计制作了自己的阿拉伯文字字体", "source_claim")],
         claims=[("constraint", "出版获准但限于非宗教内容", "supported", "原文逐字支持"),
                 ("argument", "请愿书主张以印刷保存文档、艺术与科学知识并传播到全帝国", "supported", "原文逐字支持")]),

    dict(slug="arabic-type-rome", type="term", sub_type="classification", title="罗马的阿拉伯文字体",
         name_en="Arabic type in Rome", dim=D1, topic=T11, section="书法、图书装饰与印刷",
         desc_zh="1514 年法诺出现首本活字印刷阿拉伯语书；梅蒂奇出版社在罗马由格兰荣据雷蒙迪书法设计制作活字模，用于《用药标准》；1592 年出版字模说明《阿拉伯语字母表》。",
         desc_en="Arabic movable type in Italy: the 1514 Fano prayer book, Grandjon's types for the Medici press, and the 1592 Alphabetum Arabicum specimen.",
         fields=[("term_original", "阿拉伯文字体（Metallic Arabic type）"),
                 ("year", "1514年法诺；1592年梅蒂奇出版社发行字模说明"),
                 ("definition", "第一本使用活字印刷的阿拉伯语书籍 Kitab salat al-sawa'i 是关于基督教祈祷的内容，它出现在 1514 年意大利的法诺"),
                 ("production", "曾成功设计了一系列拉丁和希腊字母的法国印刷工罗伯特·格兰荣帮助其设计了一种改良的阿拉伯字体；在雷蒙迪的书法设计基础上，格兰荣制作了相当数量的活字模"),
                 ("application", "阿维森纳（Avicenna，伊斯兰医学家）的《用药标准》（Canon of Medicine）中使用了其三种字号"),
                 ("specimen", "1592年，梅蒂奇出版社发行了一 份阿拉伯字模的使用说明《阿拉伯语字母表》（Alphabetum Arabicum，图6.19）")],
         related=[("穆特菲卡出版社", "./muteferrika-press.md")],
         relations=[],
         limits="原文称法诺本「字体设计粗糙」，与梅蒂奇本不作合并；1591/1592 图注与正文并列，照录不调和。",
         ev=[("definition", 596, "第一本使用活字印刷的阿拉伯语书籍 Kitab salat al-sawa'i 是关于基督教祈祷的内容，它出现在 1514 年意大利的法诺", "source_claim"),
             ("production", 598, "格兰荣制作了相当数量的活字模", "source_claim"),
             ("application", 598, "阿维森纳（Avicenna，伊斯兰医学家）的《用药标准》（Canon of Medicine）中使用了其三种字号", "source_claim"),
             ("specimen", 598, "1592年，梅蒂奇出版社发行了一", "source_claim")],
         claims=[("definition", "1514 年法诺出现首本活字印刷阿拉伯语书", "supported", "原文逐字支持"),
                 ("production", "格兰荣据雷蒙迪书法设计制作阿拉伯活字模", "supported", "原文逐字支持")]),
]

TOPIC_META = {
    T1: ("文艺复兴技术观与劳动分工", "Renaissance Technique and Labour", D4,
         "培根、伽利略与佩蒂怎样把机械、比例和工序拆分变成可讨论的设计知识？", "defining-design"),
    T2: ("意大利工坊与素描", "Italian Workshop and Disegno", D2,
         "工坊、disegno 与铜铸、绘画、造船如何共同支撑意大利艺术生产？", "casting-and-craftsmen"),
    T3: ("航海贸易与船型", "Maritime Trade and Ship Types", D3,
         "卡拉维尔、克拉克与快速平底船怎样把船体设计转化为贸易能力？", "engineering-systems"),
    T4: ("法国皇家制造", "French Royal Manufacture", D2,
         "从塞里尼盐罐到科博特法规与布勒镶嵌，王室赞助怎样塑造生产与风格？", "casting-and-craftsmen"),
    T5: ("英国市场家具", "English Market Furniture", D2,
         "面向个人市场的英国家具怎样把舒适、抽屉与储藏变成新的设计问题？", "casting-and-craftsmen"),
    T6: ("印刷与宗教改革", "Printing and Reformation", D1,
         "雕版、活字、凹雕与宣传册如何改变文字与图像的传播？", "writing-and-lettering"),
    T7: ("文艺复兴字体设计", "Renaissance Type Design", D1,
         "简森、格里夫、托里与加拉蒙怎样让字体脱离手抄传统而成为独立的排版设计？", "writing-and-lettering"),
    T8: ("印刷业与媒体", "Printing Industry and Media", D3,
         "印刷工厂、跨国出版企业与报纸如何形成新的制造与信息组织？", "engineering-systems"),
    T9: ("奥斯曼宫廷工艺", "Ottoman Court Craft", D2,
         "皇家艺人团体、saz 风格与伊兹尼克陶瓷如何组织生产并转移装饰主题？", "casting-and-craftsmen"),
    T10: ("奥斯曼武器与船舶", "Ottoman Arms and Ships", D3,
         "弯刀、射石炮与海军军械厂怎样把金属工艺和外来船型转为帝国能力？", "engineering-systems"),
    T11: ("奥斯曼书法与印刷", "Ottoman Calligraphy and Print", D1,
         "迪瓦尼体、图格拉与阿拉伯文字体怎样在权威符号和知识传播之间取得平衡？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 6 章「欧洲文艺复兴与奥斯曼帝国（1200—1750）」"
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

**成员 KU**（第 6 章新入）：
{members}

**边界**：本 Topic 只收第 6 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch06-renaissance-ottoman.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
        p.write_text(text.rstrip() + "\n\n**第 6 章增补**：接入 " +
                     "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) +
                     "；新话题按来源分卡，不合并既有章节内容。\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第六章「欧洲文艺复兴与奥斯曼帝国（1200—1750）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 慕拉诺玻璃、威尼斯画坊、图格拉以外的书籍装饰 | L0073-L0081 | 一段一句或仅列成就，由工坊/风格卡承载 |",
              "| 西班牙雕花立橱、加瑞特·简森 | L0095/L0149 | 形制与评价各一段，可由市场家具主题后续补卡 |",
              "| 丢勒、霍尔拜因、克拉纳赫肖像与纹章 | L0255-L0263 | 人物与作品分述，本轮以印刷传播主线收录 |",
              "| 希伯来排版各印刷中心、Vaybertayts 字体 | L0502-L0506 | 仅列名与年代，无字形材料 |",
              "| 牛津菲尔字体、王家印刷局字母规则 | L0474/L0516 | 一阵一句，留待后续章节 |",
              "| 拉丁文/法文影印页转写 | L0197-L0464 等 | 原文插入的书页影印转写，非教材叙述，不建卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 引述者（佩斯、沃森、梅格思、埃辛·阿提等）：作为观点来源写入卡内，不单独立卡。",
              "- 图片与版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 王朝、君主与宗教人物名：作为背景写入卡内，不作 KU（奥班、胡萨姆·卢米等作为设计者字段）。",
              "- 参考文献目录（L0608 起）：书目信息，不作知识元。",
              ]
    (CAT / "ch06-renaissance-ottoman.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第六章", "",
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
          "- 欧洲早期雕版印刷 → 古腾堡活字体系按 `predecessor_of` 记工艺前身；原文对中国情形用「由雕版改进而来」、对欧洲只说「受到影响」，不写成同一条承袭。",
          "- 尚书院草体 → 格里夫斜体字按 `derived_from` 记同质字形承袭；「第一人」为原文限定。",
          "- 卡索奈长箱 → 英国无双柜式储藏箱按 `derived_from` 记形制承袭；原文只说「意大利原型」，未点名具体箱件，置信度 medium。",
          "- 布勒镶嵌家具 → 镶嵌细工按 `produced_via` 记工艺；奥斯曼 saz 风格 → 伊兹尼克瓷砖按 `exemplified_by` 记风格实例，两条都不与承袭边混用。",
          "- 威尼斯军械厂与奥斯曼海军军械厂同属分工与水道/船坞组织，但原文未给承袭语句，不建跨帝国关系。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0009 | 文艺复兴是否为「急剧决裂」受到质疑 | 照录争论，不站队 |",
          "| L0055/L0313 | 灯台年代 1468 年与图注 1468—1469 年 | 两说并列，不调和 |",
          "| L0163/L0183 | 舍弗生卒年跨页断开 | 合并断行，不补年 |",
          "| L0273/L0315 | 简森字体「被认为是最出众」、可能与古腾堡合作 | 判读 partial 或仅作背景 |",
          "| L0371/L0433 | 《鲜花遍野》跨页断开，中间为拉丁文影印页 | 按原句合并引用，不补写缺失内容 |",
          "| L0544 | 伊兹尼克陶工「完全不同风格」与 saz 出现在瓷砖上 | 两说并列，未调和 |",
          "| L0562 | 君士但丁堡/康斯坦丁国王混用 | 照录，不校正 |",
          "| L0596/L0604 | 阿拉伯语字模说明 1592 年正文与 1591 年图注 | 两说并列，不调和 |",
          "| L0606 | 句末在跨页处缺失 | 照录不补写 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实。判读中的 partial 保留，不为变绿改判。"]
    (REPORTS / "discovery-ch06.md").write_text("\n".join(d) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    # 引文先全量断言，失败即停，避免写坏半套数据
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
    # 用 (ku_id, field) 去重，不用 claim_id——后者带序号，重跑会换号并重复写入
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
    print("第六章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))
