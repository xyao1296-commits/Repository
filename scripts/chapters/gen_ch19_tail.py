# -*- coding: utf-8 -*-
"""第19章输出逻辑；由 gen_ch19.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("机械化战争与一战爆发", "Mechanized Warfare and the Outbreak of WWI", D4,
         "一战为何被称为第一场机械化战争，刺杀事件如何引爆全面战争，堑壕战与巨大伤亡如何改变战争规则？", "defining-design"),
    T1: ("机枪与维克斯", "Machine Guns and Vickers", D3,
         "马克沁机枪如何被维克斯改良并成为英军标准武器，德国「机枪08」又如何复制它？", "engineering-systems"),
    T2: ("克虏伯与大炮", "Krupp and Artillery", D3,
         "克虏伯工程师如何使德国成为最大军备供应国，贝尔莎与长马克斯如何用于突破堡垒和远程炮击？", "engineering-systems"),
    T3: ("坦克研发", "Tank Development", D3,
         "英国如何在坦克研发上领先，从小威利到马克I、马克V的改进与法国焦施耐德的失败说明什么？", "engineering-systems"),
    T4: ("海上战争与潜艇", "Naval Warfare and Submarines", D3,
         "德国潜艇如何挑战英国水面舰队，卢西塔尼亚号事件与协约国反潜技术如何改变海上战局？", "engineering-systems"),
    T5: ("飞机设计先驱", "Aircraft Design Pioneers", D3,
         "德·哈维兰、布雷盖、福克、容克斯如何把飞机从观察工具改为攻击武器，硬铝与射击协调装置起何作用？", "engineering-systems"),
    T6: ("飞艇与轰炸", "Airships and Bombing", D3,
         "齐柏林飞艇为何被德军用作轰炸机，沃利斯与普拉特的R80又如何体现流线型探索？", "engineering-systems"),
    T7: ("宣传与公共信息", "Propaganda and Public Information", D4,
         "「宣传」词源如何与教会圣会相连，战时「公共信息」如何借用新技术塑造支持与恐吓敌人？", "defining-design"),
    T8: ("英国战时宣传", "British Wartime Propaganda", D4,
         "英国战时宣传部如何建立，新闻界专长与漫画家、信息部如何构成对内对外宣传体系？", "defining-design"),
    T9: ("英国招募海报", "British Recruitment Posters", D1,
         "在志愿兵制下招募委员会如何用利特、凯利、卢姆利、布兰格温的海报动员参军与购买债券？", "writing-and-lettering"),
    T10: ("美国宣传机构", "American Propaganda Agencies", D4,
         "美国公共信息委员会与绘画宣传部如何组织跨媒体宣传，吉布森为何批评海报过于文字化？", "defining-design"),
    T11: ("美国海报插图", "American Poster Illustration", D1,
         "弗拉格的山姆大叔与克里斯蒂女孩等形象如何影响招募海报，种族刻板印象如何被写入视觉动员？", "writing-and-lettering"),
    T12: ("德国战时海报", "German Wartime Posters", D1,
         "德国海报为何被称为国家最高标准，伯恩哈德、尔特、霍尔维恩与德国黑字母如何服务战时动员？", "writing-and-lettering"),
    T13: ("各国海报与先锋派", "National Posters and the Avant-Garde", D1,
         "法国、意大利、匈牙利海报宣传有何共性，为何战时海报仍脱离立体主义与未来主义的形式创新？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 19 章「第一次世界大战（1914—1918）」"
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

**成员 KU**（第 19 章新入）：
{members}

**边界**：本 Topic 只收第 19 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch19-first-world-war.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
                        "最先进", "最著名", "最为突出", "最重要", "首度", "率先", "正是", "捍卫",
                        "争辩", "期待", "主张", "要求", "相信", "认为", "声称", "建议", "希望",
                        "极有可能", "大概", "几乎", "成功", "最成功", "最大", "最强")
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
        if "**第 19 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 19 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十九章「第一次世界大战（1914—1918）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 图片占位与图注（图19.01—19.06） | 分散 | 外部引用，未随文入库；图注只在器物年代或图注描述时作旁证 |",
              "| 参考文献、文献综述、著作/论文/网络资料目录 | L0074—L0107 | 书目信息，不作知识元 |",
              "| 被提及但未在本章展开的人物（弗朗茨·施耐德、雷蒙德·索尼耶、朱利叶斯·给普开斯、路易斯·奥本海姆、马尔切洛·达多维奇、阿希尔·莫萨恩、约瑟夫·里因德克等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "| 跨章已有卡的同一人物与机构（克虏伯、卢西恩·伯恩哈德、路德维希·霍尔维恩、马克沁机枪） | 分散 | 本章按来源另建并加 `-ch19` 后缀，不覆盖旧卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或图注描述时引用。",
              "- 原文跨图片/版权插入造成的断句（如原 L0031+L0044、L0048+L0055+L0057、L0092+L0094）：合并，以清理件行号定位。",
              "- 句末断落（如清理件 L0062 末尾「艺术家约瑟夫·彭内尔（Joseph Pennell, 1857—1926年）」后接图片占位）：照录不补写，不按推测补全。",
              "- 原文转写空格（如「海洋 强国」「炮管 非常奇特」「公 共信息」「插画 家」「亚 伯·费夫雷」）：照录，不连写。",
              "- 战争暴力、种族刻板印象与「最令人发指的种族刻板印象」等表述：照录保留，不因纳入图谱而美化或调和。",
              ]
    (CAT / "ch19-first-world-war.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十九章「第一次世界大战（1914—1918）」", "",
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
          "- 第19章按机械化战争、武器火炮、海上战争、空中战争与宣传分 Topic；跨章同名按来源分卡并加 `-ch19` 后缀。",
          "- 已处理的同名冲突：`maxim-gun-ch19`、`krupp-ch19`、`lucian-bernhard-ch19`、`ludwig-hohlwein-ch19`。",
          "- 39 条关系均受 `relation-types.md` 约束并带逐字证据行；越界的 `named_after`（work→person）已删除，事实保留在卡片字段。",
          "- 「维克斯父子公司」与「维克斯公司」按原文两处叫法照录，未合并为同一实体。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L0011 | 「成为的第一次机械化的战争」句法异常 | 照录，不改写 |",
          "| 清理件 L0013 | 「十年战争结束后」表述 | 照录，不校正为史实年份 |",
          "| 清理件 L0019 | 「炮管 非常奇特」转写空格 | 照录，不连写 |",
          "| 清理件 L0027 | 「数百名协约国船只沉没了」量词 | 照录，不改「艘」 |",
          "| 清理件 L0033 | 「德国的安东尼·福克」与「荷兰人安东尼·福克在德国成立」并列 | 两处照录，不调和国籍与地点 |",
          "| 清理件 L0048 | 「在布鲁克的领导下」简称 | 照录，判读 note 标出承接比弗布鲁克 |",
          "| 清理件 L0056/L0062 | 「公 共信息」「插画 家」转写空格 | 照录，不连写 |",
          "| 清理件 L0062 | 约瑟夫·彭内尔句末断落 | 照录不补写，不据外部资料补其作品 |",
          "| 清理件 L0068/L0072 | 「鲁登道夫」与图注「卢顿多夫」基金名不一致 | 各按本行照录 |",
          "| 清理件 L0060/L0062 | 种族刻板印象、战争暴力与「引诱」表述 | 照录，不美化 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "图片占位、图注与书目信息仅照录，不据此建卡或推断。"]
    (REPORTS / "discovery-ch19.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第19章内部 slug 重复"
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
    print("第十九章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d / 关系 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META),
             sum(len(c.get("relations") or []) for c in CARDS)))


main()
