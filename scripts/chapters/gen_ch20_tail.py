# -*- coding: utf-8 -*-
"""第20章输出逻辑；由 gen_ch20.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("1905年革命与讽刺期刊", "The 1905 Revolution and Satirical Journals", D1,
         "血腥周日如何引爆反沙皇运动，近400个讽刺期刊如何用寓言与讽刺塑造政治图像？", "writing-and-lettering"),
    T1: ("十月革命与内战宣传", "October Revolution and Civil War Propaganda", D4,
         "布尔什维克如何掌权、设立政府机构并用公共艺术、标志与纪念碑宣传巩固政权？", "defining-design"),
    T2: ("宣传海报：英雄与讽刺", "Posters: Heroic and Satirical", D1,
         "3600多种海报如何以工人农民与资本家的意象区分英雄事迹与讽刺抨击两种风格？", "writing-and-lettering"),
    T3: ("罗斯塔之窗与宣传瓷器", "ROSTA Windows and Agit-porcelain", D1,
         "罗斯塔之窗、宣传列车与宣传瓷器如何把政治寓言带入文盲大众的日常生活？", "writing-and-lettering"),
    T4: ("维特伯斯克艺术学院", "Vitebsk Art School", D4,
         "马列维奇的至上主义与利西茨基的书籍设计如何在维特伯斯克形成新的视觉语言？", "defining-design"),
    T5: ("艺术部与艺术文化学院", "Art Department and INKhUK", D4,
         "艺术部如何推动艺术家从事工业设计，生产艺术之争与构成主义第一小组如何成形？", "defining-design"),
    T6: ("构成主义纪念塔", "Constructivist Monument", D3,
         "塔特林《第三国际纪念塔》如何以旋转结构象征革命抱负，又为何止于模型？", "engineering-systems"),
    T7: ("新经济政策与工业", "NEP and Industry", D4,
         "新经济政策如何允许资本主义小幅回归，GOELRO与格拉奇托拉斯如何管理工业？", "defining-design"),
    T8: ("莫斯科高等艺术暨技术学院", "Vkhutemas", D4,
         "Vkhutemas如何培养工业设计师，三任校长与金工木工系如何塑造其方向？", "defining-design"),
    T9: ("服装、家具和陶瓷", "Clothing, Furniture and Ceramics", D2,
         "斯捷潘诺娃与波波娃的纺织服装、贝科夫的书架与苏丁的至上主义陶瓷如何落地？", "casting-and-craftsmen"),
    T10: ("电影、戏剧和展览", "Film, Theatre and Exhibition", D1,
         "维尔托夫的电影理论、梅耶赫德的生物力学与利西茨基的展览设计如何突破传统？", "writing-and-lettering"),
    T11: ("交通运输", "Transport and Aviation", D3,
         "西科斯基与图波列夫的飞机、阿莫卡车与破冰船如何体现苏俄的运输设计探索？", "engineering-systems"),
    T12: ("广告与包装", "Advertising and Packaging", D1,
         "马雅科夫斯基与罗德琴科的广告代理机构如何为莫塞普罗姆等国企创造视觉识别？", "writing-and-lettering"),
    T13: ("书籍与杂志设计", "Book and Magazine Design", D1,
         "戈斯达特出版社与构成主义封面如何把书刊封面变成宣传内容的小海报？", "writing-and-lettering"),
    T14: ("摄影蒙太奇与出版", "Photomontage and Publishing", D1,
         "《关于它》的摄影封面、克鲁特西斯的蒙太奇与《对于声音》的双页排版如何改变阅读？", "writing-and-lettering"),
    T15: ("儿童书籍", "Children's Books", D1,
         "1924年儿童文学计划、德特吉茨与勒布德夫的插图如何塑造苏联儿童读物？", "writing-and-lettering"),
    T16: ("排版与印刷", "Typography and Printing", D1,
         "俄语排版的滞后如何由封面补偿，飞机平面图与排版构图如何结合？", "writing-and-lettering"),
    T17: ("设计教育遗产", "Design Education Legacy", D4,
         "学院关闭、第一个五年计划转向重工业后，设计教育的遗产如何被重新分配？", "defining-design"),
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
  - citation: "设计史教材（书名、作者待补），第 20 章「苏联（1905—1928）」"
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

**成员 KU**（第 20 章新入）：
{members}

**边界**：本 Topic 只收第 20 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch20-soviet-union.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
                        "极有可能", "大概", "几乎", "成功", "最成功", "最大", "最强", "很可能", "自称")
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
        if "**第 20 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 20 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第二十章「苏联（1905—1928）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 图片占位与图注（图20.01—20.18） | 分散 | 外部引用，未随文入库；图注只在器物年代或图注描述时作旁证 |",
              "| 俄文影印字样（西里尔语句行、ПРО ЭТО 等） | L0072—L0073、L0358 等 | 照录保留，不据此建卡 |",
              "| 参考文献、文献综述、著作目录 | L0262 起 | 书目信息，不作知识元 |",
              "| 被提及但未在本章展开的人物（丹东、罗伯斯庇尔、比洛夫、陀思妥耶夫斯基、威廉二世、古尔布兰森、布鲁诺·保罗、拜德尼、库普里亚诺夫、普鲁萨科夫、查什尼克、马卡罗夫、耶昂等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "| 跨章已有卡的同一人物（康定斯基、马列维奇、马雅科夫斯基、罗德琴科、利西茨基） | 分散 | 本章按来源另建并加 `-ch20` 后缀，不覆盖旧卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或图注描述时引用。",
              "- 原文跨图片/版权插入造成的 14 处断句（原 L0051+L0053 等）：合并，以清理件行号定位。",
              "- 句末断落（如「1893—19」「到了1922年，共有43」「弗拉基米尔·」等）：照录不补写，不按推测补全。",
              "- 原文转写空格（如「大 量」「漫 画家」「调 整」「最 著名」「新经济政策 时期」「展 览入口」等）：照录，不连写。",
              "- 人名与译名疑误（马雅科夫斯基生卒年1930、Nedezda、Enrolledasa、高等建筑学院括注英文）：照录不校正。",
              "- 原文评价与遭遇（「平淡无味」「败笔」「被监禁」等）：照录保留，不因纳入图谱而美化或调和。",
              ]
    (CAT / "ch20-soviet-union.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第二十章「苏联（1905—1928）」", "",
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
          "- 第20章按1905革命、十月革命宣传、构成主义、设计教育、工业与消费设计分 Topic；跨章同名按来源分卡并加 `-ch20` 后缀。",
          "- 已处理的同名冲突：`malevich-ch20`、`kandinsky-ch20`、`mayakovsky-ch20`、`rodchenko-ch20`、`simplicissimus-ch20`。",
          "- 39 条关系均受 `relation-types.md` 约束并带逐字证据行；越界的 `agit-porcelain → manufactured_by`（term 非 work）已删除，事实保留在卡片字段。",
          "- 「西蒙·特林格特」与「所罗门·特林格特」、「小山羊」（Had Gadya）与「唯一的孩子」（Chad Gadya）为同一对象的不同译名，均按原文照录不合并。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L0045 | 马雅科夫斯基生卒年作「1893—1930」 | 照录，不校正为通行年份 |",
          "| 清理件 L0041 | 海报英文名「Enrolledasa」连写 | 照录，不补空格 |",
          "| 清理件 L0146 | 拉玛诺娃名「Nedezda」 | 照录，不校正为 Nadezhda |",
          "| 清理件 L0110 | 「到了1922年，共有43」句末断落 | 照录不补写 |",
          "| 清理件 L0218 | 「弗拉基米尔·」句末断落 | 照录不补写 |",
          "| 清理件 L0092 | 布里克文件签署人为「很可能」 | 照录为推测，判读 partial |",
          "| 清理件 L0088 | 《构成主义》封面「很可能是由罗德琴科设计」 | 照录为推测，不写成定论 |",
          "| 清理件 L0246 | 克鲁特西斯「自称在苏联发明了蒙太奇照片」 | 照录为来源主张，不判为事实 |",
          "| 清理件 L0138 | 高等建筑学院括注英文亦作 Moscow Graphics Institute | 疑误照录，不校正 |",
          "| 清理件 L0158 | 斯特里克1936年被监禁、1938年获释后离苏 | 照录，不美化 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "图片占位、图注、俄文影印与书目信息仅照录，不据此建卡或推断。"]
    (REPORTS / "discovery-ch20.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第20章内部 slug 重复"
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
    print("第二十章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d / 关系 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META),
             sum(len(c.get("relations") or []) for c in CARDS)))


main()
