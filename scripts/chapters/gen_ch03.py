# -*- coding: utf-8 -*-
"""生成第三章卡片、证据表、判读。引文一律从 ch03 源文件逐字取出，断言校验。"""
import json, pathlib, sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources" / "design-history-textbook" / "ch03-classical-byzantine.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge" / "units"
EVID = BASE / "04-knowledge" / "evidence"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch03-classical-byzantine.md"
CHAPTER = "ch03-classical-byzantine"
DATE = "2026-12-03"

T1, T2, T3, T4 = ("greek-craft-and-invention", "roman-engineering-and-craft",
                  "signs-and-lettering", "iron-age-and-byzantium")
D1, D2, D3 = "visual-information-symbols", "materials-craft-manufacture", "objects-systems-design"


def q(line_no, text):
    """逐字取出：断言该句确实在第 line_no 行。"""
    line = LINES[line_no - 1]
    assert text in line, "第%d行找不到引文：%s" % (line_no, text[:30])
    return text


# card: slug,type,sub_type,title,name_en,dim,topic,role,section,desc_zh,desc_en,fields,related,limits,ev,claims
# ev: (field, line, quote, claim_scope)
# claims: (field, claim, outcome, reason)
CARDS = [
    dict(slug="banausoi", type="term", sub_type="concept", title="banausoi（希腊手工匠人）",
         name_en="banausoi", dim=D2, topic=T1, role="term_anchor", section="简介",
         desc_zh="希腊人对以一项技能为生的体力劳动者（手工匠人）的统称；建筑师、雕刻家、工程师、陶艺画家、修鞋匠皆在其中。",
         desc_en="The Greek term for manual craftsmen who live by a skill — architects, sculptors, engineers, vase painters and cobblers alike.",
         fields=[("term_original", "banausoi"), ("term_zh", "手工匠人"),
                 ("definition", "以一项技能为生的体力劳动者的统称"),
                 ("sub_type", "concept"),
                 ("scope_note", "青铜器铸造者、石雕艺术家与编织／制陶匠人在希腊被视作同一阶层；与苏美尔、埃及不同，希腊的各类手艺人共享「器物制造者」（makers of things）这一社会身份"),
                 ("社会评价", "希腊人与罗马人均不重视手艺人，因其从事体力而非脑力工作；柏拉图《理想国》称手工劳作压垮身体、呆板生活摧毁思想")],
         related=[("波留克列特斯", "../persons/polykleitos.md"), ("埃克塞基亚斯", "../persons/exekias.md"),
                  ("《理想国》", "../publications/republic.md")],
         limits="「banausoi」为原文转写的希腊语词，未给希腊文原拼；社会评价部分属作者转述柏拉图，非本章立场。",
         ev=[("definition", 9, "希腊人把他们称为\"banausoi\"（意，手工匠人），或者以一项技能为生的体力劳动者。", "basic_fact"),
             ("scope_note", 13, "前者作为一个统一的阶层获得了身份认同，即身处这一阶层中的各种行业手艺人共享了同一个社会身份——器物制造者（makers of things）。", "source_claim"),
             ("社会评价", 11, "柏拉图在其哲学论著《理想国》中提及体力劳动者时说，正如手工劳作压垮了他们的身体，呆板的生活同时摧毁了他们的思想。", "source_claim")],
         claims=[("definition", "希腊人把以技能为生的体力劳动者统称为 banausoi（手工匠人）", "supported", "原文逐字支持"),
                 ("scope_note", "希腊各类手艺人共享「器物制造者」这一社会身份，与苏美尔、埃及不同", "supported", "原文逐字支持")]),

    dict(slug="kylix", type="term", sub_type="classification", title="基里克斯杯（Kylix）",
         name_en="Kylix", dim=D2, topic=T1, role="term_anchor", section="希腊手工艺品及发明",
         desc_zh="希腊陶器中的一种颈短面宽的水杯；图 3.01 所列为约公元前 540 年雅典赤陶杯，画家阿玛西斯。",
         desc_en="A wide, short-necked Greek drinking cup; fig. 3.01 shows an Attic terracotta example of c. 540 BCE painted by Amasis.",
         fields=[("term_original", "kylix"), ("term_zh", "基里克斯杯"),
                 ("definition", "颈短面宽的水杯"),
                 ("sub_type", "classification"),
                 ("形制", "颈短面宽；图 3.01 为雅典赤陶杯，杯面绘马厩场景（四匹马、两名骑手），约公元前 540 年，作者为画家阿玛西斯（Amasis）")],
         related=[("banausoi", "../terms/banausoi.md")],
         limits="仅一句形制描述；用途、容量、制作工艺原文未载。",
         ev=[("definition", 29, "基里克斯（kylix）是一种颈短面宽的水杯（图3.01）。", "basic_fact"),
             ("形制", 33, "图 3.01：希腊雅典赤陶基里克斯（水杯），杯面显示一个马厩的场景，马厩内有四匹马及两名骑手，约公元前 540 年。作者为画家阿玛西斯（Amasis）。", "basic_fact")],
         claims=[("definition", "基里克斯是颈短面宽的希腊水杯", "supported", "原文逐字支持"),
                 ("形制", "图 3.01 为约公元前 540 年雅典赤陶基里克斯，作者为画家阿玛西斯", "supported", "图注逐字支持")]),

    dict(slug="kismos-chair", type="work", sub_type="furniture", title="克里斯莫斯椅（Kismos）",
         name_en="Kismos", dim=D2, topic=T1, role="representative_work", section="希腊手工艺品及发明",
         desc_zh="希腊新式座椅，与女性相关，为居家舒适与美观而设计；公元前 5 世纪实现规格统一。",
         desc_en="A new Greek chair type associated with women, designed for domestic comfort and beauty rather than ritual; standardised by the 5th century BCE.",
         fields=[("title_original", "kismos（克里斯莫斯椅）"), ("designer", "未载"),
                 ("year", "公元前 5 世纪实现规格统一（此前经大量形制实验）"),
                 ("medium", "未载（形制见赫格索石碑浮雕，图 3.02，约公元前 420 年）"),
                 ("function", "居家座椅（非仪式用）"), ("production_nature", "未载"),
                 ("design_analysis", "从弧形椅背到曲形椅腿比例精巧，反映对结构元素间平衡美的关注；美的观念已同叙事功能分离；装饰性元素依附于结构性设计，形态倾向流线型")],
         related=[("克尔利斯椅", "./sella-curulis.md"), ("埃及折叠椅", "./egyptian-folding-chair.md")],
         limits="制作者、材质、尺寸原文未载；图 3.02 为石碑浮雕，非实物。",
         ev=[("function", 39, "克里斯莫斯椅是为了居家舒适和美观需要而设计的，并非仪式所需。", "source_claim"),
             ("design_analysis", 41, "从克里斯莫斯椅可以看出，美的观念已同叙事功能分离开来，而后者曾是希腊大多数应用艺术的重要组成部分。", "source_claim")],
         claims=[("function", "克里斯莫斯椅为居家舒适与美观而设计，非仪式所需", "supported", "原文逐字支持"),
                 ("design_analysis", "克里斯莫斯椅体现美的观念与叙事功能分离", "supported", "原文逐字支持")]),

    dict(slug="aeolipile", type="work", sub_type="product", title="汽转球（Aeolipile）",
         name_en="Aeolipile", dim=D2, topic=T1, role="representative_work", section="希腊手工艺品及发明",
         desc_zh="希罗设计的蒸汽反冲装置，又称希罗引擎；许多学者视其为早期蒸汽机。",
         desc_en="Hero's steam-reaction device, also called the Hero engine; many scholars regard it as an early steam engine.",
         fields=[("title_original", "aeolipile（汽转球，又称希罗引擎）"), ("designer", "希罗（亚历山大）"),
                 ("year", "1 世纪（图 3.03 图注）"), ("medium", "未载"),
                 ("function", "演示装置：蒸汽反冲使球体转动"),
                 ("operating_mechanism", "底部热源加热蓄水池，热水沿直管流入两喷嘴旋转球，蒸汽从喷嘴喷出产生助推力，使球体滚动"),
                 ("design_analysis", "许多学者认为它就是早期蒸汽机；属「理论—装置」分离后的产物")],
         related=[("希罗", "../persons/hero.md")],
         limits="尺寸、材质、是否实际运转原文未载；「早期蒸汽机」是学者判断，非原文事实。",
         ev=[("operating_mechanism", 47, "后者包括带有底部热源的蓄水池和两喷嘴旋转球上作为旋转节点的直管。当热水顺着管道流入球体中，蒸汽从喷嘴中喷出，产生助推力并使得球体滚动（图3.03）。", "source_claim"),
             ("design_analysis", 47, "许多学者认为希罗的汽转球就是早期蒸汽机。", "interpretive_claim")],
         claims=[("operating_mechanism", "汽转球以底部热源加热水、蒸汽自喷嘴喷出反冲使球体转动", "supported", "原文逐字支持"),
                 ("design_analysis", "许多学者认为汽转球是早期蒸汽机", "supported", "原文归因于「许多学者」，未作事实断言")]),

    dict(slug="screw-press", type="procedure", sub_type="manufacturing_process", title="螺旋压榨机（Screw Press）",
         name_en="Screw press", dim=D2, topic=T1, role="procedure", section="希腊手工艺品及发明",
         desc_zh="希罗《力学》所记述的压榨设备，用于从橄榄榨油、从葡萄萃取红酒。",
         desc_en="The press described in Hero's Mechanics, used to press olive oil and extract wine from grapes.",
         fields=[("action_name", "螺旋压榨机"), ("period_developed", "未载（希罗《力学》为 1 世纪著作）"),
                 ("developed_by", "希罗（记述）"), ("inputs", "橄榄、葡萄"), ("outputs", "橄榄油、红酒"),
                 ("process_steps", "未载（原文只述用途，未述结构与步骤）"),
                 ("operating_mechanism", "螺旋加压（原文未详述结构）"),
                 ("意义", "说明希腊理论著作已把生产设备写入力学文本")],
         related=[("希罗", "../persons/hero.md")],
         limits="仅有用途记载；结构、效率、使用范围原文未载，「螺旋」为名称所暗示而非原文描述。",
         ev=[("process_steps", 47, "在《力学》一书中，希罗描述了螺旋压榨机如何把橄榄油从橄榄中压榨出来，以及从葡萄中萃取红酒。", "source_claim")],
         claims=[("process_steps", "希罗《力学》记述螺旋压榨机用于榨橄榄油与萃取红酒", "supported", "原文逐字支持")]),

    dict(slug="polykleitos", type="person", sub_type="craftsman", title="波留克列特斯（Polykleitos）",
         name_en="Polykleitos", dim=D2, topic=T1, role="key_person", section="简介",
         desc_zh="希腊雕塑家，比例匀称的《执矛人》的设计者；普鲁塔克以其为例说明艺术家不受尊重。",
         desc_en="Greek sculptor, designer of the well-proportioned Spear Bearer; Plutarch cites him to show artists were not respected.",
         fields=[("name_original", "Polykleitos"), ("name_zh", "波留克列特斯"),
                 ("birth_death", "未载"), ("occupation", "雕塑家"),
                 ("nationality", "希腊（原文一处作「奥林匹亚的波留克列特斯」）"),
                 ("contribution_scope", "设计比例匀称的执矛人（Spear Bearer）；普鲁塔克称有天赋的年轻人看过菲狄亚斯或奥林匹亚的波留克列特斯之后，不会渴望成为伟大艺术家")],
         related=[("banausoi", "../terms/banausoi.md")],
         limits="生卒、作品年代原文未载；《执矛人》无独立卡（仅此一处提及）。",
         ev=[("contribution_scope", 13, "例如波留克列特斯（Polykleitos）所设计的比例匀称的执矛人（Spear Bearer）或者帕特农神庙（Parthenon）。", "basic_fact"),
             ("occupation", 21, "尤其当他们看过雕塑家菲狄亚斯（Phidias）或奥林匹亚的波留克列特斯（Polykleitos）抑或阿格斯（Argos）之后", "basic_fact")],
         claims=[("contribution_scope", "波留克列特斯设计了比例匀称的执矛人", "supported", "原文逐字支持"),
                 ("occupation", "原文称波留克列特斯为雕塑家", "supported", "原文逐字支持")]),

    dict(slug="exekias", type="person", sub_type="craftsman", title="埃克塞基亚斯（Exekias）",
         name_en="Exekias", dim=D2, topic=T1, role="key_person", section="希腊手工艺品及发明",
         desc_zh="希腊陶艺家兼画家，是「陶艺家与画家同为一人」的实例，作品在容器上署名。",
         desc_en="Greek potter and painter, an example of potter and painter being the same person; works were signed on the vessel.",
         fields=[("name_original", "Exekias"), ("name_zh", "埃克塞基亚斯"),
                 ("birth_death", "未载"), ("occupation", "陶艺家兼画家"),
                 ("contribution_scope", "在陶器上署名；与仅作画的欧弗洛尼奥斯（Euphronios）、以首字母 A.D. 署名的画家相对")],
         related=[("banausoi", "../terms/banausoi.md"), ("基里克斯杯", "../terms/kylix.md")],
         limits="生卒、年代、作品清单原文未载；署名制度仅一句带过。",
         ev=[("occupation", 29, "例如埃克塞基亚斯（Exekias）既是陶艺家也是画家", "basic_fact"),
             ("contribution_scope", 29, "陶艺家及画家通常会在容器上署名", "source_claim")],
         claims=[("occupation", "埃克塞基亚斯既是陶艺家也是画家", "supported", "原文逐字支持"),
                 ("contribution_scope", "陶艺家及画家通常会在容器上署名", "supported", "原文逐字支持")]),

    dict(slug="philon", type="person", sub_type="other", title="菲隆（Philon of Byzantium）",
         name_en="Philon", dim=D2, topic=T1, role="key_person", section="拜占庭",
         desc_zh="拜占庭的希腊工程师，著《力学纲要》《气体力学》，被视为最早一批机械装置理论家。",
         desc_en="Greek engineer of Byzantium, author of the Mechanike Syntaxis and Pneumatics, counted among the earliest theorists of mechanical devices.",
         fields=[("name_original", "Philon"), ("name_zh", "菲隆"),
                 ("birth_death", "约公元前 280—公元前 220 年"), ("occupation", "工程师"),
                 ("nationality", "拜占庭（希腊人）"),
                 ("contribution_scope", "编撰《力学纲要》，把力学一般原理用于军事与民用工程（港口、大炮、堡垒、机械玩具）；《气体力学》记水磨、弩上链式续箭装置、自动倾倒酒壶的装置"),
                 ("著作", "《力学纲要》（Mechanike Syntaxis）、《气体力学》（Pneumatics）")],
         related=[("希罗", "../persons/hero.md"), ("特西比乌斯", "../persons/ctesibius.md"),
                  ("直轮水磨", "./water-mill.md"), ("拜占庭", "../places/byzantium.md")],
         limits="两部著作均未入库，内容仅据本章转述；生卒为原文所给约数。",
         ev=[("contribution_scope", 133, "拜占庭的早期居民希腊工程师菲隆（约公元前280—公元前220），编撰了大型力学著作《力学纲要》（Mechanike Syntaxis）。", "basic_fact"),
             ("著作", 135, "如首次出现在他所著的《气体力学》（Pneumatics）一书中的水磨", "source_claim")],
         claims=[("contribution_scope", "菲隆编撰《力学纲要》，把力学原理用于军事与民用工程", "supported", "原文逐字支持"),
                 ("著作", "水磨首次出现在菲隆《气体力学》一书中", "supported", "原文逐字支持")]),

    dict(slug="ctesibius", type="person", sub_type="other", title="特西比乌斯（Ctesibius）",
         name_en="Ctesibius", dim=D2, topic=T1, role="key_person", section="希腊手工艺品及发明",
         desc_zh="亚历山大的发明家，撰写第一本关于压缩空气的论著，制造第一台气泵。",
         desc_en="Inventor of Alexandria who wrote the first treatise on compressed air and built the first air pump.",
         fields=[("name_original", "Ctesibius"), ("name_zh", "特西比乌斯"),
                 ("birth_death", "公元前 285—公元前 222 年"), ("occupation", "发明家"),
                 ("nationality", "亚历山大（埃及）"),
                 ("contribution_scope", "第一本压缩空气论著；第一台气泵")],
         related=[("菲隆", "../persons/philon.md"), ("希罗", "../persons/hero.md")],
         limits="论著名、气泵结构原文未载；仅一句。",
         ev=[("contribution_scope", 47, "亚历山大的特西比乌斯（Ctesibius，公元前285—公元前222年）撰写了第一本关于压缩空气的论著，并制造了第一台气泵。", "basic_fact")],
         claims=[("contribution_scope", "特西比乌斯撰第一本压缩空气论著、造第一台气泵", "supported", "原文逐字支持")]),

    dict(slug="archimedes", type="person", sub_type="other", title="阿基米德（Archimedes）",
         name_en="Archimedes", dim=D2, topic=T1, role="key_person", section="希腊手工艺品及发明",
         desc_zh="以数学家知名，提出机械原理并据此造出杠杆秤、滑轮组与蜗杆等模型。",
         desc_en="Known first as a mathematician; formulated mechanical principles and built models such as the lever balance, pulley block and worm gear.",
         fields=[("name_original", "Archimedes"), ("name_zh", "阿基米德"),
                 ("birth_death", "公元前 287—公元前 212 年"), ("occupation", "数学家、发明家"),
                 ("nationality", "未载"),
                 ("contribution_scope", "提出机械原理；造杠杆秤、滑轮组、可使齿轮经螺纹与轮齿作用移动的蜗杆等模型")],
         related=[("希罗", "../persons/hero.md")],
         limits="出生地原文未载；「最初作为数学家被人熟知」为原文表述。",
         ev=[("contribution_scope", 47, "阿基米德（Archimedes，公元前287—公元前212年），最初作为数学家被人熟知，他发现并提出了机械原理，并依此创造出如杠杆秤、滑轮组以及可以使齿轮通过螺纹和轮齿之间作用移动的蜗杆等模型。", "basic_fact")],
         claims=[("contribution_scope", "阿基米德提出机械原理并造杠杆秤、滑轮组、蜗杆等模型", "supported", "原文逐字支持")]),

    dict(slug="hero", type="person", sub_type="other", title="希罗（Hero of Alexandria）",
         name_en="Hero", dim=D2, topic=T1, role="key_person", section="希腊手工艺品及发明",
         desc_zh="亚历山大的理论家与多产实验者，著《气体力学》《折光仪》《弹弩》《力学》，设计汽转球。",
         desc_en="Theorist and prolific experimenter of Alexandria; author of Pneumatics, Dioptra, Belopoica and Mechanics; designer of the aeolipile.",
         fields=[("name_original", "Hero"), ("name_zh", "希罗"),
                 ("birth_death", "约 10—70 年"), ("occupation", "理论家、实验者"),
                 ("nationality", "亚历山大（埃及）"),
                 ("contribution_scope", "四部论著；《力学》述螺旋压榨机；设想风轮与汽转球"),
                 ("著作", "《气体力学》（Pneumatics）、《折光仪》（Dioptra）、《弹弩》（Belopoica）、《力学》（Mechanics）")],
         related=[("汽转球", "../works/aeolipile.md"), ("螺旋压榨机", "../procedures/screw-press.md")],
         limits="著作均未入库；生卒为原文约数。",
         ev=[("occupation", 47, "亚历山大的希罗（Hero，约10-70年）是重要的理论家及多产的实验者。", "basic_fact"),
             ("著作", 47, "他的论著包括《气体力学》（Pneumatics）、《折光仪》（Dioptra）、《弹弩》（Belopoica）、《力学》（Mechanics）。", "basic_fact")],
         claims=[("occupation", "希罗是亚历山大的理论家与多产实验者", "supported", "原文逐字支持"),
                 ("著作", "希罗著有《气体力学》《折光仪》《弹弩》《力学》四部论著", "supported", "原文逐字支持")]),

    dict(slug="republic", type="publication", sub_type="monograph", title="《理想国》（Republic）",
         name_en="Republic", dim=D2, topic=T1, role="source_publication", section="简介",
         desc_zh="柏拉图的哲学论著；本章引用其中对体力劳动者的评述，说明希腊人对工匠的轻视。",
         desc_en="Plato's philosophical work; the chapter quotes its remark on manual labourers to illustrate Greek contempt for craftsmen.",
         fields=[("title_original", "《理想国》（Republic）"), ("author", "柏拉图（Plato）"),
                 ("publication_year", "未载"), ("publisher", "未载"), ("language", "未载"),
                 ("core_arguments", "体力劳动者因手工劳作压垮身体、呆板生活摧毁思想，故难以从事哲学思考、社交或公民义务"),
                 ("impact", "本章据以说明希腊社会对手艺人的轻视")],
         related=[("banausoi", "../terms/banausoi.md")],
         limits="仅有转述，未引原文；成书年代、版本原文未载。",
         ev=[("core_arguments", 11, "柏拉图在其哲学论著《理想国》中提及体力劳动者时说，正如手工劳作压垮了他们的身体，呆板的生活同时摧毁了他们的思想。", "source_claim")],
         claims=[("core_arguments", "《理想国》称手工劳作压垮体力劳动者的身体、呆板生活摧毁其思想", "supported", "原文逐字支持（转述）")]),

    dict(slug="water-mill", type="work", sub_type="product", title="直轮水磨（Water Mill）",
         name_en="Water mill", dim=D3, topic=T2, role="representative_work", section="罗马工艺品及工程建造",
         desc_zh="罗马帝国 2 世纪前半叶广泛应用的直轮水磨，用于锯木、切割大理石与锻造制铁。",
         desc_en="The vertical-wheel water mill, widely used in the Roman Empire in the first half of the 2nd century, for sawing timber, cutting marble and forging iron.",
         fields=[("title_original", "直轮水磨（water mill）"), ("designer", "未载"),
                 ("year", "2 世纪前半叶开始广泛应用"),
                 ("medium", "未载"),
                 ("function", "水力驱动：锯木厂锯木、切割大理石、锻造厂制铁"),
                 ("design_analysis", "罗马人比希腊人更有意识地开发利用水力（据亚当·卢卡斯）；菲隆《气体力学》已记水磨")],
         related=[("菲隆", "../persons/philon.md")],
         limits="结构、效率、具体地点原文未载；「直轮」为原文用词。",
         ev=[("year", 73, "正如亚当·卢卡斯（Adam Lucas）提到的，2世纪前半叶，直轮水磨开始在罗马帝国被广泛应用", "basic_fact"),
             ("function", 73, "在工业方面，它还被用于在锯木厂和切割大理石及锻造厂制铁。", "source_claim")],
         claims=[("year", "直轮水磨于 2 世纪前半叶在罗马帝国广泛应用", "supported", "原文逐字支持（归因于亚当·卢卡斯）"),
                 ("function", "水磨用于锯木、切割大理石与锻造制铁", "supported", "原文逐字支持")]),

    dict(slug="crosby-garrett-helmet", type="work", sub_type="product", title="克罗斯比·加勒特头盔（Crosby Garret Helmet）",
         name_en="Crosby Garret Helmet", dim=D3, topic=T2, role="representative_work", section="罗马工艺品及工程建造",
         desc_zh="罗马青铜阅兵头盔，带自然主义面具，最早可追溯至 1 或 2 世纪。",
         desc_en="A Roman bronze parade helmet with a naturalistic face mask, datable to the 1st or 2nd century.",
         fields=[("title_original", "Crosby Garret Helmet（原文拼作 Garret，通行作 Garrett）"),
                 ("designer", "未载"), ("year", "最早可追溯至 1 世纪或 2 世纪"),
                 ("medium", "青铜"), ("function", "阅兵头盔"),
                 ("design_analysis", "面甲形似年轻男性面庞；头盔类似原文所称「弗吉尼亚无边便帽」（Phrygian cap），象征从专制中获得自由")],
         related=[("罗马大写字体", "../terms/capitalis.md")],
         limits="原文把 Phrygian cap 译作「弗吉尼亚无边便帽」，通行译名为弗里吉亚帽；卡内照录原文并注明。出土地、藏地原文未载。",
         ev=[("medium", 75, "其中，克罗斯比·加勒特头盔（Crosby Garret Helmet）是这些装备中的最佳典范，它是一件带有自然主义特色面具的青铜阅兵头盔，最早可追溯至1世纪或2世纪。", "basic_fact")],
         claims=[("medium", "该头盔是带自然主义面具的青铜阅兵头盔，属 1—2 世纪", "supported", "原文逐字支持")]),

    dict(slug="portland-vase", type="work", sub_type="product", title="波特兰花瓶（Portland Vase）",
         name_en="Portland Vase", dim=D3, topic=T2, role="representative_work", section="罗马工艺品及工程建造",
         desc_zh="罗马玻璃浮雕瓶：紫罗兰色双耳瓶外覆白色玻璃，雕刻人物画面；正文作公元前 1 世纪，图注作 5—25 年。",
         desc_en="Roman cameo-glass vase: a violet amphora overlaid with white glass carved with figures; the text dates it to the 1st century BCE, the caption to 5–25 CE.",
         fields=[("title_original", "Portland Vase（波特兰花瓶）"),
                 ("designer", "未载"),
                 ("year", "正文作「公元前 1 世纪」；图 3.05 注作「5-25 年」——两说不一致，卡内并列"),
                 ("medium", "玻璃（紫罗兰色瓶体，外覆坚硬白色玻璃）"),
                 ("function", "容器／陈设（原文未明言用途）"),
                 ("technique", "玻璃切削：将玻璃表层制成浮雕图形"),
                 ("design_analysis", "画面带神话色彩但人物不具特定性，不像希腊陶器表现特定神话故事；倾向以令人愉悦的图案替代叙事")],
         related=[("玻璃吹制", "../procedures/glassblowing.md")],
         limits="正文与图注年代不一致（公元前 1 世纪 vs 5—25 年），未做统一；尺寸、藏地原文未载。",
         ev=[("year", 83, "公元前1世纪的波特兰花瓶（Portland Vase）就是很好的例子", "source_claim"),
             ("medium", 83, "紫罗兰双耳瓶外层覆盖着一层坚硬的白色玻璃，玻璃上雕刻着一名身体略微倾斜的女性与侧面的几名裸体男性的画面（图3.05）。", "basic_fact")],
         claims=[("year", "波特兰花瓶的年代：正文作公元前 1 世纪，图注作 5—25 年，两说并列", "partial", "正文与图注不一致，按来源照录未统一"),
                 ("medium", "花瓶为紫罗兰色双耳瓶，外覆白色玻璃并雕刻人物", "supported", "原文逐字支持")]),

    dict(slug="sella-curulis", type="work", sub_type="furniture", title="克尔利斯椅（Sella Curulis）",
         name_en="Sella curulis", dim=D3, topic=T2, role="representative_work", section="罗马工艺品及工程建造",
         desc_zh="罗马地方法官使用的 X 型折叠椅，形制类似埃及人与希腊人此前的设计。",
         desc_en="The X-shaped folding chair of Roman magistrates, similar to earlier Egyptian and Greek designs.",
         fields=[("title_original", "sella curulis（克尔利斯椅）"), ("designer", "未载"), ("year", "未载"),
                 ("medium", "未载"), ("function", "地方法官公务座椅"), ("production_nature", "未载"),
                 ("design_analysis", "X 型折叠椅，类似埃及人和希腊人此前的设计；属罗马少数公务家具")],
         related=[("克里斯莫斯椅", "./kismos-chair.md"), ("埃及折叠椅", "./egyptian-folding-chair.md")],
         limits="材质、尺寸、年代原文未载；「公务家具」为原文归类。",
         ev=[("design_analysis", 81, "如地方法官使用的克尔利斯椅（sella curulis），这种X型折叠椅类似于埃及人和希腊人此前的设计。", "basic_fact")],
         claims=[("design_analysis", "克尔利斯椅是罗马地方法官使用的 X 型折叠椅，形制类似埃及与希腊先前设计", "supported", "原文逐字支持")]),

    dict(slug="glassblowing", type="procedure", sub_type="manufacturing_process", title="玻璃吹制（Glassblowing）",
         name_en="Glassblowing", dim=D3, topic=T2, role="procedure", section="罗马工艺品及工程建造",
         desc_zh="公元前 1 世纪发明的玻璃成型工艺：由内而外吹胀成型，可入模定型，另可切削表层做浮雕。",
         desc_en="Glass-forming technique invented in the 1st century BCE: blowing the molten glass from within, optionally into moulds, with surface cutting for cameo relief.",
         fields=[("action_name", "玻璃吹制"), ("period_developed", "公元前 1 世纪"),
                 ("developed_by", "未载"), ("inputs", "融化的玻璃"),
                 ("process_steps", "由内而外吹胀成型；有时将容器置于模具中塑成特殊形状；另以切削在表层做浮雕"),
                 ("outputs", "容器及其他玻璃物品"), ("operating_mechanism", "吹胀 + 模具定型 + 表层切削"),
                 ("意义", "「彻底改变了」玻璃制品生产，使玻璃器再次兴起")],
         related=[("波特兰花瓶", "../works/portland-vase.md")],
         limits="发明者、具体工坊原文未载；「彻底改变」为原文评价。",
         ev=[("process_steps", 83, "公元前1世纪期间，玻璃吹制技术的发明彻底改变了这一过程。融化后的玻璃通过由内而外吹胀可以被塑造成容器或其他物品。", "source_claim")],
         claims=[("process_steps", "玻璃吹制于公元前 1 世纪发明，以吹胀成型，可入模定型", "supported", "原文逐字支持")]),

    dict(slug="libelli", type="term", sub_type="classification", title="libelli（罗马海报）",
         name_en="libelli", dim=D1, topic=T3, role="term_anchor", section="罗马标识、海报及字体",
         desc_zh="罗马用于公示信息与宣传售卖商品的早期海报，写在便笺上、张贴于柱子。",
         desc_en="Roman posted notices for public information and sales promotion, written on sheets and pasted on columns.",
         fields=[("term_original", "libelli"), ("term_zh", "罗马海报"),
                 ("definition", "用于公示信息及宣传贩售商品的早期海报"),
                 ("sub_type", "classification"),
                 ("用途", "宣传在售地产、公布潜逃债务人、招领失物"),
                 ("形制", "由专业文字书写员写在便笺上，张贴于柱子"),
                 ("局限", "写在便笺上，传播效果因此受到限制")],
         related=[("庞贝", "../places/pompeii.md")],
         limits="尺寸、材质细节、存世数量原文未载。",
         ev=[("用途", 99, "被称为 libelli 的罗马海报用于宣传在售地产、公布潜逃债务人及招领失物。", "source_claim"),
             ("局限", 99, "罗马公告或早期广告书写在便笺上，传播效果也因此受到了限制。", "source_claim")],
         claims=[("用途", "libelli 用于宣传地产、公布债务人、招领失物", "supported", "原文逐字支持"),
                 ("局限", "因写在便笺上，海报传播效果受限", "supported", "原文逐字支持")]),

    dict(slug="ordinator", type="term", sub_type="concept", title="造字师（Ordinator）",
         name_en="Ordinator", dim=D1, topic=T3, role="term_anchor", section="罗马标识、海报及字体",
         desc_zh="罗马负责碑文文字排布的人员：先用画笔在石上画字母形状，再由石匠雕刻。",
         desc_en="The Roman specialist who laid out inscriptions, drawing the letterforms on stone for masons to carve.",
         fields=[("term_original", "ordinator"), ("term_zh", "造字师"),
                 ("definition", "负责碑文文字排布的人员"),
                 ("sub_type", "concept"),
                 ("工序", "先用画笔把字母形状画在石头上，之后由石匠接手雕刻成型")],
         related=[("罗马大写字体", "./capitalis.md")],
         limits="出现年代、行会归属原文未载；仅一句。",
         ev=[("工序", 101, "负责文字排布的人员被称为\"造字师\"（ordinator），他们先用画笔把字母形状画在石头上，之后的工作由石匠接手，最终雕刻成型的字母。", "source_claim")],
         claims=[("工序", "造字师先用画笔在石上画出字母形状，再由石匠雕刻", "supported", "原文逐字支持")]),

    dict(slug="capitalis", type="term", sub_type="classification", title="罗马大写字体（Capitalis）",
         name_en="Capitalis", dim=D1, topic=T3, role="term_anchor", section="罗马标识、海报及字体",
         desc_zh="罗马人发明的两种简略大写字体：方形大写（capitalis quadrata）与简写大写（capitalis rustica），用于非正式交流。",
         desc_en="Two abbreviated Roman capital scripts — capitalis quadrata and capitalis rustica — used for informal communication.",
         fields=[("term_original", "capitalis quadrata / capitalis rustica"),
                 ("term_zh", "方形大写字体／简写大写字体"),
                 ("definition", "罗马人发明的两种简略大写字体"),
                 ("sub_type", "classification"),
                 ("用途", "非正式交流；见于庞贝与赫库兰尼姆墙上张贴的告示"),
                 ("特征", "简写大写字体见维吉尔梵蒂冈抄本（约 400 年，图 3.07）")],
         related=[("造字师", "../terms/ordinator.md"), ("安色尔字体", "./uncials.md"),
                  ("罗马字母", "./roman-alphabet.md")],
         limits="两种字体的具体字形差异原文未描述；图 3.06 为石刻铭文、3.07 为抄本，均未随文入库。",
         ev=[("definition", 113, "除了古罗马方块大写字母，罗马人还发明了用于书面文字的其他两种简略字体：方形大写字体（capitalis quadrata）及简写大写字体（capitalis rustica，图3.07）。", "source_claim")],
         claims=[("definition", "罗马人另发明方形大写与简写大写两种简略字体", "supported", "原文逐字支持")]),

    dict(slug="uncials", type="term", sub_type="classification", title="安色尔字体（Uncials）",
         name_en="Uncials", dim=D1, topic=T3, role="term_anchor", section="希腊文字",
         desc_zh="公元 2 世纪希腊抄写员创造的圆形文字，写在莎草纸手稿上，成为记录希腊思想的主要方式。",
         desc_en="Rounded script created by Greek scribes in the 2nd century, written on papyrus manuscripts; a principal medium for transmitting Greek thought.",
         fields=[("term_original", "uncials"), ("term_zh", "安色尔字体"),
                 ("definition", "圆形文字"), ("sub_type", "classification"),
                 ("时期", "公元 2 世纪"),
                 ("载体", "莎草纸手稿；亦见于木板、蜡板或泥板"),
                 ("意义", "成为记录希腊思想的一种主要方式")],
         related=[("希腊字母", "./greek-alphabet.md")],
         limits="字形细节、使用范围原文未载；「圆形」为原文描述。",
         ev=[("definition", 65, "到公元2世纪，希腊抄写员创造了更多被称为安色尔字体（uncials）的圆形文字。", "basic_fact")],
         claims=[("definition", "安色尔字体是公元 2 世纪希腊抄写员创造的圆形文字", "supported", "原文逐字支持")]),

    dict(slug="pompeii", type="place", sub_type="city", title="庞贝（Pompeii）",
         name_en="Pompeii", dim=D1, topic=T3, role="geographical_context", section="罗马标识、海报及字体",
         desc_zh="罗马城市，公元 79 年维苏威火山爆发后被掩埋；废墟中出土标识与公告，是罗马视觉传播的主要证据地。",
         desc_en="Roman city buried by Vesuvius in 79 CE; its ruins yielded signs and notices, the main evidence for Roman visual communication.",
         fields=[("modern_name", "Pompei（意大利）"), ("place_type", "罗马城市"),
                 ("period_active", "公元 79 年维苏威火山爆发前"),
                 ("coordinates", "未载"), ("得名", "未载"),
                 ("design_analysis", "出土标识（部分涂色，部分为石或赤陶浮雕）与公告（浴室开业、选举、商品广告、斗剑表演）；简写大写字体亦见于墙上告示")],
         related=[("libelli", "../terms/libelli.md"), ("罗马大写字体", "../terms/capitalis.md")],
         limits="现代地名、坐标由建卡补注（原文只作「庞贝」）；标识数量、具体出处原文未载。",
         ev=[("design_analysis", 95, "赫库兰尼姆（Herculaneum）古城和庞贝（Pompeii）古城的废墟中发现了一些标识。", "basic_fact"),
             ("period_active", 99, "公元 79 年维苏威火山（Mt. Vesuvius）爆发，庞贝一片狼藉", "basic_fact")],
         claims=[("design_analysis", "庞贝与赫库兰尼姆废墟中出土了罗马标识", "supported", "原文逐字支持"),
                 ("period_active", "庞贝在公元 79 年维苏威火山爆发中被掩埋", "supported", "原文逐字支持")]),

    dict(slug="hallstatt-culture", type="term", sub_type="classification", title="哈尔斯塔特文化（Hallstatt）",
         name_en="Hallstatt culture", dim=D3, topic=T4, role="term_anchor", section="欧洲铁器时代及大迁徙时期",
         desc_zh="欧洲铁器时代前罗马时期文化，以奥地利上奥地利州哈尔斯塔特遗址为代表；铁剑与匕首作陪葬品。",
         desc_en="Pre-Roman Iron Age culture of Europe, named after the Hallstatt site in Upper Austria; iron swords and daggers served as grave goods.",
         fields=[("term_original", "Hallstatt"), ("term_zh", "哈尔斯塔特文化"),
                 ("definition", "欧洲铁器时代前罗马时期的文化"),
                 ("sub_type", "classification"),
                 ("分布", "奥地利上奥地利州哈尔斯塔特遗址"),
                 ("特征", "铁剑与匕首为死者陪葬品；青铜、铁及金制品以青铜容器、头盔、盾牌、马饰为特点；制品内部刻复杂曲线图案，部分表现动物或植物形象")],
         related=[("拉坦诺文化", "./la-tene-culture.md")],
         limits="年代上限原文未给；「文化」为考古学分类，非原文自述。",
         ev=[("分布", 117, "尤其是在奥地利的上奥地利州哈尔斯塔特（Hallstatt）遗址中，这里的铁剑和匕首是死者的陪葬品。", "basic_fact"),
             ("特征", 117, "哈尔斯塔特文化中青铜、铁及金制品以青铜容器、头盔、盾牌及马饰为特点，制品内部刻有复杂的曲线图案", "source_claim")],
         claims=[("分布", "哈尔斯塔特遗址位于奥地利上奥地利州，铁剑与匕首作陪葬品", "supported", "原文逐字支持"),
                 ("特征", "该文化青铜、铁、金制品以容器、头盔、盾牌、马饰为特点，刻复杂曲线图案", "supported", "原文逐字支持")]),

    dict(slug="la-tene-culture", type="term", sub_type="classification", title="拉坦诺文化（La Tène）",
         name_en="La Tène culture", dim=D3, topic=T4, role="term_anchor", section="欧洲铁器时代及大迁徙时期",
         desc_zh="凯尔特铁器文化，公元前 450 年至公元 1 世纪蓬勃发展，后被罗马帝国征服；器物出口地中海。",
         desc_en="Celtic Iron Age culture flourishing 450 BCE–1 CE, later conquered by Rome; its artefacts were exported into the Mediterranean.",
         fields=[("term_original", "La Tène"), ("term_zh", "拉坦诺文化"),
                 ("definition", "公元前 450 年至公元 1 世纪间蓬勃发展的铁器文化"),
                 ("sub_type", "classification"),
                 ("分布", "爱尔兰部分地区、英国、法国、西班牙、奥地利部分地区"),
                 ("族群", "凯尔特人（Celts）、高卢人（Gauls）"),
                 ("特征", "手工器物出口至地中海区域；后期金属制品以古讷斯楚普大锅为代表")],
         related=[("哈尔斯塔特文化", "./hallstatt-culture.md"), ("古讷斯楚普大锅", "../works/gundestrup-cauldron.md")],
         limits="「凯尔特」「铁器文化」为考古学归类；起源地原文未载。",
         ev=[("definition", 119, "哈尔斯塔特文化之外的一个发现是拉坦诺（La Tène）文化，它在公元前450年到公元1世纪间得到了蓬勃发展，之后被罗马帝国征服。", "basic_fact"),
             ("分布", 119, "该文化下的手工器物在多个区域内都出现过，包括爱尔兰部分地区、英国及法国、西班牙和奥地利的部分地区。", "basic_fact")],
         claims=[("definition", "拉坦诺文化在公元前 450 年至公元 1 世纪间蓬勃发展，后被罗马征服", "supported", "原文逐字支持"),
                 ("分布", "拉坦诺器物见于爱尔兰、英国、法国、西班牙、奥地利部分地区", "supported", "原文逐字支持")]),

    dict(slug="gundestrup-cauldron", type="work", sub_type="product", title="古讷斯楚普大锅（Gundestrip Cauldron）",
         name_en="Gundestrip Cauldron", dim=D3, topic=T4, role="representative_work", section="欧洲铁器时代及大迁徙时期",
         desc_zh="拉坦诺文化后期银制大锅，出土于丹麦希默兰半岛；面板浮雕希腊神灵头像与动物形象，发源地仍有争议。",
         desc_en="Late La Tène silver cauldron found in Himmerland, Denmark; its relief panels show Greek deities' heads and animals, though its place of origin remains disputed.",
         fields=[("title_original", "Gundestrip Cauldron（原文拼写；通行作 Gundestrup）"),
                 ("designer", "未载"), ("year", "公元前 1 世纪"), ("medium", "银"),
                 ("function", "器皿（原文未言用途）"),
                 ("出土地", "丹麦希默兰半岛（Himmerland）"),
                 ("形制", "一系列带浮雕图形的面板，每张面板有希腊神灵头像，并有野猪、狗、飞马等动物形象"),
                 ("争议", "发源地仍极具争议")],
         related=[("拉坦诺文化", "../terms/la-tene-culture.md")],
         limits="原文拼作 Gundestrip，通行拼作 Gundestrup；用途、尺寸、藏地原文未载。",
         ev=[("title_original", 119, "其中最为鲜明的例子便是拉坦诺文化后期的金属制品古讷斯楚普大锅（Gundestrip Cauldron）", "basic_fact"),
             ("形制", 119, "以一系列带有浮雕图形的面板为特点，每张面板上都有一个希腊神灵的头像，还包括现实生活和神话中出现的动物形象，例如野猪、狗和飞马。", "source_claim")],
         claims=[("title_original", "该大锅属拉坦诺文化后期金属制品，原文拼作 Gundestrip", "supported", "原文逐字支持"),
                 ("形制", "大锅由带浮雕的面板组成，饰希腊神灵头像与野猪、狗、飞马等动物", "supported", "原文逐字支持")]),

    dict(slug="byzantium", type="place", sub_type="city", title="拜占庭（Byzantium）",
         name_en="Byzantium", dim=D3, topic=T4, role="geographical_context", section="拜占庭",
         desc_zh="公元前 667 年希腊殖民者建立的城市，以国王拜占斯命名；330 年康斯坦丁重建皇宫，337 年改名君士坦丁堡。",
         desc_en="City founded by Greek colonists in 667 BCE and named after King Byzas; Constantine rebuilt the palace in 330 and the city was renamed Constantinople in 337.",
         fields=[("modern_name", "未载"), ("place_type", "希腊殖民城市，后为帝国都城"),
                 ("period_active", "公元前 667 年建立；330 年重建皇宫；337 年更名"),
                 ("coordinates", "未载"),
                 ("得名", "以希腊国王拜占斯（Byzas）之名命名"),
                 ("design_analysis", "占据欧洲与亚洲之间的有利地理位置，起初为贸易城市；市徽为星星与新月，该符号可追溯至苏美尔时期，此前已见于波斯萨珊王朝硬币")],
         related=[("君士坦丁堡", "./constantinople.md"), ("菲隆", "../persons/philon.md")],
         limits="原文未给今名与坐标；「帝国首都」为叙述定位，非当时正式称号。",
         ev=[("得名", 129, "据史料记载，公元前667年，希腊殖民者发现了后来作为拜占庭帝国首都的城市，他们以希腊国王\"拜占斯\"（Byzas）之名为其命名。", "basic_fact"),
             ("design_analysis", 131, "但拜占庭选择将星星和新月作为标志", "source_claim")],
         claims=[("得名", "拜占庭由希腊殖民者于公元前 667 年建立，以国王拜占斯命名", "supported", "原文逐字支持（「据史料记载」）"),
                 ("design_analysis", "拜占庭以星星和新月为市徽", "supported", "原文逐字支持")]),

    dict(slug="constantinople", type="place", sub_type="city", title="君士坦丁堡（Constantinople）",
         name_en="Constantinople", dim=D3, topic=T4, role="geographical_context", section="拜占庭",
         desc_zh="拜占庭于 337 年康斯坦丁大帝去世后改名的城市，延续千年，1453 年被奥斯曼土耳其攻陷。",
         desc_en="Byzantium renamed after Constantine's death in 337; it lasted a thousand years until the Ottoman conquest of 1453.",
         fields=[("modern_name", "未载"), ("place_type", "帝国都城"),
                 ("period_active", "330 年康斯坦丁重建皇宫；337 年更名；1453 年陷落"),
                 ("coordinates", "未载"),
                 ("得名", "康斯坦丁大帝去世后由拜占庭更名"),
                 ("design_analysis", "原文在此处跨页缺失（「在它矗……」），后续文句未转写到")],
         related=[("拜占庭", "./byzantium.md")],
         limits="原文在「在它矗……」处跨页缺失，城市沿革的后半段（延续千年间的建设）未见于本转写；今名、坐标原文未载。",
         ev=[("得名", 129, "康斯坦丁于330年在这里重建皇宫。337年，康斯坦丁大帝去世后，这座城市更名为君士坦丁堡。", "basic_fact"),
             ("period_active", 129, "它延续了千年之久，直到1453年奥斯曼土耳其对其发动进攻。", "basic_fact")],
         claims=[("得名", "君士坦丁堡之名始于 337 年康斯坦丁大帝去世后", "supported", "原文逐字支持"),
                 ("period_active", "该城延续千年，1453 年被奥斯曼土耳其进攻", "supported", "原文逐字支持")]),
]

