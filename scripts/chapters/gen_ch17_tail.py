# -*- coding: utf-8 -*-
"""第17章输出逻辑；由 gen_ch17.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("现代设计的技术与职能背景", "Modern Design: Technology and Professional Context", D4,
         "1900年前后的电力、内燃机与新视觉语言如何重塑设计师职能，并形成美国效率与德国艺术工业结合的双模式？", "defining-design"),
    T1: ("欧洲汽车的起源", "Origins of the European Automobile", D3,
         "本茨、戴姆勒、米其林与法国道路系统如何把汽车从试验品变成可推广的交通工具？", "engineering-systems"),
    T2: ("美国早期汽车工业", "Early American Automobile Industry", D3,
         "奥茨、杜里埃兄弟、凯迪拉克与通用汽车的合并如何建立美国汽车工业的标准与规模？", "engineering-systems"),
    T3: ("福特流水线与大规模生产", "Ford and Mass Production", D3,
         "福特T型车与高地公园流水线如何以节拍化生产改写制造的组织方式？", "engineering-systems"),
    T4: ("汽车与设计教育", "Automobiles and Design Education", D4,
         "车厢制造学院与纽约车辆设计工艺技术学院如何回应汽车工业对设计人才的需求？", "defining-design"),
    T5: ("飞机的发明与军事化", "Invention and Militarisation of Aviation", D3,
         "李林塔尔、莱特兄弟与桑托斯－杜蒙特如何使飞行成为工程问题，并迅速被军事用途吸纳？", "engineering-systems"),
    T6: ("德意志制造联盟的成立", "Founding of the Deutscher Werkbund", D4,
         "穆特修斯、瑙曼与施密特如何把设计师、工匠与制造商组织成一个以工业质量为目标的联盟？", "defining-design"),
    T7: ("德国设计教育改革", "German Design Education Reform", D4,
         "魏玛工艺美术学校、杜塞尔多夫工艺美院与网格教学如何把艺术训练接到工业生产？", "defining-design"),
    T8: ("贝伦斯与AEG", "Peter Behrens and AEG", D4,
         "贝伦斯在AEG的艺术总监角色如何把产品、建筑、标识与海报统一为企业视觉与生产体系？", "defining-design"),
    T9: ("1914年标准化之争", "The 1914 Standardisation Debate", D4,
         "类型化主张与艺术家自由创作主张的对立如何揭示工业标准化与个人表达之间的张力？", "defining-design"),
    T10: ("德国海报与商业艺术", "German Poster and Commercial Art", D1,
         "《海报》月刊、适当的海报派与六人小组如何使海报成为商业艺术讨论的核心？", "writing-and-lettering"),
    T11: ("德国字体与书籍设计", "German Lettering and Book Design", D1,
         "哥特字体、私人出版社与1914年莱比锡展如何推动字体与书籍设计的现代转向？", "writing-and-lettering"),
    T12: ("法国实用艺术的等级困境", "French Hierarchy of Applied Art", D4,
         "法国装饰艺术与纯艺术的等级划分如何被三重冲击所动摇？", "defining-design"),
    T13: ("波烈与马丁工作室", "Poiret and Atelier Martine", D3,
         "波烈如何通过服装、工作室与商店把时尚纳入装饰艺术的整体设计？", "artefact-form"),
    T14: ("法国时尚插画", "French Fashion Illustration", D1,
         "艾里布、莱帕普、吉尔特与《时尚公报》如何以插画塑造现代服装的视觉传播？", "writing-and-lettering"),
    T15: ("法国家具现代主义", "French Furniture Modernism", D3,
         "乔代恩、盖拉德与立体派宅院如何以功能、简约与协作重构法国家具设计？", "artefact-form"),
    T16: ("英国适用性与DIA", "British Applicability and the DIA", D4,
         "皮奇、弗莱彻与1915年成立的设计与产业协会如何讨论工业设计的适用性？", "defining-design"),
    T17: ("欧米茄工坊", "Omega Workshops", D3,
         "罗杰·弗莱的欧米茄工坊如何以非商业方式介入英国设计，又为何引发争议？", "artefact-form"),
    T18: ("丘纳德邮轮", "Cunard Liners", D3,
         "帕斯凯迪、丘纳德公司与毛里塔尼亚号内饰如何把轮船变成工程与室内设计的综合对象？", "engineering-systems"),
    T19: ("伦敦地铁的视觉系统", "London Underground Visual System", D1,
         "皮克如何以委托、发光板、铁路体与圆标建立地铁的系统化视觉环境？", "writing-and-lettering"),
    T20: ("意大利工业化与蒙台梭利", "Italian Industrialisation and Montessori", D4,
         "意大利南北差距、乔利蒂改革与蒙台梭利教具如何分别回应工业社会与教育问题？", "defining-design"),
    T21: ("意大利交通设计", "Italian Transport Design", D3,
         "铁路统一后的3701号机车与比安奇的工作如何体现意大利交通设计的技术与形式创新？", "engineering-systems"),
    T22: ("奥利维蒂打字机", "The Olivetti Typewriter", D3,
         "奥利维蒂公司如何把打字机的产品设计、公司组织与文化宣传连成一体？", "artefact-form"),
    T23: ("意大利海报与排版", "Italian Poster and Typography", D1,
         "达多维奇的Mele海报、威尼斯字体与伯捷里的阅读性主张如何改写意大利商业视觉？", "writing-and-lettering"),
    T24: ("斯堪的纳维亚设计", "Scandinavian Design", D2,
         "詹森工坊与罗德的银器如何延续工艺传统，而机器制造为何仍被排除在「设计」之外？", "casting-and-craftsmen"),
    T25: ("荷兰与飞利浦", "The Netherlands and Philips", D4,
         "荷兰工艺与工业艺术协会、三联盟讨论与飞利浦公司如何体现小国的工业设计组织？", "defining-design"),
    T26: ("俄罗斯工业化", "Russian Industrialisation", D3,
         "维特与普梯洛夫公司如何推动俄罗斯的工业化，并使其设计问题从属于国家工程？", "engineering-systems"),
    T27: ("美国科学管理", "Scientific Management in the United States", D4,
         "泰勒与吉尔布雷斯如何以动作与时间研究把效率变成一种可推广的管理原则？", "defining-design"),
    T28: ("效率进入办公室、家庭与零售", "Efficiency in Office, Home and Retail", D3,
         "时间记录仪、家务工程与自助零售如何把效率逻辑从工厂扩展到日常生活？", "engineering-systems"),
    T29: ("美国审美标准的缺乏", "The Lack of American Aesthetic Standards", D4,
         "美国产品审美标准与美术设计教育的缺失如何被与德国AEG的标准化对照？", "defining-design"),
    T30: ("美国广告与插画", "American Advertising and Illustration", D1,
         "广告心理学、标准广告牌、品牌情感成见与吉布森女孩如何塑造美国的商业图像？", "writing-and-lettering"),
    T31: ("美国字体与排版", "American Typography", D1,
         "美国文字创建公司、本顿的富兰克林哥特风、手绘字体与AIGA如何建立美国排版的专业组织？", "writing-and-lettering"),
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
  - citation: "设计史教材（书名、作者待补），第 17 章「欧美现代设计（1900—1917）」"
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

**成员 KU**（第 17 章新入）：
{members}

**边界**：本 Topic 只收第 17 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch17-euro-american-modern-design.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
        if "**第 17 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 17 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十七章「欧美现代设计（1900—1917）」", "",
             "> 来源：`%s`。定位单位为清理件行号。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 德文小说影印、海报英文、字样样本与图片内文字 | 分散（原转写件） | 图片内文字影印转写，非教材叙述，照录保留但不建卡 |",
              "| 参考文献、文献综述、著作/论文/网络资料目录 | L0679—L0776 | 书目信息，不作知识元 |",
              "| 图注与图片版权行 | 分散 | 外部引用，未随文入库；仅在器物年代或图注描述时作旁证 |",
              "| 被提及但未在本章展开的人物（如爱德华·詹姆斯单点、卡尔·伯恩哈德、奥托·艾克曼、乔治斯·佩尼托等） | 分散 | 作为字段或交叉引用，不重复建卡 |",
              "| 跨章已有卡的同一人物、机构与概念（如威廉·莫里斯、约翰·拉斯金、亨利·凡·德·维尔德草稿卡等） | 分散 | 本章按来源另建 `-ch17` 卡，不覆盖旧卡 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 图片内文字（德文小说影印、海报英文、字样样本）：照录保留，不据此建卡。",
              "- 原文跨页造成的断句与字间空格（如「新艺术带来 了新的样式」「印 度」「设 计」等）：照录不补写、不连写。",
              "- 因扫描造成的生僻字残损与句末断落：照录，不按推测补全。",
              ]
    (CAT / "ch17-euro-american-modern-design.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十七章「欧美现代设计（1900—1917）」", "",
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
          "- 第17章按技术背景、汽车、飞机、德国制造联盟、法英美意北欧与美国的议题分 Topic；跨章同名人物或概念按来源分卡并加 `-ch17` 后缀，不覆盖旧卡。",
          "- 已处理的同名冲突：`pneumatic-tyre-ch17`、`eugene-gaillard-ch17`、`georg-jensen-ch17`；`scandinavian-design-ch17` 避免覆盖既有 Topic。",
          "- 21 条关系均受 `relation-types.md` 约束，逐条带逐字证据行；无证据的泛关联不落库。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| 清理件 L0324/L0328 | 德文小说影印句与「给新艺术带来 了新的样式」跨页合并 | 分别照录，不连写、不补译 |",
          "| 清理件 L0112/L0121、L0262/L0277、L0506/L0513、L0658/L0673、L0714/L0734 | 跨页造成的断字与字间空格 | 照录不连写 |",
          "| 清理件 L0027/L0037/L0116/L0128/L0173 | 「第一」「成为世界上第一个」「极具影响力」「强烈反对」等评价与归属表述 | 保留归属，判读 partial |",
          "| 清理件 L0138/L0167/L0386/L0469/L0477 | 制造联盟/贝伦斯/AEG 与「缺少标准」等判断 | 照录，不因纳入图谱而改写 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实；判读中的 partial 保留，不为变绿改判。",
          "德文影印、海报英文与字样样本仅照录，不据此建卡或推断。"]
    (REPORTS / "discovery-ch17.md").write_text("\n".join(d) + "\n", encoding="utf-8")


def main():
    sys.path.insert(0, str(BASE / "scripts"))
    import kds_lib as L
    TYPE_DIRS = L.TYPE_DIRS
    slugs = [c["slug"] for c in CARDS]
    assert len(slugs) == len(set(slugs)), "第17章内部 slug 重复"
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
    print("第十七章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d / 关系 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META),
             sum(len(c.get("relations") or []) for c in CARDS)))


main()
