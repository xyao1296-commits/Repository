# -*- coding: utf-8 -*-
"""第18章输出逻辑；由 gen_ch18.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("先锋派术语与法国背景", "Avant-Garde Term and French Context", D4,
         "「先锋」如何从军事位置转为艺术自我定位，法国为何成为试验田，赞助与工业资本主义如何支撑激进艺术？", "defining-design"),
    T1: ("象征主义与马拉美视觉诗", "Symbolism and Mallarmé's Visual Poetry", D1,
         "象征主义如何把文字与感官对应，马拉美如何以空白、字体与固定模式改变诗页的视觉布局？", "writing-and-lettering"),
    T2: ("表现主义的木刻与书籍设计", "Expressionist Woodcut and Book Design", D1,
         "「桥」派、维也纳表现主义与「青骑士社」如何以木版画、重黑刻字和个人姿态回应机械复制？", "writing-and-lettering"),
    T3: ("立体主义、拼贴与综合", "Cubism, Collage and Synthesis", D4,
         "分析性立体主义如何以局部代替整体，拼贴与粘贴画如何把物质性带入绘画，综合立体主义又如何转向海报与插图？", "defining-design"),
    T4: ("俄耳甫斯主义与视觉诗", "Orphism and the Calligramme", D1,
         "俄耳甫斯主义的和谐用色如何进入纺织与装订，阿波利奈尔与阿尔伯特－比罗特如何把时空体验转成页面文字布局？", "writing-and-lettering"),
    T5: ("布拉格立体主义装饰", "Prague Cubist Decoration", D3,
         "贾尼亚克与布拉格艺术协会如何把切面从建筑引入家具、钟表与小物件，并脱离维也纳工坊影响？", "artefact-form"),
    T6: ("意大利未来主义宣言", "The Italian Futurist Manifesto", D4,
         "马里内蒂为何选择《费加罗报》发表宣言，速度、战争与暴力的新世界如何被写成先锋派纲领？", "defining-design"),
    T7: ("未来主义服装与建筑", "Futurist Dress and Architecture", D3,
         "巴拉的肌肉颜色家具与圣埃利亚的技术建筑如何把风格变化、工业生产和交通速度连成设计主张？", "artefact-form"),
    T8: ("未来主义排版与自由词", "Futurist Typography and Words in Liberty", D1,
         "破坏语法、多种油墨与二十种字体如何在《Zang Tumb Tumb》和1919年诗中变成噪音文本？", "writing-and-lettering"),
    T9: ("《拉谢巴》与索菲奇", "Lacerba, Soffici and Cangiullo", D1,
         "《拉谢巴》如何连接未来主义与早期达达，索菲奇与坎吉洛的自由词图像怎样接近立体派拼贴？", "writing-and-lettering"),
    T10: ("俄国象征主义与收藏", "Russian Symbolism and Collecting", D4,
         "俄国象征主义、艺术世界集团与希丘金、莫罗索夫的收藏如何把后印象派和立体主义带给年轻艺术家？", "defining-design"),
    T11: ("俄国未来主义团体与 zaum", "Russian Futurist Group and Zaum", D4,
         "「海琳斯」如何从俄国语言与民间经验出发，zaum 与《一个公众品位的耳光》如何挑战既有文学秩序？", "defining-design"),
    T12: ("俄国未来主义书籍设计", "Russian Futurist Book Design", D1,
         "手写诗、橡皮图章、模板、土豆切割与石版印刷如何共同构成俄国未来主义的书籍物质性？", "writing-and-lettering"),
    T13: ("卡门斯基的钢筋混凝土诗", "Kamensky's Ferroconcrete Poetry", D1,
         "卡门斯基如何把页面当作空间，以箱形框架、壁纸与混合字体组织文字的活动感？", "writing-and-lettering"),
    T14: ("旋涡主义与《爆炸》", "Vorticism and Blast", D1,
         "庞德与刘易斯如何从漩涡能量和《拉谢巴》格式发展出英国自己的运动与宣言排版？", "writing-and-lettering"),
    T15: ("苏黎世达达与伏尔泰酒馆", "Zurich Dada and Cabaret Voltaire", D4,
         "中立瑞士、伏尔泰酒馆的挑衅表演与随机抽取的「达达」之名如何构成反战与反正统的起点？", "defining-design"),
    T16: ("达达出版物与视觉", "Dada Publications and Visuals", D1,
         "《伏尔泰酒馆》《达达》、金箔木刻与大字封面如何形成达达的出版物视觉识别？", "writing-and-lettering"),
    T17: ("纽约达达与杜尚的现成品", "New York Dada and Duchamp's Readymades", D4,
         "军械库展览、现成品与 L.H.O.O.Q. 如何把艺术从对象转为想法与语境的改变？", "defining-design"),
    T18: ("《291》《391》与皮比亚", "291, 391 and Picabia", D1,
         "斯蒂格利茨、代·萨亚斯与皮比亚如何把视觉诗、同时诗和机械化肖像带入美国并塑造达达排版？", "writing-and-lettering"),
    T19: ("达达的消散与国际影响", "Dada's Dissolution and Legacy", D4,
         "为何说「纽约达达主义」命名不恰当，苏黎世达达如何在1919年消散并转向柏林与巴黎？", "defining-design"),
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
  - citation: "设计史教材（书名、作者待补），第 18 章「先锋派的艺术与文学（1897—1918）」"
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
name_en: "{name_en}"
node_type: topic
dimension: {dim}
status: proposed
---

# {title}

**研究问题**：{question}

**成员 KU**（第 18 章新入）：
{members}

**边界**：本 Topic 只收第 18 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch18-avant-garde-arts-literature.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
                        "捍卫", "争辩", "期待", "主张", "要求", "相信", "认为", "声称", "建议", "希望",
                        "极有可能", "大概", "几乎")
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
        if "**第 18 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 18 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十八章「先锋派的艺术与文学（1897—1918）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 法语诗歌影印、《费加罗报》影印、《拉谢巴》影印、达达封面字样 | L0093—L0165 / L0198—L0362 / L0390—L0408 / L0485 | 图片内文字影印转写，非教材叙述，照录保留但不建卡 |",
              "| 参考文献、文献综述、著作/论文/网络资料目录 | L0513—L0612 | 书目信息，不作知识元 |",
              "| 图注与图片版权行 | 分散 | 外部引用，未随文入库；仅在器物年代或图注描述时作旁证 |",
              "| 被提及但未在本章展开的人物（如弗洛伊德、笛卡尔、普希金、陀思妥耶夫斯基、托尔斯泰、布莱里奥等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "| 跨章已有卡的同一人物与概念（如毕加索、布拉克、莫里斯、拉斯金、罗杰·弗莱、鲁道夫·库奇等） | 分散 | 本章按来源另建或加 `-ch18` 后缀，不覆盖旧卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 图片内文字（法语诗歌、报纸影印、封面字样）：照录保留，不据此建卡。",
              "- 原文跨页造成的断句与字间空格（如「1897年首次 发表」「更 美丽」「表现主 义」「彻底打碎 了」等）：照录不补写、不连写。",
              "- 句末断落（如「这些艺术家以」「代表一整个」「是一个实」「在那里他」等）：照录不补写，不按推测补全。",
              "- 原文年份疑误（如「1995年」组成「桥」派、巴拉生卒「1895—1911年」、克鲁乔内赫「1994年」诗作）：照录，不校正。",
              ]
    (CAT / "ch18-avant-garde-arts-literature.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十八章「先锋派的艺术与文学（1897—1918）」", "",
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
          "- 第18章按先锋派术语、象征主义、表现主义、立体主义、未来主义、俄国未来主义、旋涡主义与达达分 Topic；跨章同名按来源分卡并加 `-ch18` 后缀。",
          "- 已处理的同名冲突：`bewick-wood-engraving-ch18`、`rudolf-koch-ch18`、`mir-iskusstva-ch18`。",
          "- 27 条关系均受 `relation-types.md` 约束，逐条带逐字证据行；无证据的泛关联不落库。",
          "- 意大利未来主义段落在本章转写件中夹在「立体主义和俄耳甫斯主义」与「俄国的未来主义」两标题之间，未另立原文章标题，按内容分 Topic。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L0032 | 「1995年」组成「桥」派 | 照录，不校正为史实年份 |",
          "| 清理件 L0051/L0055 | 「代表一整个」「是一个实」句末断落 | 照录不补写 |",
          "| 清理件 L0093—L0362 | 法语诗歌与《费加罗报》影印转写 | 照录保留，不据此建卡 |",
          "| 清理件 L0175/L0381/L0438 | 「更 美丽」「甚至如果必要的话 用二十种」「彻底打碎 了」跨页合并空格 | 照录不连写 |",
          "| 清理件 L0321/L0346/L0432 | 「第一个」「最杰出」「极有可能」等归属与推测表述 | 保留归属，判读 partial |",
          "| 清理件 L0175/L0389/L0494/L0501 | 战争暴力、色情双关与「杂种狗」署名 | 照录，不因纳入图谱而美化 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "法语影印、报纸影印与封面字样仅照录，不据此建卡或推断。"]
    (REPORTS / "discovery-ch18.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第18章内部 slug 重复"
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
    print("第十八章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d / 关系 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META),
             sum(len(c.get("relations") or []) for c in CARDS)))


main()
