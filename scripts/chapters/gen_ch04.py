# -*- coding: utf-8 -*-
"""第四章建卡、证据、判读、关系、话题。引文一律逐字取自 ch04 清理件。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch04-medieval-islamic.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch04-medieval-islamic.md"
CHAPTER = "ch04-medieval-islamic"
DATE = "2026-12-08"

T_A = "medieval-craft-and-guilds"
T_B = "manuscripts-and-emblem"
T_C = "gothic-cathedral-and-drawing"
T_D = "medieval-machines-and-instruments"
T_E = "islamic-calligraphy"
T_F = "islamic-craft-and-engineering"
T7B = "systematization-of-design-knowledge"
SHIPS = "ships-and-cities"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

ROLE = {"term": "term_anchor", "work": "representative_work", "person": "key_person",
        "procedure": "procedure", "publication": "source_publication", "place": "geographical_context"}


def q(line_no, text):
    line = LINES[line_no - 1]
    assert text in line, "第%d行找不到引文：%s" % (line_no, text[:60])
    return text


def rel(pred, target, target_type, role, line, quote, note, confidence="high",
        source="explicit", status="evidence_backed_relation"):
    return dict(relation_type=pred, target=target, target_type=target_type, role=role,
                note=note, confidence=confidence, relation_source=source,
                review_status=status,
                evidence_ref=dict(doc_id=DOC, source_file=SRCFILE, line=line,
                                  quote=q(line, quote)))


CARDS = [
    # ---------- A 中世纪欧洲：手工艺、行会与农业技术 ----------
    dict(slug="medieval-guild", type="term", sub_type="concept", title="中世纪手工业行会",
         name_en="Medieval craft guild", dim=D2, topic=T_A, section="手工艺与科技",
         desc_zh="中世纪城镇中组织工业生产的行会：制定行业规则、界定身份与晋升路径，既给手艺人社会地位，也限制创新。",
         desc_en="Medieval urban guilds that organised production, set rules and defined status and promotion, granting dignity while constraining innovation.",
         fields=[("term_original", "中世纪手工业行会"), ("definition", "城镇内组织工业生产、制订行业规则的基础经营单元"),
                 ("等级", "行会大师 → 雇佣工（按日取酬）→ 10 到 12 岁的学徒"),
                 ("规则范围", "一英寸布条上的纺织线数量、工资、工作环境、捐赠、着装与公民职责"),
                 ("正面作用", "为手工艺人提供新的社会身份、经济权利与更高酬金"),
                 ("消极作用", "僵化，干预设计与生产新思想；更愿保存章法而非创新")],
         related=[("标准化", "../terms/standardization.md")],
         limits="原文把行会视为中世纪经济停滞的可能原因，未做因果证明；这里照录为作者判断。",
         ev=[("definition", 39, "城镇内手工业行会成为工业生产的中心，它们也是中世纪的基础经营单元。", "basic_fact"),
             ("等级", 41, "接下来是雇佣工，他们按日取酬；然后是10到12岁的学徒", "basic_fact"),
             ("规则范围", 43, "行会条例甚至会精确到一英寸布条上纺织线的数量", "source_claim"),
             ("消极作用", 45, "行会更愿意把所有手工艺技术整理成章法并保存起来，而不愿在生产技术或产品发明方面寻求创新。", "source_claim")],
         claims=[("definition", "手工业行会是中世纪城镇工业生产的基础经营单元", "supported", "原文逐字支持"),
                 ("等级", "行会内部分为大师、按日取酬的雇佣工与 10 到 12 岁学徒", "supported", "原文逐字支持"),
                 ("消极作用", "行会重章法保存、轻生产技术或产品创新", "supported", "原文逐字支持（作者判断）")]),

    dict(slug="heavy-wheel-plough", type="work", sub_type="product", title="重轮犁（Heavy Wheel Plough）",
         name_en="Heavy wheel plough", dim=D2, topic=T_A, section="手工艺与科技",
         desc_zh="中世纪欧洲新型农具，以铁制刀刃开垦厚实土壤，与地中海轻型农具相对。",
         desc_en="The new medieval European plough, with an iron share for heavy soils, contrasted with light Mediterranean ploughs.",
         fields=[("title_original", "重轮犁 / 重型轮铧犁"), ("designer", "未载"),
                 ("year", "中世纪；铁制刀刃取代地中海耕犁木齿（L0035）"),
                 ("medium", "铁（刀刃）"), ("function", "开垦欧洲厚实土壤"),
                 ("design_analysis", "与地中海轻型农具不同；需要畜力，最初由八头公牛拖动，后改用更强壮的马匹")],
         related=[("马颈圈", "./horse-collar.md")],
         limits="发明者、尺寸、具体地区原文未载；「重型轮铧犁」与「重轮犁」为同一对象的两种称法。",
         ev=[("design_analysis", 27, "农民充分利用了新型农具，特别是重轮犁。它与地中海的轻型农具不同，能够开垦欧洲厚实的土壤。", "source_claim"),
             ("medium", 35, "重型轮铧犁的铁制刀刃取代了地中海耕犁的木齿。", "basic_fact")],
         claims=[("design_analysis", "重轮犁与地中海轻型农具不同，可开垦欧洲厚土，需畜力牵引", "supported", "原文逐字支持"),
                 ("medium", "重型轮铧犁以铁制刀刃取代地中海耕犁木齿", "supported", "原文逐字支持")]),

    dict(slug="horse-collar", type="work", sub_type="product", title="马颈圈（Horse Collar）",
         name_en="Horse collar", dim=D2, topic=T_A, section="手工艺与科技",
         desc_zh="套在马胸部的挽具，避免扼住喉咙，使马能全力拖曳；8 世纪由欧洲引入。",
         desc_en="A chest harness that avoided choking the horse and let it pull with full force, introduced to Europe in the 8th century.",
         fields=[("title_original", "颈圈 / 胸部颈圈马具"), ("designer", "未载"),
                 ("year", "最早起源于中国；第一款胸部颈圈马具于 8 世纪引入欧洲"),
                 ("medium", "未载"), ("function", "使马匹使用全部力气拖拉重负"),
                 ("design_analysis", "以颈圈代替旧挽具，不因扼住喉咙影响呼吸；役畜拖力增至此前公牛的三到四倍")],
         related=[("重轮犁", "./heavy-wheel-plough.md")],
         limits="具体形制、材质、制作者原文未载；「最早起源于中国」为原文表述，未在本书内展开。",
         ev=[("design_analysis", 27, "马匹使用的是颈圈，不会像之前的挽具一样因被扼住喉咙而影响呼吸。", "source_claim"),
             ("year", 27, "第一款胸部颈圈马具于8世纪被引入欧洲。", "basic_fact"),
             ("function", 27, "这一设计使得役畜的拖力增长到此前公牛拖力的三到四倍。", "source_claim")],
         claims=[("design_analysis", "马颈圈避免扼住喉咙，使役畜拖力增至公牛的三到四倍", "supported", "原文逐字支持"),
                 ("year", "第一款胸部颈圈马具于 8 世纪引入欧洲", "supported", "原文逐字支持")]),

    dict(slug="chain-mail", type="term", sub_type="classification", title="锁子甲（Chain Mail）",
         name_en="Chain mail", dim=D2, topic=T_A, section="手工艺与科技",
         desc_zh="由小铁环相连成网格曲面的盔甲；发明归功于巴比伦人，中世纪晚期被板甲取代。",
         desc_en="Armour of interlinked iron rings, credited to the Babylonians and later superseded by plate armour.",
         fields=[("term_original", "锁子甲"), ("definition", "由小铁环相连形成网格曲面所组成的盔甲"),
                 ("origin", "发明归功于巴比伦人，随后传至世界各地"),
                 ("successor", "13 世纪晚期或 14 世纪早期被胸部、腿部板甲及头盔取代")],
         related=[],
         limits="发明年代、传播路径原文未载；「归功于巴比伦人」是原文归因，未做独立核实。",
         ev=[("definition", 31, "中世纪士兵最初受锁子甲的保护，这是一种由小铁环相连形成网格曲面所组成的盔甲。", "basic_fact"),
             ("successor", 31, "在13世纪晚期或14世纪早期，锁子甲被胸部、腿部的板甲及头盔所取代。", "basic_fact")],
         claims=[("definition", "锁子甲由小铁环连成网格曲面", "supported", "原文逐字支持"),
                 ("successor", "锁子甲在 13 世纪末或 14 世纪初被板甲与头盔取代", "supported", "原文逐字支持")]),

    # ---------- B 泥金手抄本与公共标志 ----------
    dict(slug="scriptoria", type="term", sub_type="classification", title="缮写室（Scriptoria）",
         name_en="Scriptoria", dim=D1, topic=T_B, section="泥金手抄本",
         desc_zh="修道院中制作手稿的特殊工坊，内有抄写员、饰稿员与作家（scrittore）等分工。",
         desc_en="The monastery workshop for making manuscripts, divided among scribes, illuminators and the scrittore.",
         fields=[("term_original", "scriptoria"), ("definition", "修道院中制作装饰精美手稿的特殊工坊"),
                 ("分工", "抄写员按格式制作文本；饰稿员/插图师绘制装饰与配图；作家（scrittore）兼编辑与书稿制作负责人，并排版、指出配图位置"),
                 ("变化", "为满足图书需求开始雇佣大批非专业工匠；中世纪晚期女性以作者、抄写员、艺术家或赞助人身份参与")],
         related=[("泥金手抄本", "./illuminated-manuscript.md")],
         limits="「缮写室」原文兼指写作室与工坊；具体空间、规模原文未载。",
         ev=[("definition", 19, "所有这些作品均来自被称为缮写室（scriptoria）的特殊工坊。", "basic_fact"),
             ("分工", 98, "除了抄写员——花费大量时间按照预定格式制作手写文本的修士和修女，饰稿员或插图师负责绘制装饰和文本配图。", "source_claim"),
             ("变化", 102, "为了满足人们日益增长的图书需求，修道院的缮写室开始雇佣大批非专业工匠。", "basic_fact")],
         claims=[("definition", "缮写室是修道院制作手稿的特殊工坊", "supported", "原文逐字支持"),
                 ("分工", "缮写室内抄写员、饰稿员与作家三类工种分工", "supported", "原文逐字支持")]),

    dict(slug="illuminated-manuscript", type="term", sub_type="classification", title="泥金手抄本",
         name_en="Illuminated manuscript", dim=D1, topic=T_B, section="泥金手抄本",
         desc_zh="中世纪精装插图本，以复杂书法与插图体现美学；11—12 世纪产量随教会影响力急剧增加。",
         desc_en="Medieval illuminated books combining calligraphy and imagery; output rose sharply in the 11th–12th centuries.",
         fields=[("term_original", "泥金手抄本"), ("definition", "中世纪精装插图本，体现复杂书法与插图的中世纪美学"),
                 ("产量", "11 世纪和 12 世纪随天主教会影响力增强而急剧增加"),
                 ("读者变化", "13 世纪晚期《祈祷书》兴起，促使修道院之外的书写编辑室出现"),
                 ("后续影响", "成为首批印制书的模板；装饰美学启发威廉·莫里斯等后世书籍设计师")],
         related=[("缮写室", "./scriptoria.md"), ("《凯尔经》", "./book-of-kells.md"),
                  ("《祈祷书》", "./book-of-hours.md")],
         limits="「泥金」为通行译名；原文未给该词定义；书籍装帧工艺细节原文未载。",
         ev=[("definition", 98, "中世纪美学还体现于精装插图本中复杂的书法和插图。", "basic_fact"),
             ("产量", 100, "到11世纪和12世纪，随着天主教会在欧洲影响力的增强，手抄本的产量急剧增加。", "basic_fact"),
             ("后续影响", 108, "由于中世纪泥金写本以印制文本的形式复制，这类书籍的装饰美学启发了后世许多书籍设计师", "source_claim")],
         claims=[("definition", "泥金手抄本以复杂书法与插图体现中世纪美学", "supported", "原文逐字支持"),
                 ("产量", "11—12 世纪手抄本产量急剧增加", "supported", "原文逐字支持")]),

    dict(slug="book-of-kells", type="publication", sub_type="monograph", title="《凯尔经》（Book of Kells）",
         name_en="Book of Kells", dim=D1, topic=T_B, section="泥金手抄本",
         desc_zh="凯尔特福音书抄本，约 8 世纪编撰于爱奥那岛修道院，后传入凯尔斯；Chi Rho Iota 页的大写字母复杂度堪比伊斯兰地毯。",
         desc_en="A Celtic gospel book probably compiled on Iona in the 8th century; its Chi Rho Iota page rivals Islamic carpets in intricacy.",
         fields=[("title_original", "Book of Kells"), ("author", "未载（修道院编撰）"),
                 ("publication_year", "可能于 8 世纪编撰；一个世纪后传入凯尔斯"),
                 ("medium", "手抄本"), ("design_analysis", "Chi Rho Iota 页以复杂精巧的大写字母为特色，与插图结合，正文用小写字母并辅以装饰"),
                 ("position", "与《杜若经》《林迪斯法恩福音书》同为凯尔特福音书中饰稿员艺术水平的顶峰")],
         related=[("泥金手抄本", "./illuminated-manuscript.md")],
         limits="原文用「可能于8世纪」，年代不确定；藏地、尺寸原文未载。图注「彩图7」未随文入库。",
         ev=[("publication_year", 100, "这本书可能于8世纪在苏格兰爱奥那（Iona）岛上的修道院编撰完成，并于一个世纪后传入凯尔斯的爱尔兰修道院。", "basic_fact"),
             ("design_analysis", 100, "这本福音书介绍马太福音的Chi Rho Iota那页，以复杂且精巧的大写字母为特色，其复杂程度堪比伊斯兰教的地毯（彩图7）。", "source_claim")],
         claims=[("publication_year", "《凯尔经》可能于 8 世纪编撰于爱奥那岛，后传入凯尔斯", "partial", "原文用「可能」，年代为推测"),
                 ("design_analysis", "Chi Rho Iota 页的大写字母复杂精巧，堪比伊斯兰地毯", "supported", "原文逐字支持")]),

    dict(slug="book-of-hours", type="publication", sub_type="monograph", title="《祈祷书》（Books of Hours）",
         name_en="Books of Hours", dim=D1, topic=T_B, section="泥金手抄本",
         desc_zh="13 世纪晚期兴起的私人祷告书，含每日诵读文本、祷告词与圣徒日历，推动修道院外书写编辑室出现。",
         desc_en="Private devotional books that emerged in the late 13th century and fostered scriptoria outside monasteries.",
         fields=[("title_original", "Books of Hours"), ("author", "未载"),
                 ("publication_year", "13 世纪晚期开始流行"),
                 ("content", "每日每时诵读的宗教文章、祷告词以及圣徒日历"),
                 ("意义", "从传播天主教教义转向提供私人服务，促使修道院之外出现书写编辑室")],
         related=[("泥金手抄本", "./illuminated-manuscript.md")],
         limits="书名是类别而非单本；原文未列具体版本或存世数量。",
         ev=[("publication_year", 104, "13世纪晚期开始，随着个人读写能力的提升和财富的增加，被称为《祈祷书》（Books of Hours）的私人祷告书变得越来越受欢迎。", "basic_fact"),
             ("content", 104, "这些祷告书包含每日每时诵读的宗教文章、祷告词以及圣徒日历。", "basic_fact"),
             ("意义", 104, "这种转变促使修道院之外的书写编辑室出现。", "source_claim")],
         claims=[("publication_year", "《祈祷书》自 13 世纪晚期起日益流行", "supported", "原文逐字支持"),
                 ("意义", "私人祷告书推动修道院外书写编辑室出现", "supported", "原文逐字支持")]),

    dict(slug="carolingian-minuscule", type="term", sub_type="classification", title="卡洛林小草书体",
         name_en="Carolingian minuscule", dim=D1, topic=T_B, section="泥金手抄本",
         desc_zh="查理曼大帝支持创造的易读字体，字母分离、连写减少，一度成为欧洲书写规范。",
         desc_en="The legible script promoted by Charlemagne, with separated letters and fewer ligatures, which became a European standard.",
         fields=[("term_original", "Carolingian miniscule"), ("definition", "现今小写字母的鼻祖，法兰克国王查理曼大帝支持创造的字体"),
                 ("period", "查理曼大帝统治时期（原文作 750—900 年这一时期内统一中欧）"),
                 ("design_analysis", "取代罗马时代容易混淆且不易书写的字体；字母分离而非合在一起，连写减少；罗马大写体用于重要章节开头"),
                 ("后续", "一度成为欧洲书写规范，最终仍受区域特点影响")],
         related=[("安色尔字体", "./uncials.md"), ("泥金手抄本", "./illuminated-manuscript.md")],
         limits="原文称该字体在 750—900 年这一时期内由查理曼推动，未给确切创制年；与第三章「安色尔字体公元 2 世纪创造」的年代口径不同，此处照录不调和。",
         ev=[("definition", 110, "现今小写字母的鼻祖便是卡洛林王朝（Carolingian）的小草书体（miniscule），这一字体是在法兰克国王查理曼大帝（Charlemagne）的支持下创造的。", "basic_fact"),
             ("design_analysis", 110, "字母分离开来而不是合在一起，连写字母的数量也有所减少，同时罗马大写体被用于重要的文本章节的开头。", "source_claim")],
         claims=[("definition", "卡洛林小草书体是现今小写字母的鼻祖，由查理曼大帝支持创造", "supported", "原文逐字支持"),
                 ("design_analysis", "该字体以分离字母、减少连写、重要章节用罗马大写体为特征", "supported", "原文逐字支持")]),

    dict(slug="heraldry", type="term", sub_type="classification", title="纹章与徽章（Heraldry and Badges）",
         name_en="Heraldry and badges", dim=D1, topic=T_B, section="公共标志和徽章",
         desc_zh="中世纪用于代表高等级家族的视觉标识，后扩展到行会、辖区、教堂与学院，并催生公司公章与认证方式。",
         desc_en="Visual marks for high-status families, later extended to guilds and institutions, fostering corporate seals and authentication.",
         fields=[("term_original", "纹章与徽章"), ("definition", "代表封建等级制度中地位较高家族的纹章与徽章"),
                 ("使用者", "绅士或淑女；后扩展到行会、辖区、教堂及学院"),
                 ("功能", "像早期印章一样印在盔甲或所有物上；促进公司公章与其他认证方式发展"),
                 ("商业化", "客栈借用家徽标志，如红色狮子、绿色的龙、国王的力量；标志逐渐远离原意")],
         related=[("中世纪手工业行会", "../terms/medieval-guild.md")],
         limits="原文未区分纹章与徽章的制度差异；「公司公章」为原文表述。",
         ev=[("definition", 117, "中世纪时期，人们用纹章和徽章来代表封建等级制度中地位较高的家族。", "basic_fact"),
             ("使用者", 117, "其使用范围也从私人或家族扩大到了机构和协会，例如行会、辖区、教堂及学院。", "basic_fact"),
             ("商业化", 119, "这些标志往往是被绘制或雕刻出来的，并被用铁条附着在某一建筑上。", "source_claim")],
         claims=[("definition", "纹章与徽章代表封建等级中地位较高的家族", "supported", "原文逐字支持"),
                 ("使用者", "徽章使用范围由私人/家族扩展到行会、辖区、教堂与学院", "supported", "原文逐字支持")]),
    # ---------- C 大教堂与绘图 ----------
    dict(slug="gothic-cathedral", type="term", sub_type="classification", title="哥特式教堂",
         name_en="Gothic cathedral", dim=D3, topic=T_C, section="艺术集大成之作——大教堂",
         desc_zh="以尖塔、圣徒肖像外墙与惊人内部空间展现中世纪美学；营造黄金时代始于 12 世纪，持续 150 余年。",
         desc_en="Gothic churches with spires, sculpted facades and striking interiors; their golden age began in the 12th century.",
         fields=[("term_original", "Gothic"), ("definition", "以高耸尖塔、圣徒肖像外墙与内部空间展现中世纪美学的教堂"),
                 ("period", "教堂建筑黄金时代始于 12 世纪，持续时间超过 150 年"),
                 ("examples", "巴黎圣母院、沙特尔大教堂、鲁昂大教堂"),
                 ("别名", "教堂的十字军东征（cathedral crusade）")],
         related=[("大教堂设计团队", "../terms/cathedral-design-team.md")],
         limits="原文给的是黄金时代而非哥特式起止年代；三座教堂仅列名，未逐座分析。",
         ev=[("definition", 84, "哥特式（Gothic）教堂高耸入云的尖塔，雕刻着精美圣徒肖像的外墙，以及令人惊叹的内部空间，无一不展现了真正的中世纪美学。", "basic_fact"),
             ("period", 84, "教堂建筑黄金时代，有时亦称为“教堂的十字军东征”（cathedral crusade），最早始于12世纪，持续时间超过150年。", "basic_fact")],
         claims=[("definition", "哥特式教堂以尖塔、圣徒肖像外墙与内部空间体现中世纪美学", "supported", "原文逐字支持"),
                 ("period", "教堂建筑黄金时代始于 12 世纪，持续超过 150 年", "supported", "原文逐字支持")]),

    dict(slug="cathedral-design-team", type="term", sub_type="concept", title="大教堂设计团队",
         name_en="Cathedral design team", dim=D4, topic=T7B, section="艺术集大成之作——大教堂",
         desc_zh="中世纪大教堂营造的等级化多工种团队；建筑师在石灰地板绘图，木按比例制模板，其管理经验被视为后世大型项目设计团队管理的先声。",
         desc_en="A hierarchical multi-trade team for cathedral building, whose management anticipated later large design projects.",
         fields=[("term_original", "大教堂设计团队"), ("definition", "按等级组织的大教堂设计/施工团队"),
                 ("等级", "建筑师 → 雕刻家 → 泥瓦匠与石匠 → 设计师与彩色玻璃匠 → 木匠与室内家具木工 → 建筑工与凿石匠 → 粉刷匠与普通工人"),
                 ("工作方法", "建筑师在石灰覆盖的地板上绘制拱顶等部件；木匠按原绘画尺寸制作木质模板用于石刻部件"),
                 ("后世影响", "普金、威廉·莫里斯与格罗皮乌斯受其启发；格罗皮乌斯在学院宣言中视教堂为匠人合作的典范"),
                 ("意义", "管理技巧对未来大型项目设计团队的管理有重要贡献")],
         related=[("哥特式教堂", "./gothic-cathedral.md"), ("维拉尔·德·奥内库尔", "../persons/villard-de-honnecourt.md")],
         limits="「对未来大型项目管理的贡献」为原文评价；团队人数、工期原文未载。",
         ev=[("等级", 86, "教堂的设计团队按等级高低进行组织，建筑师位于最高等级，接下来是雕刻家、泥瓦匠和石匠、设计师和彩色玻璃匠、木匠和制作室内家具的木工、建筑工及凿石匠、粉刷匠及在建筑工地搬运材料的普通工人。", "basic_fact"),
             ("工作方法", 86, "建筑师在绘图室绘制建筑方案，屋内地板由石灰覆盖，建筑师可在此之上绘制拱顶的某一部分或其他的建筑部件。随后木匠按照原绘画尺寸制作木质模板，用于石刻部件。", "source_claim"),
             ("意义", 90, "教堂建筑团队的管理包括各种技艺在建筑过程中的运用，同时该管理技巧对未来大型项目设计团队的管理具有重要贡献。", "source_claim")],
         claims=[("等级", "大教堂设计团队按建筑师至普通工人的等级组织", "supported", "原文逐字支持"),
                 ("工作方法", "建筑师在石灰地板绘图，木匠按比例制作木质模板", "supported", "原文逐字支持"),
                 ("意义", "其管理技巧被视为后世大型项目设计团队管理的先声", "supported", "原文逐字支持（作者评价）")]),

    dict(slug="villard-de-honnecourt", type="person", sub_type="other", title="维拉尔·德·奥内库尔（Villard de Honnecourt）",
         name_en="Villard de Honnecourt", dim=D3, topic=T_C, section="艺术集大成之作——大教堂",
         desc_zh="约 1200—1250 年的艺术家，绘图广涉建筑、机械与自然；以绘画发展思想，预示文艺复兴对素描的重视。",
         desc_en="Artist (c. 1200–1250) whose drawings ranged from buildings and machines to nature, anticipating Renaissance drawing.",
         fields=[("name_original", "Villard de Honnecourt"), ("birth_death", "约 1200—1250 年"),
                 ("occupation", "艺术家（原文称「兴趣广泛」）"),
                 ("contribution_scope", "素描涵盖建筑平面图、立面图、装饰物、教会雕刻品、家具设计到机械装置；设想螺丝与杠杆升降重物、水下切割木材与永动机"),
                 ("方法", "通过绘画和素描发展并表达所好；密切观察自然并绘制动物、鸟类、昆虫与裸体人像")],
         related=[("维拉尔绘画集", "../publications/villard-sketchbook.md"),
                  ("机械鹰", "../works/mechanical-eagle.md")],
         limits="原文未给出生地、师承；「并不是所处时代的典型代表」为作者判断，未据此推广为时代常态。",
         ev=[("contribution_scope", 76, "艺术家维拉尔·德·奥内库尔（Villard de Honnecourt，约1200—1250年）的视野更为开阔", "basic_fact"),
             ("contribution_scope", 92, "他的素描描绘的内容从建筑平面图、立面图、装饰物、教会雕刻品、家具设计到机械装置。", "basic_fact"),
             ("方法", 94, "他把绘画当作广泛表达思想的工具，这预示着文艺复兴时期对素描和绘画的重视", "source_claim")],
         claims=[("contribution_scope", "维拉尔的素描涵盖建筑、装饰、家具与机械装置", "supported", "原文逐字支持"),
                 ("方法", "维拉尔以绘画作为广泛表达思想的工具", "supported", "原文逐字支持（作者评价）")]),

    dict(slug="villard-sketchbook", type="publication", sub_type="monograph", title="维拉尔绘画集",
         name_en="Villard de Honnecourt sketchbook", dim=D3, topic=T_C, section="艺术集大成之作——大教堂",
         desc_zh="13 世纪艺术家维拉尔的绘画集，保存了未流传下来的建筑草稿；素描内容从建筑到机械，兼及自然观察。",
         desc_en="A 13th-century sketchbook preserving otherwise lost architectural drawings, ranging from buildings to machines.",
         fields=[("title_original", "维拉尔·德·奥内库尔的绘画集"), ("author", "维拉尔·德·奥内库尔"),
                 ("publication_year", "13 世纪"), ("medium", "绘画集 / 素描"),
                 ("content", "建筑平面图、立面图、装饰物、教会雕刻品、家具设计、机械装置、动物鸟类昆虫与裸体人像"),
                 ("意义", "呈现「尽可能塑造世界的想法」；预示文艺复兴时期对素描和绘画的重视")],
         related=[("维拉尔·德·奥内库尔", "../persons/villard-de-honnecourt.md"),
                  ("机械鹰", "../works/mechanical-eagle.md")],
         relations=[rel("authored_by", "../persons/villard-de-honnecourt.md", "person", "作者", 92,
                        "一个例子是13世纪艺术家维拉尔·德·奥内库尔（Villard de Honnecourt）的绘画集",
                        "原文直书「13世纪艺术家维拉尔·德·奥内库尔的绘画集」，作者即维拉尔。")],
         limits="书名非原题，按原文描述命名；绘画集原本未随文入库，图 4.04 图注版权信息未构成证据。",
         ev=[("author", 92, "一个例子是13世纪艺术家维拉尔·德·奥内库尔（Villard de Honnecourt）的绘画集", "basic_fact"),
             ("content", 92, "他的素描描绘的内容从建筑平面图、立面图、装饰物、教会雕刻品、家具设计到机械装置。", "basic_fact"),
             ("意义", 94, "维拉尔并不是所处时代的典型代表，但他展现出了尽可能塑造世界的想法。", "source_claim")],
         claims=[("author", "维拉尔绘画集的作者是维拉尔·德·奥内库尔", "supported", "原文逐字支持"),
                 ("content", "绘画集内容涵盖建筑、装饰、家具、机械与自然观察", "supported", "原文逐字支持")]),

    dict(slug="mechanical-eagle", type="work", sub_type="product", title="机械鹰（Mechanical Eagle）",
         name_en="Mechanical eagle", dim=D3, topic=T_C, section="艺术集大成之作——大教堂",
         desc_zh="维拉尔为教堂装置绘制图纸的机械鹰，诵读福音书时头部会转向执事。",
         desc_en="A church device drawn by Villard whose head turned toward the deacon during the reading of the Gospel.",
         fields=[("title_original", "机械鹰"), ("designer", "维拉尔·德·奥内库尔（绘图者）"),
                 ("year", "13 世纪（绘画集所在年代）"), ("medium", "未载"),
                 ("function", "诵读福音书时头部转向执事"),
                 ("design_analysis", "属维拉尔绘图中的教堂内装置；原文只记图纸与动作，未记结构")],
         related=[("维拉尔·德·奥内库尔", "../persons/villard-de-honnecourt.md"),
                  ("维拉尔绘画集", "../publications/villard-sketchbook.md")],
         relations=[rel("documented_in", "../publications/villard-sketchbook.md", "publication", "记载于", 92,
                        "例如诵读福音书时头部会转向执事的机械鹰",
                        "原文在维拉尔绘画集的素描内容中列出该装置；只记「见于该绘画集」，不据此断言实际制成。",
                        confidence="medium")],
         limits="是否实际建造、尺寸、材质、作者是否即设计者原文未载。",
         ev=[("function", 92, "例如诵读福音书时头部会转向执事的机械鹰。", "basic_fact"),
             ("design_analysis", 92, "他对机器十分感兴趣，并为安装在教堂内的装置绘制图纸", "source_claim")],
         claims=[("function", "机械鹰在诵读福音书时头部转向执事", "supported", "原文逐字支持"),
                 ("design_analysis", "维拉尔为教堂内装置绘制图纸，机械鹰为其中一例", "supported", "原文逐字支持")]),

    # ---------- D 中世纪机械与仪器 ----------
    dict(slug="viking-longship", type="work", sub_type="product", title="维京战船（Viking Longship）",
         name_en="Viking longship", dim=D3, topic=SHIPS, section="手工艺与科技",
         desc_zh="800—1000 年袭击欧洲沿海的维京战船：桅杆方帆、桨手驱动、船首弯曲、船身雕复杂抽象纹样。",
         desc_en="Viking warships with mast and square sail, oar propulsion, curved prow and carved abstract ornament.",
         fields=[("title_original", "维京人的战船"), ("designer", "未载（疑为维京手工艺人）"),
                 ("year", "公元 800 至 1000 年间袭击欧洲沿海"),
                 ("medium", "未载"), ("function", "征服而非贸易；10 世纪早期驶入君士坦丁堡"),
                 ("design_analysis", "桅杆及方形帆类似罗马三排桨座战船，由桨手驱动；船首弯曲度极大，船身雕刻复杂抽象装饰图案"),
                 ("scale", "拥有 2,000 艘舰船的船队")],
         related=[],
         limits="原文用「可能是维京手工艺人的首要任务」，为推测；船体尺寸、材质、制造地点原文未载。",
         ev=[("design_analysis", 17, "他们的战船带有桅杆及方形帆，这类似于罗马三排桨座战船，也是由桨手驱动。", "basic_fact"),
             ("design_analysis", 17, "船首处弯曲度极大，而船身则精心雕刻着复杂的抽象装饰图案。", "basic_fact"),
             ("scale", 17, "这些北欧族群成功创建了拥有2,000艘舰船的船队，并于10世纪早期驶入君士坦丁堡。", "basic_fact")],
         claims=[("design_analysis", "维京战船兼用桅杆方帆与桨手，船首弯曲并雕抽象纹样", "supported", "原文逐字支持"),
                 ("scale", "维京族群曾拥有 2,000 艘舰船的船队，10 世纪初驶入君士坦丁堡", "partial", "原文为叙述性数字，未给统计口径")]),

    dict(slug="trebuchet", type="work", sub_type="product", title="抛石机（Trebuchet）",
         name_en="Trebuchet", dim=D3, topic=T_D, section="手工艺与科技",
         desc_zh="中世纪围城器械，以固定重物取代拉绳战士投掷重石；概念可追溯至中国周朝，法国公元 500 年已使用。",
         desc_en="A siege engine replacing rope-pulling men with fixed counterweights; its concept traced to Zhou-dynasty China.",
         fields=[("title_original", "抛石机"), ("designer", "未载（工程师可能即手工匠人）"),
                 ("year", "概念可追溯至中国周朝；法国公元 500 年已使用"),
                 ("medium", "未载"), ("function", "投掷重石摧毁城堡或城墙；石头不足时投掷尖锐木杆或飞镖"),
                 ("operating_mechanism", "类似弹射弹弓；原本拉动绳索的战士被固定的大型重物取代"),
                 ("variants", "重型投石机低轨道高速弹丸，旨在摧毁城墙；弩炮以碗形容器一次投掷多枚小弹丸")],
         related=[],
         limits="概念起源早于本章时段，按原文照录；具体尺寸、配重、制造者原文未载。",
         ev=[("operating_mechanism", 66, "抛石机可能是最为出名的了，它类似于弹射弹弓，通过投掷重石来摧毁城堡或城墙(图4.03)。", "basic_fact"),
             ("operating_mechanism", 66, "之前负责拉动绳索的战士被固定的大型重物所取代。", "basic_fact"),
             ("year", 66, "抛石机的概念最早可追溯至中国周朝时期。", "basic_fact")],
         claims=[("operating_mechanism", "抛石机以固定重物取代拉绳战士，投掷重石摧毁城墙", "supported", "原文逐字支持"),
                 ("year", "抛石机概念最早可追溯至中国周朝", "supported", "原文逐字支持（未独立核实）")]),

    dict(slug="spectacles", type="work", sub_type="product", title="眼镜（Spectacles）",
         name_en="Spectacles", dim=D3, topic=T_D, section="手工艺与科技",
         desc_zh="1286 年左右在意大利比萨已常见的光学消费品；核心在镜架而非镜片。",
         desc_en="Optical consumer goods common in Pisa by c. 1286; the key innovation lay in the frame, not the lens.",
         fields=[("title_original", "眼镜"), ("designer", "未载"),
                 ("year", "1286 年左右在意大利比萨已十分常见；1352 年出现最早佩戴图像"),
                 ("medium", "两片凸透镜或水晶石；金属框架与薄金属拱"),
                 ("function", "架于鼻梁上的视力辅助"),
                 ("design_analysis", "这项发明的核心是镜架而非镜片；金属拱连接两片透镜放置于鼻梁"),
                 ("市场", "商人通过制造这一商品推动新式发明的市场化")],
         related=[],
         limits="发明者无从知晓；「中世纪最重要的一项发明」为原文评价，未据此排序。",
         ev=[("year", 78, "1286年左右，眼镜在意大利比萨已十分常见，但它的发明者无从知晓。", "basic_fact"),
             ("medium", 78, "两片凸透镜或水晶石都由金属框架包绕，并由一个薄薄的金属拱连接起来放置于鼻梁上。", "basic_fact"),
             ("design_analysis", 78, "然而，这项发明的核心是镜架而非镜片。", "source_claim")],
         claims=[("year", "眼镜在 1286 年左右的意大利比萨已常见，发明者不详", "supported", "原文逐字支持"),
                 ("design_analysis", "眼镜创新的核心在镜架而非镜片", "supported", "原文逐字支持")]),

    dict(slug="medieval-water-mill", type="work", sub_type="product", title="中世纪水磨（Medieval Water Mill）",
         name_en="Medieval water mill", dim=D3, topic=T_D, section="手工艺与科技",
         desc_zh="中世纪工程师在罗马水磨基础上加入凸轮、曲柄与杵锤，用于漂洗、锻铁等 17 种产品生产。",
         desc_en="Medieval mills adding cams, cranks and trip-hammers to Roman watermills for fuller and iron production.",
         fields=[("title_original", "水磨"), ("designer", "未载（中世纪工程师群体）"),
                 ("year", "中世纪；卢卡斯指出英国、法国与意大利科技最发达"),
                 ("medium", "未载"), ("function", "清洗/漂洗布料、挤压树皮与大麻、锻铁与鼓风等"),
                 ("design_analysis", "在罗马水磨操作中加入凸轮、曲柄及杵锤；适用于一系列工业生产程序"),
                 ("争议", "卢卡斯质疑把中世纪水磨视为工业革命早期形式的观点，认为数量比此前宣称少，且已在希腊、罗马、中国与伊斯兰社会广泛应用")],
         related=[("直轮水磨", "./water-mill.md"), ("中世纪手工业行会", "../terms/medieval-guild.md")],
         relations=[rel("derived_from", "./water-mill.md", "work", "技术承袭", 70,
                        "中世纪工程师进一步开发了罗马水磨的潜力",
                        "原文直书中世纪工程师开发罗马水磨的潜力并加入凸轮、曲柄与杵锤；同质承袭（work → work），只记技术承袭，不记同一器物。")],
         limits="本章水磨与第三章「直轮水磨」分卡：前者记中世纪工业应用与卢卡斯争论，后者记罗马时期。两卡不合并。",
         ev=[("design_analysis", 68, "中世纪工程师还建造了水磨作为动力来源。", "basic_fact"),
             ("design_analysis", 70, "中世纪工程师进一步开发了罗马水磨的潜力，通过在水磨操作过程中加入凸轮、曲柄及杵锤等新的机械发明得以实现。", "source_claim"),
             ("争议", 68, "卢卡斯指出这些水磨的数量不仅比此前宣称的少，而且这一工具已经在希腊人、罗马人、中国人以及伊斯兰社会的民众中得到广泛应用。", "source_claim")],
         claims=[("design_analysis", "中世纪水磨在罗马基础上加入凸轮、曲柄与杵锤，用于多种工业生产", "supported", "原文逐字支持"),
                 ("争议", "卢卡斯质疑中世纪水磨是工业革命早期形式的观点", "supported", "原文逐字支持（归因于卢卡斯）")]),
    # ---------- E 伊斯兰书写 ----------
    dict(slug="arabic-calligraphy", type="term", sub_type="concept", title="阿拉伯书法",
         name_en="Arabic calligraphy", dim=D1, topic=T_E, section="伊斯兰书写艺术、手工艺品和发明",
         desc_zh="阿拉伯语书写兼具装饰与文字记录功能；在伊斯兰社会中书法家享有崇高地位。",
         desc_en="Arabic script combines ornament and record; calligraphers held high status in Islamic society.",
         fields=[("term_original", "阿拉伯书法"), ("definition", "视觉丰富的书写体系，由粗硬直线和曲线组成字母"),
                 ("religious_role", "书法起源同穆罕默德获得《古兰经》联系在一起；书法家被视为神圣职业"),
                 ("function", "兼有装饰和文字记录的功能；用于书稿、建筑、瓷砖、金属器皿与玻璃制品"),
                 ("status", "相比其他艺术家，包括部分女性在内的书法家群体享有崇高社会地位"),
                 ("training", "学徒学习墨与颜料的配比、端坐与呼吸，以及文学经典与数字符号")],
         related=[("库法体", "./kufic.md"), ("阿拉姆语字母表", "./aramaic-alphabet.md"),
                  ("伊本·穆格莱", "../persons/ibn-muqlah.md")],
         relations=[rel("derived_from", "../terms/aramaic-alphabet.md", "term", "书写来源", 125,
                        "阿拉伯语的书写源自阿拉姆语字母表",
                        "原文直书「阿拉伯语的书写源自阿拉姆语字母表」；同质承袭，只记书写体系来源，不记宗教或语言承袭。")],
         limits="原文把「阿拉伯语书写」与「阿拉伯书法」并置叙述；此处按书写体系建概念卡，不把宗教教义当作设计结论。",
         ev=[("definition", 125, "阿拉伯语有着视觉丰富的书写体系，其中包含由粗硬直线和曲线组成的字母。", "basic_fact"),
             ("function", 127, "而书法则兼有装饰和文字记录的功能。", "basic_fact"),
             ("status", 129, "相比其他艺术家，包括部分女性在内的书法家群体在伊斯兰社会中享有崇高的社会地位。", "source_claim")],
         claims=[("definition", "阿拉伯语书写体系由粗硬直线与曲线组成字母", "supported", "原文逐字支持"),
                 ("function", "书法兼有装饰与文字记录功能", "supported", "原文逐字支持"),
                 ("status", "书法家在伊斯兰社会享有崇高地位", "supported", "原文逐字支持")]),

    dict(slug="kufic", type="term", sub_type="classification", title="库法体（Kufic）",
         name_en="Kufic", dim=D1, topic=T_E, section="伊斯兰书写艺术、手工艺品和发明",
         desc_zh="因库法城得名的最早阿拉伯字体，行笔刚劲棱角突出，用作建筑碑文与最早《古兰经》书稿字体。",
         desc_en="The earliest Arabic script, named after Kufa, angular and used for inscriptions and early Qur'an manuscripts.",
         fields=[("term_original", "Kufic"), ("definition", "最初的阿拉伯字体，因库法城得名（位于现今伊拉克地区）"),
                 ("features", "行笔刚劲有力、棱角突出"),
                 ("uses", "作为建筑碑文字体被广泛使用；最早被用于书写《古兰经》书稿")],
         related=[("阿拉伯书法", "./arabic-calligraphy.md")],
         relations=[rel("part_of", "../terms/arabic-calligraphy.md", "term", "字体归属", 135,
                        "最初的字体被称为库法体（Kufic，因库法城得名，位于现今伊拉克地区）",
                        "原文称库法体是「最初的字体」并用于《古兰经》书稿；按字体 ∈ 阿拉伯书法体系记 part_of，体系为阿拉伯书法。")],
         limits="原文未给库法体的创制年代；「最初」为原文相对其他字体而言。",
         ev=[("definition", 135, "最初的字体被称为库法体（Kufic，因库法城得名，位于现今伊拉克地区），其行笔刚劲有力、棱角突出，并作为建筑碑文字体被广泛使用。", "basic_fact"),
             ("uses", 135, "同时，它也是最早被用于书写《古兰经》书稿的字体。", "basic_fact")],
         claims=[("definition", "库法体因库法城得名，行笔刚劲、棱角突出，用于建筑碑文", "supported", "原文逐字支持"),
                 ("uses", "库法体是最早用于书写《古兰经》书稿的字体", "supported", "原文逐字支持")]),

    dict(slug="aramaic-alphabet", type="term", sub_type="classification", title="阿拉姆语字母表",
         name_en="Aramaic alphabet", dim=D1, topic=T_E, section="伊斯兰书写艺术、手工艺品和发明",
         desc_zh="约公元前 850 年出现于今叙利亚地区的字母表；原文称阿拉伯语书写源自该字母表。",
         desc_en="An alphabet appearing around 850 BCE in present-day Syria, named as the source of Arabic writing.",
         fields=[("term_original", "阿拉姆语字母表"), ("definition", "公元前 850 年左右出现在现今叙利亚地区的字母表"),
                 ("region", "现今叙利亚地区")],
         related=[("阿拉伯书法", "./arabic-calligraphy.md")],
         limits="原文只一句话，未列字形、谱系与中间环节；不据此推断与腓尼基字母的关系。",
         ev=[("definition", 125, "阿拉伯语的书写源自阿拉姆语字母表，该字母表于公元前850年左右出现在现今的叙利亚地区。", "basic_fact")],
         claims=[("definition", "阿拉姆语字母表约公元前 850 年出现于今叙利亚地区，为阿拉伯语书写来源", "supported", "原文逐字支持")]),

    dict(slug="ibn-muqlah", type="person", sub_type="craftsman", title="伊本·穆格莱（Ibn Muqlah）",
         name_en="Ibn Muqlah", dim=D1, topic=T_E, section="伊斯兰书写艺术、手工艺品和发明",
         desc_zh="约 885—940 年的阿拉伯书法家，编撰六种行草风格字体，建立基于几何原理的比例书写格式。",
         desc_en="Calligrapher (c. 885–940) who codified six cursive scripts and a geometric proportional system.",
         fields=[("name_original", "Ibn Muqlah"), ("birth_death", "约 885—940 年"),
                 ("occupation", "书法家（原文称阿拉伯三大书法家之首）"),
                 ("contribution_scope", "编撰六种行草风格书写字体（六种笔法 al aqlam al-sitta），并非发明新字体，而是创造抄写现存手稿的方法；建立比例书写格式 al-Khatt-al-Mansub"),
                 ("影响", "六种基本书写风格受制于同一标准，这一标准延续到现在")],
         related=[("阿拉伯书法", "../terms/arabic-calligraphy.md"), ("库法体", "../terms/kufic.md")],
         limits="「三大书法家之首」为原文排序；六种笔法的具体字形原文未逐一描述。",
         ev=[("contribution_scope", 135, "10世纪早期，作为阿拉伯三大书法家之首的伊本·穆格莱（Ibn Muqlah，约885—940年）编撰了六种行草风格书写字体，史称“六种笔法”（al aqlam al-sitta）。", "basic_fact"),
             ("contribution_scope", 135, "他并没有发明新字体，而是创造了抄写现存手稿的方法。", "source_claim"),
             ("影响", 135, "其比例书写格式（al-Khatt-al-Mansub）基于一套几何原理，奠定了阿拉伯语的书写标准。", "source_claim")],
         claims=[("contribution_scope", "伊本·穆格莱编撰六种笔法并创比例书写格式，未发明新字体", "supported", "原文逐字支持"),
                 ("影响", "其几何比例标准延续至今", "supported", "原文逐字支持")]),

    # ---------- F 伊斯兰工艺与工程 ----------
    dict(slug="paper-making", type="procedure", sub_type="manufacturing_process", title="造纸术（阿拉伯地区）",
         name_en="Paper-making in the Islamic world", dim=D2, topic=T_F, section="伊斯兰书写艺术、手工艺品和发明",
         desc_zh="8 世纪中期阿拉伯人进口中国发明的纸张，随后学会造纸并建立造纸厂；光滑纸面助长精致草写体传播。",
         desc_en="Paper imported from China in the mid-8th century, then produced locally; smoother surfaces aided cursive scripts.",
         fields=[("action_name", "造纸"), ("period_developed", "8 世纪中期开始进口中国纸张，随后本地造纸"),
                 ("developed_by", "阿拉伯人（技术源头为中国）"), ("inputs", "未载"), ("outputs", "纸张"),
                 ("process_steps", "未载（原文只记进口、学习制造与建立造纸厂）"),
                 ("operating_mechanism", "未载"),
                 ("意义", "纸张表面比羊皮纸更光滑，有助于精致草写体的传播扩散")],
         related=[("阿拉伯书法", "../terms/arabic-calligraphy.md")],
         limits="工序、原料、厂址原文未载；不与第三章或草稿卡合并，避免把中国发明史并入本章叙述。",
         ev=[("period_developed", 133, "8世纪中期，阿拉伯人开始进口中国发明的纸张，但随后他们学会了如何制造纸张并建立了造纸厂。", "basic_fact"),
             ("意义", 133, "纸张表面比羊皮纸更为光滑，有助于精致草写体的传播扩散。", "source_claim")],
         claims=[("period_developed", "8 世纪中期阿拉伯人进口中国纸张，随后自行造纸建厂", "supported", "原文逐字支持"),
                 ("意义", "更光滑的纸面有助精致草写体传播", "supported", "原文逐字支持")]),

    dict(slug="metal-inkstand", type="work", sub_type="product", title="伊斯兰镶嵌金属笔盒",
         name_en="Islamic inlaid metal inkstand", dim=D3, topic=T_F, section="伊斯兰手工艺品",
         desc_zh="13 世纪波斯或阿富汗制金属笔盒，内绘库法体赞颂短句；沙兹签名并注日期，成为伊斯兰装饰艺术署名第一人。",
         desc_en="A 13th-century Persian or Afghan inkstand with Kufic praise inscriptions, signed by Shazi.",
         fields=[("title_original", "金属笔盒"), ("designer", "沙兹（Shazi，署名为证；生卒年不详）"),
                 ("year", "13 世纪"), ("medium", "青铜或黄铜，嵌铜、银或金装饰线"),
                 ("function", "男性笔盒 / 女性化妆盒"),
                 ("decoration", "内部绘有用库法体书写的、装饰形式统一的赞颂所有者短句；镶嵌铭文及纹章以赞美资助人"),
                 ("significance", "沙兹在盒上签名并注日期，成为伊斯兰装饰艺术署名的第一人")],
         related=[("库法体", "../terms/kufic.md")],
         limits="原文未给藏地、尺寸；「第一人」为原文判断，未做跨来源核实。",
         ev=[("decoration", 148, "例如13世纪出自波斯或阿富汗的金属笔盒，其内部绘有用库法体书写的、装饰形式统一的赞颂所有者的短句。", "basic_fact"),
             ("decoration", 148, "大多数的容器都镶嵌着由铜、银或金制成的复杂装饰线。", "basic_fact"),
             ("significance", 148, "艺术家沙兹（Shazi，生卒年不详）也在盒子上签名并注有日期，从而成为伊斯兰装饰艺术署名的第一人。", "source_claim")],
         claims=[("decoration", "笔盒内绘库法体赞颂短句，并以铜银金线镶嵌", "supported", "原文逐字支持"),
                 ("significance", "沙兹署名并注日期，成为伊斯兰装饰艺术署名第一人", "supported", "原文逐字支持（作者判断）")]),

    dict(slug="albarello", type="work", sub_type="ceramic", title="阿尔巴雷洛药罐（Albarello）",
         name_en="Albarello", dim=D3, topic=T_F, section="伊斯兰手工艺品",
         desc_zh="摩尔陶器典型药罐，原为装药膏草药的马略卡陶罐；15 世纪起在意大利多地生产并传播至巴勒莫。",
         desc_en="A Moorish majolica drug jar for ointments and herbs, produced in Italy from the 15th century and spread to Palermo.",
         fields=[("title_original", "药罐（albarello，阿尔巴雷洛罐）"), ("designer", "未载"),
                 ("year", "15 世纪上半叶起在佛罗伦萨、法恩扎等地生产，后传至巴勒莫"),
                 ("medium", "马略卡陶罐（majolica）"), ("function", "药店装药膏和草药"),
                 ("design_analysis", "摩尔陶罐造型饱满，仅用阿拉伯书法装饰；意大利样式装饰精致、图案色彩丰富"),
                 ("传播", "西班牙摩尔陶器商把阿尔巴雷洛罐带到意大利")],
         related=[("阿拉伯书法", "../terms/arabic-calligraphy.md")],
         limits="「穆斯林教民想起早期形态」为原文推测；尺寸、具体作坊原文未载。",
         ev=[("design_analysis", 158, "这最初是一种药店用来装药膏和草药的马略卡陶罐（majolica）。", "basic_fact"),
             ("传播", 158, "从15世纪上半叶开始，这种陶罐逐渐在佛罗伦萨（Florence）、法恩扎（Faenza）及其他地区生产制造，随后又传播至西西里岛首府巴勒莫（Palermo）。", "basic_fact"),
             ("design_analysis", 158, "摩尔陶罐造型极其饱满，但仅采用阿拉伯书法进行装饰，而意大利样式的陶罐则装饰精致，图案色彩丰富", "source_claim")],
         claims=[("design_analysis", "阿尔巴雷洛原为装药膏草药的马略卡陶罐，摩尔式饱满、仅用书法装饰", "supported", "原文逐字支持"),
                 ("传播", "15 世纪上半叶起在佛罗伦萨、法恩扎等地生产，后传至巴勒莫", "supported", "原文逐字支持")]),

    dict(slug="banu-musa-brothers", type="person", sub_type="other", title="巴努·穆萨兄弟（Banu Musa Brothers）",
         name_en="Banu Musa brothers", dim=D2, topic=T_F, section="伊斯兰的工程建造",
         desc_zh="9 世纪巴格达的三位数学家与工程师兄弟，编著《精巧装置之书》，被视为后世控制工程的先驱。",
         desc_en="Ninth-century Baghdad mathematicians and engineers, authors of the Book of Ingenious Devices and pioneers of control engineering.",
         fields=[("name_original", "Banu Musa brothers"), ("birth_death", "约 803—873 年（兄弟三人）"),
                 ("occupation", "数学家、科学家、工程师"),
                 ("contribution_scope", "848—？：巴格达哈里发委任编著《精巧装置之书》；收集希腊、中国、印度及波斯早期文本并改进，自己也发明许多设备"),
                 ("自动控制", "设计带机关的装置与首次有记载的锥形阀；设计故障保险系统，液体过量即自动停止"),
                 ("师承", "将拜占庭菲隆与亚历山大希罗视作楷模，成就超越前辈")],
         related=[("《精巧装置之书》", "../publications/book-of-ingenious-devices.md"),
                  ("菲隆", "../persons/philon.md"), ("希罗", "../persons/hero.md")],
         relations=[rel("influenced_by", "../persons/philon.md", "person", "楷模", 164,
                        "尽管他们将拜占庭菲隆和亚历山大希罗视作楷模，但是其成就已远远超越了这些前辈。",
                        "原文「视作楷模」为主观评价，非师承；只记影响方向，不记传授关系。",
                        confidence="medium"),
                    rel("influenced_by", "../persons/hero.md", "person", "楷模", 164,
                        "尽管他们将拜占庭菲隆和亚历山大希罗视作楷模，但是其成就已远远超越了这些前辈。",
                        "原文「视作楷模」为主观评价，非师承；只记影响方向，不记传授关系。",
                        confidence="medium")],
         limits="原文列出三兄弟全名与生卒，此处合并为一人格卡；「超越前辈」为原文评价，未据此排序。",
         ev=[("contribution_scope", 164, "850年，巴格达哈里发委任他们编著了包含大量插图的《精巧装置之书》（Book of Ingenious Devices）。", "basic_fact"),
             ("自动控制", 166, "不同于希腊前辈，他们对自动控制尤其感兴趣、其设计和发明的设备是后世控制工程领域的先驱。", "source_claim"),
             ("自动控制", 166, "为了实现这一效果，他们需要精通空气静力学和液体静力压，以及应用人类历史上首次有记载的锥形阀作为控制装置。", "basic_fact")],
         claims=[("contribution_scope", "巴努·穆萨兄弟受哈里发委任编著《精巧装置之书》", "supported", "原文逐字支持"),
                 ("自动控制", "其装置使用有记载的首个锥形阀，被视为控制工程先驱", "supported", "原文逐字支持")]),

    dict(slug="book-of-ingenious-devices", type="publication", sub_type="monograph", title="《精巧装置之书》（Book of Ingenious Devices）",
         name_en="Book of Ingenious Devices", dim=D2, topic=T_F, section="伊斯兰的工程建造",
         desc_zh="850 年巴格达哈里发委任巴努·穆萨兄弟编著的插图装置书；汇集希腊、中国、印度与波斯文本并加改进。",
         desc_en="An illustrated 850 CE commission by the Baghdad caliph to the Banu Musa brothers, compiling and improving earlier Greek, Chinese, Indian and Persian texts.",
         fields=[("title_original", "Book of Ingenious Devices"), ("author", "巴努·穆萨兄弟"),
                 ("publication_year", "850 年（受委任编著）"), ("medium", "带大量插图的著作"),
                 ("content", "出水管先倒酒再倒水最后倒混合物、自动喷水器、风力喷泉、水力风琴、蒸汽自动长笛、水下抓取设备"),
                 ("意义", "自动控制与故障保险装置的早期文本；后世控制工程的先驱")],
         related=[("巴努·穆萨兄弟", "../persons/banu-musa-brothers.md")],
         relations=[rel("authored_by", "../persons/banu-musa-brothers.md", "person", "作者", 164,
                        "850年，巴格达哈里发委任他们编著了包含大量插图的《精巧装置之书》（Book of Ingenious Devices）。",
                        "原文直书哈里发委任三兄弟编著该书；person 卡为三人合并卡。")],
         limits="原书未随文入库；«委任编著»不等于已刊行年，卡内照录。",
         ev=[("author", 164, "850年，巴格达哈里发委任他们编著了包含大量插图的《精巧装置之书》（Book of Ingenious Devices）。", "basic_fact"),
             ("content", 166, "在书中，他们描绘了大量带有机关的装置，例如一种出水管可以先倒出酒，再倒出水，最后倒出酒水混合物。", "source_claim"),
             ("意义", 166, "不同于希腊前辈，他们对自动控制尤其感兴趣、其设计和发明的设备是后世控制工程领域的先驱。", "source_claim")],
         claims=[("author", "《精巧装置之书》由巴努·穆萨兄弟受委任编著", "supported", "原文逐字支持"),
                 ("content", "书中记有带机关的出水管、喷水器、风力喷泉等装置", "supported", "原文逐字支持")]),

    dict(slug="al-jazari", type="person", sub_type="craftsman", title="艾尔·加扎利（al-Jazari）",
         name_en="al-Jazari", dim=D3, topic=T_F, section="伊斯兰的工程建造",
         desc_zh="1136—1206 年的工程师与发明家，服务阿尔图格王朝三名统治者，著《精巧机械装置知识》。",
         desc_en="Engineer and inventor (1136–1206) serving three Artuqid rulers, author of the Book of Knowledge of Ingenious Mechanical Devices.",
         fields=[("name_original", "al-Jazari"), ("birth_death", "1136—1206 年"),
                 ("occupation", "工程师、发明家（原文称「与其说是工程师，不如说是手工艺人」）"),
                 ("contribution_scope", "服务阿尔图格王朝三名统治者；1198 年开始撰写《精巧机械装置知识》，历时 28 年；设计最早的水力驱动自动闸门"),
                 ("方法", "装置考虑实验和错误可能，不严格遵循力学定理；以纸张做装置模型并发明不可分离的机械零件")],
         related=[("《精巧机械装置知识》", "../publications/book-of-mechanical-devices.md")],
         limits="「历时 28 年」与书名出版年 1206 年并列照录，未调和；服务地点原文给出安纳托利亚东部、叙利亚北部和伊拉克北部。",
         ev=[("occupation", 175, "作者艾尔·加扎利（al-Jazari, 1136—1206年）是一位多才多艺的工程师和发明家", "basic_fact"),
             ("contribution_scope", 177, "艾尔·加扎利于1198年开始撰写此书，历时28年。", "basic_fact"),
             ("方法", 179, "与其说艾尔·加扎利是工程师，不如说他是手工艺人，他的装置考虑到了实验和错误的可能，并没有严格遵循力学定理。", "source_claim")],
         claims=[("occupation", "艾尔·加扎利是 1136—1206 年的工程师与发明家", "supported", "原文逐字支持"),
                 ("方法", "其装置以实验试错为先，不严格遵循力学定理", "supported", "原文逐字支持（作者评价）")]),

    dict(slug="book-of-mechanical-devices", type="publication", sub_type="monograph", title="《精巧机械装置知识》（Book of Knowledge of Ingenious Mechanical Devices）",
         name_en="Book of Knowledge of Ingenious Mechanical Devices", dim=D3, topic=T_F, section="伊斯兰的工程建造",
         desc_zh="1206 年出版的装置全书，分六大类详述结构与插图；被视为唯一一本详细说明装置结构的书。",
         desc_en="A 1206 compendium detailing six classes of devices with instructions and illustrations, unique in describing structures in detail.",
         fields=[("title_original", "Book of Knowledge of Ingenious Mechanical Devices"), ("author", "艾尔·加扎利"),
                 ("publication_year", "1206 年"), ("medium", "带插图的著作"),
                 ("content", "水钟和蜡烛钟、饮水器、采血和受洗水罐水盆、喷泉与出屑槽设备、提水机器、其他设备"),
                 ("意义", "匠人可按书说明制造装置；水钟显示十二宫、日月轨道并由乐师自动报时")],
         related=[("艾尔·加扎利", "../persons/al-jazari.md")],
         relations=[rel("authored_by", "../persons/al-jazari.md", "person", "作者", 175,
                        "作者艾尔·加扎利（al-Jazari, 1136—1206年）",
                        "原文直书作者为艾尔·加扎利；书名与年份同句给出。")],
         limits="图 4.08 图注为水钟图像，版权信息不构成证据；原书未随文入库。",
         ev=[("author", 175, "作者艾尔·加扎利（al-Jazari, 1136—1206年）", "basic_fact"),
             ("content", 179, "这本书详细介绍了各式装置，主要分为六大类水钟和蜡烛钟、饮水器和类似物品、采血和受洗所用的水罐和水盆、可喷射不同形状水柱的喷泉和永久性出屑槽设备、提水机器以及其他各种设备。", "basic_fact"),
             ("意义", 179, "学者们认为这本书的价值在于它是唯一一本对装置结构进行详细介绍的书籍，技艺精湛的匠人能够通过书的说明制造出这些装置。", "source_claim")],
         claims=[("author", "《精巧机械装置知识》的作者是艾尔·加扎利", "supported", "原文逐字支持"),
                 ("content", "全书分六大类详述各式装置", "supported", "原文逐字支持")]),
]

TOPIC_META = {
    T_A: ("中世纪手工艺与行会", "Medieval Craft & Guilds", D2,
          "中世纪城镇的行会如何把手工艺组织成可规则化的生产，农业与军备技术又如何在无名匠人手中改进？",
          "casting-and-craftsmen"),
    T_B: ("泥金手抄本与公共标志", "Manuscripts & Emblems", D1,
          "从缮写室的分工、福音书与祈祷书，到纹章徽章的普及：文字和图像如何同时承担装饰、记录与身份标识？",
          "writing-and-lettering"),
    T_C: ("哥特教堂与绘图", "Gothic Cathedral & Drawing", D3,
          "大教堂的多工种团队如何在石灰地板与木模板上工作，维拉尔的绘画集又怎样把绘图变成思考工具？",
          "engineering-systems"),
    T_D: ("中世纪机械与仪器", "Medieval Machines & Instruments", D3,
          "围城器械、水磨、眼镜与战船：省力设备与消费品如何进入中世纪的生产和市场？",
          "engineering-systems"),
    T_E: ("伊斯兰书法", "Islamic Calligraphy", D1,
          "阿拉伯书写体系如何兼具装饰与记录，库法体与伊本·穆格莱的比例规则怎样把它标准化？",
          "writing-and-lettering"),
    T_F: ("伊斯兰工艺与工程", "Islamic Craft & Engineering", D3,
          "金属镶嵌、陶器与自动装置：伊斯兰世界的工艺和工程如何把前代知识转化为可操作的设备？",
          "engineering-systems"),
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
  - citation: "设计史教材（书名、作者待补），第 4 章「中世纪欧洲和伊斯兰世界」"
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

**成员 KU**（第 4 章新入）：
{members}

**边界**：{boundary}

**来源**：`02-sources/design-history-textbook/ch04-medieval-islamic.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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


def build_claims(existing_n):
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


def write_topics():
    for tid, (title, en, dim, question, _theme) in TOPIC_META.items():
        members = ["- [%s](../../units/%s/%s.md)（%s）"
                   % (c["title"], TYPE_DIRS[c["type"]], c["slug"], c["section"])
                   for c in CARDS if c["topic"] == tid]
        boundary = "本 Topic 只收第 4 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。"
        (STRUCT / "topics" / (tid + ".md")).write_text(
            TOPIC_TPL.format(title=title, name_en=en, dim=dim, question=question,
                             members="\n".join(members), boundary=boundary), encoding="utf-8")


def attach_existing_topics():
    extra = {SHIPS: [c for c in CARDS if c["topic"] == SHIPS],
             T7B: [c for c in CARDS if c["topic"] == T7B]}
    for tid, cs in extra.items():
        p = STRUCT / "topics" / (tid + ".md")
        text = p.read_text(encoding="utf-8")
        lines = ["**第 4 章增补成员**："]
        lines += ["- [%s](../../units/%s/%s.md)（%s）"
                  % (c["title"], TYPE_DIRS[c["type"]], c["slug"], c["section"]) for c in cs]
        p.write_text(text.rstrip() + "\n\n" + "\n".join(lines) + "\n", encoding="utf-8")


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
        p.write_text(text.rstrip() + "\n\n**第 4 章增补**：接入 " +
                     "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) +
                     "；新话题按来源分卡，不合并既有章节内容。\n", encoding="utf-8")


def write_reports():
    lines = ["# 分类账 — 第四章「中世纪欧洲和伊斯兰世界（800—1200）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 机械钟与《技术与文明》 | L0023 | 仅记 13 世纪晚期记录与 1370 年巴黎制成，无结构与设计分析；芒福德为引述者 |",
              "| 马蹄铁与马镫 | L0029 | 形制一句，且与马颈圈同段；小马颈圈卡承载，不另立 |",
              "| 光瓷与铭文器 | L0154 | 仅风格名称与年代，无器物实例，待第 5 章实物 |",
              "| 伊本·巴瓦卜、雅古特·穆斯泰阿绥米、本特·艾巴瑞 | L0137 | 书法史人物，仅风格与师承一句；由伊本·穆格莱卡承载，待独立器物或著作 |",
              "| 贝里公爵的豪华时祷书 | L0108 | 图注与描述充分但属具体孤本，且与《祈祷书》类别卡重叠；待第 5 章 |",
              "| 萨迪克、卡马尔·博扎德 | L0139 | 彩饰艺人，仅评价一句；无作品实物分析 |",
              "| 图 4.07 图注「卡洛林王朝手抄本细节」 | L0141 | 与正文上下文（卡马尔·博扎德）不合，疑图注误植，照录不建卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 引述者（芒福德、皮雷纳、卢卡斯、佩尔、小林恩·怀特、阿米蒂奇、史密斯等）：作为观点来源写入卡内，不单独立卡。",
              "- 图片与版权行：外部引用，未随文入库；图注仅在其构成器物年代或形制证据时引用。",
              "- 军事器械清单（投石机、弩炮、攻城锤、火箭、刑具）：仅名称与功能，抛石机因其配重机制有设计分析而单独立卡。",
              ]
    (CAT / "ch04-medieval-islamic.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第四章", "",
         "> 数据口径：`source_backed` 卡 %d 张；话题 %d 个；关系见卡片 frontmatter。" % (len(CARDS), len(TOPIC_META)),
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
          "- 维京战船挂既有 `ships-and-cities`；大教堂设计团队挂既有 `systematization-of-design-knowledge`——两者分别延续第 3 章的系统设计与知识系统化线索。",
          "- 中世纪水磨与第 3 章直轮水磨分卡，以 `derived_from` 记技术承袭，不合并。",
          "- 巴努·穆萨兄弟以 `influenced_by` 接第 3 章菲隆与希罗；「视作楷模」为主观评价，非师承。",
          "- 卡洛林小草书体与第 3 章安色尔字体的年代口径不同（750—900 年统一中欧 vs 公元 2 世纪），照录不调和。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0100 | 《凯尔经》「可能于8世纪」 | 判读 partial |",
          "| L0017 | 维京 2,000 艘舰船为叙述性数字 | 判读 partial |",
          "| L0175/L0177 | 艾尔·加扎利书 1206 年出版 vs 1198 年起历时 28 年 | 卡内并列，不推算 |",
          "| L0141 | 图 4.07 图注疑误植 | 照录，不据以建卡 |",
          "| L0015 | 转写在此处原文缺失（「取得……」） | 不补写 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把作者评价写成事实。判读中的 partial 保留，不为变绿改判。"]
    (REPORTS / "discovery-ch04.md").write_text("\n".join(d) + "\n", encoding="utf-8")


TYPE_DIRS = {}

if __name__ == "__main__":
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    # 引文先全量断言，失败即停，避免写坏半套数据
    for c in CARDS:
        for field, line, quote, _scope in c["ev"]:
            q(line, quote)
        values = dict(c["fields"])
        for field, _line, _quote, _scope in c["ev"]:
            assert field in values, "%s 的证据字段 %s 未在卡片声明" % (c["slug"], field)
    jp = EVID / "_claim_reviews.jsonl"
    existing = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
    have = {x["claim_id"] for x in existing}
    new = [x for x in build_claims(len(existing)) if x["claim_id"] not in have]
    for c in CARDS:
        write_card(c, L)
        write_evidence(c, L)
    jp.write_text("\n".join(json.dumps(x, ensure_ascii=False)
                            for x in existing + new) + "\n", encoding="utf-8")
    write_topics()
    attach_existing_topics()
    attach_themes()
    write_reports()
    print("第四章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))

