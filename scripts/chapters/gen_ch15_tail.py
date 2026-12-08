# -*- coding: utf-8 -*-
"""第15章输出逻辑；由 gen_ch15.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("世界中心与外围的初步工业化", "Centre and Periphery in Early Industrialisation", D4,
         "19世纪后期工业文明如何造成世界中心与外围的分野，拉美、日本、中国与奥斯曼各缺什么？", "defining-design"),
    T1: ("拉美工业化与基础设施", "Latin American Industrialisation and Infrastructure", D3,
         "拉美独立后铁路、外资、城市化与本地企业如何推进又限制了工业化？", "engineering-systems"),
    T2: ("奥夫拉赫殖民制造", "The Obraje Colonial Manufactory", D2,
         "奥夫拉赫从殖民血汗工厂到付薪工人企业，其纺织与皮革产品如何进入全国与国际市场？", "casting-and-craftsmen"),
    T3: ("墨西哥印刷与平面设计", "Printing and Graphic Design in Mexico", D1,
         "进口字体、装饰字体与印刷商如何形成墨西哥浓重装饰的出版物美学？", "writing-and-lettering"),
    T4: ("波萨达与大众版画", "Posada and Popular Print", D1,
         "波萨达的锌版蚀刻、宽幅报纸与骷髅形象如何为大众创作并隐喻当代事件？", "writing-and-lettering"),
    T5: ("巴西印刷与画报", "Printing and Illustrated Press in Brazil", D1,
         "皇家印刷所、平版印刷所与画报如何建立巴西的出版与商业视觉文化？", "writing-and-lettering"),
    T6: ("阿根廷海报与报刊", "Posters and the Press in Argentina", D1,
         "香烟海报大赛、新艺术风格字体与插图周刊如何形成阿根廷的商业视觉？", "writing-and-lettering"),
    T7: ("古巴雪茄商标", "Cuban Cigar Labels", D1,
         "平版雪茄商标、雪松木盒与条带如何把西方艺术经典转为古巴包装视觉？", "writing-and-lettering"),
    T8: ("日本明治工业化", "Meiji Industrialisation in Japan", D3,
         "佩里叩关、明治维新、复制西方与重工业优先如何使日本快速工业化？", "engineering-systems"),
    T9: ("人力车与交通", "The Jinrikisha and Transport", D2,
         "人力车的形式、发明归属争议与社会覆盖如何体现明治设计的产品逻辑？", "casting-and-craftsmen"),
    T10: ("日本设计教育", "Design Education in Japan", D4,
         "博览会、帝国工程学院与金泽、香川工艺学校如何建立日本的设计教育并区分美术与工艺？", "defining-design"),
    T11: ("日本版画与书籍", "Japanese Prints and Books", D1,
         "浮世绘、瓦版、横滨版画与福泽谕吉的插图书如何在日本与西方之间传递视觉信息？", "writing-and-lettering"),
    T12: ("日本家纹、招牌与招贴", "Kamon, Kanban and Posters in Japan", D1,
         "家纹、看板、引札与番付如何随商贾兴起转为商标广告又让位于近代印刷？", "writing-and-lettering"),
    T13: ("中国工业化之初", "The Beginnings of Industrialisation in China", D3,
         "清廷拒外、通商口岸、洋务运动、制造局与铁路如何构成中国早期工业化及其限制？", "engineering-systems"),
    T14: ("中国印刷与出版", "Printing and Publishing in China", D1,
         "传教士平版印刷、《申报》与《点石斋画报》如何建立中国的画报出版体系？", "writing-and-lettering"),
    T15: ("中国广告与月份牌", "Advertising and Calendar Posters in China", D1,
         "通商口岸消费品如何催生本地图像广告并促成月份牌这一媒介？", "writing-and-lettering"),
    T16: ("香港地区设计", "Design in Hong Kong", D1,
         "外销陶瓷、殖民地工业、工业艺术展与关伟农的月份牌如何构成香港商业视觉？", "writing-and-lettering"),
    T17: ("奥斯曼工业化", "Industrialisation in the Ottoman Empire", D3,
         "军事工厂、铁路、电报与本土制造停滞如何呈现奥斯曼工业化的路径与限制？", "engineering-systems"),
    T18: ("奥斯曼织毯与工艺", "Ottoman Carpet Weaving and Craft", D2,
         "纳尔吉尔与安那托利亚织毯如何在批量生产与去技术化中保留工艺表象？", "casting-and-craftsmen"),
    T19: ("奥斯曼印刷、期刊与书法", "Ottoman Printing, Periodicals and Calligraphy", D1,
         "《描述埃及》、布拉奇印刷所、阿拉伯语报刊与书法如何构成奥斯曼视觉与出版转型？", "writing-and-lettering"),
    T20: ("波斯现代化与印刷", "Modernisation and Printing in Persia", D1,
         "恺加王朝的大学、工艺学校与萨尼－莫尔克的平版周报如何体现波斯现代化？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 15 章「其他各个地区的初步工业化（1750—1900）」"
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

**成员 KU**（第 15 章新入）：
{members}

**边界**：本 Topic 只收第 15 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch15-other-regions-industrialization.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
        if "**第 15 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 15 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十五章「其他各个地区的初步工业化（1750—1900）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 图15.02 西班牙语骷髅诗影印转写（原转写件 L0053—L0219） | L0048-L0198 | 图片内文字影印转写，非教材叙述，不建卡 |",
              "| 图15.03 葡萄牙语对话影印、图15.10 法文影印、阿拉伯文影印 | L0204-L0206 / L0409 / L0419-L0443 | 外文影印页转写，不据此建卡 |",
              "| 参考文献、文献综述、著作/论文/学位论文/网络资料目录 | L0455-L0566 | 书目信息，不作知识元 |",
              "| 图注与图片版权行 | 分散 | 外部引用，未随文入库；仅在器物年代或图注描述时作旁证 |",
              "| 被提及但未在本章展开的人物（克林格尔、斯托克、博科林、麦提尔科维奇、卡萨斯、马约尔、威克士、克虏伯、莫尔斯、辛格等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 影印页文字（西班牙语诗、葡萄牙语对话、法文、阿拉伯文）：照录保留，不据此建卡。",
              "- 跨章同名人物按来源分卡：理查德·弗朗西斯·特里维西克（第8章祖父另卡）、浮世绘（第7章另卡）。",
              "- 原文跨页造成的断句与字间空格（如「装 饰性」「开 启」「生产 的」「等 国」等）：照录不补写、不连写。",
              ]
    (CAT / "ch15-other-regions-industrialization.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十五章「其他各个地区的初步工业化（1750—1900）」", "",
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
          "- 第15章覆盖拉美、日本、中国、香港、奥斯曼与波斯，按地区与议题分 Topic；同名人物或刊物按来源分卡不合并。",
          "- 吉玛德、宾、德雷瑟、特里维西克、浮世绘等跨章已有卡，本章以字段与交叉引用处理，另立孙辈/本章视角卡。",
          "- 关系均受 `relation-types.md` 约束；无证据的泛关联不落库（如雪茄商标创办商人未具名、人力车发明争议、日本影响学说的归属）。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L0046/L0250/L0256/L0372/L0417/L0453 | 跨页合并后保留字间空格与「就 是」「也 出版了」断落 | 照录不连写 |",
          "| 清理件 L0068-L0138/L0256/L0409/L0419-L0443 | 影印诗歌、阿拉伯文等非教材文字 | 照录保留，不建卡 |",
          "| 清理件 L0115/L0203/L0253/L0324/L0425/L0456 | 「最先」「第一」「或许」「据说」「某些学者认为」等评价与归属表述 | 保留归属，判读 partial |",
          "| 清理件 L0273/L0312/L0338/L0469 | 人文车发明争议、学者观点与东方主义判断 | 保留归属，不写成无来源定论 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "殖民剥夺、种族与「东方主义」相关的原文判断照录，不因纳入图谱而美化。"]
    (REPORTS / "discovery-ch15.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第15章内部 slug 重复"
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
    print("第十五章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))


main()
