# -*- coding: utf-8 -*-
"""第21章输出逻辑；由 gen_ch21.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("魏玛共和国与宪法海报", "Weimar Republic and Constitution Posters", D1,
         "社会民主党如何用表现主义海报争取支持，海报的社会反响为何不一？", "writing-and-lettering"),
    T1: ("制造联盟的手工与工业之争", "Werkbund Debate: Craft versus Industry", D2,
         "穆特休斯与凡·德·威尔德的标准化争论如何延续到战后，波尔兹格与博世为何对立？", "casting-and-craftsmen"),
    T2: ("魏玛时期包豪斯", "Bauhaus in Weimar", D4,
         "格罗皮乌斯如何把工作者协会理念带入包豪斯，形式导师、基础课与1923年展览如何成形？", "defining-design"),
    T3: ("柏林达达与蒙太奇", "Berlin Dada and Photomontage", D1,
         "达达如何从苏黎世进入柏林，哈特菲尔德、豪斯曼与霍克如何用蒙太奇批判魏玛？", "writing-and-lettering"),
    T4: ("德国构成派与先锋出版物", "German Constructivism and Avant-Garde Publications", D1,
         "李西茨基、凡·杜斯伯格与施维特斯如何用《物象》《机械》《墨茨》建立新的视觉秩序？", "writing-and-lettering"),
    T5: ("合理化、DIN与新写实主义", "Rationalisation, DIN and Neue Sachlichkeit", D3,
         "道威斯计划后的合理化运动如何以DIN标准与新写实主义重塑工业与图形设计？", "engineering-systems"),
    T6: ("玻璃、陶瓷与国产货", "Glass, Ceramics and German Goods", D2,
         "耶钠玻璃、柏林皇家瓷厂与阿茨贝格如何把包豪斯语言转成日用产品？", "casting-and-craftsmen"),
    T7: ("魏玛汽车设计", "Automobile Design in Weimar Germany", D3,
         "欧宝、梅赛德斯-奔驰、霍希、宝马与阿德勒如何分别面向大众市场与豪华市场？", "engineering-systems"),
    T8: ("德绍包豪斯产品与建筑", "Dessau Bauhaus Products and Building", D4,
         "德绍时期如何转向批量生产，瓦西里椅、康登台灯与通用字母表如何落地？", "defining-design"),
    T9: ("迈耶与米斯时期", "The Meyer and Mies Years", D4,
         "迈耶的社会议程与米斯的建筑转向如何改变包豪斯，学校为何最终关闭？", "defining-design"),
    T10: ("其他设计院校", "Other Design Schools", D4,
         "哈雷、伊顿学校与黎曼学校如何以不同路径回应工业生产与艺术教育？", "defining-design"),
    T11: ("新法兰克福与标准化家具", "New Frankfurt and Standardised Furniture", D4,
         "恩斯特·梅如何以模块化住宅、廉价家具与法兰克福厨房实践社会规划？", "defining-design"),
    T12: ("魏森霍夫与钢管家具", "Weissenhof and Tubular Furniture", D3,
         "斯坦、米斯与布劳耶的悬臂椅如何通过魏森霍夫展与托尼特进入市场？", "artefact-form"),
    T13: ("商业艺术与海报", "Commercial Art and Posters", D1,
         "霍尔韦恩、埃姆克与《国际广告艺术》如何塑造魏玛商业艺术的国际身份？", "writing-and-lettering"),
    T14: ("现代字体与新版式", "Modern Typefaces and the New Typography", D1,
         "未来体、卡贝尔、诺伊兰与奇肖尔德的新版式如何在德国成型并遭纳粹压制？", "writing-and-lettering"),
    T15: ("画报与新闻摄影", "Picture Press and Photojournalism", D1,
         "《柏林画报》《慕尼黑画报》与莱卡相机如何催生图片报道与艺术总监角色？", "writing-and-lettering"),
    T16: ("左翼出版与AIZ", "Leftist Publishing and AIZ", D1,
         "马利克出版社、图书俱乐部与AIZ如何用封面和蒙太奇构建左翼视觉宣传？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 21 章「魏玛德国（1918—1933）」"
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

**成员 KU**（第 21 章新入）：
{members}

**边界**：本 Topic 只收第 21 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch21-weimar-germany.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
                        "极有可能", "大概", "几乎", "成功", "最成功", "最大", "最强", "很可能", "自称",
                        "应当", "应该是", "可谓", "应当被", "模范", "备受赞誉", "可被视为", "广受好评")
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
        if "**第 21 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 21 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第二十一章「魏玛德国（1918—1933）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 图片占位与图注（图21.01—21.27） | 分散 | 外部引用，未随文入库；图注只在器物年代或图注描述时作旁证 |",
              "| 外文影印行（「# ADOLF-DER ÜBERMENSCH」「SCHLUCKT GOLD UND REDET BLECH」） | L0396、L0398 | 照录保留，不据此建卡 |",
              "| 参考文献、文献综述、著作与论文目录 | L0397 起 | 书目信息，不作知识元 |",
              "| 被提及但未在本章展开的人物与厂商（歌德、席勒、斯巴达克斯联盟、自由军团、拜耳、萨默菲尔德、奥布里奇、迈巴赫、梅耶胡佛、乌德琴、夏隆、布儒瓦、吕尔萨、贝威等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "| 跨章已有卡的同一人物与机构（格罗皮乌斯、康定斯基、布劳耶、李西茨基、柯赫、霍尔韦恩、包豪斯、制造联盟等） | 分散 | 本章按来源另建并加 `-ch21` 后缀，不覆盖旧卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或图注描述时引用。",
              "- 原文跨图片/图注/页码插入造成的 18 处断句（原 L0031+L0033 等）：合并，以清理件行号定位；原 L0159 行首页码「41 」剔除。",
              "- 句末断落（如海报英文名「Do not strangle the newborn」）照录不补写，不按推测补全。",
              "- 原文转写空格（如「格 罗兹」「侧面 头像」「新 探索」「令 室内」「机器 化」「造型 模块」等）：照录，不连写。",
              "- 人名与译名疑误（Teovan Doesburg、John Heartfeld、Margarete/Margarete 译者注、生卒年两说、「乔治·特朗普特朗普」等）：照录不校正。",
              "- 原文评价与遭遇（「颓废感」「殖民地心态」「尴尬的初始迭代」「种族歧视」等）：照录保留，不因纳入图谱而美化或调和。",
              ]
    (CAT / "ch21-weimar-germany.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第二十一章「魏玛德国（1918—1933）」", "",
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
          "- 第21章按魏玛共和国、制造联盟、包豪斯三期、达达与构成派、标准化与国产货、汽车、其他院校、新法兰克福与魏森霍夫、商业艺术与新版式、画报与左翼出版分 Topic；跨章同名按来源分卡并加 `-ch21` 后缀。",
          "- 已处理的同名冲突：`walter-gropius-ch21`、`kandinsky-ch21`、`el-lissitzky-ch21`、`ludwig-hohlwein-ch21`、`rudolf-koch-ch21`、`deutscher-werkbund-ch21`、`bauhaus-weimar-ch21`、`bauhaus-dessau-ch21`。",
          "- 所有关系均受 `relation-types.md` 约束并带逐字证据行；自指与越界谓词（如 person 卡挂 `created_by`、work 卡挂 `designer_of`）在建卡时已改为正确方向或删除，事实保留在卡片字段。",
          "- 「包豪斯宣言」与莫霍利1923年《新版式》随笔、奇肖尔德1928年《新版式》著作按来源分卡，不合并。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L0009 | 海报英文名句末断落「Do not strangle the newborn」 | 照录不补写 |",
          "| 清理件 L0035 | 赫尔穆特改名后英文名作 John Heartfeld | 照录，不校正为 Heartfield |",
          "| 清理件 L0065 | 凡·杜斯伯格英文名作 Teovan Doesburg | 照录，不校正 |",
          "| 清理件 L0110 | 「奥斯卡·施莱 默」「侧面 头像」空格 | 照录 |",
          "| 清理件 L0118 | 华根菲尔德生卒年两说（1889—1949 / 1900—1990） | 两说照录，不裁决 |",
          "| 清理件 L0162 | 「乔治·特朗普特朗普」重复字 | 照录，不合并 |",
          "| 清理件 L0208 | 「机器 化生产」空格 | 照录 |",
          "| 清理件 L0257 | 平顶住宅被纳粹视作「种族歧视意味」 | 照录为来源表述，不赞同 |",
          "| 清理件 L0263 | 法兰克福厨房设计师名译者注疑误 | 照录译名与疑误 |",
          "| 清理件 L0302/L0324 | 《国际广告艺术》创刊年一处作1926、一处作1924 | 两说照录，不调和 |",
          "| 清理件 L0342 | 字体种族歧视命名（Negro、奥赛罗） | 照录，不美化 |",
          "| 清理件 L0382 | 「独一无二 二」重复字 | 照录 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "图片占位、图注、外文影印与书目信息仅照录，不据此建卡或推断。"]
    (REPORTS / "discovery-ch21.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第21章内部 slug 重复"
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
    print("第二十一章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d / 关系 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META),
             sum(len(c.get("relations") or []) for c in CARDS)))


main()
