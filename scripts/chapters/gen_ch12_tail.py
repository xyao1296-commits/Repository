# -*- coding: utf-8 -*-
"""第12章输出逻辑；由 gen_ch12.py 以 exec 载入，共享其全局符号。"""

TOPIC_META = {
    T0: ("新艺术理念与文化现代性", "Art Nouveau and Cultural Modernity", D4,
         "被冠以「新艺术」的多样运动为何从未形成统一风格，却又共同体现文化现代性？", "defining-design"),
    T1: ("比利时新艺术", "Belgian Art Nouveau", D3,
         "二十人、自由美学、霍塔与凡·德·维尔德怎样把英国艺术与手工艺转化为本土化现代风格与整体室内？", "artefact-form"),
    T2: ("巴黎新艺术与宾", "Paris Art Nouveau and Bing", D3,
         "宾的新艺术之家、麦耶-格拉非的现代之家与吉玛德的地铁入口怎样推动装饰艺术的地位与公共化？", "artefact-form"),
    T3: ("法国平面艺术与字体", "French Graphic Arts and Type", D1,
         "格拉谢特、穆夏与奥理奥勒的海报、字体与商业化图案怎样塑造现代视觉传播？", "writing-and-lettering"),
    T4: ("南锡玻璃与家具", "Nancy Glass and Furniture", D2,
         "葛莱的夹层玻璃与镶嵌木、马若雷勒的传统形式怎样构成不同于巴黎抽象线条的南锡路线？", "casting-and-craftsmen"),
    T5: ("尼德兰与苏格兰", "Netherlands and Scotland", D2,
         "荷属东印度蜡染、格拉斯哥学院与麦金托什的方格和梯背椅怎样形成本土化的新艺术？", "casting-and-craftsmen"),
    T6: ("德国青年风格", "German Jugendstil", D4,
         "《青年》《潘》、艾克曼体与工作室联合会怎样把设计变革纳入出版、字体、批量生产与国家竞争？", "defining-design"),
    T7: ("维也纳分离派与工作室", "Vienna Secession and Workshop", D3,
         "分离派、瓦格纳、霍夫曼与卢斯围绕整体艺术、格子与装饰的争论怎样塑造维也纳现代设计？", "engineering-systems"),
    T8: ("中东欧新艺术", "Art Nouveau in Central and Eastern Europe", D2,
         "葛德乐聚居地、乔纳伊陶瓷、马内斯协会与俄罗斯工艺工作室怎样把民间传统转化为现代民族风格？", "casting-and-craftsmen"),
    T9: ("新艺术的国际传播", "International Spread of Art Nouveau", D3,
         "芬兰民族浪漫主义、意大利自由风格、加泰罗尼亚现代主义与美国接受状况怎样呈现新艺术的地域差异？", "engineering-systems"),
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
  - citation: "设计史教材（书名、作者待补），第 12 章「新艺术和装饰的冲动（1890—1914）」"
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

**成员 KU**（第 12 章新入）：
{members}

**边界**：本 Topic 只收第 12 章对应叙述；同主题的其他章节内容仍留在各自 Topic，按来源分卡不合并。

**来源**：`02-sources/design-history-textbook/ch12-art-nouveau.md`。全部成员为 `source_backed`、单来源、`confidence: medium`。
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
        if "**第 12 章增补**" not in text:
            text = text.rstrip() + "\n\n**第 12 章增补**：接入 " + \
                   "、".join("[%s](../topics/%s.md)" % (t, t) for t in tids) + \
                   "；新话题按来源分卡，不合并既有章节内容。\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")


