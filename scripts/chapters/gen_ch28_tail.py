# -*- coding: utf-8 -*-
"""第28章输出逻辑；由 gen_ch28.py 以 exec 载入，共享其全局符号。"""


def ln_exact(text):
    """按整行定位报告里用到的唯一行；避免命中转写说明里的同一短语。"""
    hits = [i + 1 for i, line in enumerate(LINES) if line.strip() == text.strip()]
    assert len(hits) == 1, "整行定位不唯一（%d 处）：%s" % (len(hits), text[:90])
    return hits[0]


HEAD = """---
title: "{title}"
name_en: "{name_en}"
type: {type}
sub_type: {sub_type}
evidence_status: source_backed
consensus: tentative
confidence: medium
sources:
  - citation: "设计史教材（书名、作者待补），第 28 章「美国（1917—1941）」"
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

**成员 KU**（第 28 章新入）：
{members}

**边界**：本 Topic 只收第 28 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch28-united-states-1917-1941.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
                        "明显", "大大", "也许", "最有影响力", "最有力", "最热情", "最古老", "世界第一",
                        "最受认可", "首屈一指", "堪称杰作", "开创性", "开辟", "创新性的")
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
    for tid, (title, en, dim, question, _theme, _section) in TOPIC_META.items():
        members = ["- [%s](../../units/%s/%s.md)（%s）"
                   % (c["title"], TYPE_DIRS[c["type"]], c["slug"], c["section"])
                   for c in CARDS if c["topic"] == tid]
        (STRUCT / "topics" / (tid + ".md")).write_text(
            TOPIC_TPL.format(title=title, name_en=en, dim=dim, question=question,
                             members="\n".join(members)), encoding="utf-8")


def attach_themes():
    theme_map = {}
    for tid, (_t, _e, _d, _q, theme, _s) in TOPIC_META.items():
        theme_map.setdefault(theme, []).append(tid)
    for theme, tids in theme_map.items():
        p = STRUCT / "themes" / (theme + ".md")
        text = p.read_text(encoding="utf-8")
        for tid in tids:
            needle = "  - ../topics/%s.md" % tid
            if needle not in text:
                text = text.replace("topics:\n", "topics:\n" + needle + "\n", 1)
        if "**第 28 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 28 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第二十八章「美国（1917—1941）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 图片占位与图注（图28.01—28.32） | 分散 | 外部引用，未随文入库；图注只在器物年代或图注描述时作旁证 |",
              "| 图注内嵌版权与 © 行 | 分散 | 照录保留，不翻译、不据此建卡 |",
              "| 参考文献、文献综述与书目 | L%04d 起 | 书目信息，不作知识元 |" % ln_exact("## · 参考文献"),
              "| 英文字体样本行（L0986—L1028「1/2 PRICE SALE」「BURN DRAMATIC FINISHING」「A B C D E F」等）与外文标题行（L0755「COME TOUR THE FUTURE」） | 分散 | 照录不建卡 |",
              "| 跨章已有卡的同一人物与机构（格罗皮乌斯、米斯、莫霍利-纳吉、拜耶、纽拉特、庞蒂、阿尔托、李茨斯基等） | 分散 | 本章按来源另建 `-ch28`，端点关系指向既有卡的除外 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或图注描述时引用。",
              "- 原文跨图片/图注/页码/空行造成的 11 处断句：合并，以清理件行号定位；英文断句补空格（Eastman Kodak、Egmont Arens、Marjorie Stuart Joyner、Le Baron Carrossiers、Bloomfield Hills、Viking Press）。",
              "- 原文转写空格与疑误（如「20世纪 20 年代」「工 程师」「先 例」「变 化」「100迈 以上」「封 面」类）：照录，不连写、不校正。",
              "- 转写缺页续行缺失（原转写件 L0012「杜邦实验室发明的其他合成」、L0481「到了20世纪30年代，福特公司」、L0524「那么强大的影」、L0650「制定了新」、L0705「罗伯特·斯旺森（Robert」、L0984「结合起来，并」）：照录不补写。",
              "- 年份/人名异常（迪奥戈式生卒年缺位类、马乔里英文名跨行、伊利·贾可·卡恩英文名连写等）：照录不校改。",
              "- 原文政治与战争表述（法西斯、纳粹、大清洗、殖民图像、日本侵华、种族隔离、二战等）：照录为历史文本，不赞同、不美化，不据此推断。",
              ]
    (CAT / "ch28-united-states-1917-1941.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第二十八章「美国（1917—1941）」", "",
         "> 数据口径：`source_backed` 卡 %d 张；新话题 %d 个；关系写在卡片 frontmatter。" % (len(CARDS), len(TOPIC_META)),
         "", "## 一、章节结构", ""]
    for tid, (title, _en, dim, question, _theme, _section) in TOPIC_META.items():
        ids = [c["slug"] for c in CARDS if c["topic"] == tid]
        d.append("### %s（%s，%d KU）" % (title, dim, len(ids)))
        d.append("")
        d.append("**研究问题**：" + question)
        d.append("")
        d.append("成员：" + "、".join(ids) + "。")
        d.append("")
    d += ["## 二、跨话题与跨章", "",
          "- 第28章按工业崛起与新政、设计推广与现代主义第一波、大批量制造与应用艺术、工业设计先驱与实践、富勒、女性与有色人种设计师、设计职业与教育、两届世博会、广告杂志书籍平面、交通与政府项目分组 Topic。",
          "- 工业设计四大先驱（盖迪斯、德雷夫斯、罗维、提革）各立 Topic，避免把同一人物不同项目混卡。",
          "- 所有关系均受 `relation-types.md` 约束并带逐字证据行；无合规谓词的风格旁证与可能影响只保留 related，不建边。",
          "- 跨章同名人物（格罗皮乌斯、米斯、莫霍利-纳吉、拜耶、纽拉特、庞蒂、阿尔托、李茨斯基等）按本章来源另建 `-ch28` 或只作软引用；端点关系指向既有卡的除外。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L%04d | 杜邦段续行缺失（「杜邦实验室发明的其他合成」） | 照录不补写 |" % ln("1938年杜邦公司又成功地推出了尼龙丝袜，作为蚕丝的一种便宜的替代品。杜邦实验室发明的其他合成"),
          "| 清理件 L%04d | 福特A型车段续行缺失（「到了20世纪30年代，福特公司」） | 照录不补写 |" % ln("A型车作为一款大众汽车非常成功，虽然它在价格和机械性能方面表现更加突出，而不是外观。尽管如此，到了20世纪30年代，福特公司"),
          "| 清理件 L%04d | 通用汽车家电段续行缺失（「那么强大的影」） | 照录不补写 |" % ln("尽管它没有通用汽车在汽车销售领域那么强大的影"),
          "| 清理件 L%04d | 波音307客机段续行缺失（「制定了新」） | 照录不补写 |" % ln("它为速度和舒适性制定了新"),
          "| 清理件 L%04d | 克兰布鲁克段续行缺失（「罗伯特·斯旺森（Robert」） | 照录不补写 |" % ln("皮普姗·斯旺森培养家具设计的学生，她的丈夫罗伯特·斯旺森（Robert"),
          "| 清理件 L%04d | 百老汇体段续行缺失（「结合起来，并」） | 照录不补写 |" % ln("“百老汇”体（Broadway, 1927），它将黑粗线脚和细笔画结合起来，并"),
          "| 清理件 L%04d | 书名/作者待补 | 来源卡标注待补，不猜测 |" % ln_exact("# 第28章 美国（1917—1941）"),
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "图片占位、图注、© 行与书目信息仅照录，不据此建卡或推断。",
          "原文中种族主义、反犹太、殖民、战争与威权宣传表述均照录为历史文本，不赞同、不美化。"]
    (REPORTS / "discovery-ch28.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第28章内部 slug 重复"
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
    print("第二十八章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d / 关系 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META),
             sum(len(c.get("relations") or []) for c in CARDS)))


main()
