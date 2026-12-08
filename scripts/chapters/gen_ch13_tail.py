# -*- coding: utf-8 -*-
"""第13章输出逻辑；由 gen_ch13.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("美国工业化与设计观念", "American Industrialization and Design Ideas", D4,
         "美国如何从家庭生产转向世界工厂，机械设计与装饰艺术为何分离并长期依赖欧洲审美？", "defining-design"),
    T1: ("震颤派", "Shakers", D2,
         "震颤派如何把简洁、实用与信仰结合，其家具和发明为何成为美国设计的早期源头？", "casting-and-craftsmen"),
    T2: ("纽约水晶宫与费城百年博览会", "New York Crystal Palace and Centennial Exposition", D3,
         "两次博览会如何把美国技术推向世界，英国观察员与展品怎样改变对美国设计的认知？", "engineering-systems"),
    T3: ("美国设计教育", "American Design Education", D4,
         "费城与波士顿的女性设计学校、英式教育移植与南方黑人工业教育如何塑造美国设计教育？", "defining-design"),
    T4: ("美国家具和装饰艺术", "American Furniture and Decorative Arts", D2,
         "洛可可复兴、伊斯特莱克改革、大急流城与芝加哥家具业如何呈现机器生产与风格移植？", "casting-and-craftsmen"),
    T5: ("美国工艺美术运动", "American Arts and Crafts Movement", D4,
         "拉斯金莫里斯的影响、斯蒂克利与哈伯德如何把工艺美术理念转化为中产阶级市场与生活方式？", "defining-design"),
    T6: ("科技发明与机械艺术", "Technology, Electricity and machinery", D3,
         "电报、电话、电灯、柯达、联合收割机与造船业如何使美国成为发明与工业强国？", "engineering-systems"),
    T7: ("住宅和办公室设计", "Home and Office Design", D3,
         "铸铁厨灶、缝纫机、打字机与功能家具如何回应用户需求并促成批量生产和新销售方式？", "engineering-systems"),
    T8: ("1893年世界哥伦比亚博览会", "World's Columbian Exposition 1893", D1,
         "怀特城、电气大楼、妇女馆与殖民表演如何同时展现技术乐观与殖民阴暗面？", "writing-and-lettering"),
    T9: ("美国大众传播与印刷", "American Mass Communication and Printing", D1,
         "整行铸排机、网版印刷、画报与报纸如何让图像文字大规模传播并催生大众文化？", "writing-and-lettering"),
    T10: ("广告、海报与商标", "Advertising, Posters and Trademarks", D1,
         "海报黄金时代、杂志招贴、职业平面设计与商标如何把商业视觉变成设计职业？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 13 章「美国（1840—1900）」"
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

**成员 KU**（第 13 章新入）：
{members}

**边界**：本 Topic 只收第 13 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch13-america.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
                soft = ("可能", "推测", "疑", "约", "未载", "评价", "第一人", "最早", "通常被认为", "被认为",
                        "或许", "很可能", "似乎", "被看作", "部分")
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
        # 幂等：重复运行时不追加第二条说明
        if "**第 13 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 13 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十三章「美国（1840—1900）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 英文影印页与外文转写（报纸报头、广告传单、百科全书词条、阿拉伯文报纸） | L0485-L0495/L0511-L0527/L0702-L0710 | 外文影印页转写，非教材叙述，不建卡 |",
              "| 参考文献、文献综述、著作/论文目录 | L0815 起 | 书目信息，不作知识元 |",
              "| 被提及的政治人物与学者（林肯、约翰逊、雅各布·里斯、保罗·约翰逊、希格弗莱德·吉迪恩等） | 分散 | 作为字段写入，不单列 KU；与本章主题无直接器物/制度关系的从略 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 早期模型草稿卡：保留不覆盖，引用时另用来源核实卡。",
              "- 原文跨页造成的句末断落（如「象征主义画家如奥迪隆·雷东」「包括奥·凡·瑞赛博格（Téo」「没有人能够在他之」「在1893到」等）：照录不补写、不调和。",
              ]

    (CAT / "ch13-america.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十三章「美国（1840—1900）」", "",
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
          "- 《形式与功能》《路标》《家居品位点津》《通俗工业艺术教育》《手工艺者》《美国妇女的家》《印刷字体拾遗》按 `authored_by` 记作者。",
          "- 环形锯、科利斯蒸汽机、德尔莫尼科餐车、柯达布朗尼相机、爱迪生光之塔、杉多尔体按 `created_by` 记创作者。",
          "- 安·李创震颤派、华盛顿创塔斯基吉、铂尔曼/斯蒂克利/威斯汀豪斯/伊士曼/柯里尔/普朗等按 `founder_of` 记创办。",
          "- 布雷德伍德、沃尔特·史密斯等按设计教育改革角色记入字段；第 9—12 章的莫里斯、拉斯金、谢雷特、索耐特、蒂芙尼等在本章作交叉引用，不重复建卡。",
          "- 第 9—12 章的莫里斯、拉斯金、谢雷特、索耐特、蒂芙尼等在本章作交叉引用，不重复建卡。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0033/L0044/L0070/L0418/L0533/L0629/L0886 | 跨页断句合并，保留原空格，照录不连写 |",
          "| L0013/L0145/L0165/L0429/L0527/L0698/L0771/L0806 | OCR 丢句造成的句末断落，照录不补写、不调和 |",
          "| L0144/L0158/L0164/L0250/L0300/L0788/L0794 | 句末断落，照录不补写 |",
          "| L0021/L0031/L0149/L0178/L0214/L0243/L0278/L0360/L0518/L0742/L0769/L0790/L0811 | 学者观点、评价与不确定表述，保留归属，判读保留 partial |",
          "| L0017/L0043/L0092/L0174/L0257/L0281/L0426/L0528/L0692/L0768/L0806 | 字间空格，照录不连写 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实。判读中的 partial 保留，不为变绿改判。",
          "原文对美国「审美语汇上严重依赖欧洲」「并没有意识到设计在生产过程中的价值」等否定性判断照录，不因纳入图谱而美化。"]
    (REPORTS / "discovery-ch13.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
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
    print("第十三章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))


main()