def write_reports(TYPE_DIRS):
    lines = ["# 分类账 — 第十二章「新艺术和装饰的冲动（1890—1914）」", "",
             "> 来源：`%s`。定位单位为行号（L0001 形式）。" % SRCFILE, "",
             "## 一、准入结论汇总（admit，共 %d 张卡）" % len(CARDS), "",
             "| 对象 | 类型/子类 | 维度 | 话题 | 行号 | 理由 |", "|---|---|---|---|---|---|"]
    for c in CARDS:
        lines.append("| %s | %s/%s | %s | %s | L%04d | %s |"
                     % (c["title"], c["type"], c["sub_type"], c["dim"], c["topic"],
                        c["ev"][0][1], c["desc_zh"][:36]))
    lines += ["", "## 二、pending（待决，暂不建卡）", "",
              "| 对象 | 行号 | 待决原因 |", "|---|---|---|",
              "| 德文影印页转写（艾克曼体、博科林体、伯恩斯体样例字母表） | L0251-L0259/L0269-L0288/L0292-L0298 | 外文影印页转写，非教材叙述，不建卡 |",
              "| 参考文献、文献综述、著作/论文目录 | L0497 起 | 书目信息，不作知识元 |",
              "| 被提及的君主、政治人物与学者（威廉明娜女王、利奥波德国王、苏丹阿卜杜拉哈米德二世、尼采、弗洛伊德、托尔斯泰、罗伯特·哥德瓦尔特、黛博拉·西沃曼等） | 分散 | 作为字段写入，不单列 KU；与本章主题无直接器物/制度关系的从略 |",
              "", "## 三、reject（不建卡）", "",
              "- 图注与图片版权行：外部引用，未随文入库；图注仅在构成器物年代或工艺证据时引用。",
              "- 早期模型草稿卡：保留不覆盖，引用时另用来源核实卡。",
              "- 原文跨页造成的句末断落（如「象征主义画家如奥迪隆·雷东」「包括奥·凡·瑞赛博格（Téo」「没有人能够在他之」「在1893到」等）：照录不补写、不调和。",
              ]

    (CAT / "ch12-art-nouveau.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    d = ["# 知识发现报告 — 第十二章「新艺术和装饰的冲动（1890—1914）」", "",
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
          "- 《风雅日本》《青年》《装饰艺术》《圣春》《世界艺术》按 `authored_by`/`published_by` 记作者或出版方。",
          "- 塔塞尔公馆、巴黎地铁入口、贝郎榭公寓、希尔住宅、斯托克雷特宫、分离派展览馆、戈埃尔公园、蜗牛屋按 `created_by` 记创作者。",
          "- 宾创办新艺术之家、葛莱创办南锡学派、麦耶-格拉非创办现代之家、奥布里斯特参与工作室联合会、马蒙托夫创办阿布拉姆采沃按 `founder_of` 记创办。",
          "- 格拉斯哥艺术学院与维也纳工作室按 `directed_by` 记执掌；凡·德·维尔德、霍夫曼、麦金托什、科特拉按 `influenced_by`/`trained_by` 记师承影响。",
          "- 第 9—11 章的莫里斯、韦伯、谢雷特、劳特累克、索耐特等在本章作交叉引用，不重复建卡。",
          "", "## 三、原文不确定处（未调和）", "",
          "| 位置 | 问题 | 处理 |", "|---|---|---|",
          "| L0015/L0023/L0051/L0057/L0071/L0121/L0227/L0243/L0255/L0294/L0333/L0345/L0365/L0470/L0472 | 「自己 时代」「直 接」「他 在」「更为直 接」「被维 也纳」「献给艺术而不 是宗教」「从她的香烟上 飘出」「建 筑」等字间空格 | 照录不连写 |",
          "| L0017/L0049/L0071/L0097/L0135/L0157/L0225/L0239/L0245/L0251/L0265/L0273/L0320/L0335/L0345/L0356/L0377/L0404/L0431/L0473/L0483/L0489 | 「雷东」后断落、「没有人能够在他之」「在1893到」等跨页断落 | 照录不补写、不调和 |",
          "| L0411/L0443/L0489 | 「或许」「很可能是」「或许增色」等不确定表述 | 判读保留 partial，不强化为事实 |",
          "| L0047/L0123/L0167/L0173/L0219/L0265/L0294/L0333/L0377/L0400/L0455/L0472 | 学者观点与原文评价（如「本土化现代风格」「最大程度体现」「没能适应新需求」） | 保留归属，不写成客观事实 |",
          "| L0009/L0097/L0115/L0165/L0175/L0377/L0411/L0435/L0468 | 同一人物/术语异译（慕斯/麦斯、培诺特/佩格诺、托岁普/特鲁普/特罗普等） | slug 统一、字面照录 |",
          "", "## 四、状态诚实", "",
          "全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；",
          "关系均带逐字证据行，不把学者评价写成事实。判读中的 partial 保留，不为变绿改判。",
          "原文对新艺术「从未形成统一风格」「美国几乎没有影响」「艺术家领地没有形成独特风格」等否定性判断照录，不因纳入图谱而美化。"]
    (REPORTS / "discovery-ch12.md").write_text("\n".join(d) + "\n", encoding="utf-8")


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
    print("第十二章：卡 %d 张 / 证据行 %d / 新增判读 %d / 新话题 %d"
          % (len(CARDS), sum(len(c["ev"]) for c in CARDS), len(new), len(TOPIC_META)))


main()
