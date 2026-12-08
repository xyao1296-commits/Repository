# -*- coding: utf-8 -*-
"""语义判读：逐卡逐陈述判断「卡片断言 vs 证据原文」，生成 _review.yml + _claim_reviews.jsonl。

本文件中的 CLAIMS 是 Agent 逐条语义判读的结果，不是脚本自动生成：
- 绝大多数 supported：证据原文直接支持卡片断言。
- partial：卡片断言与原文有出入（规范名改写 / 把推测写成事实），须写明缺哪部分。
"""
import json
import yaml
import pathlib

EVID = pathlib.Path(__file__).resolve().parent.parent / "04-knowledge" / "evidence"

# (ku_id, field, claim, outcome, reason)
CLAIMS = [
    # ===== 第一章 =====
    ("units/terms/design", "definition", "制造生存必需的工具/设备/仪器/图像是一项追溯到人类起源前的基本活动", "supported", "原文逐字支持"),
    ("units/terms/design", "definition", "工具制造与后来引发工业革命的活动被视为设计的载体形式", "supported", "原文支持（作者论断）"),
    ("units/terms/design", "definition", "工具制造是设计的发端", "supported", "原文支持（作者论断）"),
    ("units/terms/design", "distinctions", "18世纪生存被赋予不同意义，开始为大众制造物品", "supported", "原文逐字支持"),
    ("units/terms/prehistory", "definition", "史前史以石/青铜/铁三时代划分", "supported", "原文逐字支持"),
    ("units/terms/prehistory", "definition", "历史从有迹可循的语言痕迹开始", "supported", "原文支持（作者立场）"),
    ("units/terms/prehistory", "definition", "旧/中/新石器时代年代范围", "supported", "原文逐字支持"),
    ("units/terms/prehistory", "scope_note", "各地脱离石器时代时间不一", "supported", "原文逐字支持"),
    ("units/terms/three-age-system", "proposed_by", "汤姆森19世纪初总结三时代体系", "supported", "原文逐字支持"),
    ("units/terms/three-age-system", "definition", "为不同地区/时代史前古器物分类的体系", "supported", "原文逐字支持"),
    ("units/terms/three-age-system", "related", "威尔逊1851年向英语读者介绍「史前」一词", "supported", "原文逐字支持"),
    ("units/terms/oldowan", "definition", "与能人及东非直立人相关的石器工具制造文化", "supported", "原文逐字支持"),
    ("units/terms/oldowan", "发现", "利基20世纪30年代发现第一批", "supported", "原文逐字支持"),
    ("units/terms/oldowan", "别称", "别称 Mode 1", "supported", "原文逐字支持"),
    ("units/terms/oldowan", "材料与工艺", "球面石锤打制鳞片石，鳞片石切割、岩心砍", "supported", "原文逐字支持"),
    ("units/terms/acheulean", "definition", "170万年前起传播到非洲亚洲欧洲", "supported", "原文逐字支持"),
    ("units/terms/acheulean", "得名", "得名于法国亚眠圣阿舍利", "supported", "原文逐字支持"),
    ("units/terms/acheulean", "别称与形态", "Mode 2，心形/锥形/卵形手斧", "supported", "原文逐字支持"),
    ("units/terms/acheulean", "特征", "两端对称处理（两面器）", "supported", "原文逐字支持"),
    ("units/terms/acheulean", "用途", "科恩与米森提出手斧可能具象征目的", "supported", "原文支持（归因于科恩/米森的推测）"),
    ("units/procedures/levallois-technique", "action_name", "将鳞片石石芯像龟甲一样通体磨光", "supported", "原文逐字支持"),
    ("units/procedures/levallois-technique", "所属", "Mode 3（莫斯特类型），由阿舍利演变", "supported", "原文逐字支持"),
    ("units/procedures/levallois-technique", "关联", "与穴居人有关", "supported", "原文逐字支持"),
    ("units/persons/christian-jurgensen-thomsen", "birth_death", "生卒 1788–1865", "supported", "原文逐字支持"),
    ("units/persons/christian-jurgensen-thomsen", "occupation", "丹麦考古学家", "supported", "原文逐字支持"),
    ("units/persons/christian-jurgensen-thomsen", "contribution_scope", "三时代体系的系统总结者", "supported", "原文逐字支持"),
    ("units/persons/christian-jurgensen-thomsen", "name_zh", "克里斯蒂安斯泰恩森·托姆森（原文译名）", "supported", "原文逐字支持（已按原文修正译名）"),
    ("units/persons/daniel-wilson", "birth_death", "生卒 1816–1892", "supported", "原文逐字支持"),
    ("units/persons/daniel-wilson", "occupation", "苏格兰考古学家", "supported", "原文逐字支持"),
    ("units/persons/daniel-wilson", "contribution_scope", "1851年专著向英语读者介绍「史前」一词", "supported", "原文逐字支持"),
    ("units/persons/louis-leakey", "contribution_scope", "20世纪30年代在奥杜韦峡谷发现第一批奥杜韦工具", "supported", "原文逐字支持"),
    ("units/works/holmgaard-bow", "year", "约公元前9000年", "supported", "原文逐字支持"),
    ("units/works/holmgaard-bow", "design_analysis", "木条塑形赋拉伸强度、木材须有弹性", "supported", "原文逐字支持"),
    ("units/works/holmgaard-bow", "significance", "今天仍遵循这种设计制造弓箭", "supported", "原文支持（作者论断）"),
    ("units/works/jomon-pottery", "year", "绳文时代约公元前12000–300年", "supported", "原文逐字支持"),
    ("units/works/jomon-pottery", "function", "装盛器皿，用途先于制造技术构想", "supported", "原文逐字支持"),
    ("units/works/jomon-pottery", "design_analysis", "代表早期工艺而非工具制造", "supported", "原文支持（作者论断）"),
    ("units/works/jomon-pottery", "装饰", "绳子按压图案", "supported", "原文逐字支持"),
    ("units/places/olduvai-gorge", "得名", "奥杜韦文化得名于此", "supported", "原文逐字支持"),
    ("units/places/olduvai-gorge", "related_events", "利基在此发现首批工具", "supported", "原文逐字支持"),
    ("units/places/saint-acheul", "得名", "阿舍利工具得名于此", "supported", "原文逐字支持"),
    # ===== 第二章 =====
    ("units/terms/civilization", "definition", "有高度内部组织结构的城市社会", "supported", "原文逐字支持"),
    ("units/terms/civilization", "distinctions", "不同于小型定居社会与游牧部落", "supported", "原文逐字支持"),
    ("units/terms/cuneiform", "definition", "苏美尔人发明的最早有记载的文字", "supported", "原文支持（「学者们认为」已归因）"),
    ("units/terms/cuneiform", "definition", "可追溯到公元前3000年前", "supported", "原文逐字支持"),
    ("units/terms/cuneiform", "term_original", "源于拉丁语「楔形的」，发源于象形文字", "supported", "原文逐字支持"),
    ("units/terms/cuneiform", "材料/书写", "芦苇笔在湿黏土刻写、晒干或窑烤", "supported", "原文逐字支持"),
    ("units/terms/hieroglyphs", "definition", "埃及象形文字系统", "supported", "原文逐字支持"),
    ("units/terms/hieroglyphs", "proposed_period", "最早公元前3100年，最晚公元前394年", "supported", "原文逐字支持"),
    ("units/terms/hieroglyphs", "scope_note", "未采用楔形文字的音标符号路线", "supported", "原文逐字支持"),
    ("units/terms/phoenician-alphabet", "definition", "首个字母文字系统", "supported", "原文支持（「被认为是」已归因）"),
    ("units/terms/phoenician-alphabet", "proposed_period", "现存最早公元前11世纪", "supported", "原文逐字支持"),
    ("units/terms/phoenician-alphabet", "related", "希腊/罗马/阿拉伯/希伯来字母源头", "supported", "原文逐字支持"),
    ("units/terms/oracle-bone-script", "definition", "中国首个文字记载，商朝，约公元前1200年", "supported", "原文逐字支持"),
    ("units/terms/oracle-bone-script", "definition", "刻于兽骨龟甲，区分金文", "supported", "原文逐字支持"),
    ("units/terms/oracle-bone-script", "process", "灸甲骨至裂纹，祭司据裂纹刻卜辞", "supported", "原文逐字支持"),
    ("units/terms/chinese-script", "definition", "语标文字系统", "supported", "原文逐字支持"),
    ("units/terms/chinese-script", "proposed_period", "公元前1400年约2500–3000字", "supported", "原文逐字支持"),
    ("units/terms/chinese-script", "scope_note", "楷书使用近2000年", "supported", "原文逐字支持"),
    ("units/terms/papyrus", "definition", "纸莎草编制、汁液黏合而成", "supported", "原文逐字支持"),
    ("units/terms/papyrus", "definition", "发展出保存信息的新事物：书", "supported", "原文逐字支持"),
    ("units/terms/trireme", "definition", "三层桨手位战船，取代双排桨快艇", "supported", "原文逐字支持"),
    ("units/terms/trireme", "design_analysis", "腓尼基船舶中最高效（帆+桨系统构思）", "supported", "原文逐字支持"),
    ("units/terms/trireme", "design_analysis", "那个时代最复杂的设计之一", "supported", "原文支持（作者论断）"),
    ("units/terms/trireme", "design_analysis", "船舶设计师身份介于工匠与建筑师之间", "supported", "原文支持（作者论断）"),
    ("units/procedures/potters-wheel", "developed_by", "奥贝德人可能最早使用陶轮", "supported", "原文逐字支持（「可能」已保留）"),
    ("units/procedures/potters-wheel", "action_name", "乌鲁克引入变速轮原理的制陶快轮", "supported", "原文逐字支持"),
    ("units/procedures/potters-wheel", "operating_mechanism", "从机械过程产生能量，机器与工具之别", "supported", "原文支持（作者论断）"),
    ("units/procedures/piece-mold-casting", "process_steps", "制模→陶范→浇铸→部件结合", "supported", "原文逐字支持"),
    ("units/procedures/piece-mold-casting", "period_developed", "极有可能由商朝最先应用", "supported", "原文支持（已补「极有可能」限定）"),
    ("units/works/cylinder-seal", "year", "约公元前3400年圆柱形印模", "supported", "原文逐字支持"),
    ("units/works/cylinder-seal", "function", "压印证明财产归属", "supported", "原文逐字支持"),
    ("units/works/cylinder-seal", "design_analysis", "图像具备公众权威性的早期例子", "supported", "原文支持（作者论断）"),
    ("units/works/lydian-coin", "year", "公元前7世纪标准重量硬币", "supported", "原文逐字支持"),
    ("units/works/lydian-coin", "version_or_model", "克利萨斯王统治期铸牛狮金币", "supported", "原文逐字支持"),
    ("units/works/lydian-coin", "design_analysis", "货币是经济价值的符号系统", "supported", "原文支持（作者论断）"),
    ("units/works/egyptian-folding-chair", "year", "中王朝公元前2040–1674年间", "supported", "原文逐字支持"),
    ("units/works/egyptian-folding-chair", "design_analysis", "交叉相扣框架，首个可折叠便携家具", "supported", "原文逐字支持"),
    ("units/works/bronze-ding", "version_or_model", "立鼎圆腹三足、方鼎方腹四足两耳", "supported", "原文逐字支持"),
    ("units/works/bronze-ding", "design_analysis", "精装饰，极可能具备礼器功能", "supported", "原文逐字支持（「极有可能」已保留）"),
    ("units/works/bronze-ding", "design_analysis", "「饕餮」可能较晚才被设计", "supported", "原文支持（「可能」已保留）"),
    ("units/publications/kao-gong-ji", "impact", "中国手工业史上最早的书籍", "supported", "原文逐字支持"),
    ("units/publications/kao-gong-ji", "core_arguments", "6大类30种工作", "supported", "原文逐字支持"),
    ("units/places/uruk", "period_active", "约公元前4000–3100年乌鲁克文化", "supported", "原文逐字支持"),
    ("units/places/uruk", "design_analysis", "确立苏美尔城市和政治模式", "supported", "原文逐字支持"),
    ("units/places/mohenjo-daro", "design_analysis", "街道路网、公共建筑与市场", "supported", "原文逐字支持"),
    ("units/places/mohenjo-daro", "design_analysis", "巅峰期南亚最发达城市", "supported", "原文支持（作者论断）"),
]