TOPIC_META = {
    T1: ("希腊手工艺与发明", "Greek Craft & Invention", D2,
         "古典时期希腊的匠人身份、陶器与家具、力学发明与理论型发明家，如何把「制造」变成可讨论的知识。"),
    T2: ("罗马工程与手工艺", "Roman Engineering & Craft", D3,
         "罗马的水力、军工、玻璃与家具：工程取向如何改变器物与生产组织。"),
    T3: ("标识、海报与字体", "Signs, Posters & Lettering", D1,
         "罗马的公共标识、早期海报与碑文字体，以及承载它们的城市。"),
    T4: ("铁器时代与拜占庭", "Iron Age & Byzantium", D3,
         "罗马之外的欧洲铁器文化，以及作为帝国延续的拜占庭。"),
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
  - citation: "设计史教材（书名、作者待补），第 3 章「古典时期和早期拜占庭」"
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
review_due: 2027-12-03
version: 1
primary_domain: design-history
primary_dimension: {dim}
topic_memberships:
  - topic: ../../structure/topics/{topic}.md
    role: {role}
    primary: true
---
"""


def write_card(c):
    body = [HEAD.format(title=c["title"], name_en=c["name_en"], type=c["type"], sub_type=c["sub_type"],
                        section=c["section"], doc=DOC, srcfile=SRCFILE, chapter=CHAPTER, date=DATE,
                        dim=c["dim"], topic=c["topic"], role=c["role"])]
    head2 = "## 定义" if c["type"] in ("term", "procedure", "publication") else "## 描述"
    body.append(head2)
    body.append("")
    body.append("**中文：** " + c["desc_zh"])
    body.append("")
    body.append("**English:** " + c["desc_en"])
    body.append("")
    body.append("## 核心内容")
    body.append("")
    for k, v in c["fields"]:
        body.append("- **%s**: %s" % (k, v))
    body.append("")
    body.append("## 相关知识元")
    body.append("")
    for label, path in c["related"]:
        body.append("- [%s](%s)" % (label, path))
    body.append("")
    body.append("## 验证状态")
    body.append("")
    body.append("- evidence_status: source_backed（单来源）")
    body.append("- verification_level: 未填")
    body.append("- limits: " + c["limits"])
    path = UNITS / L.TYPE_DIRS[c["type"]] / (c["slug"] + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(body) + "\n", encoding="utf-8")
    return path


def write_evidence(c):
    ku = "units/%s/%s" % (L.TYPE_DIRS[c["type"]], c["slug"])
    rows = ["# 证据表 — %s" % c["title"], "",
            "| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |",
            "|---|---|---|---|---|---|---|---|---|"]
    for i, (field, line, quote, scope) in enumerate(c["ev"], 1):
        eid = "evd-%s-%03d" % (c["slug"], i)
        quote = q(line, quote)
        rows.append("| %s | %s | %s | %s | 「%s」 | %s | %s | book_%s | — |"
                    % (eid, ku, field, DOC, c["section"], quote, scope, DOC))
    path = EVID / (ku.split("/", 1)[1] + ".md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(rows) + "\n", encoding="utf-8")


CLAIMS = []


def add_claims(c):
    ku = "units/%s/%s" % (L.TYPE_DIRS[c["type"]], c["slug"])
    for field, text, outcome, reason in c["claims"]:
        CLAIMS.append({"claim_id": "claim-%s-%03d" % (c["slug"].replace("-", ""), len(CLAIMS) + 1),
                       "ku_id": ku, "field": field, "claim": text, "outcome": outcome,
                       "source_reviews": [{"source_id": DOC, "verdict": outcome, "reason": reason}]})


if __name__ == "__main__":
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    for c in CARDS:
        write_card(c)
        write_evidence(c)
        add_claims(c)
    jp = EVID / "_claim_reviews.jsonl"
    existing = [json.loads(l) for l in jp.read_text(encoding="utf-8").splitlines() if l.strip()]
    have = {x["claim_id"] for x in existing}
    new = [x for x in CLAIMS if x["claim_id"] not in have]
    jp.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in existing + new) + "\n", encoding="utf-8")
    print("卡 %d 张，证据行 %d 条，新增判读 %d 条" % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new)))
