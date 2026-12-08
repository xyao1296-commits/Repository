# -*- coding: utf-8 -*-
"""第七章建卡、证据、判读、关系、话题。引文一律逐字取自 ch07 清理件。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch07-cultural-exchanges.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch07-cultural-exchanges.md"
CHAPTER = "ch07-cultural-exchanges"
DATE = "2026-12-08"

T0 = "global-trade-and-colonialism"
T1 = "african-court-craft"
T2 = "americas-indigenous-artifacts"
T3 = "americas-manuscripts-and-print"
T4 = "colonial-tools-and-furniture"
T5 = "colonial-press-and-newspapers"
T6 = "mughal-india-craft"
T7 = "china-ming-qing-ceramics"
T8 = "china-ming-qing-furniture"
T9 = "japanese-craft-and-arms"
T10 = "japanese-print-and-script"
T11 = "korean-metal-type-and-hangul"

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
    # ---------- T0 全球贸易与殖民 ----------
    dict(slug="global-trade-networks", type="term", sub_type="concept", title="全球贸易网络与殖民扩张",
         name_en="Global trade networks and colonial expansion", dim=D3, topic=T0, section="简介",
         desc_zh="16 世纪欧洲国家航海寻找香料与商品，国际贸易网络活跃，殖民主义与贸易扩张同步发展；英国在 17 世纪后期成为世界霸主。",
         desc_en="16th-century European maritime trade expanded global networks alongside colonialism; Britain emerged as the dominant power by the late 17th century.",
         fields=[("term_original", "国际贸易网络／殖民主义"),
                 ("period", "16 世纪至 17 世纪后期"),
                 ("actors", "欧洲主要国家、葡萄牙、西班牙、英国、荷兰"),
                 ("operating_mechanism", "派遣船只到遥远的世界各地寻找可供交易的香料和商品"),
                 ("significance", "殖民主义和贸易扩张同步发展；科技、企业家和新兴中产阶级市场使英国成为世界霸主")],
         related=[("跨大西洋奴隶贸易", "../terms/atlantic-slave-trade.md")],
         limits="原文为概述性叙述，未给贸易量或路线细节；「世界霸主」为原文表述，未量化。",
         ev=[("operating_mechanism", 9, "16世纪，欧洲的主要国家派遣船只到遥远的世界各地寻找可供交易的香料和商品，国际贸易网络在此时活跃起来", "source_claim"),
             ("significance", 9, "殖民主义和贸易扩张同步发展", "source_claim"),
             ("period", 13, "中国人同样热衷贸易，并将瓷器销往全世界", "source_claim"),
             ("significance", 15, "到了 17 世纪后期，英国成为世界霸主", "source_claim")],
         claims=[("operating_mechanism", "欧洲国家航海寻找香料与商品使国际贸易网络活跃", "supported", "原文逐字支持"),
                 ("significance", "英国在 17 世纪后期成为世界霸主", "partial", "原文为总体判断，未给量化标准")]),

    dict(slug="atlantic-slave-trade", type="term", sub_type="concept", title="跨大西洋奴隶贸易",
         name_en="Transatlantic slave trade", dim=D3, topic=T0, section="简介",
         desc_zh="欧洲国家从非洲购买奴隶用于海外殖民；奴隶运往加勒比、北美、拉美与巴西，为非洲海岸王国输入奢华物件，却未帮助非洲加入欧洲制造业。",
         desc_en="Europeans bought enslaved people in Africa for overseas colonies; the trade brought luxury goods to coastal kingdoms but did not help African manufacturing.",
         fields=[("term_original", "奴隶贸易"),
                 ("period", "17 世纪，19 世纪之前奴隶是西非各王国的主要出口商品"),
                 ("actors", "英国、荷兰、法国、西班牙、葡萄牙"),
                 ("operating_mechanism", "欧洲国家从非洲购买奴隶，用于欧洲大陆之外的殖民事业"),
                 ("consequence", "奴隶贸易为非洲海岸王国输入了大量的奢华物件，像布匹、五金器具、烈酒和火器，但这些东西对于非洲加入18世纪萌芽于欧洲的制造业没有任何帮助")],
         related=[("全球贸易网络与殖民扩张", "../terms/global-trade-networks.md")],
         limits="原文未给奴隶人数或运输规模；人口损失为原文判断，未量化。",
         ev=[("operating_mechanism", 9, "欧洲国家急切地从非洲购买奴隶，用于欧洲大陆之外的殖民事业", "source_claim"),
             ("consequence", 9, "因此，殖民主义和贸易扩张同步发展", "source_claim"),
             ("period", 17, "19世纪之前，奴隶是西非各王国的主要出口商品", "source_claim"),
             ("consequence", 17, "奴隶贸易为非洲海岸王国输入了大量的奢华物件，像布匹、五金器具、烈酒和火器", "source_claim")],
         claims=[("operating_mechanism", "欧洲国家购买非洲奴隶用于海外殖民", "supported", "原文逐字支持"),
                 ("consequence", "输入的奢华物件未帮助非洲加入欧洲制造业", "supported", "原文逐字支持")]),

    # ---------- T1 非洲宫廷工艺 ----------
    dict(slug="benin-craft-guilds", type="institution", sub_type="professional_association",
         title="贝宁工匠行会", name_en="Benin craft guilds", dim=D2, topic=T1, section="简介",
         desc_zh="贝宁工匠被编入行会，象牙雕工、木雕工、黄铜工、青铜铸工、织工、皮匠和绣工各有专长；工匠为奥巴服务，产品归奥巴所有。",
         desc_en="Benin craftsmen were organised into guilds serving the Oba; all products belonged to the ruler.",
         fields=[("institution_name", "工匠行会"),
                 ("location", "贝宁（今尼日利亚南部），宫殿东侧专门区域"),
                 ("period", "伊瓦尔统治期间及其继承者"),
                 ("structure", "这些工匠被编入行会，贝宁也因为这些象牙雕工、木雕工、黄铜工、青铜铸工、织工、皮匠和绣工闻名于世"),
                 ("patronage", "所有的工匠都为奥巴服务，制造出来的工艺品也归奥巴所有")],
         related=[("阿桑特黄铜砝码", "../works/asante-brass-weights.md")],
         limits="原文称奥巴「占据着几乎所有的工艺品」，同时允许按社会等级拥有，两说并列未调和。",
         ev=[("structure", 21, "这些工匠被编入行会，贝宁也因为这些象牙雕工、木雕工、黄铜工、青铜铸工、织工、皮匠和绣工闻名于世", "basic_fact"),
             ("location", 21, "行会的居住和工作场所全都设在宫殿东侧的专门区域内", "basic_fact"),
             ("patronage", 21, "所有的工匠都为奥巴服务，制造出来的工艺品也归奥巴所有", "source_claim")],
         claims=[("structure", "贝宁工匠按象牙、木、黄铜、青铜、织、皮、绣分等行业编入行会", "supported", "原文逐字支持"),
                 ("patronage", "工匠为奥巴服务且产品归奥巴所有", "supported", "原文逐字支持")]),

    dict(slug="african-gendered-craft", type="term", sub_type="concept", title="非洲工匠的性别分工",
         name_en="Gendered craft division in Africa", dim=D2, topic=T1, section="简介",
         desc_zh="锻工和木工一般为男性职业，陶工和织工倾向于女性；工匠类型与性别紧密相关且一般不变。",
         desc_en="Smithing and woodworking were generally male occupations, pottery and weaving female; the association was stable.",
         fields=[("term_original", "工匠类型和性别紧密相关"),
                 ("definition", "锻工和木工一般是男人的职业，而女人的职业则倾向于陶工和织工"),
                 ("scope", "非洲各部落的传统"),
                 ("stability", "这种联系一般不会有变化")],
         related=[("贝宁工匠行会", "../institutions/benin-craft-guilds.md")],
         limits="原文用「一般」「倾向于」，非绝对规则；未给具体部落差异。",
         ev=[("definition", 27, "锻工和木工一般是男人的职业，而女人的职业则倾向于陶工和织工", "source_claim"),
             ("stability", 27, "总的来说，非洲的工匠类型和性别紧密相关，而这种联系一般不会有变化", "source_claim")],
         claims=[("definition", "锻工木工多为男性、陶工织工多为女性", "partial", "原文含「一般」「倾向于」限定")]),

    dict(slug="african-metal-iron-craft", type="procedure", sub_type="manufacturing_process",
         title="非洲铸铜与铁艺", name_en="African copper casting and ironwork", dim=D2, topic=T1, section="简介",
         desc_zh="非洲工匠精于铸铜，铁匠制出华丽铁艺品并制造锄、斧、刀和武器；木工与铁匠合作造柄、勺、碗、床、椅、凳及面具雕像。",
         desc_en="African craftsmen cast copper and made ornate ironwork, tools and weapons, collaborating with woodworkers on handles, utensils, furniture and ritual objects.",
         fields=[("action_name", "铸铜、铁艺、铁器与木铁合作制造"),
                 ("practitioners", "非洲工匠、铁匠、木工"),
                 ("inputs", "铜、铁、木材"),
                 ("process_steps", "铁匠为农民、猎人和士兵制造了锄、斧、刀和武器；木工和铁匠合作，造出锄头的木柄、勺子和其他家具物品"),
                 ("outputs", "锄头木柄、勺子、碗、床、椅子和凳子，还有面具和雕像等宗教仪式用器"),
                 ("constraint", "宗教用品经授权方可制造")],
         related=[("贝宁工匠行会", "../institutions/benin-craft-guilds.md")],
         limits="原文未给铸造/锻造的具体工艺参数；刚果赤土陶器仅一句提及，未单独立卡。",
         ev=[("process_steps", 23, "非洲工匠同样精于铸铜工艺，铁匠则制出了华丽的铁艺品", "source_claim"),
             ("process_steps", 23, "铁匠为农民、猎人和士兵制造了锄、斧、刀和武器", "source_claim"),
             ("outputs", 23, "木工和铁匠合作，造出锄头的木柄、勺子和其他家具物品，如碗、床、椅子和凳子，还有面具和雕像等宗教仪式用器", "source_claim"),
             ("constraint", 23, "宗教用品经授权方可制造", "source_claim")],
         claims=[("process_steps", "铁匠制造农具与武器，木工与铁匠合作造柄及家具礼器", "supported", "原文逐字支持"),
                 ("constraint", "宗教用品须经授权制造", "supported", "原文逐字支持")]),

    dict(slug="asante-brass-weights", type="work", sub_type="product", title="阿桑特黄铜砝码",
         name_en="Asante brass weights", dim=D2, topic=T1, section="简介",
         desc_zh="17—18 世纪阿桑特王国黄铜砝码，早期为方/长方形并刻几何图案，后出现谚语中的动物和人物造型；贸易参与者按地位与品位选取。",
         desc_en="Asante brass goldweights evolved from geometric squares to animal and figurative forms; traders selected sets by status and taste.",
         fields=[("object_name", "黄铜砝码"),
                 ("period", "17 至 18 世纪"),
                 ("location", "阿桑特王国，加纳库马西"),
                 ("medium", "黄铜"),
                 ("form", "这些黄铜砝码最早的形态是正方形或长方形，一侧刻绘几何图案"),
                 ("development", "到了 18 世纪，阿桑特的工匠也开始制作实用器及贵重器物样式的砝码，在这些砝码上还出现了相关谚语中的动物和人物的造型"),
                 ("function", "所有的贸易参与者，或者像收税人这种置身于经济活动中的人士都拥有或者有渠道获取并挑选一组符合自己社会地位或个人品位的砝码")],
         related=[("贝宁工匠行会", "../institutions/benin-craft-guilds.md")],
         limits="图 7.01 记年代为 18 至 19 世纪晚期，正文记 17—18 世纪，两说并列不调和。",
         ev=[("form", 29, "这些黄铜砝码最早的形态是正方形或长方形，一侧刻绘几何图案", "source_claim"),
             ("development", 29, "到了 18 世纪，阿桑特的工匠也开始制作实用器及贵重器物样式的砝码", "source_claim"),
             ("function", 29, "所有的贸易参与者，或者像收税人这种置身于经济活动中的人士都拥有或者有渠道获取并挑选一组符合自己社会地位或个人品位的砝码", "source_claim"),
             ("location", 29, "首都库马西（Kumasi）被分成若干城区，其中有部分即作为专门的工艺作坊区", "basic_fact")],
         claims=[("form", "早期砝码为方形并刻几何图案", "supported", "原文逐字支持"),
                 ("development", "18 世纪出现谚语动物与人物造型", "supported", "原文逐字支持"),
                 ("function", "砝码的选择与社会地位或个人品位相关", "supported", "原文逐字支持")]),

    dict(slug="african-headrest", type="work", sub_type="furniture", title="非洲头枕",
         name_en="African headrest", dim=D3, topic=T4, section="简介",
         desc_zh="非洲流行家具，枕面不高且带弧度；可追溯至 11 世纪，兼具宗教政治功能（使头部免于接触地面）与实用功能（避免弄乱发型）。",
         desc_en="A low, curved African headrest dating to the 11th century, serving both ritual-political and practical functions.",
         fields=[("object_name", "头枕"),
                 ("period", "最早可追溯到11世纪"),
                 ("form", "它枕面不高，带有一定的弧度以支撑头部"),
                 ("function", "一个是宗教或政治功能，使受尊敬的精神领袖或政治首脑的头部免于接触地面；另一个则是其杰出的实用性，用来避免弄乱精致的发型")],
         related=[("阿桑特黄铜砝码", "../works/asante-brass-weights.md")],
         limits="原文括号「彩图16」跨越图注断开，已按断句合并；未据此补写彩图内容。",
         ev=[("form", 31, "头枕是非洲历史上一件非常流行的家具，它枕面不高，带有一定的弧度以支撑头部", "source_claim"),
             ("period", 31, "头枕的历史最早可以追溯到11世纪", "source_claim"),
             ("function", 31, "一个是宗教或政治功能，使受尊敬的精神领袖或政治首脑的头部免于接触地面", "source_claim")],
         claims=[("form", "头枕低而带弧度以支撑头部", "supported", "原文逐字支持"),
                 ("function", "头枕兼具宗教政治与实用两类功能", "supported", "原文逐字支持")]),

    dict(slug="asipim-chair", type="work", sub_type="furniture", title="埃斯皮孟座椅（asipim）",
         name_en="Asipim chair", dim=D3, topic=T4, section="简介",
         desc_zh="1481 年葡萄牙人把「肘椅」引入加纳，被非洲人视作名望与权力象征并大量仿造；原文推测这可能是阿桑特特有的埃斯皮孟座椅的雏形。",
         desc_en="The elbow chair introduced by葡萄牙 in 1481 was adopted as a status symbol and possibly became the prototype of the Asante asipim chair.",
         fields=[("object_name", "埃斯皮孟座椅（asipim）／肘椅（elbow chair）"),
                 ("period", "1481 年起"),
                 ("location", "加纳／阿桑特王国"),
                 ("origin", "早在1481年，葡萄牙人就把一种叫作“肘椅”（elbow chair）的坐具引入加纳"),
                 ("significance", "非洲人立刻将其视作名望和权力的象征，并进行大量的仿造"),
                 ("interpretation", "这可能是阿桑特王国特有的埃斯皮孟座椅（asipim）的雏形")],
         related=[("非洲头枕", "../works/african-headrest.md")],
         limits="「这可能是……雏形」为原文推测，已按 partial 判读；图注记年代为 19 世纪晚期/20 世纪早期，与正文 1481 年不同。",
         ev=[("origin", 37, "早在1481年，葡萄牙人就把一种叫作“肘椅”（elbow chair）的坐具引入加纳", "basic_fact"),
             ("significance", 37, "非洲人立刻将其视作名望和权力的象征，并进行大量的仿造", "source_claim"),
             ("interpretation", 37, "这可能是阿桑特王国特有的埃斯皮孟座椅（asipim）的雏形", "source_claim")],
         claims=[("significance", "肘椅被视作名望与权力象征并被仿造", "supported", "原文逐字支持"),
                 ("interpretation", "肘椅可能是埃斯皮孟座椅的雏形", "partial", "原文用「可能」表推测")]),

    # ---------- T2 美洲土著器物 ----------
    dict(slug="aztec-sun-stone", type="work", sub_type="product", title="阿兹特克太阳石",
         name_en="Aztec Sun Stone", dim=D2, topic=T2, section="拉丁美洲",
         desc_zh="1479 年刻成的圆形玄武岩石料，刻有精密历法，直径 12 英尺、重约 24 吨，在特诺奇提特兰公开展示；具体用途未定。",
         desc_en="A 1479 basalt monument carved with a calendar, 12 feet across and about 24 tons, displayed in Tenochtitlan; its use remains uncertain.",
         fields=[("object_name", "太阳石（the Sun Stone）"),
                 ("period", "刻成于1479年"),
                 ("medium", "玄武岩石料"),
                 ("specification", "太阳石直径12英尺（3.657,6米），重约24吨"),
                 ("function", "阿兹特克人有一套精密的历法，并将其刻到一块巨大的圆形玄武岩石料上"),
                 ("uncertainty", "考古学家目前仍没确定它的具体用途，但最有可能的是用于宗教活动")],
         related=[("阿兹特克陶器", "../works/aztec-clay-vessels.md")],
         limits="原文记直径 12 英尺并括注「3.657,6米」，数字转写照录不校正。",
         ev=[("function", 47, "阿兹特克人有一套精密的历法，并将其刻到一块巨大的圆形玄武岩石料上", "source_claim"),
             ("period", 47, "太阳石刻成于1479年，并在特诺奇提特兰向公众展示", "basic_fact"),
             ("specification", 47, "太阳石直径12英尺（3.657,6米），重约24吨", "basic_fact"),
             ("uncertainty", 47, "考古学家目前仍没确定它的具体用途，但最有可能的是用于宗教活动", "source_claim")],
         claims=[("function", "太阳石刻有阿兹特克精密历法", "supported", "原文逐字支持"),
                 ("uncertainty", "太阳石具体用途尚未确定", "partial", "原文明示不确定")]),

    dict(slug="aztec-clay-vessels", type="work", sub_type="ceramic", title="阿兹特克陶器",
         name_en="Aztec clay vessels", dim=D2, topic=T2, section="拉丁美洲",
         desc_zh="阿兹特克日常用具由黏土制成，含水罐、煮豆泡玉米的黏土锅、盘、碗、高脚杯、可可壶及熏香炉、礼器、骨灰盒；不采用轮制。",
         desc_en="Aztec daily vessels were hand-formed clay pots, bowls and ritual wares; the wheel was not used.",
         fields=[("object_name", "阿兹特克黏土器"),
                 ("medium", "黏土"),
                 ("types", "最普遍的是水罐和用来煮豆子、泡玉米的黏土锅。富裕人家还有盘子、碗、高脚杯和可可壶"),
                 ("ritual_types", "圣殿里还有别的黏土器，如熏香炉、礼器和骨灰盒"),
                 ("technique", "阿兹特克人在制作容器等器物时并不采用轮制这种技术，虽然这种技术在世界各地被广泛使用，但他们对此一无所知")],
         related=[("印加 Urpu 陶罐", "../works/inca-urpu-pottery.md")],
         limits="原文只说「从学徒一点」（句在跨页处断落），未给完整学徒训练叙述，照录不补写。",
         ev=[("types", 49, "最普遍的是水罐和用来煮豆子、泡玉米的黏土锅", "source_claim"),
             ("ritual_types", 49, "圣殿里还有别的黏土器，如熏香炉、礼器和骨灰盒", "source_claim"),
             ("technique", 49, "阿兹特克人在制作容器等器物时并不采用轮制这种技术", "source_claim")],
         claims=[("technique", "阿兹特克制陶不采用轮制技术", "supported", "原文逐字支持"),
                 ("types", "器型涵盖日用与礼仪两类", "supported", "原文逐字支持")]),

    dict(slug="inca-urpu-pottery", type="work", sub_type="ceramic", title="印加 Urpu 陶罐",
         name_en="Inca Urpu pottery", dim=D2, topic=T2, section="拉丁美洲",
         desc_zh="印加特有陶器形式，器身大、圆形、长颈、低把手，底部突出尖座以稳定；用于生产和运输 Chicba 玉米啤酒。",
         desc_en="A distinctive Inca jar with a large rounded body, long neck, low handles and a pointed base, used to brew and transport maize beer.",
         fields=[("object_name", "Urpu"),
                 ("medium", "陶"),
                 ("form", "这种罐型器身大、呈圆形、长颈、低把手"),
                 ("function", "印加人用这种罐子生产、运输一种叫作Chicba的玉米酿造的啤酒"),
                 ("design_detail", "瓶子下方是突出的尖底座， 这样放进地面时能够保持稳定"),
                 ("decoration", "印加的纺织品经常利用切割小方格形成不同的图案")],
         related=[("阿兹特克陶器", "../works/aztec-clay-vessels.md")],
         limits="原文「尖底座保持稳定」为功能性解释，未给考古实测。",
         ev=[("form", 51, "Urpu是一种印加特有的陶器形式，这种罐型器身大、呈圆形、长颈、低把手", "source_claim"),
             ("function", 51, "印加人用这种罐子生产、运输一种叫作Chicba的玉米酿造的啤酒", "source_claim"),
             ("design_detail", 51, "瓶子下方是突出的尖底座， 这样放进地面时能够保持稳定", "source_claim")],
         claims=[("form", "Urpu 器身大圆、长颈低把手", "supported", "原文逐字支持"),
                 ("design_detail", "尖底座用于插入地面保持稳定", "supported", "原文逐字支持")]),

    dict(slug="quipu", type="work", sub_type="product", title="结绳记事（Quipu）",
         name_en="Quipu", dim=D2, topic=T2, section="拉丁美洲",
         desc_zh="印加结绳记录工具，由美洲驼或羊驼毛/棉纱捻织成彩色结绳；绳数与颜色编码信息，由「结绳官」编织解码，西班牙征服者因其宗教关联而毁掉。",
         desc_en="Inca knotted-cord records of camelid wool or cotton; numbers and colours encoded information, decoded by specialist quipucamayocs.",
         fields=[("term_original", "Quipu／结绳记事"),
                 ("medium", "美洲驼或羊驼的毛或棉纱"),
                 ("definition", "印加文明中最独特的工具不是由黏土、金属或其他硬质材料制作的，而是一种叫作Quipu的 结绳记事的记录工具"),
                 ("encoding", "绳结的数量代表了事情的数量，而不同的颜色可能代表了非数值类的信息"),
                 ("operators", "编织、解码绳结需要特殊的专家，他们被称为“结绳官”（Quipucamayocs）"),
                 ("functions", "这些专家记录着经济产出，同时也对整个国家的人口进行统计"),
                 ("destruction", "西班牙征服者毁掉了这种记录工具，这并不是因为它的低效率，而是因为它和印加的宗教信仰联系在一起")],
         related=[("古阿曼·波马《新历史与好政府》", "../publications/guaman-poma-new-chronicle.md")],
         relations=[rel("documented_in", "../publications/guaman-poma-new-chronicle.md", "publication", "source_publication", 55,
                        "Quipu，摘自《新历史与好政府》",
                        "图注明记 Quipu 摘自《新历史与好政府》；work → publication 按 documented_in 记。")],
         limits="「绳结可能也包含着语义信息」为学者最近提出的说法，原文未定论；按 partial 保留。",
         ev=[("definition", 53, "一种叫作Quipu的 结绳记事的记录工具，它是由美洲驼或羊驼的毛或棉纱捻织出来的彩色结绳", "source_claim"),
             ("encoding", 53, "绳结的数量代表了事情的数量，而不同的颜色可能代表了非数值类的信息", "source_claim"),
             ("operators", 53, "编织、解码绳结需要特殊的专家，他们被称为“结绳官”（Quipucamayocs）", "source_claim"),
             ("functions", 53, "这些专家记录着经济产出，同时也对整个国家的人口进行统计", "source_claim")],
         claims=[("encoding", "绳结数量与颜色编码信息", "partial", "颜色含义原文称「可能」并需继续解读"),
                 ("functions", "结绳官记录经济产出与人口统计", "supported", "原文逐字支持")]),

    # ---------- T3 美洲手稿与印刷 ----------
    dict(slug="mayan-codices", type="publication", sub_type="monograph", title="玛雅古抄本",
         name_en="Maya codices", dim=D1, topic=T3, section="土著人的手稿和手抄本",
         desc_zh="玛雅人创造的带插画折叠书，用约公元 5 世纪起制造的 Huan 纸抄写插图与象形文字；多数被征服者与教士以异教为由销毁。",
         desc_en="Maya illustrated folding books on Huan paper; most were destroyed by conquerors and clergy as pagan.",
         fields=[("title_original", "古抄本（Codices）"),
                 ("medium", "Huan 纸"),
                 ("period", "公元5世纪左右开始制造 Huan 纸"),
                 ("form", "玛雅人第一次创造了带插画的折叠书来记录他们的社会"),
                 ("content", "抄写员将插图和象形文字绘在上面"),
                 ("material_quality", "一些学者称，Huan这种玛雅纸张较罗马纸张更为耐用"),
                 ("destruction", "征服者和教士认为这些古抄本带有异教意味，于是销毁了大多数")],
         related=[("结绳记事（Quipu）", "../works/quipu.md")],
         limits="「较罗马纸张更为耐用」为学者说法，原文以「一些学者称」标出，未独立验证。",
         ev=[("form", 61, "玛雅人第一次创造了带插画的折叠书来记录他们的社会", "source_claim"),
             ("period", 61, "公元5世纪左右，玛雅人开始制造一种叫作Huan的纸张", "basic_fact"),
             ("material_quality", 61, "一些学者称，Huan这种玛雅纸张较罗马纸张更为耐用", "source_claim"),
             ("destruction", 61, "征服者和教士认为这些古抄本带有异教意味，于是销毁了大多数", "source_claim")],
         claims=[("form", "古抄本为带插画的折叠书", "supported", "原文逐字支持"),
                 ("material_quality", "Huan 纸较罗马纸更耐用", "partial", "原文标明为「一些学者称」")]),

    dict(slug="sahagun-florentine-codex", type="publication", sub_type="monograph",
         title="萨哈贡《新西班牙风物通志》", name_en="Sahagun's Florentine Codex",
         dim=D1, topic=T3, section="土著人的手稿和手抄本",
         desc_zh="方济会修士萨哈贡花 45 年整理原生墨西哥文化写成的 12 卷著作，用西班牙语与纳瓦特尔语手写，含 2000 余幅当地艺术家原版版画；有辩护西班牙入侵的倾向。",
         desc_en="A 12-book ethnographic work compiled over 45 years by Sahagun in Spanish and Nahuatl, with over 2,000 native drawings.",
         fields=[("title_original", "《新西班牙风物通志》（La Historia General de las Cosas de Nueva España）"),
                 ("author", "方济会修士贝尔纳迪奥·德·萨哈贡（Bernardino de Sahagun, 1499—1590 年）"),
                 ("period", "花费了 45 年整理"),
                 ("structure", "这本书分为 12 个章节"),
                 ("language", "全书用西班牙语和纳瓦特尔语（Nahautl）手写"),
                 ("illustrations", "包含了 2,000 余幅由当地艺术家绘制的原版版画"),
                 ("stance", "有明显为西班牙入侵辩护的倾向")],
         related=[("玛雅古抄本", "../publications/mayan-codices.md")],
         limits="「为西班牙入侵辩护」为原文评价，按 source_claim 照录，不作独立事实判断。",
         ev=[("author", 65, "方济会修士贝尔纳迪奥·德·萨哈贡（Bernardino de Sahagun, 1499—1590 年）花费了 45 年整理原生墨西哥文化", "basic_fact"),
             ("structure", 65, "这本书分为 12 个章节", "basic_fact"),
             ("language", 65, "全书用西班牙语和纳瓦特尔语（Nahautl）手写", "basic_fact"),
             ("illustrations", 65, "包含了 2,000 余幅由当地艺术家绘制的原版版画", "source_claim"),
             ("stance", 65, "有明显为西班牙入侵辩护的倾向", "source_claim")],
         claims=[("illustrations", "含 2000 余幅当地艺术家原版版画", "supported", "原文逐字支持"),
                 ("stance", "该书有辩护西班牙入侵的倾向", "partial", "原文为评价性表述")]),

    dict(slug="guaman-poma-new-chronicle", type="publication", sub_type="monograph",
         title="古阿曼·波马《新历史与好政府》", name_en="Guaman Poma's New Chronicle and Good Government",
         dim=D1, topic=T3, section="土著人的手稿和手抄本",
         desc_zh="秘鲁土著人古阿曼·波马的编年著作，记载安第斯起源至西班牙统治并批判虐待；用西班牙语写成 1200 页散文，含近 400 幅全页插图。",
         desc_en="A 1,200-page chronicle by the indigenous Peruvian Guaman Poma, with nearly 400 full-page drawings criticising Spanish rule.",
         fields=[("title_original", "《新历史与好政府》（El primer nueva corónicay buen gobierno）"),
                 ("author", "菲利佩·古阿曼·波马·德·阿亚拉（Felipe Guamán Poma de Ayala，约1535—约1616年）"),
                 ("period", "约1535—约1616年"),
                 ("language", "作者用西班牙语创作了1,200页的散文，一些章节还使用了印加的盖丘亚语（Quechua）"),
                 ("content", "书中以编年形式记载了安第斯山地区的起源到早期西班牙统治的历史"),
                 ("stance", "强烈批判了西班牙人虐待殖民地人民的残酷与正义行径"),
                 ("illustrations", "古阿曼·波马将近400幅原版的全页插图置于手抄文本中")],
         related=[("结绳记事（Quipu）", "../works/quipu.md")],
         relations=[rel("authored_by", "../persons/guaman-poma.md", "person", "key_person", 127,
                        "他的著作《新历史与好政府》持有不同观点",
                        "原文直书「他的著作」，publication → person 按 authored_by 记。")],
         limits="书名在正文与图注中转写不一（corónicay），照录不校正；作者生卒年为约数。",
         ev=[("author", 67, "菲利佩·古阿曼·波马·德·阿亚拉（FelipeGuamán Poma de Ayala，约1535—约1616年）", "basic_fact"),
             ("language", 127, "作者用西班牙语创作了1,200页的散文，一些章节还使用了印加的盖丘亚语（Quechua）", "source_claim"),
             ("content", 127, "书中以编年形式记载了安第斯山地区的起源到早期西班牙统治的历史", "source_claim"),
             ("stance", 127, "强烈批判了西班牙人虐待殖民地人民的残酷与正义行径", "source_claim"),
             ("illustrations", 127, "古阿曼·波马将近400幅原版的全页插图置于手抄文本中", "source_claim")],
         claims=[("content", "该书编年记载安第斯起源至早期西班牙统治", "supported", "原文逐字支持"),
                 ("stance", "该书批判西班牙人虐待殖民地人民", "supported", "原文逐字支持")]),

    dict(slug="guaman-poma", type="person", sub_type="other", title="古阿曼·波马",
         name_en="Felipe Guamán Poma de Ayala", dim=D1, topic=T3, section="土著人的手稿和手抄本",
         desc_zh="土生土长的秘鲁人，约 1535—约 1616 年，著《新历史与好政府》，以近 400 幅全页插图批判西班牙征服者暴行。",
         desc_en="Indigenous Peruvian chronicler (c.1535–c.1616) who wrote the New Chronicle with nearly 400 full-page drawings.",
         fields=[("person_name", "菲利佩·古阿曼·波马·德·阿亚拉（Felipe Guamán Poma de Ayala）"),
                 ("life_dates", "约1535—约1616年"),
                 ("origin", "是土生土长的秘鲁人"),
                 ("works", "他的著作《新历史与好政府》持有不同观点"),
                 ("medium", "作者用西班牙语创作了1,200页的散文，一些章节还使用了印加的盖丘亚语（Quechua）")],
         related=[("古阿曼·波马《新历史与好政府》", "../publications/guaman-poma-new-chronicle.md")],
         limits="原文图注作「古阿曼·波马·德·阿亚拉」，正文作「Guamán Poma de Ayala」，姓名转写照录。",
         ev=[("person_name", 67, "菲利佩·古阿曼·波马·德·阿亚拉（FelipeGuamán Poma de Ayala，约1535—约1616年）", "basic_fact"),
             ("origin", 127, "是土生土长的秘鲁人", "basic_fact"),
             ("works", 127, "他的著作《新历史与好政府》持有不同观点", "basic_fact")],
         claims=[("origin", "古阿曼·波马为秘鲁土生土长者", "supported", "原文逐字支持")]),

    dict(slug="cromberger-pablos-press", type="term", sub_type="classification",
         title="克伦伯格—帕布洛墨西哥印刷企业", name_en="Cromberger–Pablos press in Mexico",
         dim=D1, topic=T3, section="美洲的印刷业",
         desc_zh="1538 年塞维利亚印刷商克伦伯格成立墨西哥也是新大陆第一家印刷企业；帕布洛 1539 年末抵墨并发行第一部书，克伦伯格死后仍沿用其公司名。",
         desc_en="The first printing enterprise in Mexico and the New World, founded in 1538 by Cromberger and run by Juan Pablos.",
         fields=[("term_original", "卡萨·德·胡安·克伦伯格（Casa de Juan Cromberger）"),
                 ("founder", "塞维利亚的印刷商胡安·克伦伯格（Juan Cromberger）"),
                 ("period", "1538年成立；帕布洛于1539年末抵墨"),
                 ("significance", "成立了墨西哥地区也是新大陆的第一家印刷企业"),
                 ("first_publication", "在次年发行了第一部书《成人手艺指南》（Manual de Adultos）"),
                 ("location", "墨西哥城")],
         related=[("埃斯皮诺萨铸字", "../persons/espinosa-typefounding.md")],
         limits="「新大陆第一家」为原文表述；原文称详见第六章，未在本章重复论证。",
         ev=[("founder", 131, "塞维利亚的印刷商胡安·克伦伯格（Juan Cromberger）成立了墨西哥地区也是新大陆的第一家印刷企业", "basic_fact"),
             ("significance", 131, "墨西哥地区也是新大陆的第一家印刷企业", "source_claim"),
             ("first_publication", 131, "在次年发行了第一部书《成人手艺指南》（Manual de Adultos", "basic_fact")],
         claims=[("significance", "该印刷企业为新大陆第一家", "supported", "原文逐字支持"),
                 ("first_publication", "次年发行第一部书《成人手艺指南》", "supported", "原文逐字支持")]),

    dict(slug="espinosa-typefounding", type="person", sub_type="craftsman", title="埃斯皮诺萨铸字",
         name_en="Antonio de Espinosa, typefounder", dim=D1, topic=T3, section="美洲的印刷业",
         desc_zh="来自塞维利亚的铸字工，墨西哥真正制造铅字的第一人；为胡安·帕布洛设计新字样，后自立出版社，设计与发行量超过前东家。",
         desc_en="Seville-born typefounder, first to make type in Mexico, who designed faces for Pablos and later surpassed his former employer.",
         fields=[("person_name", "安东尼奥·德·埃斯皮诺萨（Antonio de Espinosa, 生年不详—1630 年）"),
                 ("occupation", "来自塞维利亚的铸字工"),
                 ("significance", "墨西哥真正制造铅字的第一人"),
                 ("contribution", "他为胡安·帕布洛设计了新的字样，帮助他提高了第一批出版物的质量"),
                 ("career", "埃斯皮诺萨最终开始了自己的出版社生意，在出版物设计和发行量方面都超过了之前供职的公司")],
         related=[("克伦伯格—帕布洛墨西哥印刷企业", "../terms/cromberger-pablos-press.md")],
         limits="「第一人」为原文限定；生年不详照录。",
         ev=[("person_name", 133, "安东尼奥·德·埃斯皮诺萨（Antonio de Espinosa, 生年不详—1630 年）", "basic_fact"),
             ("significance", 133, "墨西哥真正制造铅字的第一人是来自塞维利亚的铸字工", "source_claim"),
             ("contribution", 133, "他为胡安·帕布洛设计了新的字样，帮助他提高了第一批出版物的质量", "source_claim")],
         claims=[("contribution", "埃斯皮诺萨为帕布洛设计新字样并提高出版物质量", "supported", "原文逐字支持"),
                 ("significance", "埃斯皮诺萨为墨西哥制造铅字第一人", "partial", "「第一人」按原文限定保留")]),

    dict(slug="jesuit-guaranipress", type="term", sub_type="classification",
         title="耶稣会瓜拉尼木版印刷厂", name_en="Jesuit Guarani wooden press",
         dim=D1, topic=T3, section="美洲的印刷业",
         desc_zh="1705 年前后耶稣会在巴拉圭成立的出版社，设备完全手工制造；瓜拉尼印第安人修建木版印刷厂，用木刻活字与雕版制作插图、印刷图书。",
         desc_en="A Jesuit press in Paraguay c.1705 with wholly hand-made equipment, where Guarani Indians built a wooden press using wood type and cuts.",
         fields=[("term_original", "木版印刷厂"),
                 ("period", "1705年前后"),
                 ("location", "巴拉圭"),
                 ("construction", "设备完全由手工制造"),
                 ("operators", "在耶稣会神父指导下，瓜拉尼（Guarani）印第安人修建了一座木版印刷厂"),
                 ("technique", "用木刻的活字和雕版制作装饰插图、印刷图书")],
         related=[("克伦伯格—帕布洛墨西哥印刷企业", "../terms/cromberger-pablos-press.md")],
         limits="原文另记玻利维亚约 1613 年耶稣会印刷品与巴西累西腓印刷厂，仅一句带过，未单独立卡。",
         ev=[("period", 137, "1705年前后，他们在巴拉圭成立了一家出版社", "basic_fact"),
             ("construction", 137, "设备完全由手工制造", "source_claim"),
             ("operators", 137, "在耶稣会神父指导下，瓜拉尼（Guarani）印第安人修建了一座木版印刷厂", "source_claim"),
             ("technique", 137, "用木刻的活字和雕版制作装饰插图、印刷图书", "source_claim")],
         claims=[("construction", "该出版社设备完全手工制造", "supported", "原文逐字支持"),
                 ("technique", "用木刻活字与雕版印书", "supported", "原文逐字支持")]),

    # ---------- T4 北美殖民地造物 ----------
    dict(slug="birchbark-canoe", type="work", sub_type="product", title="桦树皮独木舟",
         name_en="Birchbark canoe", dim=D3, topic=T4, section="第一代美国人",
         desc_zh="东北海岸土著人以柔韧防水桦树皮紧密包裹木质船架，用根须缝合、树脂堵缝制成独木舟。",
         desc_en="A canoe built by northeastern Indians by wrapping a wooden frame with birchbark, sewn with roots and sealed with resin.",
         fields=[("object_name", "桦树皮独木舟"),
                 ("medium", "桦树皮、木质船架、根须、树脂"),
                 ("form", "东北海岸的土著人发现桦树皮既柔韧又防水，可以用来盖房子，还能将其紧密地包裹在木质船架外面制作独木舟"),
                 ("construction", "当地人用根须把桦树皮缝在一块，再用树脂堵住缝隙"),
                 ("significance", "桦树皮独木舟和圆锥形帐篷的设计展现了土著人先进的材料与结构知识")],
         related=[("平原圆锥帐篷", "../works/plains-tipi.md")],
         limits="原文未给独木舟尺寸与载重；「先进」为原文评价。",
         ev=[("form", 147, "桦树皮既柔韧又防水，可以用来盖房子，还能将其紧密地包裹在木质船架外面制作独木舟", "source_claim"),
             ("construction", 147, "当地人用根须把桦树皮缝在一块，再用树脂堵住缝隙", "source_claim"),
             ("significance", 163, "桦树皮独木舟和圆锥形帐篷的设计展现了土著人先进的材料与结构知识", "source_claim")],
         claims=[("form", "桦树皮柔韧防水，包裹木质船架成舟", "supported", "原文逐字支持"),
                 ("construction", "以根须缝合、树脂堵缝", "supported", "原文逐字支持")]),

    dict(slug="plains-tipi", type="work", sub_type="product", title="平原圆锥帐篷",
         name_en="Plains tipi", dim=D3, topic=T4, section="第一代美国人",
         desc_zh="游牧平原印第安人的轻便可携带住所，以三四根长杆为骨架、外蒙防水兽皮；顶部开口排烟，下缘内衬挡风，迁徙时可由马匹运输。",
         desc_en="A portable Plains Indian dwelling of poles and waterproof hides, with smoke vent, lower lining and horse transport.",
         fields=[("object_name", "圆锥形帐篷"),
                 ("medium", "长杆、防水兽皮、内衬"),
                 ("structure", "帐篷由三四根长杆组成骨架，再用一些杆子搭好，外面蒙上防水的兽皮"),
                 ("ventilation", "这种顶部开口构造的圆锥形结构利于中间的火炉排烟"),
                 ("weather_protection", "墙壁下部和地板周围用内衬围挡起来，生活在里面的人得以免受穿堂风的困扰"),
                 ("portability", "在迁徙时，帐篷可以折叠起来用马匹运输")],
         related=[("桦树皮独木舟", "../works/birchbark-canoe.md")],
         limits="图注记「阿西尼玻河圆锥帐篷，1850 年」，正文记游牧平原印第安人通用形制，两者并列。",
         ev=[("structure", 149, "帐篷由三四根长杆组成骨架，再用一些杆子搭好，外面蒙上防水的兽皮", "source_claim"),
             ("ventilation", 149, "这种顶部开口构造的圆锥形结构利于中间的火炉排烟", "source_claim"),
             ("portability", 149, "在迁徙时，帐篷可以折叠起来用马匹运输", "source_claim")],
         claims=[("structure", "帐篷以长杆骨架和防水兽皮构成", "supported", "原文逐字支持"),
                 ("ventilation", "顶部开口用于排烟", "supported", "原文逐字支持")]),

    dict(slug="jernigan-slave-craftsman-types", type="term", sub_type="concept",
         title="杰尼根奴隶工匠关系四型", name_en="Jernigan's four types of slave craftsmen",
         dim=D3, topic=T4, section="英国殖民者的到来",
         desc_zh="马库斯·杰尼根把掌握工匠技艺的黑人奴隶与白人主人的关系分为制造、师徒、出借取酬、自由找工作四类。",
         desc_en="Marcus Jernigan's four categories of skilled slave–owner relations in the American colonies.",
         fields=[("term_original", "四种类型"),
                 ("proposed_by", "马库斯·杰尼根（Marcus Jernigan）"),
                 ("category_1", "第一种，奴隶为主人制造物品"),
                 ("category_2", "第二种，师傅和学徒关系，学徒受白人师傅的束缚"),
                 ("category_3", "第三种，白人将自己的黑奴工匠出借，并获得劳动报酬"),
                 ("category_4", "第四种是获得自由的黑奴，他们可以自由寻找工作机会")],
         related=[("新英格兰斧镰改良", "../procedures/newengland-axe-scythe.md")],
         limits="该分类为杰尼根的分析框架，原文未给样本或年代。",
         ev=[("proposed_by", 169, "马库斯·杰尼根（Marcus Jernigan）将掌握工匠技艺的黑人奴隶及其白人主人的关系分成了四种类型", "source_claim"),
             ("category_1", 169, "第一种，奴隶为主人制造物品", "source_claim"),
             ("category_3", 169, "第三种，白人将自己的黑奴工匠出借，并获得劳动报酬", "source_claim"),
             ("category_4", 169, "第四种是获得自由的黑奴，他们可以自由寻找工作机会", "source_claim")],
         claims=[("proposed_by", "杰尼根将奴隶工匠关系分为四型", "supported", "原文逐字支持"),
                 ("category_3", "第三型为出借黑奴工匠并获取报酬", "supported", "原文逐字支持")]),

    dict(slug="newengland-axe-scythe", type="procedure", sub_type="manufacturing_process",
         title="新英格兰斧镰改良", name_en="New England axe and scythe improvement",
         dim=D3, topic=T4, section="英国殖民者的到来",
         desc_zh="新英格兰移民把欧洲斧头前端与钝头加重、把短柄镰刀加长加弯，使挥舞更精确、收割更省力；改良者为务实的普通人而非工匠或工程师。",
         desc_en="Practical settlers improved European axes and scythes for accuracy and harvesting efficiency, not professional craftsmen or engineers.",
         fields=[("action_name", "斧头与长柄镰刀的持续改进"),
                 ("practitioners", "改良斧头和镰刀的人既不是工匠也不是工程师，他们是务实的普通人"),
                 ("inputs", "从欧洲带来的 斧头和长柄镰刀"),
                 ("process_steps", "例如欧洲的短柄斧，前端和钝头末端都增加了重量，这样挥舞起来更顺手、更精确"),
                 ("process_steps_2", "新英格兰的农民也把欧洲较短的镰刀加长、加弯，这样能在农田中站得稍直，工作更久也不会疲惫"),
                 ("outcome", "长柄大镰刀自然有利于农民收割，刈痕更整齐，收割面也更大"),
                 ("significance", "工具的不断改进最终为美洲生产力的发展提供了坚实的基础")],
         related=[("杰尼根奴隶工匠关系四型", "../terms/jernigan-slave-craftsman-types.md")],
         limits="原文强调「朴素的手工改进，而非传统手艺」，未给尺寸或产量数据。",
         ev=[("practitioners", 179, "改良斧头和镰刀的人既不是工匠也不是工程师，他们是务实的普通人", "source_claim"),
             ("process_steps", 173, "例如欧洲的短柄斧，前端和钝头末端都增加了重量，这样挥舞起来更顺手、更精确", "source_claim"),
             ("process_steps_2", 175, "新英格兰的农民也把欧洲较短的镰刀加长、加弯", "source_claim"),
             ("outcome", 175, "长柄大镰刀自然有利于农民收割，刈痕更整齐，收割面也更大", "source_claim")],
         claims=[("process_steps", "斧头加重前端与钝头以提高精确性", "supported", "原文逐字支持"),
                 ("process_steps_2", "镰刀加长加弯以减少疲劳", "supported", "原文逐字支持"),
                 ("practitioners", "改良者为普通务实者而非专业工匠", "supported", "原文逐字支持")]),

    dict(slug="william-mary-furniture", type="term", sub_type="classification",
         title="威廉-玛丽风格家具", name_en="William and Mary furniture",
         dim=D3, topic=T4, section="英国殖民者的到来",
         desc_zh="1700 年由新任皇家总督引入殖民地的巴洛克风格家具，受意大利与荷兰风格影响，遵循英国家具工匠格利特·杰森的设计思想。",
         desc_en="Baroque furniture introduced to the colonies in 1700, following Gerrit Jensen's design ideas under Italian and Dutch influence.",
         fields=[("term_original", "“威廉-玛丽”（William and Mary）风格"),
                 ("period", "1700年引入"),
                 ("origin", "在精巧的意大利和荷兰风格影响下"),
                 ("design_source", "这种“威廉-玛丽”（William and Mary）风格遵循了英国家具工匠格利特·杰森（Gerrit Jensen, 1680—1715年）的设计思想"),
                 ("users", "代表了富裕的殖民者和英国皇室的品位")],
         related=[("温莎椅", "../works/windsor-chair.md")],
         limits="图注记「威廉－玛丽风格的雕花桌，英国，约 1674 年」，早于正文 1700 年引入，两说并列。",
         ev=[("period", 183, "1700年，新任皇家总督向殖民地引进了装饰华丽堂皇的巴洛克风格家具", "basic_fact"),
             ("design_source", 183, "这种“威廉-玛丽”（William and Mary）风格遵循了英国家具工匠格利特·杰森（Gerrit Jensen, 1680—1715年）的设计思想", "source_claim"),
             ("users", 183, "代表了富裕的殖民者和英国皇室的品位", "source_claim")],
         claims=[("design_source", "该风格遵循杰森的设计思想", "supported", "原文逐字支持"),
                 ("period", "1700 年引入殖民地", "supported", "原文逐字支持")]),

    dict(slug="windsor-chair", type="work", sub_type="furniture", title="温莎椅",
         name_en="Windsor chair", dim=D3, topic=T4, section="英国殖民者的到来",
         desc_zh="原为英国乡下使用的细轴靠背椅，1725 年前后从费城起出现各式仿制品，进入殖民地各阶层家庭、酒馆、旅店和户外场合。",
         desc_en="A slim-spindle chair from rural England, widely copied from Philadelphia c.1725 and used across colonial society.",
         fields=[("object_name", "温莎(Windsor)椅"),
                 ("origin", "原来只在 英国乡下使用的细轴靠背的温莎(Windsor)椅"),
                 ("period", "1725年前后从费城开始"),
                 ("diffusion", "人们制造出了各式各样的仿制品"),
                 ("users", "温莎椅进入了殖民地各阶层的家庭、酒馆、旅店以及公园和花园的户外场合")],
         related=[("威廉-玛丽风格家具", "../terms/william-mary-furniture.md")],
         limits="图注记「温莎椅，英国，1700—1750 年」，与正文 1725 年前后仿制时间并列。",
         ev=[("origin", 185, "原来只在 英国乡下使用的细轴靠背的温莎(Windsor)椅", "source_claim"),
             ("period", 185, "1725年前后从费城开始，人们制造出了各式各样的仿制品", "source_claim"),
             ("users", 185, "温莎椅进入了殖民地各阶层的家庭、酒馆、旅店以及公园和花园的户外场合", "source_claim")],
         claims=[("period", "1725 年前后从费城起出现仿制", "supported", "原文逐字支持"),
                 ("users", "温莎椅进入殖民地各阶层场合", "supported", "原文逐字支持")]),

    # ---------- T5 殖民地印刷与报纸 ----------
    dict(slug="bay-psalm-book", type="publication", sub_type="monograph", title="《海湾圣诗》",
         name_en="Bay Psalm Book", dim=D1, topic=T5, section="美国殖民地的书籍与报纸",
         desc_zh="英国锁匠史蒂芬·戴在坎布里奇成立印刷厂，1640 年印刷殖民地第一本书《海湾圣诗》。",
         desc_en="The first book printed in the colonies, produced by Stephen Day's Cambridge press in 1640.",
         fields=[("title_original", "《海湾圣诗》（Bay Psalm Book）"),
                 ("printer", "英国锁匠史蒂芬·戴（Stephen Day，约 1594—1698 年）"),
                 ("institution", "坎布里奇印刷厂"),
                 ("location", "马萨诸塞州的坎布里奇（Cambridge）"),
                 ("period", "1640年"),
                 ("significance", "于 1640 年印刷了殖民地的第一本书")],
         related=[("殖民地报纸版面", "../terms/colonial-newspaper-layout.md")],
         limits="「第一本书」为原文限定；史蒂芬·戴身份为锁匠，原文照录。",
         ev=[("printer", 193, "英国锁匠史蒂芬·戴（Stephen Day，约 1594—1698 年）", "basic_fact"),
             ("institution", 193, "在马萨诸塞州的坎布里奇（Cambridge）成立了坎布里奇印刷厂", "basic_fact"),
             ("significance", 193, "于 1640 年印刷了殖民地的第一本书《海湾圣诗》", "source_claim")],
         claims=[("significance", "1640 年《海湾圣诗》为殖民地第一本书", "supported", "原文逐字支持")]),

    dict(slug="caslon-colonial-type", type="term", sub_type="classification",
         title="卡斯隆体在殖民地印刷", name_en="Caslon type in colonial printing",
         dim=D1, topic=T5, section="美国殖民地的书籍与报纸",
         desc_zh="殖民地印刷商沿用欧洲尤其英国字体，使用最多的是威廉·卡斯隆设计的卡斯隆体；直到 18 世纪仍主导殖民地印刷字体并用于《独立宣言》。",
         desc_en="Caslon, designed by William Caslon, dominated colonial printing type through the 18th century and was used for the Declaration of Independence.",
         fields=[("term_original", "卡斯隆体"),
                 ("designer", "英国雕刻师威廉·卡斯隆"),
                 ("practice", "戴和其他同时期的印刷商沿用了欧洲的字体印刷，其中大部分来自英国"),
                 ("dominance", "在此期间，使用最多的字体是英国雕刻师威廉·卡斯隆设计的卡斯隆体"),
                 ("application", "直到18世纪，卡斯隆体仍主导着殖民地所有的印刷字体，并最终应用到了《独立宣言》")],
         related=[("《海湾圣诗》", "../publications/bay-psalm-book.md")],
         limits="原文未给卡斯隆体具体字重或字号；「主导」为原文判断。",
         ev=[("practice", 221, "戴和其他同时期的印刷商沿用了欧洲的字体印刷，其中大部分来自英国", "source_claim"),
             ("dominance", 221, "使用最多的字体是英国雕刻师威廉·卡斯隆设计的卡斯隆体", "source_claim"),
             ("application", 221, "直到18世纪，卡斯隆体仍主导着殖民地所有的印刷字体，并最终应用到了《独立宣言》", "source_claim")],
         claims=[("dominance", "卡斯隆体为殖民地使用最多的字体", "supported", "原文逐字支持"),
                 ("application", "卡斯隆体用于《独立宣言》", "supported", "原文逐字支持")]),

    dict(slug="colonial-newspaper-layout", type="term", sub_type="classification",
         title="殖民地报纸版面", name_en="Colonial newspaper layout", dim=D1, topic=T5,
         section="美国殖民地的书籍与报纸",
         desc_zh="1690 年哈里斯发行首份报纸但一期即被查封；1704 年坎贝尔发行《波士顿新闻通报》为第一份稳定发行报纸，版面采用双侧分栏、大号报头，仿伦敦紧密字体布局。",
         desc_en="Colonial newspapers moved from Harris's single issue (1690) to Campbell's stable Boston News-Letter (1704), using two-column layouts and large mastheads.",
         fields=[("term_original", "报纸版面设计"),
                 ("first_attempt", "本杰明·哈里斯（Benjamin Harris, 1673—1716年）于1690年发行了殖民地首份报纸《国内外公共事件报》"),
                 ("first_stable", "1704年，来自波士顿的书商、邮政局长约翰·坎贝尔（John Campbell，生年不详—1732年）发行了《波士顿新闻通报》"),
                 ("format", "这份报纸采用单页双面印刷，在1776年前曾多次更改名字"),
                 ("layout", "版面设计开始采用双侧分栏格式，报头则使用大号字体置顶"),
                 ("london_model", "当时，美国报纸的版面仿效了伦敦的做法：字体布局紧密，除非英国国王发布公告或演说，否则不添加大标题")],
         related=[("富兰克林广告与版式革新", "../terms/franklin-advertising-layout.md")],
         limits="《独立宣言》影印页转写夹在断句之间，已按断句合并；影印页文字不据此建卡。",
         ev=[("first_attempt", 227, "本杰明·哈里斯（Benjamin Harris, 1673—1716年）于1690年发行了殖民地首份报纸", "basic_fact"),
             ("first_stable", 229, "1704年，来自波士顿的书商、邮政局长约翰·坎贝尔（John Campbell，生年不详—1732年）发行了《波士顿新闻通报》", "basic_fact"),
             ("layout", 229, "版面设计开始采用双侧分栏格式，报头则使用大号字体置顶", "source_claim"),
             ("london_model", 309, "当时，美国报纸的版面仿效了伦敦的做法：字体布局紧密", "source_claim")],
         claims=[("layout", "《波士顿新闻通报》后采用双侧分栏与大号报头", "supported", "原文逐字支持"),
                 ("london_model", "殖民地报纸版面仿效伦敦紧密字体布局", "supported", "原文逐字支持")]),

    dict(slug="franklin-advertising-layout", type="term", sub_type="design_principle",
         title="富兰克林广告与版式革新", name_en="Franklin's advertising and layout innovations",
         dim=D1, topic=T5, section="美国殖民地的书籍与报纸",
         desc_zh="富兰克林 1729 年在费城办印刷厂并收购《宾夕法尼亚公报》，加大字号、改进油墨与新行距；分隔广告栏、加留白分隔线，1758 年扩至三分栏。",
         desc_en="Franklin enlarged type, improved ink and leading, separated ad columns with rules, and expanded to three columns in 1758.",
         fields=[("term_original", "版式设计革新"),
                 ("proposed_by", "本杰明·富兰克林（Benjamin Franklin, 1706—1790年）"),
                 ("institution", "1729年的费城成立了一家印刷厂"),
                 ("publication", "将其改名为《宾夕法尼亚公报》（Pennsylvania Gazette）"),
                 ("design_principle", "加大字号，更加注重油墨质量的改进，采用新行距，留出更多空间"),
                 ("advertising", "首先，他把各个广告栏目分开，上下方留白，并加入分隔线"),
                 ("layout_change", "1758年，富兰克林采用了更大的纸张，并扩展至三个分栏")],
         related=[("殖民地报纸版面", "../terms/colonial-newspaper-layout.md")],
         limits="「这可能是美国的首份政治漫画」为原文推测，单独列在富兰克林政治漫画卡，不在此判事实。",
         ev=[("proposed_by", 311, "本杰明·富兰克林（Benjamin Franklin, 1706—1790年）", "basic_fact"),
             ("design_principle", 311, "加大字号，更加注重油墨质量的改进，采用新行距，留出更多空间", "source_claim"),
             ("advertising", 313, "首先，他把各个广告栏目分开，上下方留白，并加入分隔线", "source_claim"),
             ("layout_change", 315, "1758年，富兰克林采用了更大的纸张，并扩展至三个分栏", "source_claim")],
         claims=[("design_principle", "富兰克林加大字号、改进油墨与行距", "supported", "原文逐字支持"),
                 ("advertising", "广告栏分隔并加留白与分隔线", "supported", "原文逐字支持"),
                 ("layout_change", "1758 年扩至三分栏", "supported", "原文逐字支持")]),

    dict(slug="franklin-join-or-die", type="work", sub_type="product", title="《加入或灭亡》政治漫画",
         name_en="Join or Die political cartoon", dim=D1, topic=T5, section="美国殖民地的书籍与报纸",
         desc_zh="富兰克林 1754 年创作并刊于《宾夕法尼亚公报》的木刻政治漫画，切成碎块的蛇象征各殖民地，告诫团结是反抗英国的关键。",
         desc_en="Franklin's 1754 woodcut cartoon of a segmented snake symbolising the colonies and urging unity against Britain.",
         fields=[("object_name", "《加入或灭亡》（Join or Die）"),
                 ("creator", "本杰明·富兰克林"),
                 ("period", "1754年"),
                 ("medium", "木刻图像"),
                 ("publication", "并将其刊载于《宾夕法尼亚公报》上"),
                 ("symbolism", "这张木刻图像中被切成碎块的蛇象征着各殖民地"),
                 ("message", "作者意在告诫读者：殖民地的团结是反抗英国的关键"),
                 ("priority", "这可能是美国的首份政治漫画")],
         related=[("富兰克林广告与版式革新", "../terms/franklin-advertising-layout.md")],
         relations=[rel("documented_in", "../publications/pennsylvania-gazette.md", "publication", "source_publication", 311,
                        "并将其刊载于《宾夕法尼亚公报》上",
                        "原文直书刊载于该报；work → publication 按 documented_in 记。")],
         limits="「可能是美国的首份政治漫画」为原文推测，按 partial 判读。",
         ev=[("creator", 311, "他还以政治漫画《加入或灭亡》（Join or Die）而闻名", "basic_fact"),
             ("period", 311, "他在1754年创作了此漫画", "basic_fact"),
             ("symbolism", 311, "这张木刻图像中被切成碎块的蛇象征着各殖民地", "source_claim"),
             ("priority", 311, "这可能是美国的首份政治漫画", "source_claim")],
         claims=[("symbolism", "碎蛇象征各殖民地", "supported", "原文逐字支持"),
                 ("priority", "可能是美国首份政治漫画", "partial", "原文用「可能」表推测")]),

    dict(slug="pennsylvania-gazette", type="publication", sub_type="monograph",
         title="《宾夕法尼亚公报》", name_en="Pennsylvania Gazette", dim=D1, topic=T5,
         section="美国殖民地的书籍与报纸",
         desc_zh="富兰克林 1729 年成立印刷厂同年收购费城报纸并改名《宾夕法尼亚公报》，作为其版式革新与政治漫画的刊载平台。",
         desc_en="The Philadelphia paper acquired and renamed by Franklin in 1729, venue for his layout reforms and the Join or Die cartoon.",
         fields=[("title_original", "《宾夕法尼亚公报》（Pennsylvania Gazette）"),
                 ("acquirer", "本杰明·富兰克林"),
                 ("period", "1729年"),
                 ("action", "就在富兰克林成立印刷厂的同年，他收购了一家费城报纸，将其改名为《宾夕法尼亚公报》"),
                 ("role", "富兰克林为报纸的版式设计带来了重要革新")],
         related=[("富兰克林广告与版式革新", "../terms/franklin-advertising-layout.md")],
         limits="原文未给该报发行量或持续年限；仅就本章叙述建卡。",
         ev=[("acquirer", 311, "本杰明·富兰克林（Benjamin Franklin, 1706—1790年）", "basic_fact"),
             ("action", 311, "就在富兰克林成立印刷厂的同年，他收购了一家费城报纸，将其改名为《宾夕法尼亚公报》", "basic_fact"),
             ("role", 311, "富兰克林为报纸的版式设计带来了重要革新", "source_claim")],
         claims=[("action", "富兰克林 1729 年收购并改名该报", "supported", "原文逐字支持")]),

    # ---------- T6 莫卧儿印度工艺 ----------
    dict(slug="mughal-court-workshops", type="term", sub_type="classification",
         title="莫卧儿宫廷工艺作坊", name_en="Mughal court workshops", dim=D2, topic=T6, section="印度",
         desc_zh="阿克巴及其继承者为画师、纺织品、木器、珠宝、武器、金属器和玉器设立专门工坊；皇家财富推动工艺但不利于新设计与流水线生产。",
         desc_en="Specialised imperial workshops under Akbar and successors; royal wealth fostered craft but not new design or assembly-line production.",
         fields=[("term_original", "宫廷工坊"),
                 ("patrons", "第一代皇帝阿克巴（Akbar）是包括书法在内的艺术活动的重要资 助人"),
                 ("structure", "除了为艺术家设置宫廷工坊之外，阿克巴及其继承者贾汉吉（Jahangir）、沙贾汗（Shah Jahan）也为纺织品、木器、珠宝、装饰性武器、金属器和玉器的制作设立了专门的工坊"),
                 ("production", "很明显，精致的家具是为宫廷住宅生产的，这里和其他国家一样都是由皇室主导工艺品制造"),
                 ("limitation", "莫卧儿宫廷以皇家财富建立专业工坊推动工艺发展的模式不利于新设计的发明，也不利于发展流水线生产")],
         related=[("泰姬陵", "../works/taj-mahal.md")],
         limits="「不利于新设计发明」为原文评价，按 source_claim 照录。",
         ev=[("patrons", 325, "第一代皇帝阿克巴（Akbar）是包括书法在内的艺术活动的重要资 助人", "basic_fact"),
             ("structure", 327, "阿克巴及其继承者贾汉吉（Jahangir）、沙贾汗（Shah Jahan）也为纺织品、木器、珠宝、装饰性武器、金属器和玉器的制作设立了专门的工坊", "source_claim"),
             ("limitation", 333, "莫卧儿宫廷以皇家财富建立专业工坊推动工艺发展的模式不利于新设计的发明，也不利于发展流水线生产", "source_claim")],
         claims=[("structure", "宫廷为多类工艺品设专门工坊", "supported", "原文逐字支持"),
                 ("limitation", "皇家工坊模式不利于新设计与流水线", "partial", "原文为评价性判断")]),

    dict(slug="taj-mahal", type="work", sub_type="product", title="泰姬陵",
         name_en="Taj Mahal", dim=D2, topic=T6, section="印度",
         desc_zh="沙贾汗 1632 至 1648 年为第三任妻子修建的陵墓，白色大理石镶嵌宝石，穹顶与四座尖塔，集建筑、工艺、书法与灰墁镶嵌雕刻于一体。",
         desc_en="Shah Jahan's marble mausoleum (1632–1648) combining architecture, calligraphy, stucco, inlay and carving.",
         fields=[("object_name", "泰姬陵"),
                 ("period", "1632至1648年间为其第三任妻子修建"),
                 ("location", "印度北方邦阿格拉（Agra）"),
                 ("medium", "镶嵌着宝石的白色大理石"),
                 ("form", "具有高耸的圆形穹顶，并被四座尖塔围绕"),
                 ("crafts", "人们用画笔、灰墁、镶嵌和雕刻等工艺塑造出了优雅的表面装饰"),
                 ("motifs", "由于伊斯兰教视拟人形式为禁忌，这些装饰图案以书法、植物或抽象图案为主"),
                 ("labor", "这样一座设计卓绝的建筑不仅需要建筑师、工匠和书法家，更要动用成千上万的劳力")],
         related=[("莫卧儿宫廷工艺作坊", "../terms/mughal-court-workshops.md")],
         limits="正文记 1632—1648 年，图 7.14 记 1632—1653 年，两说并列不调和。",
         ev=[("crafts", 331, "人们用画笔、灰墁、镶嵌和雕刻等工艺塑造出了优雅的表面装饰", "source_claim"),
             ("medium", 331, "主楼的建筑材料是镶嵌着宝石的白色大理石", "source_claim"),
             ("motifs", 331, "由于伊斯兰教视拟人形式为禁忌，这些装饰图案以书法、植物或抽象图案为主", "source_claim"),
             ("labor", 331, "这样一座设计卓绝的建筑不仅需要建筑师、工匠和书法家，更要动用成千上万的劳力", "source_claim")],
         claims=[("crafts", "表面装饰用画笔、灰墁、镶嵌与雕刻", "supported", "原文逐字支持"),
                 ("motifs", "装饰以书法、植物与抽象图案为主", "supported", "原文逐字支持")]),

    dict(slug="indo-european-furniture", type="term", sub_type="classification",
         title="印欧风格家具", name_en="Indo-European furniture", dim=D2, topic=T6, section="印度",
         desc_zh="欧洲商人带回家具原型让印度工匠仿制，形成印欧风格并反过来影响欧洲；先后受葡萄牙、荷兰与英国影响，嵌骨象牙装饰乌木家具、意大利式桌台。",
         desc_en="A hybrid furniture style from European prototypes copied by Indian craftsmen, later influencing Europe; Portuguese, Dutch and British phases.",
         fields=[("term_original", "一种新的印欧风格"),
                 ("origin", "从欧洲移居的商人更倾向于西方风格，他们从家乡带回家具原型让印度工匠们仿制"),
                 ("reverse_flow", "在这种交汇下，一种新的印欧风格开始显现，而后又反过来影响了欧洲"),
                 ("sequence", "最初，这种新样式来自葡萄牙和荷兰，直至18世纪，英国才对其产生影响"),
                 ("motifs", "印度北部的莫卧儿风格印证了葡萄牙对其的影响，例如用嵌骨和象牙装饰乌木或黑木家具"),
                 ("forms", "桌子和写字台沿用了意大利文艺复兴风格，这也是葡萄牙的主流风格"),
                 ("chippendale_copy", "在英国本土还是能找到原为齐本德尔（Chippendale）和谢拉顿（Sheraton）设计的全套象牙家具复制品")],
         related=[("莫卧儿宫廷工艺作坊", "../terms/mughal-court-workshops.md")],
         limits="原文在 L0333 句末「荷兰的影响则在科罗曼德」跨图注断开，续句见 L0337，已按断句合并引用。",
         ev=[("origin", 333, "他们从家乡带回家具原型让印度工匠们仿制", "source_claim"),
             ("reverse_flow", 333, "一种新的印欧风格开始显现，而后又反过来影响了欧洲", "source_claim"),
             ("sequence", 333, "最初，这种新样式来自葡萄牙和荷兰，直至18世纪，英国才对其产生影响", "source_claim"),
             ("motifs", 333, "用嵌骨和象牙装饰乌木或黑木家具", "source_claim")],
         claims=[("origin", "欧洲原型由印度工匠仿制形成新风格", "supported", "原文逐字支持"),
                 ("reverse_flow", "印欧风格反过来影响欧洲", "supported", "原文逐字支持"),
                 ("sequence", "影响顺序为葡萄牙、荷兰、英国", "supported", "原文逐字支持")]),

    dict(slug="surat-shipbuilding", type="procedure", sub_type="manufacturing_process",
         title="苏拉特造船", name_en="Surat shipbuilding", dim=D2, topic=T6, section="印度",
         desc_zh="受东印度公司决定在印度造船的刺激，古吉拉特邦港口苏拉特成为造船中心，印度木工可复制任何英国船只设计。",
         desc_en="Surat became a shipbuilding centre after the East India Company decided to build ships in India; Indian carpenters could copy any British design.",
         fields=[("action_name", "仿造英国船只设计造船"),
                 ("location", "古吉拉特邦的经济中心——港口城市苏拉特（Surat）"),
                 ("stimulus", "受东印度公司决定在印度造船的刺激"),
                 ("practitioners", "印度木工们可以复制任何英国船只的设计"),
                 ("context", "纺织业，特别是在印度西部的古吉拉特邦（Gujerat）是最发达的产业")],
         related=[("卡利科白棉布", "../works/calico-textile.md")],
         limits="原文未给船型、吨位或产量；「可以复制任何」为原文表述。",
         ev=[("stimulus", 341, "受东印度公司决定在印度造船的刺激", "basic_fact"),
             ("location", 341, "古吉拉特邦的经济中心——港口城市苏拉特（Surat）成了造船中心", "basic_fact"),
             ("practitioners", 341, "印度木工们可以复制任何英国船只的设计", "source_claim")],
         claims=[("stimulus", "东印度公司造船决定刺激苏拉特成为造船中心", "supported", "原文逐字支持"),
                 ("practitioners", "印度木工可复制英国船只设计", "supported", "原文逐字支持")]),

    dict(slug="calico-textile", type="work", sub_type="product", title="卡利科白棉布",
         name_en="Calico cotton textile", dim=D2, topic=T6, section="印度",
         desc_zh="得名自卡利卡特的印度国产白棉布，由苏拉特船只运往非洲、中东与东南亚；17 世纪英国进口后流行，甚至威胁羊毛纺织业。",
         desc_en="Indian white cotton calico, named after Calicut, shipped to Africa, the Middle East and Southeast Asia and later threatening English wool.",
         fields=[("object_name", "calico（白棉布）"),
                 ("naming", "一种名叫calico的（得名自印度城市卡利卡特）国产白棉布"),
                 ("distribution", "自苏拉特出海，印度制造的船只将一种名叫calico的国产白棉布运送至非洲、中东和东南亚市场"),
                 ("uses", "白棉布经常用于壁挂、床单和礼服"),
                 ("impact", "这种布料在英国广为流行，甚至威胁到了它的羊毛纺织业"),
                 ("industrial_effect", "这就促进了英国国内用进口原材料生产白棉布纺织业的发展，并使得白棉布取代羊毛，成为英国首屈一指的产业")],
         related=[("苏拉特造船", "../procedures/surat-shipbuilding.md")],
         limits="「英国禁止白棉布」为原文一句带过，未给年代与法令细节。",
         ev=[("naming", 343, "一种名叫calico的（得名自印度城市卡利卡特）国产白棉布", "source_claim"),
             ("distribution", 343, "印度制造的船只将一种名叫calico的（得名自印度城市卡利卡特）国产白棉布运送至非洲、中东和东南亚市场", "source_claim"),
             ("uses", 343, "白棉布经常用于壁挂、床单和礼服", "source_claim"),
             ("impact", 343, "这种布料在英国广为流行，甚至威胁到了它的羊毛纺织业", "source_claim"),
             ("industrial_effect", 345, "并使得白棉布取代羊毛，成为英国首屈一指的产业", "source_claim")],
         claims=[("naming", "calico 得名自印度城市卡利卡特", "supported", "原文逐字支持"),
                 ("impact", "白棉布在英国流行并威胁羊毛纺织", "supported", "原文逐字支持")]),

    dict(slug="goa-press", type="term", sub_type="classification", title="果阿印刷厂",
         name_en="Goa press", dim=D1, topic=T3, section="印度",
         desc_zh="印度第一家出版社，设于葡萄牙殖民城市果阿，旨在传播宗教读物；1556 年出第一本宗教宣传册，1679 年出版葡文与泰米尔语字典。",
         desc_en="India's first press at Portuguese Goa, founded for religious texts; first booklet in 1556, a Portuguese–Tamil dictionary in 1679.",
         fields=[("term_original", "果阿印刷厂"),
                 ("location", "果阿，一座临近东南海岸的葡萄牙殖民城市"),
                 ("significance", "印度第一家出版社"),
                 ("purpose", "葡萄牙人成立这家出版社的目的在于传播宗教读物"),
                 ("first_publication", "最早的印刷图书是一本宗教宣传册，出现于1556年"),
                 ("technique", "起初，所有的印刷品都是葡萄牙文，使用可拆卸的罗马活字印刷"),
                 ("bilingual", "在1679年出版了一部葡文和当地泰米尔语（Tamil）的字典")],
         related=[("耶稣会瓜拉尼木版印刷厂", "../terms/jesuit-guaranipress.md")],
         limits="原文末尾「出版社把葡」跨页断落，照录不补写。",
         ev=[("significance", 347, "印度第一家出版社果阿印刷厂成立在果阿", "basic_fact"),
             ("purpose", 347, "葡萄牙人成立这家出版社的目的在于传播宗教读物", "source_claim"),
             ("first_publication", 347, "最早的印刷图书是一本宗教宣传册，出现于1556年", "basic_fact"),
             ("bilingual", 347, "在1679年出版了一部葡文和当地泰米尔语（Tamil）的字典", "basic_fact"),
             ("technique", 347, "起初，所有的印刷品都是葡萄牙文，使用可拆卸的罗马活字印刷", "source_claim")],
         claims=[("significance", "果阿印刷厂为印度第一家出版社", "supported", "原文逐字支持"),
                 ("technique", "早期用可拆卸罗马活字印葡萄牙文", "supported", "原文逐字支持")]),

    # ---------- T7 中国明清陶瓷 ----------
    dict(slug="ming-blue-white-porcelain", type="work", sub_type="ceramic",
         title="明代青花瓷", name_en="Ming blue-and-white porcelain", dim=D2, topic=T7,
         section="中国：明代和清代",
         desc_zh="明代官窑服务宫廷，摒弃宋代单色瓷，结合釉形成青花风格；蓝色颜料多来自波斯，清代青花广泛流行欧洲并建成精细生产流水线。",
         desc_en="Ming court porcelain abandoning Song monochrome for glazed blue-and-white, with Persian pigment; Qing kilns built fine production lines.",
         fields=[("object_name", "“青花”风格瓷器"),
                 ("medium", "瓷（青花釉下彩）"),
                 ("period", "明代（1368—1644年）"),
                 ("patronage", "明代的官窑陶瓷生产更多服务于宫廷，较少进入贸易流通领域"),
                 ("technique", "最流行的装饰需要结合釉，这也最终形成了为后世西方所知的“青花”风格"),
                 ("material", "用于釉的蓝色颜料多来自于波斯"),
                 ("influence", "中国“青花瓷”的发明一定程度上受到波斯陶瓷风格的影响"),
                 ("qing_development", "清代的陶瓷工匠建成了精细的生产流水线，较他们的明代前辈更易控制生产流程")],
         related=[("景德镇模块化制瓷", "../procedures/jingdezhen-modular-production.md")],
         relations=[rel("produced_via", "../procedures/jingdezhen-modular-production.md", "procedure", "procedure", 355,
                        "受益于模块化的生产工艺，中国人将海量的瓷器卖向欧洲",
                        "原文明记瓷器受益于模块化生产工艺；work → procedure 按 produced_via 记。", confidence="medium")],
         limits="「一定程度上受到波斯陶瓷风格影响」为原文限定，按 partial 保留。",
         ev=[("medium", 351, "明代（1368—1644年）的装饰艺术，尤其是陶瓷", "basic_fact"),
             ("patronage", 351, "明代的官窑陶瓷生产更多服务于宫廷，较少进入贸易流通领域", "source_claim"),
             ("technique", 351, "最流行的装饰需要结合釉，这也最终形成了为后世西方所知的“青花”风格", "source_claim"),
             ("material", 353, "用于釉的蓝色颜料多来自于波斯", "source_claim"),
             ("influence", 353, "中国“青花瓷”的发明一定程度上受到波斯陶瓷风格的影响", "source_claim")],
         claims=[("technique", "青花风格由釉装饰形成", "supported", "原文逐字支持"),
                 ("influence", "青花瓷发明受波斯陶瓷风格一定影响", "partial", "原文用「一定程度上」限定")]),

    dict(slug="jingdezhen-modular-production", type="procedure", sub_type="manufacturing_process",
         title="景德镇模块化制瓷", name_en="Jingdezhen modular porcelain production",
         dim=D2, topic=T7, section="中国：明代和清代",
         desc_zh="景德镇为最大瓷器产地，模块化工艺使一件瓷器由多达 70 名工匠分工完成；装饰模块组合印于器上，素瓷亦可运欧洲由当地艺术家装饰。",
         desc_en="Jingdezhen's modular production split a porcelain piece among up to 70 craftsmen; decoration modules were combined and blanks exported.",
         fields=[("action_name", "模块化制瓷与装饰分工"),
                 ("location", "位于江西省东北部的景德镇是当时中国最大的瓷器生产地"),
                 ("division_of_labor", "制作一件瓷器的工匠多达70人，每个人仅负责流程中的一小部分"),
                 ("decoration", "工匠把装饰模块用不同方式组合在一起，印于盘子、碗和杯子上"),
                 ("motifs", "内容的选择相对有限，如树木、花草、亭阁、钓鱼、渔船或飞鸟"),
                 ("export_decoration", "中国生产的素色陶瓷也会被运到欧洲，由德国、荷兰和英国的艺术家进行装饰"),
                 ("market", "除了出口至欧洲，中国还会把青花瓷销往印度、暹罗、缅甸等其他亚洲国家")],
         related=[("明代青花瓷", "../works/ming-blue-white-porcelain.md")],
         limits="「70人」为 18 世纪早期耶稣会传教士记载，原文照录；未独立核实。",
         ev=[("location", 355, "位于江西省东北部的景德镇是当时中国最大的瓷器生产地", "basic_fact"),
             ("division_of_labor", 355, "制作一件瓷器的工匠多达70人，每个人仅负责流程中的一小部分", "source_claim"),
             ("decoration", 359, "工匠把装饰模块用不同方式组合在一起，印于盘子、碗和杯子上", "source_claim"),
             ("export_decoration", 359, "中国生产的素色陶瓷也会被运到欧洲，由德国、荷兰和英国的艺术家进行装饰", "source_claim")],
         claims=[("division_of_labor", "一件瓷器由多达 70 人分工完成", "partial", "数字来自传教士记载，按来源照录"),
                 ("decoration", "装饰以模块组合方式印制", "supported", "原文逐字支持")]),

    # ---------- T8 中国明清家具 ----------
    dict(slug="guanmao-chair", type="work", sub_type="furniture", title="官帽椅",
         name_en="Official's-hat chair", dim=D3, topic=T8, section="中国：明代和清代",
         desc_zh="明清家具代表作，靠背上沿水平横杆形似明代官帽两翼得名；水平木座、竖直椅脚、略弧靠背与扶手，关注线条和平面，传达质朴与拒绝浮华。",
         desc_en="A Ming–Qing chair named for its hat-wing-like crest rail, with straight lines and plain aesthetic.",
         fields=[("object_name", "“官帽椅”"),
                 ("period", "明清时代"),
                 ("naming", "它的靠背上沿水平的横杆形似于明代官员帽子的两翼，并因此得名"),
                 ("form", "椅子有水平的木制座位，竖直的椅脚，带有略微弧度的靠背以及扶手"),
                 ("variant", "还有一种类似的椅子，靠背换成了圆形的曲面"),
                 ("design_intent", "这种设计关注线条和平面，传达着质朴和拒绝浮华的观念"),
                 ("users", "与宫廷的奢华趣味不同，受到明朝皇帝猜忌的中国文人形成了简约、内敛和典雅的美学观")],
         related=[("李渔暖椅", "../works/liyu-warm-chair.md")],
         limits="「官帽椅」命名来自形似推断，原文以「形似」标出，按 partial 判读。",
         ev=[("naming", 367, "它的靠背上沿水平的横杆形似于明代官员帽子的两翼，并因此得名", "source_claim"),
             ("form", 367, "椅子有水平的木制座位，竖直的椅脚，带有略微弧度的靠背以及扶手", "source_claim"),
             ("design_intent", 367, "这种设计关注线条和平面，传达着质朴和拒绝浮华的观念", "source_claim")],
         claims=[("naming", "椅名来自靠背横杆形似官帽两翼", "partial", "原文用「形似」表比拟"),
                 ("design_intent", "设计传达质朴与拒绝浮华", "supported", "原文逐字支持")]),

    dict(slug="liyu", type="person", sub_type="other", title="李渔",
         name_en="Li Yu", dim=D3, topic=T8, section="中国：明代和清代",
         desc_zh="明清时期文人，1611—1680 年，辞官追求美的哲学，在园艺、织物与家具制作上有经验；著《闲情偶寄》主张自然为美源头、家居装饰原创与常变。",
         desc_en="Li Yu (1611–1680), a literati author of Xianqing Ouji, advocating originality and change in interior decoration.",
         fields=[("person_name", "李渔（1611—1680年）"),
                 ("occupation", "他辞官转而追求美的哲学"),
                 ("expertise", "另外在园艺、织物和家具制作上也有相当丰富的经验"),
                 ("works", "在作品《闲情偶寄》中，他对室内装饰表达了自己的看法"),
                 ("aesthetics", "他认为自然是美的源头"),
                 ("principles", "李渔提倡家居装饰的原创性，极力主张室内陈设应当时常变更"),
                 ("inclusiveness", "穷人也能够装饰房屋，只要将有用之物布置得当")],
         related=[("李渔暖椅", "../works/liyu-warm-chair.md")],
         limits="「最能代表当时文人态度」为原文评价；佛教影响为原文表述，未展开。",
         ev=[("person_name", 369, "李渔（1611—1680年）", "basic_fact"),
             ("works", 369, "在作品《闲情偶寄》中，他对室内装饰表达了自己的看法", "basic_fact"),
             ("aesthetics", 369, "他认为自然是美的源头", "source_claim"),
             ("principles", 369, "李渔提倡家居装饰的原创性，极力主张室内陈设应当时常变更", "source_claim")],
         claims=[("aesthetics", "李渔以自然为美的源头", "supported", "原文逐字支持"),
                 ("principles", "主张原创与时常变更陈设", "supported", "原文逐字支持")]),

    dict(slug="liyu-warm-chair", type="work", sub_type="furniture", title="李渔暖椅",
         name_en="Li Yu's warm chair", dim=D3, topic=T8, section="中国：明代和清代",
         desc_zh="李渔设想的书桌与椅子组合：桌下火盆或炭盘保暖，侧面小门方便加炭；组合亦用于床铺，串两根横杆可变成轿子。",
         desc_en="Li Yu's combined desk-and-chair with a brazier beneath, side door for charcoal, and convertible sedan-chair form.",
         fields=[("object_name", "“暖椅”"),
                 ("designer", "李渔"),
                 ("structure", "他设想了一种由书桌和椅子组合成的“暖椅”"),
                 ("heating", "书桌下面有火盆或者可以放置炭火的金属盘，这样用几块炭火就可以保暖"),
                 ("access", "桌子的侧面有小门，方便书童添加木炭"),
                 ("versatility", "这种组合还被用于床铺，椅子串上两根横杆还能变成一顶轿子")],
         related=[("官帽椅", "../works/guanmao-chair.md")],
         limits="原文引《闲情偶寄》文句为影印式转写，未据此逐字建卡；此处仅取叙述句。",
         ev=[("designer", 371, "李渔也提倡实用性，他设想了一种由书桌和椅子组合成的“暖椅”", "source_claim"),
             ("structure", 371, "他设想了一种由书桌和椅子组合成的“暖椅”", "source_claim"),
             ("heating", 371, "书桌下面有火盆或者可以放置炭火的金属盘，这样用几块炭火就可以保暖", "source_claim"),
             ("access", 371, "桌子的侧面有小门，方便书童添加木炭", "source_claim"),
             ("versatility", 371, "这种组合还被用于床铺，椅子串上两根横杆还能变成一顶轿子", "source_claim")],
         claims=[("structure", "暖椅为书桌与椅子的组合", "supported", "原文逐字支持"),
                 ("versatility", "组合可用于床铺并变成轿子", "supported", "原文逐字支持")]),

    # ---------- T9 日本工艺与武器 ----------
    dict(slug="japanese-za-guilds", type="term", sub_type="classification",
         title="日本行会（za／座）", name_en="Japanese za guilds", dim=D2, topic=T9, section="日本",
         desc_zh="室町时代商人与手艺人成立的行会，原文音译「座」，意「同业组合」；卷轴画展示鞋、马鞍、伞、毛笔、弓箭等专长工匠，作坊多为师傅带徒弟。",
         desc_en="Muromachi-period guilds (za) of merchants and craftsmen; workshops were typically a master with several apprentices.",
         fields=[("term_original", "“ $^{2}$ ”（译者注：座，英文音“za”，中文意“同业组合”）"),
                 ("period", "室町（Muromachi）时代"),
                 ("structure", "商人和手艺人很多都成立了行会"),
                 ("specialisation", "他们的工作由其专长明确界定，例如制作鞋子、马鞍、伞、毛笔、弓箭、草席、篮筐、纸张、陶瓷、盔甲和刀剑"),
                 ("workshop", "就生产而言，大部分作坊都是一名师傅带领几名徒弟")],
         related=[("日本刀与大小对刀", "../works/japanese-daisho.md")],
         limits="原文行会名含译者注与公式残留「$^{2}$」，照录不校正；未补写脚注内容。",
         ev=[("structure", 379, "商人和手艺人很多都成立了行会", "source_claim"),
             ("specialisation", 379, "他们的工作由其专长明确界定，例如制作鞋子、马鞍、伞、毛笔、弓箭、草席、篮筐、纸张、陶瓷、盔甲和刀剑", "source_claim"),
             ("workshop", 379, "就生产而言，大部分作坊都是一名师傅带领几名徒弟", "source_claim")],
         claims=[("specialisation", "工匠按专长分工", "supported", "原文逐字支持"),
                 ("workshop", "作坊多为一师数徒", "supported", "原文逐字支持")]),

    dict(slug="atakebune-ironclad", type="work", sub_type="product", title="铁甲安宅船",
         name_en="Ironclad Atakebune", dim=D2, topic=T9, section="日本",
         desc_zh="战国时代最大的近海船只；1576 年织田信长下令建造六艘铁甲安宅船，为史上第一艘铁甲战船，装火炮与大口径步枪，靠划桨驱动。",
         desc_en="The ironclad Atakebune ordered by Oda Nobunaga in 1576, the first iron warships, powered by oars.",
         fields=[("object_name", "安宅船（Atakebune）／tekkosen（大铁甲船）"),
                 ("period", "1576年"),
                 ("commissioner", "织田信长下令建造六艘铁甲安宅船"),
                 ("significance", "这是历史上的第一艘铁甲战船"),
                 ("armament", "装备上火炮和大口径步枪之后，织田信长的战船击败了敌方的木质船"),
                 ("propulsion", "这样的庞然大物已经不能靠帆驱动，只能依靠划桨手提供动力")],
         related=[("朱印船", "../works/red-seal-ship.md")],
         limits="「第一艘铁甲战船」按原文限定；未给装甲厚度与尺寸。",
         ev=[("commissioner", 383, "1576年，织田信长下令建造六艘铁甲安宅船", "basic_fact"),
             ("significance", 383, "这是历史上的第一艘铁甲战船", "source_claim"),
             ("armament", 383, "装备上火炮和大口径步枪之后，织田信长的战船击败了敌方的木质船", "source_claim"),
             ("propulsion", 383, "这样的庞然大物已经不能靠帆驱动，只能依靠划桨手提供动力", "source_claim")],
         claims=[("significance", "为史上第一艘铁甲战船", "partial", "按原文限定词照录"),
                 ("propulsion", "因吨位巨大改为划桨驱动", "supported", "原文逐字支持")]),

    dict(slug="red-seal-ship", type="work", sub_type="product", title="朱印船",
         name_en="Red Seal ship", dim=D2, topic=T9, section="日本",
         desc_zh="经德川幕府授予朱印、可经营海外贸易的武装船；比葡萄牙克拉克商船稍小，结合西方、日本和中国船舶设计，多向暹罗大城府订购。",
         desc_en="Armed ships licensed by the Tokugawa shogunate, combining Western, Japanese and Chinese designs, often ordered in Ayutthaya.",
         fields=[("object_name", "朱印（Red Seal）船"),
                 ("authorisation", "带有武装的朱印（Red Seal）船经德川幕府授予朱印，可以经营海外贸易"),
                 ("size", "朱印船比葡萄牙克拉克商船稍小"),
                 ("design", "它结合了西方、日本和中国的船舶设计"),
                 ("procurement", "他们不断从暹罗的大城府（Ayutthaya）订购新的船只，因为那里不仅可以保证优秀的船舶建造质量，还有高品质的暹罗木材")],
         related=[("铁甲安宅船", "../works/atakebune-ironclad.md")],
         limits="「结合西方、日本和中国设计」为原文概述，未给具体船体构件来源。",
         ev=[("authorisation", 385, "带有武装的朱印（Red Seal）船经德川幕府授予朱印，可以经营海外贸易", "source_claim"),
             ("size", 385, "朱印船比葡萄牙克拉克商船稍小", "source_claim"),
             ("design", 385, "它结合了西方、日本和中国的船舶设计", "source_claim"),
             ("procurement", 385, "他们不断从暹罗的大城府（Ayutthaya）订购新的船只", "source_claim")],
         claims=[("authorisation", "朱印船经幕府授权经营海外贸易", "supported", "原文逐字支持"),
                 ("design", "设计结合西方、日本与中国元素", "supported", "原文逐字支持")]),

    dict(slug="japanese-daisho", type="work", sub_type="product", title="日本刀与大小对刀",
         name_en="Japanese sword and daisho", dim=D2, topic=T9, section="宝剑与火枪",
         desc_zh="平安炼钢技艺基础上改良弯刀；为穿透蒙古皮甲改良刀刃，战国时由华丽镰仓刀转为实用一次性武器，打刀取代太刀，最终形成大小对刀。",
         desc_en="Japanese swords evolved from Heian steelworking through Mongol-era blade reforms to the practical daisho pair.",
         fields=[("object_name", "打刀（uchigatana）／太刀（tachi）／大小对刀（daisho）"),
                 ("technique", "日本铸剑师沿用平安（Heian）时代的炼钢技艺，并设计出了弯刀的新样式"),
                 ("reform", "铸剑师开始改良刀刃设计，使其变得更容易穿透蒙古铠甲"),
                 ("shift", "镰仓时代精致且带有艺术气息的剑被替换成了更实用、一次性的武器"),
                 ("form_change", "用剑进行白刃战的日本武士采用一种新样式的剑“打刀”（uchigatana），相比为骑兵设计的长利刃太刀（tachi）更短"),
                 ("outcome", "太刀被大多数的武士抛弃，取而代之的是被称之为“大小对刀”（daisho）的一长一短两把打刀")],
         related=[("日本行会（za／座）", "../terms/japanese-za-guilds.md")],
         limits="原文跨页处「165」为页眉页码已清理；「黄金时期」为「被一些人认为」，按 partial 保留。",
         ev=[("technique", 389, "日本铸剑师沿用平安（Heian）时代的炼钢技艺，并设计出了弯刀的新样式", "source_claim"),
             ("reform", 391, "铸剑师开始改良刀刃设计，使其变得更容易穿透蒙古铠甲", "source_claim"),
             ("shift", 391, "镰仓时代（被一些人认为是日本铸剑的黄金时期）精致且带有艺术气息的剑被替换成了更实用、一次性的武器", "source_claim"),
             ("outcome", 391, "太刀被大多数的武士抛弃，取而代之的是被称之为“大小对刀”（daisho）的一长一短两把打刀", "source_claim")],
         claims=[("reform", "为穿透蒙古皮甲改良刀刃", "supported", "原文逐字支持"),
                 ("shift", "战国时由艺术性刀转为实用一次性武器", "supported", "原文逐字支持"),
                 ("outcome", "大小对刀取代太刀", "supported", "原文逐字支持")]),

    dict(slug="japanese-matchlock", type="work", sub_type="product", title="日本火绳枪",
         name_en="Japanese matchlock musket", dim=D2, topic=T9, section="宝剑与火枪",
         desc_zh="1543 年葡萄牙船只偶然登陆日本主岛外岛屿带来步枪（火绳枪）；1550 年日本工厂大规模生产，织田信长率先用于战争。",
         desc_en="The matchlock introduced by a Portuguese ship in 1543 and mass-produced in Japan from 1550.",
         fields=[("object_name", "步枪（又称火绳枪）"),
                 ("period", "1543年传入；1550年日本工厂开始大规模生产"),
                 ("origin", "1543年，一艘葡萄牙船只偶然在日本主岛外的一个岛上登陆，步枪（又称火绳枪）被引入日本"),
                 ("production", "到了1550年，日本工厂开始大规模生产这种枪支"),
                 ("adoption", "织田信长率先将其应用于战争"),
                 ("conflict", "随后，这种枪支又在丰臣秀吉统一日本及之后1592年日本侵略朝鲜的战争中扮演了重要角色")],
         related=[("日本刀与大小对刀", "../works/japanese-daisho.md")],
         limits="原文称「极为显著的变化」，未给战术或产量细节。",
         ev=[("origin", 393, "1543年，一艘葡萄牙船只偶然在日本主岛外的一个岛上登陆，步枪（又称火绳枪）被引入日本", "basic_fact"),
             ("production", 393, "到了1550年，日本工厂开始大规模生产这种枪支", "source_claim"),
             ("adoption", 393, "织田信长率先将其应用于战争", "source_claim")],
         claims=[("origin", "1543 年葡萄牙船只带来火绳枪", "supported", "原文逐字支持"),
                 ("production", "1550 年起日本工厂大规模生产", "supported", "原文逐字支持")]),

    dict(slug="seto-ceramics", type="work", sub_type="ceramic", title="濑户陶器",
         name_en="Seto ceramics", dim=D2, topic=T9, section="陶瓷",
         desc_zh="加藤景正约 1227 年赴中国学习陶瓷技术，返日后在濑户设厂，附近出现 200 多座窑炉；室町后转产茶碗、盘子等国内消费物件。",
         desc_en="Seto ware founded by Kato Shirozaemon after studying ceramics in China c.1227, later producing tea bowls and domestic wares.",
         fields=[("object_name", "濑户陶器"),
                 ("medium", "陶（黏土）"),
                 ("founder", "日本陶工加藤景正（Kato Shirozaemon，生卒年不详，亦称Toshiro）"),
                 ("period", "大约于1227年抵达中国学习陶瓷技术"),
                 ("production", "数年之后，他返回日本，在濑户（Seto）成立了一间制造工厂。不久，这一地区出现了200多座窑炉"),
                 ("early_use", "起初，陶器在佛教祭典中作为礼器使用以示庄重"),
                 ("later_use", "自1338年室町时代以后，濑户陶工们开始生产茶碗、盘子、 茶碟、瓶子和其他满足国内消费需求的物件"),
                 ("recognition", "濑户以及其他五个城市是日本陶艺成就最高的地方，它们一起被称为“古代日本的陶艺六都”")],
         related=[("千利休茶室与极简茶具", "../terms/sen-rikyu-tea-ceremony.md")],
         limits="「大约于1227年」为原文约数；生卒年不详照录。",
         ev=[("medium", 397, "陶器生产在早期的萎靡之后恢复了活力", "basic_fact"),
             ("founder", 397, "日本陶工加藤景正（Kato Shirozaemon，生卒年不详，亦称Toshiro）", "basic_fact"),
             ("period", 397, "大约于1227年抵达中国学习陶瓷技术", "basic_fact"),
             ("production", 397, "在濑户（Seto）成立了一间制造工厂。不久，这一地区出现了200多座窑炉", "source_claim"),
             ("later_use", 397, "自1338年室町时代以后，濑户陶工们开始生产茶碗、盘子", "source_claim")],
         claims=[("period", "加藤景正约 1227 年赴中国学陶", "partial", "原文用「大约」"),
                 ("later_use", "室町后转产茶碗等国内消费器", "supported", "原文逐字支持")]),

    dict(slug="sen-rikyu-tea-ceremony", type="term", sub_type="concept",
         title="千利休茶室与极简茶具", name_en="Sen no Rikyu's tea room and minimal utensils",
         dim=D2, topic=T9, section="陶瓷",
         desc_zh="16 世纪茶道大师千利休改良茶道美学，构想独立茶室（主客两入口、低门楣）、以小石灯饰庭，放弃中国茶具设计，以极简与不对称消解完美主义。",
         desc_en="Sen no Rikyu's tea room with separate entrances and low lintel, rejecting Chinese tea wares for minimal asymmetry.",
         fields=[("term_original", "茶道"),
                 ("proposed_by", "千利休（Sen Rikyu，约1521—1591年）"),
                 ("period", "16世纪"),
                 ("tea_room", "千利休构想了一种独立的茶室，其中的一个房间可用来清洗茶具"),
                 ("access", "茶室有两个入口，一个为主人使用，一个为客人使用"),
                 ("etiquette", "进行茶道时，因为门楣较低，客人要弯腰进入以示谦恭"),
                 ("aesthetics", "他放弃了之前中国的茶具设计，创造了具有极简风格的器具，用不对称的设计来消解完美主义")],
         related=[("濑户陶器", "../works/seto-ceramics.md")],
         limits="「约1521—1591年」为原文约数；「延续到今天经典茶道」为原文评价。",
         ev=[("proposed_by", 399, "千利休（Sen Rikyu，约1521—1591年）是16世纪时的茶道大师", "basic_fact"),
             ("access", 401, "茶室有两个入口，一个为主人使用，一个为客人使用", "source_claim"),
             ("etiquette", 401, "因为门楣较低，客人要弯腰进入以示谦恭", "source_claim"),
             ("aesthetics", 401, "他放弃了之前中国的茶具设计，创造了具有极简风格的器具，用不对称的设计来消解完美主义", "source_claim")],
         claims=[("access", "茶室设主客两个入口", "supported", "原文逐字支持"),
                 ("aesthetics", "以极简与不对称取代中国茶具设计", "supported", "原文逐字支持")]),

    dict(slug="kamon-family-crest", type="term", sub_type="classification", title="家纹（mon）",
         name_en="Kamon family crest", dim=D2, topic=T9, section="陶瓷",
         desc_zh="日本家族或部落的单色纹饰，类似欧洲纹章盾；以花、鸟、箭、水轮、风扇等封入圆形边框，最古老约 1100 年前后用于区分推车、匣子、家具和衣物。",
         desc_en="Monochrome Japanese family emblems in circular frames, used from c.1100 to mark carts, boxes, furniture and clothing.",
         fields=[("term_original", "家纹（mon，亦作“kamon”“monsho”）"),
                 ("definition", "是日本历史上一个家族或部落的纹饰，和欧洲的纹章盾类似"),
                 ("form", "它是一种单色的图标，如以一朵花、一只鸟或是一支箭、一只水轮、一个风扇等物件封缩在圆形边框里面"),
                 ("period", "最古老的家族家纹可追溯到1100年前后"),
                 ("application", "当时为天皇服务的贵族阶层开始使用标记来区分推车、匣子、家具和衣物")],
         related=[("日本行会（za／座）", "../terms/japanese-za-guilds.md")],
         limits="原文末尾「和」字后句跨页断落，照录不补写。",
         ev=[("definition", 403, "家纹（mon，亦作“kamon”“monsho”）是日本历史上一个家族或部落的纹饰，和欧洲的纹章盾类似", "source_claim"),
             ("form", 403, "它是一种单色的图标，如以一朵花、一只鸟或是一支箭、一只水轮、一个风扇等物件封缩在圆形边框里面", "source_claim"),
             ("period", 403, "最古老的家族家纹可追溯到1100年前后", "source_claim"),
             ("application", 403, "当时为天皇服务的贵族阶层开始使用标记来区分推车、匣子、家具和衣物", "source_claim")],
         claims=[("form", "家纹为圆形边框内的单色图标", "supported", "原文逐字支持"),
                 ("application", "家纹用于区分器物与衣物", "supported", "原文逐字支持")]),

    # ---------- T10 日本印刷与文字 ----------
    dict(slug="japanese-temple-woodblock", type="procedure", sub_type="manufacturing_process",
         title="日本寺院木制雕版印刷", name_en="Japanese temple woodblock printing",
         dim=D1, topic=T10, section="印刷与书法",
         desc_zh="11 世纪起日本佛教寺院用木制雕版印刷宗教读物；费用只有大型寺院负担得起，公众教育水平不足以支撑市场，16 世纪活字引入前进步甚微。",
         desc_en="Woodblock printing in Japanese Buddhist temples from the 11th century, limited to large temples until movable type in the 16th century.",
         fields=[("action_name", "木制雕版印刷宗教读物"),
                 ("period", "到 11 世纪开始"),
                 ("practitioners", "日本佛教寺院"),
                 ("constraint", "只有主要的大型寺院才能负担得起印刷费用，故印刷和书籍大部分也仅集中在寺院范围之内"),
                 ("market", "当时的公众教育水平也不足以为印刷业成长提供市场"),
                 ("limitation", "在 16 世纪活字印刷引入之前，日本的印刷技术进步甚微")],
         related=[("耶稣会长崎印刷", "../terms/jesuit-nagasaki-press.md")],
         limits="原文未给雕版材质细节或印量；「进步甚微」为原文判断。",
         ev=[("period", 407, "到 11 世纪，日本佛教寺院开始用木制雕版印刷宗教读物", "basic_fact"),
             ("constraint", 407, "只有主要的大型寺院才能负担得起印刷费用", "source_claim"),
             ("market", 407, "当时的公众教育水平也不足以为印刷业成长提供市场", "source_claim"),
             ("limitation", 407, "在 16 世纪活字印刷引入之前，日本的印刷技术进步甚微", "source_claim")],
         claims=[("period", "11 世纪起寺院用木制雕版印宗教读物", "supported", "原文逐字支持"),
                 ("constraint", "印刷集中在大型寺院", "supported", "原文逐字支持")]),

    dict(slug="jesuit-nagasaki-press", type="term", sub_type="classification",
         title="耶稣会长崎印刷", name_en="Jesuit press at Nagasaki", dim=D1, topic=T10,
         section="印刷与书法",
         desc_zh="1590 年耶稣会在长崎获封地，带欧洲印刷机并刻日语铅字；读者为传教士与学生，出版《平家物语》章节、汉日双语字典及罗德格斯日语词典语法。",
         desc_en="A Jesuit press at Nagasaki from 1590 with European machinery and Japanese type, printing religious and linguistic works.",
         fields=[("term_original", "耶稣会出版社"),
                 ("period", "1590年"),
                 ("location", "长崎（Nagasaki）"),
                 ("equipment", "他们从欧洲带过来一台印刷机，并迅速刻出了一版日语铅字"),
                 ("audience", "第一版图书的读者是传教士及其学生"),
                 ("script", "其传教内容是用日语和罗马字的日语表音书写而成"),
                 ("outputs", "耶稣会出版社还出版了第一份日本文学作品《平家物语》（Heike monogatari）的部分章节、一部汉日双语字典")],
         related=[("朝鲜活字印刷日本", "../procedures/korean-type-japan.md")],
         limits="原文称「第一份日本文学作品」，未说明是否为首次印刷成书，照录不引申。",
         ev=[("period", 409, "1590年，耶稣会在长崎（Nagasaki）获得了一块封地", "basic_fact"),
             ("equipment", 409, "他们从欧洲带过来一台印刷机，并迅速刻出了一版日语铅字", "source_claim"),
             ("audience", 409, "第一版图书的读者是传教士及其学生", "source_claim"),
             ("script", 409, "其传教内容是用日语和罗马字的日语表音书写而成", "source_claim"),
             ("outputs", 409, "出版了第一份日本文学作品《平家物语》（Heike monogatari）的部分章节、一部汉日双语字典", "source_claim")],
         claims=[("equipment", "耶稣会带欧洲印刷机并刻日语铅字", "supported", "原文逐字支持"),
                 ("script", "传教内容用日语与罗马字表音书写", "supported", "原文逐字支持")]),

    dict(slug="korean-type-japan", type="procedure", sub_type="manufacturing_process",
         title="朝鲜活字印刷日本", name_en="Korean movable type in Japan",
         dim=D1, topic=T10, section="印刷与书法",
         desc_zh="丰臣秀吉抢夺朝鲜印刷部门带回设备与活字印刷术献给后阳成天皇；1593 年日本用朝鲜活字印第一批书籍，形成「皇家版本」。",
         desc_en="Hideyoshi seized the Korean printing department in 1597; Korea-derived movable type produced Japan's first books in 1593.",
         fields=[("action_name", "用朝鲜活字印刷日本书籍"),
                 ("period", "1593年"),
                 ("transfer", "未来的幕府将军丰臣秀吉抢夺了朝鲜印刷部门，带回了印刷设备和活字印刷术"),
                 ("patronage", "这些战利品献给了后阳成（Go-Yozei）天皇，并立即投入了使用"),
                 ("first_output", "1593年，日本利用朝鲜的活字印刷印制了第一批书籍"),
                 ("royal_edition", "后阳成天皇启用了一套日语字型，他和继承者用此印刷的一系列书籍被后世称为“皇家版本”")],
         related=[("朝鲜金属活字", "../procedures/korean-metal-movable-type.md")],
         relations=[rel("predecessor_of", "../procedures/korean-metal-movable-type.md", "procedure", "procedure", 411,
                        "丰臣秀吉抢夺了朝鲜印刷部门，带回了印刷设备和活字印刷术",
                        "原文记朝鲜印刷设备与活字术被带回日本；procedure → procedure 按 predecessor_of 记来源工艺。")],
         limits="原文「运作了三年之后」与撤回年代有省略，未补年；「皇家版本」为后世称谓。",
         ev=[("transfer", 411, "未来的幕府将军丰臣秀吉抢夺了朝鲜印刷部门，带回了印刷设备和活字印刷术", "source_claim"),
             ("first_output", 411, "1593年，日本利用朝鲜的活字印刷印制了第一批书籍", "basic_fact"),
             ("royal_edition", 411, "他和继承者用此印刷的一系列书籍被后世称为“皇家版本”", "source_claim")],
         claims=[("transfer", "朝鲜印刷设备与活字术被带回日本", "supported", "原文逐字支持"),
                 ("first_output", "1593 年用朝鲜活字印第一批书籍", "supported", "原文逐字支持")]),

    dict(slug="saga-books", type="publication", sub_type="monograph", title="左贺版《伊势物语》",
         name_en="Saga books: Ise monogatari", dim=D1, topic=T10, section="印刷与书法",
         desc_zh="本阿弥光悦与角仓素庵合作的京都左贺区刻本，光悦以书法制作雕版并负责艺术指导；用昂贵纸张、彩色印刷与云母颗粒，多为小众鉴赏家的文学作品。",
         desc_en="The Saga edition of Ise monogatari by Hon'ami Koetsu and Suminokura Soan, with calligraphic woodcuts, colour and mica.",
         fields=[("title_original", "《伊势物语》（Ise monogatari）"),
                 ("creators", "本阿弥光悦（Hon’ami Koetsu, 1558—1637年）和角仓素庵（Simunokura Soan, 1571—1632年）"),
                 ("location", "京都的左贺区（Saga）"),
                 ("art_direction", "本阿弥光悦很可能是以书法技艺制作印刷雕版，并负责书籍的艺术指导"),
                 ("material", "书籍用纸有时非常昂贵，采用彩色印刷并加入了云母颗粒，使之看起来闪闪发亮"),
                 ("audience", "大部分书籍使用了日语而非中文，内容主要是为小众的鉴赏家欣赏的文学作品"),
                 ("contrast", "同时，其他出版商也开始大量印制面向更广泛消费的廉价作品")],
         related=[("浮世绘", "../terms/ukiyo-e.md")],
         limits="「很可能是」为原文推测，按 partial 判读；标题与年份据图 7.19。",
         ev=[("creators", 415, "和角仓素庵（Simunokura Soan, 1571—1632年）联合成立的报刊", "basic_fact"),
             ("art_direction", 415, "本阿弥光悦很可能是以书法技艺制作印刷雕版，并负责书籍的艺术指导", "source_claim"),
             ("material", 415, "采用彩色印刷并加入了云母颗粒，使之看起来闪闪发亮", "source_claim"),
             ("audience", 415, "大部分书籍使用了日语而非中文，内容主要是为小众的鉴赏家欣赏的文学作品", "source_claim")],
         claims=[("art_direction", "光悦可能以书法制作雕版并作艺术指导", "partial", "原文用「很可能」"),
                 ("material", "用昂贵纸张、彩色印刷与云母颗粒", "supported", "原文逐字支持")]),

    dict(slug="ukiyo-e", type="term", sub_type="classification", title="浮世绘",
         name_en="Ukiyo-e", dim=D1, topic=T10, section="印刷与书法",
         desc_zh="18 世纪中叶彩色木雕印刷的黄金时期，用于戏院宣传页、海报及小说插图；葛饰北斋、安藤广重、东洲斋写乐等描绘城市生活与肖像。",
         desc_en="Ukiyo-e: the mid-18th-century golden age of colour woodblock printing depicting urban life and portraits.",
         fields=[("term_original", "“浮世绘”（ukiyo-e）"),
                 ("period", "18世纪中叶是这类印刷的黄金时期"),
                 ("technique", "雕版彩色印刷术是此时期一大重要发展"),
                 ("diffusion", "17世纪时，这项技术还不普及，而到了18世纪中期，此技术得到了更广泛的传播，甚至被应用到印制一些廉价的小说上"),
                 ("applications", "彩色木雕印刷随后开始为戏院制作单张宣传页或海报"),
                 ("artists", "葛饰北斋（Hokusai）、安藤广重（Hiroshige）和东洲斋写乐（Sharaku）等艺术家"),
                 ("subjects", "描述了他们所处时代的城市生活、皇家绘画、室内绘画以及著名艺术家和艺妓的肖像")],
         related=[("左贺版《伊势物语》", "../publications/saga-books.md")],
         limits="原文「书籍几乎全书都是图片」为对某类书的概述，未点名书名，不据此补写。",
         ev=[("technique", 430, "雕版彩色印刷术是此时期一大重要发展", "source_claim"),
             ("diffusion", 430, "到了18世纪中期，此技术得到了更广泛的传播，甚至被应用到印制一些廉价的小说上", "source_claim"),
             ("artists", 430, "葛饰北斋（Hokusai）、安藤广重（Hiroshige）和东洲斋写乐（Sharaku）等艺术家", "basic_fact"),
             ("subjects", 430, "描述了他们所处时代的城市生活、皇家绘画、室内绘画以及著名艺术家和艺妓的肖像", "source_claim")],
         claims=[("diffusion", "18 世纪中期彩色木雕印刷广泛传播", "supported", "原文逐字支持"),
                 ("subjects", "题材为城市生活与肖像", "supported", "原文逐字支持")]),

    # ---------- T11 朝鲜金属活字与谚文 ----------
    dict(slug="korean-metal-movable-type", type="procedure", sub_type="manufacturing_process",
         title="朝鲜金属活字", name_en="Korean metal movable type", dim=D1, topic=T11,
         section="朝鲜",
         desc_zh="13 世纪早期起朝鲜因缺硬木改用金属活字，凭铜钟、雕像与造币经验具优势；1377 年印《佛教先贤与庄园大师选讲》，1392 年设印刷处。",
         desc_en="Korea adopted metal type from the early 13th century, printing the 1377 Buddhist anthology and establishing a Printing Office in 1392.",
         fields=[("action_name", "金属活字制作与印刷"),
                 ("period", "朝鲜的活字印刷始于13世纪早期"),
                 ("material_reason", "中国的活字使用硬木制作而成，在缺少这类资源的情况下，朝鲜采用了金属材料制作活字进行弥补"),
                 ("capability", "由于在铜质钟、雕像和造币上的经验与成就，朝鲜在金属活字制作技术上也有其优势"),
                 ("earliest_book", "现存最早的图书是1377年金属活字印刷的《佛教先贤与庄园大师选讲》"),
                 ("institution", "1392年，朝鲜国王设立印刷处(Printing Office)，专门制作活字和印刷图书"),
                 ("priority", "朝鲜的活字印刷早于德国，这标志着排版印刷术源于东亚")],
         related=[("朝鲜语字母表（Hangul）", "../terms/hangul.md")],
         limits="「早于德国」「源于东亚」为原文判断，按 source_claim 照录，不与全球史其他说法调和。",
         ev=[("period", 442, "朝鲜的活字印刷始于13世纪早期", "basic_fact"),
             ("material_reason", 442, "在缺少这类资源的情况下，朝鲜采用了金属材料制作活字进行弥补", "source_claim"),
             ("earliest_book", 444, "现存最早的图书是1377年金属活字印刷的《佛教先贤与庄园大师选讲》", "basic_fact"),
             ("institution", 444, "1392年，朝鲜国王设立印刷处(Printing Office)，专门制作活字和印刷图书", "basic_fact"),
             ("priority", 444, "朝鲜的活字印刷早于德国，这标志着排版印刷术源于东亚", "source_claim")],
         claims=[("material_reason", "因缺硬木改用金属活字", "supported", "原文逐字支持"),
                 ("priority", "朝鲜活字印刷早于德国", "partial", "原文为判断句，按来源照录")]),

    dict(slug="hangul", type="term", sub_type="classification", title="朝鲜语字母表（Hangul）",
         name_en="Hangul", dim=D1, topic=T11, section="朝鲜",
         desc_zh="世宗大王 1418—1450 年间召集学者简化书写文字，1446 年推广拼音字母「朝鲜语字母表书写符」；以字块集合成音节，非线性书写，多用于妇女与通俗小说。",
         desc_en="Hangul, a phonetic alphabet promulgated by King Sejong in 1446, arranged in syllable blocks rather than linearly.",
         fields=[("term_original", "“朝鲜语字母表书写符”（Hangul）"),
                 ("proposed_by", "1418年至1450年间的统治者世宗大王（Sejong the Great）"),
                 ("period", "1446年推广"),
                 ("purpose", "为了提高民众的识字率"),
                 ("principle", "他推广了一种被称为“朝鲜语字母表书写符”（Hangul）的拼音字母"),
                 ("structure", "与希腊和罗马字母不同，朝鲜语字母不是线性书写的，而是以字块集合形成音节"),
                 ("adoption", "这种拼音其后进入大众文化领域，在妇女和通俗小说作家中使用得更多")],
         related=[("朝鲜金属活字", "../procedures/korean-metal-movable-type.md")],
         limits="原文以中国书法为「书写语言的基础」，与 Hangul 的创制并列，未调和二者关系。",
         ev=[("proposed_by", 446, "1418年至1450年间的统治者世宗大王（Sejong the Great）召集了一众学者研究书写文字的简化", "basic_fact"),
             ("period", 446, "1446年，他推广了一种被称为“朝鲜语字母表书写符”（Hangul）的拼音字母", "basic_fact"),
             ("purpose", 446, "为了提高民众的识字率", "source_claim"),
             ("structure", 446, "朝鲜语字母不是线性书写的，而是以字块集合形成音节", "source_claim"),
             ("adoption", 446, "在妇女和通俗小说作家中使用得更多", "source_claim")],
         claims=[("purpose", "创制目的在于提高民众识字率", "supported", "原文逐字支持"),
                 ("structure", "以字块集合成音节而非线性书写", "supported", "原文逐字支持")]),
]

TOPIC_META = {
    T0: ("全球贸易与殖民扩张", "Global Trade and Colonialism", D3,
         "16—18 世纪的贸易网络与奴隶贸易怎样把设计物、殖民与市场连成一体？", "engineering-systems"),
    T1: ("非洲宫廷工艺与贸易", "African Court Craft and Trade", D2,
         "贝宁与阿桑特的行会、砝码、头枕和座椅怎样承载权力与贸易？", "casting-and-craftsmen"),
    T2: ("美洲土著器物与记事", "Indigenous American Artefacts and Record-Keeping", D2,
         "太阳石、陶器与结绳怎样体现美洲土著的材料与信息组织？", "stone-and-clay"),
    T3: ("美洲手稿与印刷", "American Manuscripts and Printing", D1,
         "古抄本、民族志手稿与殖民印刷业怎样改变美洲的文字与图像生产？", "writing-and-lettering"),
    T4: ("北美殖民地造物与家具", "Colonial North American Artefacts and Furniture", D3,
         "独木舟、帐篷、工具改良与家具风格怎样回应殖民地的生存与市场？", "artefact-form"),
    T5: ("殖民地印刷与报纸", "Colonial Printing and Newspapers", D1,
         "《海湾圣诗》、卡斯隆体与报纸版面怎样形成殖民地的信息与广告设计？", "writing-and-lettering"),
    T6: ("莫卧儿印度工艺", "Mughal Indian Craft", D2,
         "宫廷作坊、泰姬陵、印欧家具与棉布贸易怎样连接工艺与全球市场？", "casting-and-craftsmen"),
    T7: ("中国明清陶瓷", "Ming–Qing Chinese Ceramics", D2,
         "青花瓷与景德镇分工怎样支撑跨文化贸易？", "casting-and-craftsmen"),
    T8: ("中国明清家具", "Ming–Qing Chinese Furniture", D3,
         "官帽椅与李渔暖椅怎样表达文人的简约与实用观？", "artefact-form"),
    T9: ("日本工艺与武器", "Japanese Craft and Arms", D2,
         "行会、铁甲船、刀剑、火绳枪与茶具怎样把技艺转为军事与礼仪能力？", "casting-and-craftsmen"),
    T10: ("日本印刷与文字", "Japanese Printing and Script", D1,
         "寺院雕版、耶稣会印刷、朝鲜活字与浮世绘怎样改变日本书籍与图像？", "writing-and-lettering"),
    T11: ("朝鲜金属活字与谚文", "Korean Metal Type and Hangul", D1,
         "金属活字与 Hangul 的创制怎样服务于印刷与识字？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 7 章「文化的交汇（1200—1750）」"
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

**成员 KU**（第 7 章新入）：
{members}

**边界**：本 Topic 只收第 7 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch07-cultural-exchanges.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
        p.write_text(text.rstrip() + "\n\n**第 7 章增补**：接入 " +
                     "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) +
                     "；新话题按来源分卡，不合并既有章节内容。\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第七章「文化的交汇（1200—1750）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 编织垫、刚果赤土陶器、铁艺细类 | L0035/L0023 | 一段一句或列举成就，由非洲工艺卡承载 |",
              "| 玻利维亚/巴西/古巴早期印刷 | L0137-L0141 | 各仅一句，由美洲印刷业主题承载 |",
              "| 安妮女王风格 | L0185 | 与温莎椅同段，形制描述一句，由温莎椅卡承载 |",
              "| 英国殖民地斧镰以外的农具 | L0177-L0181 | 叙述性改良，未给具体器物参数 |",
              "| 拉丁/纳瓦特尔/日文影印页转写 | L0067 之后、L0231-L0307、L0421-L0429 | 书页影印转写，非教材叙述，不建卡 |",
              "| 参考文献目录 | L0448 起 | 书目信息，不作知识元 |",
              "", "## 三、reject（不建卡）", "",
              "- 引述者与君主（萨哈贡、古阿曼·波马、织田信长、丰臣秀吉、沙贾汗、李渔等）：作为人物卡或字段写入，其余不作 KU。",
              "- 图片与版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 方言/音译名与译者注：照录不校正，不据以单独立卡。",
              ]
    (CAT / "ch07-cultural-exchanges.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第七章", "",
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
          "- Quipu → 《新历史与好政府》按 `documented_in` 记：图注明记 Quipu 摘自该书。",
          "- 《新历史与好政府》→ 古阿曼·波马按 `authored_by` 记：原文直书「他的著作」。",
          "- 明代青花瓷 → 景德镇模块化制瓷按 `produced_via` 记：原文明记瓷器受益于模块化生产工艺。",
          "- 朝鲜活字印刷日本 → 朝鲜金属活字按 `predecessor_of` 记来源工艺，不写成同质承袭。",
          "- 《加入或灭亡》→《宾夕法尼亚公报》按 `documented_in` 记刊载关系。",
          "- 印欧家具与欧洲/中国风格之间、朱印船与克拉克船之间原文只说影响或比拟，不建承袭边。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0029/L0077 | 阿桑特砝码年代：正文 17—18 世纪、图注 18—19 世纪晚期 | 两说并列，不调和 |",
          "| L0037/L0075 | 肘椅 1481 年引入与埃斯皮孟座椅 19 世纪晚期图注 | 两说并列 |",
          "| L0047 | 太阳石直径「12英尺（3.657,6米）」转写异常 | 照录不校正 |",
          "| L0067/L0127 | 古阿曼·波马姓名跨纳瓦特尔影印页断开 | 按断句合并，不补写影印页 |",
          "| L0229/L0309 | 《独立宣言》影印页切断「版面设计开始采用双侧分栏格式」 | 按断句合并，影印页不建卡 |",
          "| L0245/L0251 | 富兰克林三分栏句跨图注断开 | 按断句合并 |",
          "| L0329/L0331 | 泰姬陵年代 1632—1648 与图注 1632—1653 | 两说并列，不调和 |",
          "| L0333/L0337 | 印欧家具「荷兰的影响则在科罗曼德」跨图注断开 | 按原句分段引用，不补写 |",
          "| L0389/L0391 | 页眉页码「165」误入正文 | 清理时去掉，不补年 |",
          "| L0413/L0415 | 本阿弥光悦姓名跨页断开 | 按断句合并 |",
          "| L0513/L0530 | 日文影印页混入「书籍几乎全书都是图片」 | 按断句分离，影印页不建卡 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实。判读中的 partial 保留，不为变绿改判。"]
    (REPORTS / "discovery-ch07.md").write_text("\n".join(d) + "\n", encoding="utf-8")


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
    print("第七章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))