def write_yml(claims_out):
    """_review.yml 是 jsonl 的派生视图：按 ku_id 聚合，键为 claim_id。"""
    review = {}
    for c in claims_out:
        reviews = c.get("source_reviews") or [{}]
        review.setdefault(c["ku_id"], {})[c["claim_id"]] = {
            "claim": c["claim"], "outcome": c["outcome"],
            "reason": reviews[0].get("reason", ""),
        }
    (EVID / "_review.yml").write_text(
        yaml.safe_dump(review, allow_unicode=True, sort_keys=False), encoding="utf-8")


def main():
    # 防覆盖：本脚本的 CLAIMS 是手工清单，后续追加的判读（新增卡片那批）不在其中。
    # 直接重跑会把那批判读静默抹掉，而卡级覆盖校验仍然 40/40 通过——数据丢了也看不出来。
    existing = EVID / "_claim_reviews.jsonl"
    if existing.exists():
        rows = [json.loads(l) for l in existing.read_text(encoding="utf-8").splitlines() if l.strip()]
        if len(rows) > len(CLAIMS):
            print("拒绝覆盖：现有判读 %d 条，本脚本 CLAIMS 只有 %d 条。" % (len(rows), len(CLAIMS)))
            print("先把缺的 %d 条并入 CLAIMS，否则重跑会丢掉已判结论。" % (len(rows) - len(CLAIMS)))
            write_yml(rows)   # 派生视图照现有数据重建，避免 yml 与 jsonl 脱节
            print("已按现有 jsonl 重建 _review.yml（%d 条）。" % len(rows))
            return 1
    claims_out = []
    for ku_id, field, claim, outcome, reason in CLAIMS:
        cid = "claim-%s-%03d" % (ku_id.rsplit("/", 1)[-1].replace("-", ""), len(claims_out) + 1)
        claims_out.append({
            "claim_id": cid, "ku_id": ku_id, "field": field,
            "claim": claim, "outcome": outcome,
            "source_reviews": [{"source_id": "design-history-textbook",
                                "verdict": outcome,
                                "reason": reason}],
        })
    n_sup = sum(1 for c in claims_out if c["outcome"] == "supported")
    n_part = sum(1 for c in claims_out if c["outcome"] == "partial")
    (EVID / "_claim_reviews.jsonl").write_text(
        "\n".join(json.dumps(c, ensure_ascii=False) for c in claims_out) + "\n", encoding="utf-8")
    write_yml(claims_out)
    print("判读完成：%d 条陈述（supported=%d，partial=%d）" % (len(claims_out), n_sup, n_part))
    for c in claims_out:
        if c["outcome"] == "partial":
            print("  [PARTIAL] %s · %s: %s" % (c["ku_id"], c["field"], c["claim"]))
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
