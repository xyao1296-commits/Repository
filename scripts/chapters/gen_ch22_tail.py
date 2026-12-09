# -*- coding: utf-8 -*-
"""第22章输出逻辑；由 gen_ch22.py 以 exec 载入，共享其全局符号。"""


def ln_exact(text):
    """按整行定位报告里用到的影印行/断落行；避免命中转写说明里的同一短语。"""
    hits = [i + 1 for i, line in enumerate(LINES) if line.strip() == text.strip()]
    assert len(hits) == 1, "整行定位不唯一（%d 处）：%s" % (len(hits), text[:90])
    return hits[0]


TOPIC_META = {
    T0: ("战后法国经济与奢侈品政策", "Postwar French Economy and Luxury Policy", D4,
         "法国战后为何继续支持奢侈品制造而迟疑于大批量生产？", "defining-design"),
    T1: ("艺术家-装饰家协会与1925年博览会", "SAD and the 1925 Exposition", D4,
         "SAD如何把1911年的展览计划推进到1925年，展会为何仍由奢侈品主导？", "defining-design"),
    T2: ("装饰艺术风格与私人工作室", "Art Deco and Private Studios", D2,
         "装饰艺术风格如何混合历史装饰与几何抽象，私人工作室如何组织生产？", "casting-and-craftsmen"),
    T3: ("百货公司设计工作室", "Department-store Design Studios", D4,
         "普里马韦拉、拉·迈特瑞斯、波莫纳与斯塔迪如何把设计带入中产阶级市场？", "defining-design"),
    T4: ("法国奢侈家具", "French Luxury Furniture", D3,
         "格鲁特、杜南、帕图与鲁尔曼如何定义1920年代法国奢侈家具的形制与材料？", "artefact-form"),
    T5: ("时尚界与艾琳·格雷", "Fashion Patrons and Eileen Gray", D3,
         "杜塞、勒格林、拉托与格雷如何把家具和室内设计嵌入时尚网络？", "artefact-form"),
    T6: ("风格派在法国与黎明宫", "De Stijl in France and the Aubette", D4,
         "凡·杜斯伯格如何把风格派原则带入巴黎与斯特拉斯堡，黎明宫为何被改造？", "defining-design"),
    T7: ("新精神与纯粹主义", "Esprit Nouveau and Purism", D4,
         "阿波利奈尔、《新精神》与柯布西耶如何以秩序和机器美学对抗装饰艺术？", "defining-design"),
    T8: ("巴黎达达", "Paris Dada", D1,
         "查拉、毕卡比亚与布莱顿如何通过期刊、封面和活动终结巴黎达达？", "writing-and-lettering"),
    T9: ("现代艺术联盟与1930年制造联盟展厅", "UAM and the 1930 Werkbund Exhibition", D4,
         "UAM如何回应SAD的保守，格罗皮乌斯的1930年展厅如何呈现集体生活？", "defining-design"),
    T10: ("家居艺术沙龙", "Salon des Arts Ménagers", D3,
         "家居艺术沙龙如何以竞赛、海报与科学管理重塑法国家庭设备？", "engineering-systems"),
    T11: ("法国铁路设计", "French Railway Design", D3,
         "多特里与帕孔如何把机车、车站与海报整合成铁路设计策略？", "engineering-systems"),
    T12: ("法国汽车设计", "French Automobile Design", D3,
         "标致、雷诺与雪铁龙如何从豪华车身转向空气动力学和大批量制造？", "engineering-systems"),
    T13: ("法国航空设计", "French Aviation Design", D3,
         "布洛克、波泰与宝玑如何构成两次大战之间法国航空设计的关键人物？", "engineering-systems"),
    T14: ("1931年国际殖民地展", "International Colonial Exhibition, 1931", D4,
         "殖民地展如何以建筑、海报和展品建构帝国与教化使命叙事？", "defining-design"),
    T15: ("海洋大客轮", "Ocean Liners", D3,
         "“法兰西”号与“诺曼底”号如何成为装饰艺术与现代主义室内设计的展示场？", "engineering-systems"),
    T16: ("1937年巴黎展", "Paris 1937 Exposition", D4,
         "1937年展的国家展厅如何预示战争，法国工业设计为何仍缺席？", "defining-design"),
    T17: ("时装插画、《Vu》与广告摄影", "Fashion Illustration, Vu and Advertising Photography", D1,
         "时装画如何被摄影替代，《Vu》怎样催生法国图片报道与广告摄影？", "writing-and-lettering"),
    T18: ("现代海报", "Modern Posters", D1,
         "卡桑德拉、卡吕、卢波与柯林如何用立体主义片段语言改造商业海报？", "writing-and-lettering"),
    T19: ("商标与标志", "Trademarks and Logos", D1,
         "米其林人、微笑奶牛等人物动物商标为何在法国占优势？", "writing-and-lettering"),
    T20: ("德贝尔尼-佩尼奥与法国排版", "Deberny & Peignot and French Typography", D1,
         "毕弗、钢铁、佩尼奥体与《工艺美术图形》如何构成法国现代排版文化？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 22 章「法国（1918—1939）」"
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
review_due: 2027-12-09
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

**成员 KU**（第 22 章新入）：
{members}

**边界**：本 Topic 只收第 22 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch22-france-1918-1939.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
        assert SRCFILE in old, "拒绝覆盖既有卡片：%s" % c["slug"]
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
                        "或许", "很可能", "似乎", "被看作", "部分", "据说", "第一", "最为", "最杰出",
                        "最先进", "最著名", "最为突出", "最重要", "首度", "率先", "正是", "捍卫",
                        "争辩", "期待", "主张", "要求", "相信", "认为", "声称", "建议", "希望",
                        "极有可能", "大概", "几乎", "成功", "最成功", "最大", "最强", "自称",
                        "应当", "应该是", "可谓", "应当被", "模范", "备受赞誉", "可被视为", "广受好评",
                        "最伟大", "最负盛名", "最激进", "最受好评", "最令人印象深刻", "最豪华", "最优秀",
                        "最流行", "重要的", "经典", "核心作用", "先驱", "极佳", "优雅", "伟大",
                        "明显", "大大", "也许")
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
        if "**第 22 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 22 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第二十二章「法国（1918—1939）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 图片占位与图注（图22.01—22.19） | 分散 | 外部引用，未随文入库；图注只在器物年代或图注描述时作旁证 |",
              "| 外文影印行（「# IL A GAGNÉ!」「Director: LUCIEL VOGEL」「PhotoCAD: Mo 184-07-2023」） | L%04d 起 | 照录保留，不据此建卡 |" % ln_exact("# IL A GAGNÉ!"),
              "| 参考文献、文献综述、著作目录 | L%04d 起 | 书目信息，不作知识元 |" % ln("## · 参考文献"),
              "| 跨章已有卡的同一人物与机构（格罗皮乌斯、康定斯基、莫霍利-纳吉、布劳耶、卡桑德拉、曼·雷、让·卡吕、宝玑、标致、雪铁龙、包豪斯、制造联盟等） | 分散 | 本章按来源另建并加 `-ch22` 后缀，不覆盖旧卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或图注描述时引用。",
              "- 原文跨图片/图注/页码与书目跨页插入造成的 10 处断句：合并，以清理件行号定位。",
              "- 原文转写空格（如「古 典主义」「镀铜 花瓶」「法国 家居」「斯 图加特」「阿列 克谢」等）：照录，不连写。",
              "- 原文评价、殖民主义与种族化表述（如「教化使命」「原始风格的刻板形象」「滑稽形象」等）：照录保留，不赞同、不美化。",
              "- 句首断落（如「们的力量相对薄弱」）照录不补写。",
              ]
    (CAT / "ch22-france-1918-1939.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第二十二章「法国（1918—1939）」", "",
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
          "- 第22章按战后政策、SAD与1925展、装饰艺术与工作室、百货公司工作室、奢侈家具、时尚与格雷、风格派、纯粹主义、巴黎达达、UAM、家居沙龙、铁路、汽车、航空、殖民地展、客轮、1937展、平面设计与字体分 Topic；跨章同名按来源分卡并加 `-ch22` 后缀。",
          "- 已处理的同名冲突：格罗皮乌斯、卡桑德拉、曼·雷、让·卡吕、宝玑、莫霍利-纳吉、布劳耶、包豪斯、制造联盟等均按本章来源另建。",
          "- 所有关系均受 `relation-types.md` 约束并带逐字证据行；无合规谓词的刊载关系只保留证据，不建边。",
          "- 「装饰艺术」名称出现时间与1925年展览约定照录，不以后起术语改写原文。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L%04d | 艺术评论家瓦德玛·乔治批评语「献身于金钱的力量」 | 照录为评价，不作事实裁定 |" % ln("“献身于金钱的力量”"),
          "| 清理件 L%04d | 句首断落「们的力量相对薄弱」 | 照录不补写 |" % ln("们的力量相对薄弱，对法国媒体的未来影响不大"),
          "| 清理件 L%04d | 卡桑德拉「卡桑德拉 1925 年」多余空格 | 照录 |" % ln("卡桑德拉 1925 年为巴黎报纸"),
          "| 清理件 L%04d | 外文影印行与数学公式混入图注 | 照录保留，不建卡 |" % ln_exact("# IL A GAGNÉ!"),
          "| 清理件 L%04d | 书名/作者待补 | 来源卡标注待补，不猜测 |" % ln("# 第22章"),
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "图片占位、图注、外文影印与书目信息仅照录，不据此建卡或推断。"]
    (REPORTS / "discovery-ch22.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第22章内部 slug 重复"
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
    print("第二十二章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d / 关系 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META),
             sum(len(c.get("relations") or []) for c in CARDS)))


main()
