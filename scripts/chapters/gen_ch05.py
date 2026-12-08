# -*- coding: utf-8 -*-
"""第五章建卡、证据、判读、关系、话题。引文一律逐字取自 ch05 清理件。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch05-asia-africa-americas.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch05-asia-africa-americas.md"
CHAPTER = "ch05-asia-africa-americas"
DATE = "2026-12-08"

T1 = "chinese-modular-production"
T2 = "chinese-printing-and-calligraphy"
T3 = "chinese-song-innovation"
T4 = "japanese-craft-and-writing"
T5 = "indian-craft-and-scripts"
T6 = "african-metalwork-and-scripts"
T7 = "mesoamerican-ceramics-and-writing"
T8 = "arctic-survival-technology"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

ROLE = {"term": "term_anchor", "work": "representative_work", "person": "key_person",
        "procedure": "procedure", "publication": "source_publication", "place": "geographical_context",
        "institution": "key_institution", "event": "key_event"}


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
    # ---------- T1 中国：模块化生产与批量制造 ----------
    dict(slug="terracotta-army", type="work", sub_type="product", title="秦始皇兵马俑",
         name_en="Terracotta Army of Qin Shi Huang", dim=D2, topic=T1, section="早期系列生产和发明",
         desc_zh="公元前 3 世纪晚期秦始皇陵的陶俑军队：以有限的基本部件分件塑造、湿黏土粘接，再由小队工人在监工下组合，手工补加细节。",
         desc_en="The Qin imperial terracotta army: modular parts joined with wet clay and assembled by supervised teams, with details added by hand.",
         fields=[("title_original", "秦始皇兵马俑"), ("designer", "未载（官窑陶工群体）"),
                 ("year", "公元前 3 世纪晚期；秦始皇于公元前221年统一中国时已能大规模生产陶俑"),
                 ("medium", "陶（湿黏土粘接）"),
                 ("function", "再现秦始皇军队，随葬帝陵"),
                 ("production_method", "每个陶俑一般由七大部分组成，需分别塑造后湿黏土粘接；不采用装配线，由小队工人在监工管理下使用相同且数量有限的基本部件制作"),
                 ("design_analysis", "两种类型的脚和腿与八种不同的躯干和头部组合；工人手工添加眉毛等小细节使每个陶俑略有不同")],
         related=[("模块化生产", "./modular-production-chinese.md"),
                  ("汉代漆器", "./han-lacquerware.md")],
         limits="发明者姓名只见刻于俑上的生产者名字，原文未指认设计者；「几千个」为原文叙述性数字，未给统计口径。",
         ev=[("year", 21, "秦始皇于公元前221年统一中国，这时中国已经可以熟练地运用大规模的技术生产陶俑", "basic_fact"),
             ("production_method", 21, "每个陶俑一般由七大部分组成，需要分别塑造然后用湿黏土粘接。", "source_claim"),
             ("production_method", 21, "生产过程不采用装配线，而是小队工人在监工的管理下使用相同的、数量有限的基本部件进行制作。", "source_claim"),
             ("design_analysis", 21, "两种类型的脚和腿与八种不同的躯干和头部的组合。", "source_claim"),
             ("design_analysis", 21, "工人手工添加如眉毛等小细节时，使每个陶俑会略有不同。", "source_claim")],
         claims=[("year", "秦始皇于公元前 221 年统一中国时已能大规模生产陶俑", "supported", "原文逐字支持"),
                 ("production_method", "兵马俑以七大部分分件塑造、湿黏土粘接，小队工人在监工下组合而非装配线", "supported", "原文逐字支持"),
                 ("design_analysis", "以有限部件的不同组合与手工细节造成每个陶俑的差异", "supported", "原文逐字支持")]),

    dict(slug="modular-production-chinese", type="term", sub_type="concept", title="模块化生产（中国）",
         name_en="Modular production in China", dim=D2, topic=T1, section="早期系列生产和发明",
         desc_zh="以可互换的基本模块组织批量制造的中国式生产思想；原文以陶俑、公元前 3000 年的陶罐和秦代官窑工厂式管理为证。",
         desc_en="A Chinese mode of batch production organised around interchangeable modules, evidenced by terracotta figures, early pots and Qin official workshops.",
         fields=[("term_original", "模块化生产"),
                 ("definition", "以陶瓷模块和组装工人团队组织批量生产的思考与探索"),
                 ("early_evidence", "早在公元前3000年就有模块化生产的陶罐"),
                 ("management", "在较短时间内组织大量生产工人制造皇帝的军队，管理技术更像一家工厂而非小作坊")],
         related=[("秦始皇兵马俑", "./terracotta-army.md"), ("汉代漆器", "./han-lacquerware.md")],
         relations=[rel("exemplified_by", "../works/terracotta-army.md", "work", "实例", 25,
                        "陶瓷模块的使用和陶俑组装工人的团队组织标志着中国对批量生产技术的思考和探索",
                        "原文以兵马俑的模块使用与团队组织为这一生产思想的标志；term → work 只记实例。")],
         limits="「模块化生产」为原文用语（模块/组合），未据此推定现代工业标准的互换性；工厂式管理为作者比较性判断。",
         ev=[("definition", 25, "陶瓷模块的使用和陶俑组装工人的团队组织标志着中国对批量生产技术的思考和探索", "source_claim"),
             ("early_evidence", 25, "有证据表明，早在公元前3000年就有模块化生产的陶罐", "source_claim"),
             ("management", 25, "组织大量的生产工人在较短的时期内制造皇帝的“军队”，这种管理技术更像是出自一家工厂，而非出自古代地中海世界或中国之前的朝代占据主导地位的小作坊", "source_claim")],
         claims=[("definition", "中国以陶瓷模块与组装团队组织批量生产", "supported", "原文逐字支持"),
                 ("early_evidence", "公元前 3000 年已有模块化生产的陶罐", "supported", "原文逐字支持"),
                 ("management", "秦代官窑的工厂式管理不同于此前小作坊", "supported", "原文逐字支持（作者比较）")]),

    dict(slug="han-lacquerware", type="work", sub_type="product", title="汉代漆器",
         name_en="Han-period lacquerware", dim=D2, topic=T1, section="早期系列生产和发明",
         desc_zh="朝廷控制的工厂生产的奢侈品，工种分为漆匠、轮金工、画家与抛光工，由监工监管；与组合模具青铜铸造共享小型分工。",
         desc_en="Luxury goods from court-controlled factories, divided among lacquerers, gilders, painters and polishers under overseers.",
         fields=[("title_original", "汉代漆器"), ("designer", "未载（朝廷控制工厂的工匠群体）"),
                 ("year", "早期工厂式生产制度自公元前206年秦朝存续至公元220年"),
                 ("medium", "漆"), ("function", "供皇室与朝廷机构官员使用的奢侈品"),
                 ("division_of_labor", "漆匠、轮金工、画家和抛光工分工，皆由监工监管"),
                 ("design_analysis", "使用组合模具的青铜器铸造中也存在类似的小型分工，包含几种不同技术专长的工匠")],
         related=[("模块化生产", "./modular-production-chinese.md")],
         relations=[rel("part_of", "../terms/modular-production-chinese.md", "term", "生产制度归属", 27,
                        "早期工厂式的生产制度从公元前206年秦朝时期获得成功并存续至公元220年，它在汉代漆器的生产中同样发挥着显著作用",
                        "原文直书秦代工厂式制度在汉代漆器生产中发挥显著作用；work → term 按 part_of 记制度归属，不记器物形制承袭。")],
         limits="具体器型、尺寸与出土数量原文未载；「轮金工」照原文写法保留。",
         ev=[("year", 27, "早期工厂式的生产制度从公元前206年秦朝时期获得成功并存续至公元220年", "basic_fact"),
             ("division_of_labor", 27, "在漆器生产中，劳动分工明确，工匠工种包括漆匠、轮金工、画家和抛光工。", "source_claim"),
             ("medium", 27, "漆器作为奢侈品，主要由朝廷控制的工厂生产并供给皇室和各种朝廷机构的官员使用", "basic_fact"),
             ("design_analysis", 27, "在使用组合模具的青铜器铸造中也存在类似的小型分工", "source_claim")],
         claims=[("division_of_labor", "汉代漆器生产分漆匠、轮金工、画家、抛光四工种，由监工监管", "supported", "原文逐字支持"),
                 ("design_analysis", "组合模具青铜铸造存在类似的小型分工", "supported", "原文逐字支持")]),

    dict(slug="junk-ship", type="work", sub_type="product", title="舢板（中国帆船）",
         name_en="Chinese junk", dim=D3, topic=T1, section="早期系列生产和发明",
         desc_zh="不同于腓尼基船的中国船舶设计：方形船尾、平底船体、可内转向的帆，适合顶风航行与风浪海区。",
         desc_en="A Chinese ship design with square stern, flat bottom and a sail that can be turned inward for windward sailing.",
         fields=[("title_original", "舢板（junk）"), ("designer", "未载"),
                 ("year", "汉代之后各朝持续改良；明朝（15至17世纪）用于战争"),
                 ("medium", "未载"), ("function", "贸易与战争；适合狂风暴雨海区"),
                 ("design_analysis", "方形船尾和平底船体；帆可向内转向以适应顶风航行，与腓尼基战船的横帆不同"),
                 ("scale", "明朝军事指挥官曾指挥多达400艘船的舰队投入战斗")],
         related=[],
         limits="设计者与具体年代原文未载；400 艘舰队为叙述性数字；史密斯的「高效设计」为引述评价。",
         ev=[("design_analysis", 31, "其中之一是其方形船尾和平底船体", "basic_fact"),
             ("design_analysis", 31, "与腓尼基战船的横帆不同，中式帆船的帆可以向内转向以适应顶风航行。", "source_claim"),
             ("function", 31, "历史学家H.沃灵顿·史密斯（H.Warrington Smyth）认为，中式帆船是一种高效的设计，特别适合航行于狂风暴雨的海区", "source_claim"),
             ("scale", 31, "到明朝（15至17世纪期间），军事指挥官曾指挥着多达400艘船的舰队投入战斗", "source_claim")],
         claims=[("design_analysis", "舢板方尾平底，帆可内转以适应顶风航行", "supported", "原文逐字支持"),
                 ("scale", "明朝曾有指挥多达 400 艘船舰队投入战斗的记载", "partial", "原文为叙述性数字，未给统计口径")]),

    # ---------- T2 中国：印刷和书法 ----------
    dict(slug="paper-making-han", type="procedure", sub_type="manufacturing_process", title="蔡伦造纸术",
         name_en="Cai Lun's papermaking", dim=D1, topic=T2, section="印刷和书法",
         desc_zh="东汉和帝时期蔡伦于 105 年发明的造纸法：天然纤维浸泡、捣浆稀释、筛网提取、晾干，纸卷轴仿此前埃及纸莎草卷轴。",
         desc_en="Papermaking attributed to Cai Lun in 105 CE: soaking fibre, pulping, screening and drying; rolls modelled on papyrus scrolls.",
         fields=[("action_name", "造纸"), ("period_developed", "105年（汉和帝时期）"),
                 ("developed_by", "蔡伦（50-121年）"), ("inputs", "不同种类的天然纤维"),
                 ("outputs", "纸；书写卷轴由纸张黏合而成"),
                 ("process_steps", "天然纤维浸泡在大水桶里，捣碎成浆稀释，用筛子浸入纸浆溶液提取一定量纸浆淋去水分，提取直到晾干"),
                 ("operating_mechanism", "以筛网从纸浆中定量抄取纤维层")],
         related=[("雕版印刷", "./woodblock-printing.md")],
         limits="原文未记纤维种类、纸幅尺寸与产地；「类似于埃及人之前制作的纸莎草卷轴」为原文类比，不据此断言技术承袭。",
         ev=[("developed_by", 63, "中国在汉朝的一项主要创新发明是纸，这要归功于汉和帝时期的一位官员蔡伦（50-121年）在105年的发明", "basic_fact"),
             ("process_steps", 63, "将不同种类的天然纤维浸泡在大水桶里，然后捣碎成浆稀释，之后用筛子浸入纸浆溶液中提取一定量的纸浆淋去水份，然后提取直到晾干", "source_claim"),
             ("outputs", 63, "书写的卷轴是由纸张黏合而成，类似于埃及人之前制作的纸莎草卷轴", "source_claim")],
         claims=[("developed_by", "纸由蔡伦于 105 年发明", "supported", "原文逐字支持"),
                 ("process_steps", "造纸经浸泡、捣浆、筛取、晾干四步", "supported", "原文逐字支持")]),

    dict(slug="woodblock-printing", type="procedure", sub_type="manufacturing_process", title="中国雕版印刷",
         name_en="Chinese woodblock printing", dim=D1, topic=T2, section="印刷和书法",
         desc_zh="约公元 770 年已发达的凸版印刷：先在宣纸上以笔墨作书画，再雕镌于木板，上墨印刷；与欧洲后世木版印刷方式类似。",
         desc_en="Relief printing well developed by c. 770: brushwork on xuan paper carved into wooden blocks, inked and printed.",
         fields=[("action_name", "雕版印刷"), ("period_developed", "据说大约在公元770年已非常发达"),
                 ("developed_by", "未载（书画家或工匠）"), ("inputs", "宣纸、毛笔、墨、木板"),
                 ("outputs", "印本，包括最古老的书籍《金刚经》"),
                 ("process_steps", "先在宣纸上用毛笔和墨绘画作品和书法，然后将其雕镌在木板上，上墨后就可以印刷"),
                 ("operating_mechanism", "反向雕镌木版后上墨转印")],
         related=[("《金刚经》", "./diamond-sutra.md"), ("蔡伦造纸术", "./paper-making-han.md")],
         limits="发明者未载；「据说」为原文不确定性表述，照录不改；与欧洲木版印刷的相似为原文类比。",
         ev=[("period_developed", 65, "据说大约在公元770年，凸版印刷已经非常发达", "source_claim"),
             ("process_steps", 65, "书画家或工匠先在宣纸上用毛笔和墨绘画作品和书法，然后将其雕镌在木板上，上墨后就可以印刷", "source_claim"),
             ("outputs", 65, "雕版印刷被用于印刷最古老的书籍——中国版的《金刚经》", "basic_fact")],
         claims=[("period_developed", "约公元 770 年凸版印刷已非常发达", "partial", "原文用「据说」，年代为转述"),
                 ("process_steps", "书画上纸、雕镌木板、上墨印刷三步", "supported", "原文逐字支持")]),

    dict(slug="diamond-sutra", type="publication", sub_type="monograph", title="《金刚经》（Diamond Sutra）",
         name_en="Diamond Sutra", dim=D1, topic=T2, section="印刷和书法",
         desc_zh="868 年唐朝出版的中国版佛教文本，早期手卷形式，原文称为雕版印刷的最古老书籍。",
         desc_en="A Chinese Buddhist text printed in 868 under the Tang, in early handscroll form and called the oldest printed book.",
         fields=[("title_original", "《金刚经》（Diamond Sutra）"), ("author", "未载（佛教文本）"),
                 ("publication_year", "868年，唐朝"), ("medium", "雕版印刷；早期手卷形式"),
                 ("content", "佛教文本"), ("significance", "雕版印刷被用于印刷的最古老书籍")],
         related=[("中国雕版印刷", "./woodblock-printing.md")],
         limits="原文未记译者、印数与藏地；图 5.04 图注只作年代佐证，不单独建卡。",
         ev=[("significance", 65, "雕版印刷被用于印刷最古老的书籍——中国版的《金刚经》（Diamond Sutra）", "source_claim"),
             ("content", 65, "这是一本早期手卷形式的佛教文本", "basic_fact"),
             ("publication_year", 65, "在868年的唐朝（图5.04）时期出版", "basic_fact")],
         claims=[("publication_year", "《金刚经》于 868 年唐朝出版", "supported", "原文逐字支持"),
                 ("significance", "原文称其为雕版印刷的最古老书籍", "supported", "原文逐字支持（未跨来源核实）")]),

    dict(slug="bi-sheng", type="person", sub_type="craftsman", title="毕昇",
         name_en="Bi Sheng", dim=D1, topic=T2, section="印刷和书法",
         desc_zh="990—1051 年的印刷雕版工，1045 年左右发明胶泥活字印刷；因雕版费时费力且一次性的局限而改创可重复使用的字模。",
         desc_en="A woodblock carver (990–1051) who invented movable clay type around 1045 because one-use blocks were laborious.",
         fields=[("name_original", "毕昇"), ("birth_death", "990—1051年"),
                 ("occupation", "印刷的雕版工"),
                 ("contribution_scope", "1045年左右发明活字印刷术，使用胶泥刻字烧制成陶一字一印，按需要编排，字模可重复使用"),
                 ("motivation", "发现雕版费时费力，仅能使用一次，新书需要雕新版，从而启发活字版印刷方法")],
         related=[("活字印刷术", "./movable-type.md"), ("《梦溪笔谈》", "./dream-pool-notes.md")],
         limits="沈括为记载者而非同时代人；「领先于欧洲古腾堡」为原文比较，未据此推年。",
         ev=[("contribution_scope", 69, "毕昇（990—1051年）在1045年左右发明的活字印刷术，这项技术早早领先于欧洲的古腾堡", "source_claim"),
             ("occupation", 71, "毕昇原为印刷的雕版工", "basic_fact"),
             ("motivation", 71, "他发现雕版费时费力，仅能使用一次，新书就需要雕新版，从而启发了他发明了活字版印刷的方法", "source_claim")],
         claims=[("contribution_scope", "毕昇于 1045 年左右发明活字印刷术", "partial", "原文用「左右」，年代为约数"),
                 ("motivation", "雕版费时费力且一次性促使毕昇改创活字", "supported", "原文逐字支持")]),

    dict(slug="movable-type", type="procedure", sub_type="manufacturing_process", title="活字印刷术（毕昇）",
         name_en="Movable-type printing (Bi Sheng)", dim=D1, topic=T2, section="印刷和书法",
         desc_zh="约 1045 年毕昇以胶泥刻字烧成陶质单字，按需编排、字模重复使用；沈括《梦溪笔谈》记载此术。",
         desc_en="Clay movable type invented c. 1045 by Bi Sheng: individual fired characters arranged as needed and reused.",
         fields=[("action_name", "活字印刷"), ("period_developed", "1045年左右"),
                 ("developed_by", "毕昇（990—1051年）"),
                 ("inputs", "胶泥、火烧陶字模"), ("outputs", "印本"),
                 ("process_steps", "用胶泥刻字，烧制成陶一字一印，使用时根据需要的文字编排，字模可以重复使用"),
                 ("operating_mechanism", "以可复用单字模替代一次性整版雕刻"),
                 ("record", "沈括1088年出版的《梦溪笔谈》手稿中记载")],
         related=[("毕昇", "../persons/bi-sheng.md"), ("中国雕版印刷", "./woodblock-printing.md"),
                  ("《梦溪笔谈》", "../publications/dream-pool-notes.md")],
         relations=[rel("documented_in", "../publications/dream-pool-notes.md", "publication", "记载于", 69,
                        "在其1088年出版的《梦溪笔谈》手稿中记载了毕昇（990—1051年）在1045年左右发明的活字印刷术",
                        "原文直书沈括《梦溪笔谈》记载该术；procedure → publication 合法，documented_in 第 4 例。"),
                    rel("derived_from", "./woodblock-printing.md", "procedure", "前身工艺", 71,
                        "毕昇原为印刷的雕版工，他发现雕版费时费力，仅能使用一次，新书就需要雕新版",
                        "原文以毕昇由雕版工身份与雕版一次性局限发明活字，记 procedure → procedure 技术承袭。")],
         limits="「领先于欧洲古腾堡」为原文比较，未据此推算欧洲年代；王祯木活字另立卡，不与本卡合并。",
         ev=[("period_developed", 69, "毕昇（990—1051年）在1045年左右发明的活字印刷术", "source_claim"),
             ("record", 69, "宋代的科学家和官员沈括（1031—1095年）在其1088年出版的《梦溪笔谈》手稿中记载了毕昇（990—1051年）在1045年左右发明的活字印刷术", "basic_fact"),
             ("process_steps", 71, "毕昇使用胶泥片刻字，然后烧制成陶一字一印，使用时根据需要的文字编排，字模可以重复使用", "source_claim")],
         claims=[("period_developed", "毕昇于 1045 年左右发明活字印刷", "partial", "原文用「左右」，年代为约数"),
                 ("record", "沈括《梦溪笔谈》记载了毕昇的活字印刷术", "supported", "原文逐字支持"),
                 ("process_steps", "胶泥刻字烧成陶字模，按需编排且可重复使用", "supported", "原文逐字支持")]),

    dict(slug="dream-pool-notes", type="publication", sub_type="monograph", title="《梦溪笔谈》",
         name_en="Dream Pool Essays", dim=D1, topic=T2, section="印刷和书法",
         desc_zh="沈括（1031—1095年）1088 年出版的手稿，记载毕昇 1045 年左右的活字印刷术，是本章技术史的关键文献端点。",
         desc_en="Shen Kuo's 1088 manuscript recording Bi Sheng's movable type, a key documentary endpoint for this chapter.",
         fields=[("title_original", "《梦溪笔谈》"), ("author", "沈括（1031—1095年），宋代科学家和官员"),
                 ("publication_year", "1088年"), ("medium", "手稿"),
                 ("content", "记载毕昇1045年左右发明的活字印刷术")],
         related=[("毕昇", "../persons/bi-sheng.md"), ("活字印刷术", "../procedures/movable-type.md")],
         limits="原文只引其记载活字印刷一事，未述全书内容；作为关系端点建立，不据此推断其他条目。",
         ev=[("author", 69, "宋代的科学家和官员沈括（1031—1095年）在其1088年出版的《梦溪笔谈》手稿中记载了毕昇（990—1051年）在1045年左右发明的活字印刷术", "basic_fact"),
             ("content", 69, "记载了毕昇（990—1051年）在1045年左右发明的活字印刷术", "basic_fact")],
         claims=[("author", "《梦溪笔谈》作者为沈括，1088 年出版", "supported", "原文逐字支持"),
                 ("content", "该书记载毕昇发明活字印刷术", "supported", "原文逐字支持")]),

    dict(slug="wang-zhen-type-case", type="work", sub_type="product", title="王祯转轮排字盘与木活字",
         name_en="Wang Zhen's revolving type case", dim=D3, topic=T2, section="印刷和书法",
         desc_zh="王祯约 1298 年以木刻字替代胶泥字，并制旋转字盘按韵与常用字编目、以数字选字；锡字试验因吸墨差而终止。",
         desc_en="Wang Zhen's c. 1298 wooden type and revolving case, indexed by rhyme and frequency; a tin-type trial failed for poor ink adhesion.",
         fields=[("title_original", "旋转排版板 / 木活字"), ("designer", "王祯（1290—1333年），元代官员"),
                 ("year", "1298年左右"), ("medium", "木；锡（试验失败）"),
                 ("function", "更有效地储存和选取字符"),
                 ("design_analysis", "按官方韵书音调建整合汉字系统：押韵类型表与最常用字符表，每字配数字，点到数字即选中字符块；稀用字由刻工当场制作"),
                 ("limitation", "锡字块吸墨性差，实验终止")],
         related=[("活字印刷术", "./movable-type.md")],
         relations=[rel("produced_via", "../procedures/movable-type.md", "procedure", "所用工艺", 73,
                        "在1298年左右开发了一个替代毕昇使用胶泥制字的方法，他把文字刻在木块上",
                        "原文直书「替代毕昇使用胶泥制字的方法」；work → procedure 记其沿用活字法并改以木字，不记形制承袭。")],
         limits="原文称「最重要的贡献也许是」，为作者判断；旋转台具体尺寸、字符数量未载。",
         ev=[("designer", 73, "元代的一位官员王祯（1290—1333年）在1298年左右开发了一个替代毕昇使用胶泥制字的方法，他把文字刻在木块上", "basic_fact"),
             ("design_analysis", 73, "他对中国印刷术最重要的贡献也许是旋转台上的字盘，这可以更有效地储存字符", "source_claim"),
             ("design_analysis", 73, "每个文字都配有一个数字，当合适的数字被点到时，字符块即被选中", "source_claim"),
             ("limitation", 73, "王祯也尝试过用锡制成字符，但锡字块吸墨性差，实验就因此终止了", "source_claim")],
         claims=[("designer", "王祯约 1298 年开发木活字替代胶泥字", "supported", "原文逐字支持"),
                 ("design_analysis", "旋转字盘以韵表与常用字表配数字选字", "supported", "原文逐字支持"),
                 ("limitation", "锡字吸墨性差，试验终止", "supported", "原文逐字支持")]),

    # ---------- T3 中国：宋代技术创新 ----------
    dict(slug="song-paper-money", type="work", sub_type="product", title="宋代纸币",
         name_en="Song-dynasty paper money", dim=D3, topic=T3, section="早期系列生产和发明",
         desc_zh="宋朝廷为促进国内贸易、弥补铸币铜缺口推出的世界上最早纸币；先在特定区域有限使用，后以金银储备支撑通行全国。",
         desc_en="The world's earliest paper money introduced by the Song court to meet a copper coin shortage, later nationwide on bullion reserves.",
         fields=[("title_original", "纸币"), ("designer", "未载（宋朝廷）"),
                 ("year", "宋朝（960—1279年）"), ("medium", "纸"),
                 ("function", "促进国内贸易、弥补铸币出现的铜缺口"),
                 ("design_analysis", "最初在特定区域有限使用，在金银储备支撑下开始在全国范围内使用")],
         related=[],
         limits="原文未给票面、面额与发行年份；「世界上最早」为原文判断，未跨来源核实。",
         ev=[("year", 43, "宋朝廷推出了世界上最早的纸币", "source_claim"),
             ("function", 43, "为了促进国内贸易和弥补铸币出现的铜缺口", "source_claim"),
             ("design_analysis", 43, "这最初在特定的区域有限使用，但在金银储备的支撑下，纸币开始在全国范围内使用", "source_claim")],
         claims=[("year", "宋朝廷推出世界上最早的纸币", "supported", "原文逐字支持（作者判断）"),
                 ("design_analysis", "纸币由区域限用扩展到全国通行，以金银储备支撑", "supported", "原文逐字支持")]),

    dict(slug="wujing-zongyao", type="publication", sub_type="monograph", title="《武经总要》",
         name_en="Wujing Zongyao", dim=D3, topic=T3, section="早期系列生产和发明",
         desc_zh="1044 年出版的中国军事技术合集，最早记录火药配方；插图丰富，涵盖海军战舰、火攻船、喷火器与发射机，兼为雕版印刷代表作。",
         desc_en="A 1044 compilation of military technology recording the earliest gunpowder formula, with illustrations of ships and weapons.",
         fields=[("title_original", "《武经总要》"), ("author", "未载（官修军事技术合集）"),
                 ("publication_year", "1044年"), ("medium", "雕版印刷；插图丰富"),
                 ("content", "涵盖海军战舰、火攻船、喷火器、发射机等许多类型的武器；最早记录火药配方"),
                 ("significance", "令人印象深刻的雕版印刷代表作；火药配方记载早于1250年罗吉尔·培根所提成分")],
         related=[("火药武器", "./gunpowder-weapons.md"), ("中国雕版印刷", "../procedures/woodblock-printing.md")],
         limits="原文未列编纂者；与培根年代的比较为原文排序，未据此推断传播路径。",
         ev=[("publication_year", 55, "火药的配方最早被记录于1044年出版的《武经总要》（最重要军事技术的集合）中", "basic_fact"),
             ("content", 55, "这本插图丰富的中文专著涵盖了从海军战舰、火攻船到喷火器、发射机等许多类型的武器", "basic_fact"),
             ("significance", 55, "同时也是令人印象深刻的雕版印刷代表作", "source_claim")],
         claims=[("publication_year", "《武经总要》出版于 1044 年，最早记录火药配方", "supported", "原文逐字支持"),
                 ("content", "该书涵盖多类武器与火药配方", "supported", "原文逐字支持")]),

    dict(slug="gunpowder-weapons", type="work", sub_type="product", title="宋代火药武器",
         name_en="Song gunpowder weapons", dim=D3, topic=T3, section="早期系列生产和发明",
         desc_zh="宋代大型火器制造厂生产的火长矛、火箭、火焰喷射器、火攻船，以及炸弹、信号弹、早期手榴弹与青铜大炮。",
         desc_en="Gunpowder weapons made in Song state workshops: lances, rockets, flamethrowers, fire ships, bombs and bronze cannon.",
         fields=[("title_original", "火器"), ("designer", "未载（宋代火器制造厂）"),
                 ("year", "五代十国已有活塞泵喷火器；宋代设大型制造厂"),
                 ("medium", "火药、铸铁外壳、陶瓷或金属容器、青铜"),
                 ("function", "战争：投掷、爆炸、喷射与发射"),
                 ("variants", "火长矛、火箭、火焰喷射器、火攻船；装满炸药和铸铁外壳的炸弹、信号弹、早期手榴弹、发射小型炮弹的青铜大炮")],
         related=[("《武经总要》", "../publications/wujing-zongyao.md")],
         relations=[rel("documented_in", "../publications/wujing-zongyao.md", "publication", "记载于", 55,
                        "火药的配方最早被记录于1044年出版的《武经总要》（最重要军事技术的集合）中",
                        "原文直书火药配方最早记录于该书；work → publication 合法，documented_in 第 5 例。")],
         limits="原文未给各武器的形制尺寸与实战效果；配方「最早记录」限于本章叙述范围。",
         ev=[("year", 57, "在宋朝之前的五代十国时期，活塞泵喷火器就已在战斗中使用", "basic_fact"),
             ("variants", 57, "在宋代，有生产使用火药的“火器”大型制造厂，其中包括火长矛、火箭、火焰喷射器和火攻船", "basic_fact"),
             ("variants", 57, "其他火药驱动的装备包括装满炸药和铸铁外壳的炸弹、在空中爆炸的信号弹、扔向敌人的装满火药的陶瓷或金属容器的早期手榴弹和发射小型炮弹的青铜大炮", "basic_fact")],
         claims=[("variants", "宋代火器厂生产火长矛、火箭、火焰喷射器与火攻船等", "supported", "原文逐字支持"),
                 ("year", "五代十国已有活塞泵喷火器投入战斗", "supported", "原文逐字支持")]),

    dict(slug="paddle-wheel-warship", type="work", sub_type="product", title="宋代明轮战船",
         name_en="Song paddle-wheel warship", dim=D3, topic=T3, section="早期系列生产和发明",
         desc_zh="1161 年宋金战役中使用的明轮驱动快船，装有发射火药炸弹的弹射器；李约瑟称 1162—1183 年间造多型明轮船，一舷十一桨轮。",
         desc_en="Paddle-wheel warships used in 1161, fitted with catapults for gunpowder bombs; Needham reports multi-sized types with eleven wheels per side.",
         fields=[("title_original", "明轮快船 / 明轮船只"), ("designer", "未载（宋朝海军）"),
                 ("year", "1161年投入对金战役；1162至1183年间大量建造"),
                 ("medium", "未载"), ("function", "海军作战，发射火药炸弹"),
                 ("design_analysis", "由明轮驱动；装备用来发射火药炸弹的弹射器；一些船只仅一边就有十一个桨轮")],
         related=[("火药武器", "./gunpowder-weapons.md")],
         limits="桨轮数与建造规模为李约瑟的引述判断（原文用「认为」），非本库独立核实；船体尺寸未载。",
         ev=[("design_analysis", 59, "1161年，在北方对金的战役中，宋朝海军建造了由明轮驱动的快船", "basic_fact"),
             ("design_analysis", 59, "乔瑟芬·李约瑟（Joseph Needham）认为，在1162至1183年之间，海军建造了大量不同大小的明轮船只，一些船只仅一边就有十一个桨轮", "source_claim"),
             ("function", 59, "这些船只都装备了用来发射火药炸弹的弹射器", "basic_fact")],
         claims=[("design_analysis", "明轮快船 1161 年用于宋金战役，由明轮驱动", "supported", "原文逐字支持"),
                 ("design_analysis", "1162—1183 年间多型明轮船，一舷可达十一桨轮", "partial", "原文为李约瑟引述判断，未独立核实")]),

    # ---------- T4 日本：工艺与书写 ----------
    dict(slug="japanese-sword", type="work", sub_type="product", title="日本刀",
         name_en="Japanese sword", dim=D1, topic=T4, section="· 日本",
         desc_zh="双手握持、以削切而非刺击的弯曲刀锋；与唐朝、西伯利亚和阿伊努人的贸易技术相关，随骑兵成为主要战斗单位而普及。",
         desc_en="A two-handed curved cutting sword whose technique was shaped by trade with Tang China, Siberia and the Ainu.",
         fields=[("title_original", "日本刀 / Ko-Kitsune（小狐狸）刀"), ("designer", "未载（铸剑工匠群体）"),
                 ("year", "平安时代至镰仓幕府时期；图注所见雕版印刷作于1887年"),
                 ("medium", "钢"), ("function", "对抗骑兵的削切武器"),
                 ("design_analysis", "用双手握住用来削切而非刺击；刀锋微微弯曲，成为更有效的对抗骑兵武器"),
                 ("technology_source", "铸剑工匠通过与唐朝、西伯利亚和阿伊努人贸易获得技术")],
         related=[],
         limits="图 5.06 为 1887 年尾形月耕的雕版印刷，非刀本体年代证据；具体锻造工序、尺寸原文未载。",
         ev=[("design_analysis", 85, "这是一种用双手握住用来削切的刀而不是用来刺的剑", "basic_fact"),
             ("design_analysis", 85, "它的刀锋微微弯曲，使其成为一种更有效的对抗骑兵的武器，它的受欢迎程度随着骑兵发展成为主要的战斗单位而得到增强", "source_claim"),
             ("technology_source", 85, "铸剑工匠还通过与唐朝、西伯利亚和占据日本北部领土的阿伊努（Ainu）人之间进行贸易来获得他们的技术", "source_claim")],
         claims=[("design_analysis", "日本刀为双手削切的弯刀，适应对抗骑兵", "supported", "原文逐字支持"),
                 ("technology_source", "铸剑技术受唐、西伯利亚与阿伊努贸易影响", "supported", "原文逐字支持")]),

    dict(slug="kana-syllabaries", type="term", sub_type="classification", title="平假名与片假名",
         name_en="Hiragana and Katakana", dim=D1, topic=T4, section="写作和书法",
         desc_zh="9 世纪在简化汉字基础上创建的两套音节表；平假名源自中国草书，最初在女性间流行，后与汉字混合成为书面日语标准。",
         desc_en="Two syllabaries created in the 9th century from simplified Chinese characters; hiragana arose from cursive script and spread among women.",
         fields=[("term_original", "平假名 / 片假名（假名）"),
                 ("definition", "在简化汉字基础上创建的两套代表语音的音节表"),
                 ("period", "9世纪"),
                 ("origin", "平假名文字来源于中国书法的草书；此前用楷书写日语被称「男手」，女性用草书称「sosho」，故平假名又称「onnade」女性书写"),
                 ("usage", "最终由数千个中文汉字加假名组合的混合书写方式成为书面日语标准")],
         related=[("汉字", "../terms/chinese-script.md"),
                  ("《源氏物语》与《枕草子》", "../publications/tale-of-genji.md")],
         relations=[rel("derived_from", "../terms/chinese-script.md", "term", "字形来源", 93,
                        "在9世纪，在简化汉字的基础上，他们又创建了两个音节表——平假名和片假名",
                        "原文直书「在简化汉字的基础上」创建假名；term → term 记字形承袭。")],
         limits="「汉字」「男手」「onnade」均为原文用语；具体字形演变原文本篇未逐字展示。",
         ev=[("definition", 93, "在9世纪，在简化汉字的基础上，他们又创建了两个音节表——平假名和片假名，用此来代表语音。这两者都是假名", "basic_fact"),
             ("origin", 95, "平假名文字来源于中国书法的草书", "source_claim"),
             ("usage", 95, "最终，一种由数千个中文汉字加假名组合而成的混合书写方式成为书面日语的标准", "source_claim")],
         claims=[("definition", "平假名与片假名是 9 世纪基于简化汉字创建的音节表", "supported", "原文逐字支持"),
                 ("origin", "平假名源自中国书法草书，最初在女性中流行", "supported", "原文逐字支持"),
                 ("usage", "汉字加假名的混合书写成为书面日语标准", "supported", "原文逐字支持")]),

    dict(slug="tale-of-genji", type="publication", sub_type="monograph", title="《源氏物语》与《枕草子》",
         name_en="The Tale of Genji and The Pillow Book", dim=D1, topic=T4, section="写作和书法",
         desc_zh="平安时代藤原紫式部与清少纳言的宫廷文学代表作；原为手绘插图画卷，流通副本靠手工，17 世纪才用雕版批量印刷。",
         desc_en="Heian court literature by Murasaki Shikibu and Sei Shonagon: painted scrolls copied by hand until woodblock printing in the 17th century.",
         fields=[("title_original", "《源氏物语》（The Tale of Genji）/《枕草子》（The Pillow Book）"),
                 ("author", "藤原紫式部 / 清少纳言（Sei Shonagon）"),
                 ("publication_year", "平安时代；17世纪始有雕版批量印刷"),
                 ("medium", "手绘插图画卷；手工副本"),
                 ("content", "长篇小说与宫廷生活回忆录"),
                 ("significance", "女性在平安时代创作的不朽文学代表")],
         related=[("平假名与片假名", "./kana-syllabaries.md")],
         limits="两书合卡：原文并列叙述、未分别给成书年；「17世纪」为雕版印刷起始时间而非成书时间。",
         ev=[("author", 97, "藤原紫式部的长篇小说《源氏物语》（The Tale of Genji），以及清少纳言（Sei Shonagon）的宫廷生活回忆录《枕草子》（The Pillow Book）都是突出的代表", "basic_fact"),
             ("medium", 97, "最初两本书都是手绘插图的画卷", "basic_fact"),
             ("publication_year", 97, "它们第一次作为流通的副本也由手工完成，直到17世纪的时候才用雕版批量印刷", "source_claim")],
         claims=[("author", "两书作者分别为藤原紫式部与清少纳言", "supported", "原文逐字支持"),
                 ("publication_year", "17 世纪才用雕版批量印刷", "supported", "原文逐字支持")]),

    # ---------- T5 印度：工艺与文字 ----------
    dict(slug="damascus-steel", type="term", sub_type="material", title="大马士革钢（印度）",
         name_en="Damascus steel (India)", dim=D2, topic=T5, section="·印度",
         desc_zh="印度早在公元 200 年即掌握的优质钢技术产品，与欧洲、中国、阿拉伯世界广泛贸易；印度作坊以匕首与钢刃剑闻名。",
         desc_en="High-quality steel produced in India by 200 CE and traded across Europe, China and the Arab world.",
         fields=[("term_original", "大马士革钢（Damascus steel）"),
                 ("definition", "印度发展出的优质钢，被欧洲、中国和阿拉伯世界广泛交易"),
                 ("period", "早在公元200年"),
                 ("production", "印度工匠成为生产匕首和不同种类钢刃剑的专家"),
                 ("trade", "印度大马士革作坊生产的剑远销国外")],
         related=[],
         limits="原文未记冶炼配方、纹路特征与作坊遗址；名称「大马士革」按原文照录，不据此推定产地。",
         ev=[("definition", 113, "早在公元200年，这个国家已经发展出了生产优质钢的技术，并与古老的欧洲、中国和阿拉伯世界广泛进行贸易，这种钢被称作大马士革钢（Damascus steel）", "basic_fact"),
             ("trade", 113, "印度工匠成为生产匕首和不同种类钢刃剑的专家，印度大马士革作坊生产的剑远销国外", "source_claim")],
         claims=[("definition", "印度公元 200 年前已能生产优质钢并外销", "supported", "原文逐字支持"),
                 ("trade", "印度大马士革作坊的钢刃剑远销国外", "supported", "原文逐字支持")]),

    dict(slug="spinning-wheel-india", type="work", sub_type="product", title="印度纺车",
         name_en="Indian spinning wheel", dim=D2, topic=T5, section="·印度",
         desc_zh="约 13 世纪引入印度的纺车，大幅加快纱线生产速度，刺激广泛分布的纺织生产。",
         desc_en="A spinning wheel introduced around the 13th century that greatly accelerated yarn production in India.",
         fields=[("title_original", "纺车"), ("designer", "未载"),
                 ("year", "约13世纪引入"), ("medium", "未载"),
                 ("function", "纺纱；加快纱线生产速度"),
                 ("significance", "纺织生产分布广泛，纺车引入刺激了生产")],
         related=[],
         limits="原文未给形制、传动方式与产地；「约13世纪」为约数。",
         ev=[("significance", 109, "纺织生产分布广泛，约13世纪时，纺车的引入刺激了生产，大大加快了纱线的生产速度", "source_claim")],
         claims=[("significance", "13 世纪纺车引入显著加快纱线生产", "partial", "原文用「约」，年代为约数")]),

    dict(slug="vishwakarma", type="term", sub_type="concept", title="维什瓦卡玛（工匠群体）",
         name_en="Vishwakarma", dim=D2, topic=T5, section="·印度",
         desc_zh="朱罗王朝工匠的自称，涵盖金匠、铜匠、铁匠、木匠、石匠五类；12 世纪见于铭文，源于寺庙建设中的密切合作，订单主要来自寺庙与地方政府。",
         desc_en="The self-designation of Chola craftsmen across five trades, appearing in 12th-century inscriptions from temple-building cooperation.",
         fields=[("term_original", "维什瓦卡玛（Vishwakarma）"),
                 ("definition", "工匠自称，受印度教神统摄，形成五个工艺群体"),
                 ("composition", "金匠、铜匠、铁匠、木匠和石匠"),
                 ("period", "12世纪开始出现在铭文上"),
                 ("origin", "起源于建设寺庙过程中的密切合作关系"),
                 ("economy", "寺庙是工艺活动主要中心；工匠从寺庙和当地政府获得大部分订单，形成专制集权式经济")],
         related=[],
         limits="「专制集权式经济」为拉马斯瓦米的引述判断；原文另记城镇商业化使工匠凝聚力下降，照录不调和。",
         ev=[("definition", 115, "建筑师和工匠们自称维什瓦卡玛（Vishwakarma），受印度教的神统摄，并且形成了五个工艺群体——金匠、铜匠、铁匠、木匠和石匠", "basic_fact"),
             ("period", 115, "维什瓦卡玛是一个在12世纪开始出现在铭文上的术语，起源于建设寺庙过程中的密切合作关系", "source_claim"),
             ("economy", 115, "有进一步的证据证明，这里是被经济实力雄厚的神职人员而不是商人和业主支撑着的专制集权式经济", "source_claim")],
         claims=[("definition", "维什瓦卡玛涵盖金、铜、铁、木、石五类工匠", "supported", "原文逐字支持"),
                 ("period", "该词 12 世纪见于铭文，源于寺庙建设合作", "supported", "原文逐字支持"),
                 ("economy", "寺庙与地方政府提供大部分订单", "supported", "原文逐字支持（引述判断）")]),

    dict(slug="brahmi-script", type="term", sub_type="classification", title="婆罗米文",
         name_en="Brahmi script", dim=D1, topic=T5, section="·印度",
         desc_zh="印度第一个文字系统，源自阿拉姆语，可追溯至公元前 7 或 8 世纪；阿育王用以发布刻于石柱的法令。",
         desc_en="India's first writing system, derived from Aramaic and dated to the 7th or 8th century BCE; used by Ashoka for edicts.",
         fields=[("term_original", "婆罗米文（Brahmi）"),
                 ("definition", "印度的第一个文字系统"),
                 ("origin", "由阿拉姆语（Aramaic）派生出来；闪米特商人传授给印度商人"),
                 ("period", "公元前7世纪或8世纪"),
                 ("usage", "阿育王使用这种文字发布法令，刻在遍布印度北部的大柱子上")],
         related=[("阿拉姆语字母表", "../terms/aramaic-alphabet.md"),
                  ("佉卢文", "./kharosthi.md")],
         relations=[rel("derived_from", "../terms/aramaic-alphabet.md", "term", "书写来源", 119,
                        "印度的第一个文字系统婆罗米文（Brahmi）是阿拉姆语（Aramaic）派生出来的语言",
                        "原文直书婆罗米文由阿拉姆语派生；与第 4 章阿拉伯书法源自阿拉姆语字母表构成同源分流的两个分支。")],
         limits="原文用「公元前7世纪或8世纪」，为区间；「派生出来的语言」为原文表述，此处按书写体系承袭记录。",
         ev=[("definition", 119, "印度的第一个文字系统婆罗米文（Brahmi）是阿拉姆语（Aramaic）派生出来的语言", "source_claim"),
             ("period", 119, "它可以追溯到公元前7世纪或8世纪，来自闪米特文化的商人将其传授给了印度商人", "basic_fact"),
             ("usage", 119, "他使用这种文字发布一系列的法令。这些文字都被雕刻在遍布印度北部的许多大柱子上", "basic_fact")],
         claims=[("definition", "婆罗米文源自阿拉姆语，是印度第一个文字系统", "supported", "原文逐字支持"),
                 ("period", "可追溯至公元前 7 或 8 世纪", "partial", "原文用「或」，年代为区间")]),

    dict(slug="kharosthi", type="term", sub_type="classification", title="佉卢文",
         name_en="Kharosthi", dim=D1, topic=T5, section="·印度",
         desc_zh="另一早期印度文字系统，最初铭文可追溯至约公元前 250 年；最可能源自波斯人占领期间的阿拉姆语字母表，后随婆罗米文普及而衰落。",
         desc_en="An early Indian script attested from c. 250 BCE, probably from Aramaic during Persian rule, later displaced by Brahmi.",
         fields=[("term_original", "佉卢文（Kharosthi）"),
                 ("definition", "印度另一个早期文字系统"),
                 ("period", "最初的铭文可追溯到公元前250年左右"),
                 ("origin", "起源于印度之外，最有可能源自公元前5世纪波斯人占领印度期间的阿拉姆语字母表"),
                 ("decline", "也受到婆罗米文的一些影响，但随着婆罗米文的广泛使用而逐渐衰落")],
         related=[("婆罗米文", "./brahmi-script.md"),
                  ("阿拉姆语字母表", "../terms/aramaic-alphabet.md")],
         limits="「最有可能」为原文推测语气；未据此断言与婆罗米文之间的方向性承袭。",
         ev=[("period", 119, "佉卢文（Kharosthi），其最初的铭文可以追溯到公元前250年左右", "basic_fact"),
             ("origin", 119, "它起源于印度之外，最有可能源自于公元前5世纪波斯人占领印度期间的阿拉姆语字母表", "source_claim"),
             ("decline", 119, "它也受到过婆罗米文的一些影响，但随着婆罗米文的广泛使用而逐渐衰落下去", "source_claim")],
         claims=[("period", "佉卢文最早铭文约公元前 250 年", "partial", "原文用「左右」，年代为约数"),
                 ("origin", "最可能源自波斯占领期间的阿拉姆语字母表", "partial", "原文用「最有可能」，为推测")]),

    # ---------- T6 非洲：冶金与文字 ----------
    dict(slug="nok-culture", type="term", sub_type="classification", title="诺克文化",
         name_en="Nok culture", dim=D2, topic=T6, section="·非洲",
         desc_zh="非洲西部最早铁制工艺品的证据（公元前 1000—公元 500 年）；诺克雕塑家兼陶瓦专家，被认为是撒哈拉以南首批陶俑生产者。",
         desc_en="The earliest ironwork evidence in West Africa (1000 BCE–500 CE); Nok sculptors were also terracotta specialists.",
         fields=[("term_original", "诺克文化（Nok）"),
                 ("definition", "非洲西部早期文化，最早铁制工艺品的证明来自该文化"),
                 ("period", "公元前1000—公元500年"),
                 ("technique", "雕塑家也是使用陶瓦方面的专家，被认为是撒哈拉以南地区的第一批陶俑生产者")],
         related=[("伊博乌科渥青铜器", "./igbo-ukwu-bronzes.md")],
         limits="「被认为是」为原文 attribution，未跨来源核实；具体遗址与器物尺寸原文未载。",
         ev=[("period", 127, "最早铁制工艺品的证明来自于非洲西部的诺克文化（公元前1000—公元500年）", "basic_fact"),
             ("technique", 127, "诺克的雕塑家也是使用陶瓦方面的专家，而且他们被认为是撒哈拉以南地区的第一批陶俑生产者", "source_claim")],
         claims=[("period", "诺克文化年代为公元前 1000—公元 500 年", "supported", "原文逐字支持"),
                 ("technique", "诺克陶俑被视为撒哈拉以南首批", "partial", "原文用「被认为是」，为归属判断")]),

    dict(slug="igbo-ukwu-bronzes", type="work", sub_type="bronze_vessel", title="伊博乌科渥青铜器",
         name_en="Igbo-Ukwu bronzes", dim=D2, topic=T6, section="·非洲",
         desc_zh="尼日利亚东南部考古发现的 9 世纪青铜铸造繁荣期器物：黄铜、青铜与铁制，含盆、碗、刀、剑及统治者随葬品；图注记脱蜡铸造。",
         desc_en="9th-century brass, bronze and iron objects from Igbo-Ukwu in southeastern Nigeria, including vessels, weapons and grave goods.",
         fields=[("title_original", "伊博乌科渥青铜器"), ("designer", "未载（伊博乌科渥铁匠）"),
                 ("year", "9世纪青铜铸造兴盛繁荣"), ("medium", "黄铜、青铜、铁"),
                 ("function", "日用金属物品与统治者坟墓随葬品"),
                 ("design_analysis", "铁匠率先在西非使用铜及其合金；器物包括盆、碗、刀、剑"),
                 ("technique_note", "图 5.08 图注记「脱蜡铸造的青铜器皿」")],
         related=[("诺克文化", "./nok-culture.md")],
         limits="「率先」为原文判断；脱蜡铸造仅见图注，未据图注单独建卡或反推其他器物工艺。",
         ev=[("year", 129, "在尼日利亚东南部的一个小镇伊博乌科渥（Igbo-Ukwu）和其他附近的遗址考古发掘中，人们发现青铜铸造在9世纪逐渐兴盛繁荣起来", "basic_fact"),
             ("design_analysis", 129, "伊博乌科渥的铁匠率先在西非使用了铜及其合金", "source_claim"),
             ("function", 129, "他们生产的日用金属物品包括盆、碗、刀、剑以及统治者坟墓中的随葬品", "basic_fact")],
         claims=[("year", "伊博乌科渥青铜铸造于 9 世纪兴盛", "supported", "原文逐字支持"),
                 ("design_analysis", "当地铁匠率先在西非使用铜及其合金", "partial", "原文用「率先」，为原文判断")]),

    dict(slug="tifinagh", type="term", sub_type="classification", title="提非纳文",
         name_en="Tifinagh", dim=D1, topic=T6, section="·非洲",
         desc_zh="源自柏柏尔语本土准文字的字母系统，公元前 3 世纪已有，今仍以改良形式在图瓦雷克地区使用。",
         desc_en="A script descended from the Berber proto-writing tradition, attested from the 3rd century BCE and still used by the Tuareg.",
         fields=[("term_original", "提非纳文（Tifinagh）"),
                 ("definition", "源自本土准文字柏柏尔语的字母系统"),
                 ("period", "公元前3世纪被发现"),
                 ("usage", "现在以一种改良后的形式在北非的图瓦雷克（Taureg）被继续使用"),
                 ("origin_note", "柏柏尔语被认为是其起源，具体年代尚不能确定")],
         related=[],
         limits="「被认为」与「具体年代尚不能确定」照原文保留；麦罗埃文与吉兹语仅列名，未另建卡。",
         ev=[("origin_note", 133, "柏柏尔语被认为是提非纳文（Tifinagh）的起源", "source_claim"),
             ("period", 133, "提非纳文被发现于公元前3世纪", "basic_fact"),
             ("usage", 133, "现在以一种改良后的形式在北非的图瓦雷克（Taureg）被继续使用", "source_claim")],
         claims=[("origin_note", "提非纳文源自柏柏尔语，起源年代不确定", "partial", "原文用「被认为」且明言年代未定"),
                 ("period", "公元前 3 世纪已有提非纳文", "supported", "原文逐字支持")]),

    # ---------- T7 拉丁美洲：陶瓷与文字 ----------
    dict(slug="zapotec-urn", type="work", sub_type="ceramic", title="萨巴特克瓮棺",
         name_en="Zapotec funerary urn", dim=D2, topic=T7, section="·拉丁美洲",
         desc_zh="瓦哈卡山谷萨巴特克文化的动物与拟人形瓮棺；有学者认为高级官员与精英墓中的人形瓮棺描绘祖先而非神。",
         desc_en="Zoomorphic and anthropomorphic funerary urns of the Zapotec of Oaxaca, possibly depicting ancestors rather than gods.",
         fields=[("title_original", "瓮棺"), ("designer", "未载（萨巴特克陶工）"),
                 ("year", "阿尔班山公元前500—前200年为最早繁荣期；图注所见约2世纪"),
                 ("medium", "陶"), ("function", "瓮棺；祖先崇拜相关"),
                 ("design_analysis", "以动物和拟人化形状制成；人形瓮棺或有祖先与神祇两种解读")],
         related=[("特奥蒂瓦坎陶模", "./teotihuacan-molds.md")],
         limits="「一些学者认为」为原文引述；文字系统年代未定且未被破译，不据图注推定年代。",
         ev=[("year", 153, "公元前500到公元前200年之间是最早的繁荣时期", "basic_fact"),
             ("design_analysis", 153, "陶工以制造有动物和拟人化形状的瓮棺而闻名", "basic_fact"),
             ("design_analysis", 153, "一些学者认为，当时高级官员和精英们坟墓中的人形瓮棺描绘的是祖先而不是神", "source_claim")],
         claims=[("design_analysis", "萨巴特克瓮棺为动物与拟人形，或与祖先崇拜有关", "partial", "祖先解读为原文引述的学者观点")]),

    dict(slug="teotihuacan-molds", type="work", sub_type="ceramic", title="特奥蒂瓦坎陶模",
         name_en="Teotihuacan pottery moulds", dim=D2, topic=T7, section="·拉丁美洲",
         desc_zh="特奥蒂瓦坎城 150 余个陶器作坊中出土的大量陶土模具，单个作坊发现 15,000 多个制碗模具；用于批量生产带盖和腿的碗并施彩绘。",
         desc_en="Over 150 workshops and 15,000+ bowl moulds found at Teotihuacan, used for batch production of decorated vessels.",
         fields=[("title_original", "陶土模具"), ("designer", "未载（特奥蒂瓦坎陶工）"),
                 ("year", "公元600年左右发展至顶峰"),
                 ("medium", "陶土"), ("function", "制造碗、盘、圆柱形花瓶与小雕像"),
                 ("production_method", "使用陶土模具基本形状批量制作，再施复杂鸟兽图案与红棕、绿色彩绘"),
                 ("scale", "陶器生产作坊超过150个；一个作坊发现15,000多个制碗模具"),
                 ("trade", "特奥蒂瓦坎陶瓷曾在中美洲广泛用于交易，换取绿咬鹃羽毛等奢侈品")],
         related=[("萨巴特克瓮棺", "./zapotec-urn.md"), ("莫希马镫壶", "./moche-vessel.md")],
         limits="20 万居民为原文「可能有多达」，未据此推算人均产量；作坊专业化用途为考古推断。",
         ev=[("scale", 155, "陶器生产作坊超过150个并遍布城市，生产出了这些用品", "basic_fact"),
             ("scale", 155, "在一个作坊中，考古学家发现了15,000多个用来制造碗的基本形状的陶土模具，这些碗带有盖子和腿", "basic_fact"),
             ("production_method", 155, "容器都经过精心装饰，附以复杂的鸟类和动物图案", "source_claim"),
             ("trade", 159, "特奥蒂瓦坎陶瓷曾在中美洲被广泛用于交易，用以换取绿咬鹃（quetzal）的羽毛等奢侈品", "source_claim")],
         claims=[("scale", "150 余作坊、单作坊 15,000 余碗模", "supported", "原文逐字支持"),
                 ("production_method", "模具成形后施鸟兽彩绘", "supported", "原文逐字支持"),
                 ("trade", "陶瓷用于换取绿咬鹃羽毛等奢侈品", "supported", "原文逐字支持")]),

    dict(slug="moche-vessel", type="work", sub_type="ceramic", title="莫希马镫壶",
         name_en="Moche stirrup-spout vessel", dim=D2, topic=T7, section="·拉丁美洲",
         desc_zh="公元 200—700 年秘鲁北海岸莫希文化的模具批量陶器：马镫壶嘴改良为圆弧与直线管结合，附着于模仿人、动物与建筑的容器，并作人首形器。",
         desc_en="Moche mould-made stirrup-spout vessels with a curved-and-straight spout attached to human, animal and architectural forms.",
         fields=[("title_original", "马镫壶 / 肖像容器"), ("designer", "未载（莫希陶工）"),
                 ("year", "约公元200—700年"), ("medium", "陶"),
                 ("function", "容器；肖像容器"),
                 ("design_analysis", "改善马镫壶嘴为圆弧和直线管结合形态，附着于模仿人类、动物、建筑形状的容器；另创人类头部形状器皿"),
                 ("production_method", "同样使用陶瓷模具进行批量生产")],
         related=[("特奥蒂瓦坎陶模", "./teotihuacan-molds.md")],
         limits="图 5.10 图注给公元前 100—公元 500 年，与正文 200—700 年不同，两说并列不调和。",
         ev=[("production_method", 161, "大约在公元200到700年之间，莫希（Moche）文化主导着秘鲁北海岸，它同样使用陶瓷模具进行批量生产", "basic_fact"),
             ("design_analysis", 161, "莫希陶工改善了马镫壶嘴，使之呈现为一种圆弧和直线管的结合形态，他们将其附着在模仿人类、动物、建筑形状的容器之上", "source_claim"),
             ("design_analysis", 161, "他们还创造了人类头部形状的器皿", "basic_fact")],
         claims=[("design_analysis", "马镫壶嘴为圆弧与直线管结合，容器模仿人、动物与建筑", "supported", "原文逐字支持"),
                 ("year", "正文 200—700 年与图注前 100—公元 500 年不一致", "partial", "两说并列，未调和")]),

    dict(slug="maya-writing", type="term", sub_type="classification", title="玛雅文字",
         name_en="Maya writing", dim=D1, topic=T7, section="·拉丁美洲",
         desc_zh="由代表玛雅语言符号组成的象形文字书写系统；见于彩绘花瓶、插图书籍、石碑与壁画，记录历史事件、超自然与神话场景。",
         desc_en="A hieroglyphic writing system of Maya language signs on painted vases, books, stelae and murals.",
         fields=[("term_original", "玛雅象形文字"),
                 ("definition", "由代表玛雅语言符号组成的象形文字书写系统"),
                 ("period", "玛雅中心公元前600年已形成，公元前250—公元900年为鼎盛"),
                 ("medium", "彩绘花瓶、插图书籍或文本、大量石碑和壁画"),
                 ("function", "记录当时历史事件、超自然与神话故事；记录员与花瓶画家多属统治阶层")],
         related=[("萨巴特克瓮棺", "./zapotec-urn.md")],
         limits="原文未给字符总数与破译程度；「最先进」为原文比较判断，未跨来源核实。",
         ev=[("period", 163, "玛雅中心早在公元前600年就已形成，同时在公元前250年到公元900年之间达到鼎盛时期", "basic_fact"),
             ("definition", 163, "后者是一个由代表玛雅语言符号组成的象形文字书写系统", "basic_fact"),
             ("medium", 163, "在彩绘花瓶、插图书籍或文本、大量的石碑和壁画中最常出现这些字符", "basic_fact"),
             ("function", 163, "多色花瓶上的复杂场景描绘的是当时的历史事件，或者超自然，或神话故事", "source_claim")],
         claims=[("definition", "玛雅文字为由语言符号组成的象形书写系统", "supported", "原文逐字支持"),
                 ("medium", "字符见于花瓶、书籍、石碑与壁画", "supported", "原文逐字支持"),
                 ("function", "场景描绘历史事件与神话", "supported", "原文逐字支持")]),

    # ---------- T8 北美洲：北极生存技术 ----------
    dict(slug="igloo", type="work", sub_type="product", title="冰屋（Igloo）",
         name_en="Igloo", dim=D3, topic=T8, section="·北美洲",
         desc_zh="图勒原始因纽特人以雪块建造的圆形房屋，被当作图勒文化的象征；与整个因纽特文化密切联系。",
         desc_en="A round snow-block house built by the Thule proto-Inuit, treated as a hallmark of Thule culture.",
         fields=[("title_original", "冰屋（igloo）"), ("designer", "未载（图勒原始因纽特人）"),
                 ("year", "公元1000年左右原始因纽特人在阿拉斯加沿海发展，13世纪左右到达格陵兰岛"),
                 ("medium", "雪块"), ("function", "北极苔原居住"),
                 ("design_analysis", "用雪块建造的圆形房子；被当作图勒的象征")],
         related=[("图勒鱼叉", "./thule-harpoon.md"), ("海豹油灯", "./seal-oil-lamp.md")],
         limits="原文未给穹顶结构、尺寸与保温机制；「象征」为原文表述。",
         ev=[("year", 173, "公元1000年左右，原始因纽特人在阿拉斯加沿海发展起来，并在13世纪左右到达格陵兰岛", "basic_fact"),
             ("design_analysis", 173, "他们用雪块建造的圆形房子——冰屋（igloo），尽管与整个因纽特文化都有密切联系，但已被当作图勒的象征", "source_claim")],
         claims=[("design_analysis", "冰屋为雪块砌成的圆形房屋，是图勒文化的象征", "supported", "原文逐字支持"),
                 ("year", "原始因纽特人约 1000 年起于阿拉斯加沿海，13 世纪到达格陵兰", "partial", "原文用「左右」，年代为约数")]),

    dict(slug="thule-harpoon", type="work", sub_type="product", title="图勒鱼叉",
         name_en="Thule harpoon", dim=D3, topic=T8, section="·北美洲",
         desc_zh="图勒人以骨、鹿角、象牙或木雕刻的鱼叉；顶端刀刃很小，大型用于海豹与海洋哺乳动物，小型用于陆地动物与鸟类。",
         desc_en="Carved harpoons with small points: large ones for seals and marine mammals, small ones for land animals and birds.",
         fields=[("title_original", "鱼叉"), ("designer", "未载（图勒人）"),
                 ("year", "公元前500—公元1500年多塞特文化；公元1000年后图勒文化"),
                 ("medium", "骨头、鹿角、象牙或木头"),
                 ("function", "捕捉海豹和其他海洋哺乳动物；狩猎小型陆地动物和鸟类"),
                 ("design_analysis", "顶端刀刃很小；以尺寸区分海洋大型猎物与陆地小型猎物")],
         related=[("冰屋", "./igloo.md"), ("海豹油灯", "./seal-oil-lamp.md")],
         limits="原文未给叉头固定方式与尺寸；多塞特与图勒为前后文化，未据此断言鱼叉形制承袭。",
         ev=[("medium", 173, "早期北极曾有过用骨头、鹿角、象牙或木头雕刻的物品", "basic_fact"),
             ("design_analysis", 173, "图勒人制作的鱼叉顶端刀刃很小", "basic_fact"),
             ("function", 173, "他们使用大型的鱼叉捕捉海豹和其他海洋哺乳动物，而用较小的鱼叉狩猎小型陆地动物和鸟类", "basic_fact")],
         claims=[("design_analysis", "图勒鱼叉顶端刀刃小，按猎物分大小两型", "supported", "原文逐字支持"),
                 ("medium", "早期北极雕刻材料包括骨、鹿角、象牙与木", "supported", "原文逐字支持")]),

    dict(slug="seal-oil-lamp", type="work", sub_type="product", title="海豹油灯（Quilliq）",
         name_en="Seal-oil lamp (quilliq)", dim=D3, topic=T8, section="·北美洲",
         desc_zh="图勒文化继承者因纽特人以皂石雕刻的知名工艺品，称「库立克」（quilliq）；同章另记特种犬拉动的木质雪橇。",
         desc_en="A soapstone-carved seal-oil lamp called quilliq, alongside wooden sledges pulled by Arctic dogs.",
         fields=[("title_original", "库立克（quilliq）"), ("designer", "未载（因纽特人）"),
                 ("year", "图勒文化之后；原文未给具体年代"),
                 ("medium", "皂石"), ("function", "海豹油灯"),
                 ("design_analysis", "以皂石雕刻；与北极特种犬拉动的木质雪橇同属该地技术体系")],
         related=[("冰屋", "./igloo.md"), ("图勒鱼叉", "./thule-harpoon.md")],
         limits="「知名工艺品」为原文评价；灯体结构与燃料供给方式未载。雪橇仅一句，由本卡承载不另立。",
         ev=[("medium", 173, "图勒文化继承者因纽特人用皂石雕刻出了一种知名工艺品——海豹油灯，人们称其为“库立克”（quilliq）", "source_claim"),
             ("design_analysis", 173, "此外，他们还制造了一种由北极地区的特种犬拉动的木质雪橇", "basic_fact")],
         claims=[("medium", "海豹油灯以皂石雕刻，称库立克", "supported", "原文逐字支持"),
                 ("design_analysis", "另制由特种犬拉动的木质雪橇", "supported", "原文逐字支持")]),
]

TOPIC_META = {
    T1: ("中国模块化生产与批量制造", "Chinese Modular Production", D2,
         "秦代官窑与汉代漆器如何以模块、分工和工厂式管理组织批量制造，舢板又把这一思路带到哪里？",
         "casting-and-craftsmen"),
    T2: ("中国印刷与书法", "Chinese Printing and Calligraphy", D1,
         "从造纸、雕版到毕昇活字与王祯转轮字盘，复制技术怎样改变文字的生产，而书法为何未被取代？",
         "writing-and-lettering"),
    T3: ("宋代技术创新", "Song-dynasty Innovation", D3,
         "纸币、火药武器、明轮战船如何把材料与设计转化为市场、军事与海军能力？",
         "engineering-systems"),
    T4: ("日本工艺与书写", "Japanese Craft and Writing", D1,
         "在中国技术输入之后，日本刀、假名与宫廷文学怎样形成本土的工艺与书写体系？",
         "writing-and-lettering"),
    T5: ("印度工艺与文字", "Indian Craft and Scripts", D2,
         "种姓制度约束下，钢、纺车与寺庙工匠群体如何组织生产，文字系统又如何从阿拉姆语分流？",
         "casting-and-craftsmen"),
    T6: ("非洲冶金与文字", "African Metalwork and Scripts", D2,
         "诺克与伊博乌科渥的铁、铜合金技术，以及柏柏尔语系的文字，如何支撑撒哈拉以南的生产与记忆？",
         "stone-and-clay"),
    T7: ("中美洲陶瓷与文字", "Mesoamerican Ceramics and Writing", D2,
         "萨巴特克、特奥蒂瓦坎、莫希与玛雅如何用陶模和象形文字支撑城市规模与仪式生活？",
         "stone-and-clay"),
    T8: ("北极生存技术", "Arctic Survival Technology", D3,
         "多塞特与图勒人群如何用冰屋、鱼叉、油灯与雪橇在北极苔原维持生存？",
         "artefact-form"),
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
  - citation: "设计史教材（书名、作者待补），第 5 章「亚洲、非洲和美洲」"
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

**成员 KU**（第 5 章新入）：
{members}

**边界**：本 Topic 只收第 5 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch05-asia-africa-americas.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
        p.write_text(text.rstrip() + "\n\n**第 5 章增补**：接入 " +
                     "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) +
                     "；新话题按来源分卡，不合并既有章节内容。\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第五章「亚洲、非洲和美洲（公元前 800—公元 1200）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 宋代瓷窑系（龙泉/定/越/建/耀州/钧/磁州/青白） | L0045-L0049 | 仅列名与釉色风格，无单件器物形制分析；由定窑阶梯窑具卡承载生产方式 |",
              "| 曲辕犁、秧马、木制翻水车、铁犁刀 | L0051 | 与农具主题重叠且仅各一句，待独立器物描述 |",
              "| 活塞泵喷火器、火长矛以外武器清单 | L0055-L0057 | 泛军事清单，火药武器卡已承载机制与变体 |",
              "| 藤原佐理、藤原行成、小野道风「三迹」 | L0099 | 师承与风格一句，无作品形制；由假名与宫廷文学卡承载书写语境 |",
              "| 佉卢文以外的笈多文与梵文 | L0121 | 谱系一句，由婆罗米文卡承载阿拉姆语分流线索 |",
              "| 麦罗埃文、吉兹语 | L0133 | 仅列名与年代，无字形材料 |",
              "| 凯鲁万大清真寺、奥卡巴清真寺 | L0137 | 建筑评价一句，无结构与营造分析 |",
              "| 加纳帝国、昆比撒勒城、加涅姆、马里 | L0143-L0147 | 政治实体与城市，原文明确「贸易而非制造」，不属本库 KU 范围 |",
              "| 哈尔滨/多塞特文化工具、木质雪橇 | L0171-L0173 | 仅一句，雪橇由海豹油灯卡承载 |",
              "| 1632 年穆罕默德去世 | L0135 | 与通行纪年不合，照录原文，不据此建卡或推年 |",
              "", "## 三、reject（不建卡）", "",
              "- 引述者（雷德侯、杭间、史密斯、卢卡斯、李约瑟、拉马斯瓦米、小林恩·怀特等）：作为观点来源写入卡内，不单独立卡。",
              "- 图片与版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 王朝与部族名（宋、元、朱罗、倭马亚、法蒂玛、穆拉比特、班图、萨巴特克等）：作为背景写入卡内，不作 KU。",
              ]
    (CAT / "ch05-asia-africa-americas.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第五章", "",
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
          "- 婆罗米文、佉卢文与第 4 章阿拉伯书法同源自阿拉姆语字母表，构成同源分流；两处均按原文承袭语句建 `derived_from`，不合并。",
          "- 毕昇活字印刷与王祯木活字分卡：前者记胶泥字与起源，后者记木字与旋转字盘，以 `derived_from` 记「替代毕昇方法」。",
          "- 《武经总要》记载火药配方、沈括《梦溪笔谈》记载毕昇活字——两条 `documented_in` 使该谓词达到 5 例，达到 §2.4 转正门槛。",
          "- 中国胸带马具与第 4 章马颈圈为不同地区各自的防窒息挽具，原文未给承袭语句，不建跨章关系。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0035 | 中国水车工业用途年代晚于地中海（卢卡斯观点） | 不据此建跨章承袭关系 |",
          "| L0065 | 雕版印刷「据说」约 770 年 | 判读 partial |",
          "| L0069/L0071 | 毕昇活字「1045年左右」 | 判读 partial |",
          "| L0135 | 穆罕默德去世作 1632 年 | 照录原文，不建卡 |",
          "| L0161/L0165 | 莫希文化年代正文 200—700 年、图注前 100—公元 500 年 | 两说并列，不调和 |",
          "| L0173 | 北极各文化年代均用「左右」 | 判读 partial |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把作者评价写成事实。判读中的 partial 保留，不为变绿改判。"]
    (REPORTS / "discovery-ch05.md").write_text("\n".join(d) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    # 引文先全量断言，失败即停，避免写坏半套数据
    for c in CARDS:
        for field, line, quote, _scope in c["ev"]:
            q(line, quote)
            assert field in dict(c["fields"]), "%s 的证据字段 %s 未在卡片声明" % (c["slug"], field)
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
    print("第五章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))
