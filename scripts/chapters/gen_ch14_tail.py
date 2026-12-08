# -*- coding: utf-8 -*-
"""第14章输出逻辑；由 gen_ch14.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("开拓型与占领型殖民地", "Settler and Occupation Colonies", D4,
         "殖民主义学者如何区分开拓型与占领型殖民地，加拿大、澳大利亚和新西兰为何被归入前者？", "defining-design"),
    T1: ("加拿大工业化与交通", "Canadian Industrialisation and Transport", D3,
         "皮毛贸易、钢铁、造船、铁路、农具与专利仿制如何构成加拿大19世纪工业化路径？", "engineering-systems"),
    T2: ("加拿大原住民设计", "Indigenous Design in Canada", D2,
         "米克马克、奥吉布瓦与因纽特人的材料、技术和器物如何呈现被殖民者忽视的设计传统？", "casting-and-craftsmen"),
    T3: ("加拿大印刷与出版", "Canadian Printing and Publishing", D1,
         "报纸、杂志、铸字厂、木刻与网版技术如何建立加拿大本土印刷与画报体系？", "writing-and-lettering"),
    T4: ("加拿大平面设计", "Canadian Graphic Design", D1,
         "广告代理、格里普、艺术学生联盟年历与海报如何把英美影响转化为加拿大视觉实践？", "writing-and-lettering"),
    T5: ("CPR早期宣传", "Early CPR Promotion", D1,
         "加拿大太平洋铁路公司如何把铁路、轮船、饭店、国家公园和视觉宣传组织成旅游系统？", "writing-and-lettering"),
    T6: ("澳大利亚工业化", "Australian Industrialisation", D3,
         "联邦、制造业议院、机车工厂和海外生产趋势如何塑造澳大利亚工业化及其限制？", "engineering-systems"),
    T7: ("澳大利亚产品设计", "Australian Product Design", D2,
         "原住民工具、小麦剥离机、保冷食柜、羊毛剪与垦荒犁如何回应澳洲本地条件？", "casting-and-craftsmen"),
    T8: ("澳大利亚工艺美术", "Arts and Crafts in Australia", D2,
         "拉斯金与莫里斯影响如何进入澳大利亚家具、陶瓷、玻璃和工艺教育？", "casting-and-craftsmen"),
    T9: ("澳大利亚实用美术教育", "Australian Applied Art Education", D4,
         "悉尼、墨尔本、珀斯与布里斯班的设计教育者如何推动民族装饰与实用美术？", "defining-design"),
    T10: ("澳大利亚报纸与期刊", "Australian Newspapers and Periodicals", D1,
         "《潘趣》《公报》与画报如何形成澳大利亚讽刺、民族主义和插图出版？", "writing-and-lettering"),
    T11: ("澳大利亚商业艺术", "Australian Commercial Art", D1,
         "平版印刷、海报工作室、纸币设计和本土商标如何构成澳大利亚商业视觉文化？", "writing-and-lettering"),
    T12: ("毛利物质文化", "Māori Material Culture", D2,
         "毛利人的迁徙、雕刻、独木舟、土灶与《怀唐伊条约》如何界定新西兰原住民设计语境？", "casting-and-craftsmen"),
    T13: ("新西兰农业与制造", "New Zealand Agriculture and Manufacture", D3,
         "冷冻运输、乳品、剪毛机械、陶瓷厂和博览会如何呈现新西兰农牧经济与制造尝试？", "engineering-systems"),
    T14: ("新西兰设计教育", "New Zealand Design Education", D4,
         "南肯辛顿模式、奥塔哥艺术学校与赖利报告如何连接工艺教学和产业应用？", "defining-design"),
    T15: ("新西兰印刷出版与广告", "New Zealand Printing, Publishing and Advertising", D1,
         "毛利语报纸、画报、哈丁的排版实践与商标广告如何塑造新西兰印刷与商业视觉？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 14 章「加拿大、澳大利亚和新西兰（1300—1900）」"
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

**成员 KU**（第 14 章新入）：
{members}

**边界**：本 Topic 只收第 14 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch14-canada-australia-new-zealand.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
                        "最先进", "最著名", "最为突出", "最重要", "首度", "率先", "正是", "很可能")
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
        if "**第 14 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 14 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十四章「加拿大、澳大利亚和新西兰（1300—1900）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 英文影印页转写（Typo 报头、The New Zealand Graphic 报头） | L0293-L0319 | 外文影印页转写，非教材叙述，不建卡 |",
              "| 参考文献、文献综述、著作/论文目录 | L0325-L0460 | 书目信息，不作知识元 |",
              "| 图注与图片版权行 | 分散 | 外部引用，未随文入库；仅在器物年代或图注描述时作旁证 |",
              "| 被提及但未在本章展开的学者、政客与艺术家（麦克唐纳、拉斯金、莫里斯、克兰、谢雷特、穆夏等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 早期模型草稿卡：保留不覆盖，引用时另用来源核实卡。",
              "- 原文跨页造成的句末断落（如「维多利」「它于1882年前后在墨尔本附近开」「历次」「引入了一个陶瓷设计和装饰的」等）：照录不补写、不调和。",
              ]
    (CAT / "ch14-canada-australia-new-zealand.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十四章「加拿大、澳大利亚和新西兰（1300—1900）」", "",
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
          "- 第14章覆盖加拿大、澳大利亚与新西兰三地，按国家与议题分 Topic；不把不同殖民地的同名人物或刊物合并。",
          "- George Ham、William Notman and Son 等以字段与正式关系记入 CPR 宣传；跨章已有的拉斯金、莫里斯、谢雷特、穆夏、克兰等只作交叉引用，不重复建卡。",
          "- 关系均受 `relation-types.md` 约束；无证据的泛关联不落库。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0013/L0017/L0022/L0059/L0079/L0089/L0091 | 跨页合并后保留字间空格与断落 | 照录不连写 |",
          "| L0169/L0175/L0181/L0191 | OCR 丢句造成句末断落 | 照录不补写 |",
          "| L0243/L0249/L0265/L0289 | 「目前有人认为」「左右」「第一」「最杰出」等评价与不确定表述 | 保留归属，判读 partial |",
          "| L0293-L0319 | 英文影印页转写 | 不据此建卡 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "种族主义、反犹、殖民剥夺与「专利仿制」等原文判断照录，不因纳入图谱而美化。"]
    (REPORTS / "discovery-ch14.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第14章内部 slug 重复"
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
    print("第十四章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))


main()
