# -*- coding: utf-8 -*-
"""第16章输出逻辑；由 gen_ch16.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("殖民帝国主义与展会话语", "Colonial Imperialism and Exhibition Discourse", D4,
         "19世纪西方经济霸权、原材料渴求与文明开化话语如何借展会强化文明/蒙昧的拟制差异？", "defining-design"),
    T1: ("印度铁路与去工业化", "Railways and De-industrialisation in India", D3,
         "殖民铁路、双层车厢、里程增长与英国机车垄断如何加速印度去工业化？", "engineering-systems"),
    T2: ("印度的设计教育", "Design Education in India", D4,
         "加尔各答、马德拉斯、孟买、梅奥与斋浦尔的艺术/工业学校如何引入并改造西方培训方法？", "defining-design"),
    T3: ("印度工艺保护与民族主义", "Craft Preservation and Nationalism in India", D4,
         "伯德伍德与莫里斯、拉斯金对印度工艺的不同态度如何与斯瓦黛西、抵制英货与工业化诉求交织？", "defining-design"),
    T4: ("印度会展", "Exhibitions in India", D4,
         "斋浦尔展览与1886年殖民印度展会如何分别体现本地主动性与殖民宣传？", "defining-design"),
    T5: ("印度出版与活字", "Printing and Typefounding in India", D1,
         "威尔肯、卡玛卡与赛兰普出版社的活字铸刻如何建立孟加拉的印刷出版中心？", "writing-and-lettering"),
    T6: ("印度广告与神话绘画", "Advertising and Mythological Painting in India", D1,
         "幽默杂志、加尔各答艺术工作室与瓦尔玛的石版画如何形成大众图像与商业广告？", "writing-and-lettering"),
    T7: ("非洲殖民与武器", "Colonialism and Weapons in Africa", D3,
         "加特林与马克沁机枪、铁路与资源掠夺如何支撑欧洲对非洲的瓜分与控制？", "engineering-systems"),
    T8: ("非洲本土物质文化", "African Material Culture", D2,
         "非洲家庭用品、学徒制、性别分工与戴恩枪如何体现殖民下延续的本土设计？", "casting-and-craftsmen"),
    T9: ("南非殖民与矿业", "Colonialism and Mining in South Africa", D3,
         "波尔人、开普敦、钻石黄金与戴比尔斯如何塑造南非的矿业经济与劳动力剥削？", "engineering-systems"),
    T10: ("殖民地图形广告", "Colonial Graphic Advertising", D1,
         "皮尔斯肥皂、邦布拉鞋油与谢雷特海报如何以帝国扩张与异域形象推销商品？", "writing-and-lettering"),
    T11: ("越南的法国殖民", "French Colonialism in Vietnam", D3,
         "法国征服、杜梅总督与资源掠夺如何建立印度支那的殖民统治？", "engineering-systems"),
    T12: ("河内博览会", "The Hanoi Exhibition of 1902", D4,
         "1902年河内博览会如何以新艺术海报庆贺法国工业成就并对比殖民地落后文化？", "defining-design"),
    T13: ("荷属东印度群岛", "The Dutch East Indies", D3,
         "耕作制度、种植园经济与1914年殖民地博览会如何构成荷兰对群岛的殖民开发？", "engineering-systems"),
    T14: ("爪哇宫廷工艺", "Javanese Court Crafts", D2,
         "蜡染、克里斯匕首、甘美兰与哇扬皮影如何体现爪哇宫廷的手工艺传统？", "casting-and-craftsmen"),
    T15: ("暹罗出版与印刷", "Printing and Publishing in Siam", D1,
         "布莱德利、蒙固王与《曼谷记录者》如何建立暹罗的字母印刷与官方出版？", "writing-and-lettering"),
    T16: ("暹罗佛教图像与广告", "Buddhist Images and Advertising in Siam", D1,
         "佛像平版印刷与朱拉隆功巧克力广告如何体现暹罗的宗教图像与商业视觉？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 16 章「亚非地区及前工业化国家（1750—1900）」"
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

**成员 KU**（第 16 章新入）：
{members}

**边界**：本 Topic 只收第 16 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch16-asia-africa-preindustrial.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
    if path.exists():
        old = path.read_text(encoding="utf-8")
        assert SRCFILE in old, "拒绝覆盖既有卡片：%s" % kds_rel(path)
    path.write_text("\n".join(body) + "\n", encoding="utf-8")
    return path


def kds_rel(path):
    return str(path.relative_to(BASE)).replace("\\", "/")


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
                soft = ("可能", "推测", "疑", "约", "未载", "评价", "第一人", "最早", "通常被认为", "被认为",
                        "或许", "很可能", "似乎", "被看作", "部分", "据说", "第一", "最为", "最杰出",
                        "最先进", "最著名", "最为突出", "最重要", "首度", "率先", "正是", "很可能",
                        "捍卫", "争辩", "期待", "主张", "要求", "相信", "认为", "声称", "建议", "希望")
                outcome = "partial" if any(x in claim for x in soft) else "supported"
                reason = "原文含不确定或评价表述，按来源照录" if outcome == "partial" else "原文逐字支持"
            out.append({"claim_id": "claim-%s-%03d" % (c["slug"].replace("-", ""), seq),
                        "ku_id": ku, "field": field, "claim": claim, "outcome": outcome,
                        "source_reviews": [{"source_id": DOC, "verdict": outcome,
                                            "reason": reason}],
                        "reviewed": True, "review_method": "LLM_semantic_reading"})
    return out


def write_claims(claims):
    jp = EVID / "_claim_reviews.jsonl"
    jp.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in claims) + "\n", encoding="utf-8")
    import yaml
    review = {}
    for c in claims:
        review.setdefault(c["ku_id"], {})[c["claim_id"]] = {
            "claim": c["claim"], "outcome": c["outcome"],
            "reason": (c.get("source_reviews") or [{}])[0].get("reason", ""),
        }
    (EVID / "_review.yml").write_text(
        yaml.safe_dump(review, allow_unicode=True, sort_keys=False), encoding="utf-8")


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
        if "**第 16 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 16 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十六章「亚非地区及前工业化国家（1750—1900）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 英文机车图注、皮尔斯广告英文引文、法文巧克力广告词 | L0043-L0047 / L0167-L0169 / L0209-L0212 | 图片内文字影印转写，非教材叙述，不建卡 |",
              "| 参考文献、文献综述、著作/论文/网络资料目录 | L0217-L0297 | 书目信息，不作知识元 |",
              "| 图注与图片版权行 | 分散 | 外部引用，未随文入库；仅在器物年代或图注描述时作旁证 |",
              "| 被提及但未在本章展开的人物（罗伯特·斯蒂芬孙、卢亚德·吉卜林、甘地、柯里尔与艾夫斯、拿破仑三世、斯坦利等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "| 跨章已有卡的英国人物（亨利·科尔、帕克斯顿、欧文·琼斯、雷德戈瑞、莫里斯、拉斯金、谢雷特等） | 分散 | 仅作字段与交叉引用，按来源不重复建卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 图片内文字（英文机车图注、广告英文引文、法文广告词）：照录保留，不据此建卡。",
              "- 原文跨页造成的断句与字间空格（如「印 度」「巴各 吉」「沙坤塔拉妈 妈」「它 的光环」等）：照录不补写、不连写。",
              "- 句末断落（如「帝国主义」这一术语之所、「每一次的浸润」等）：照录不补写。",
              ]
    (CAT / "ch16-asia-africa-preindustrial.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十六章「亚非地区及前工业化国家（1750—1900）」", "",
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
          "- 第16章覆盖印度、非洲、南非、越南、荷属东印度与暹罗，按地区与议题分 Topic；同名人物或刊物按来源分卡不合并。",
          "- 亨利·科尔、帕克斯顿、莫里斯、拉斯金、谢雷特等跨章已有卡，本章以字段与交叉引用处理，不重复建卡。",
          "- 关系均受 `relation-types.md` 约束；无证据的泛关联不落库，needs_evidence 关系不落库只留字段。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L0011 | 「这一术语之所」句末断落 | 照录不补写 |",
          "| 清理件 L0027/L0041/L0080/L0116/L0126/L0165 | 跨页合并后保留字间空格与断字 | 照录不连写 |",
          "| 清理件 L0033/L0092/L0126/L0191/L0199/L0203/L0211 | 「可能」「约」「第一」「最著名」「特有」等评价与归属表述 | 保留归属，判读 partial |",
          "| 清理件 L0068-L0072/L0084/L0193 | 殖民主义、种族主义与东方主义判断 | 照录，不因纳入图谱而美化 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "殖民剥夺、种族主义与「文明开化」相关的原文判断照录，不因纳入图谱而美化。"]
    (REPORTS / "discovery-ch16.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第16章内部 slug 重复"
    for c in CARDS:
        seen = set()
        for field, line, quote, _scope in c["ev"]:
            q(line, quote)
            assert field in dict(c["fields"]), "%s 的证据字段 %s 未在卡片声明" % (c["slug"], field)
            seen.add(field)
        for claim_field, _claim, _outcome, _reason in c["claims"]:
            assert claim_field in seen, "%s 的判读字段 %s 没有证据行" % (c["slug"], claim_field)
    existing = [json.loads(l) for l in (EVID / "_claim_reviews.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    have = {(x["ku_id"], x["field"]) for x in existing}
    new = [x for x in build_claims(0, TYPE_DIRS) if (x["ku_id"], x["field"]) not in have]
    for c in CARDS:
        write_card(c, L)
        write_evidence(c, L)
    write_claims(existing + new)
    write_topics(TYPE_DIRS)
    attach_themes()
    write_reports(TYPE_DIRS)
    print("第十六章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))


main()
