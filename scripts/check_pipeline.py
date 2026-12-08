# -*- coding: utf-8 -*-
"""统一只读检查：卡片格式 + 来源路径 + 层级/关系端点 + 证据层一致性（逐字引文必须出现在原文）
+ sub_type 枚举与材质一致 + 判读层双向校验 + 主域/主维度必填。
非零退出码 = 有机械错误。"""
import sys
import json
import re
import kds_lib
import check_relations


def normalize(s):
    """去掉空白并归一化引号字形，用于逐字引文比对（抓内容改写，不抓字形差异）。"""
    s = re.sub(r"\s+", "", s)
    s = s.replace("“", "\"").replace("”", "\"").replace("‘", "'").replace("’", "'")
    s = s.replace("「", "\"").replace("」", "\"").replace("＂", "\"")
    return s


def load_source_registry():
    """读 02-sources/registry.yml 的 sources 段。"""
    import yaml
    p = kds_lib.BASE / "02-sources" / "registry.yml"
    if not p.exists():
        return {}
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    return data.get("sources") or {}


def local_doc_ids():
    """本地有全文、可逐字核对的来源（kind: text）。其余按外部来源处理。"""
    return {k for k, v in load_source_registry().items() if (v or {}).get("kind") == "text"}


def load_source_text():
    parts = []
    for p in sorted((kds_lib.BASE / "02-sources" / "design-history-textbook").glob("*.md")):
        parts.append(p.read_text(encoding="utf-8"))
    return normalize("\n".join(parts))


def parse_evidence_table(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 9:
            continue
        if cells[0] in ("evidence_id",) or cells[0].startswith("---"):
            continue
        rows.append({
            "evidence_id": cells[0], "ku_id": cells[1], "field": cells[2],
            "source_id": cells[3], "source_span": cells[4],
            "original_quote": cells[5], "claim_scope": cells[6],
            "independence_group": cells[7], "accessed_date": cells[8],
        })
    return rows


def check_cards():
    errs = []
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        rel = kds_lib.rel(p)
        if fm is None:
            errs.append("%s: frontmatter 无法解析" % rel)
            continue
        if kds_lib.is_draft(fm):
            continue
        for f in kds_lib.REQUIRED_FIELDS:
            if f not in fm:
                errs.append("%s: 缺少必需字段 %s" % (rel, f))
        t = fm.get("type")
        if t not in kds_lib.VALID_TYPES:
            errs.append("%s: 非法 type=%s" % (rel, t))
        elif p.parent.name != kds_lib.TYPE_DIRS[t]:
            errs.append("%s: type=%s 应在 %s/" % (rel, t, kds_lib.TYPE_DIRS[t]))
        for key, valid in [("evidence_status", kds_lib.VALID_EVIDENCE),
                           ("consensus", kds_lib.VALID_CONSENSUS),
                           ("confidence", kds_lib.VALID_CONFIDENCE)]:
            if fm.get(key) not in valid:
                errs.append("%s: 非法 %s=%s" % (rel, key, fm.get(key)))
        sc = fm.get("source_count")
        sources = fm.get("sources") or []
        if isinstance(sc, int) and sc != len(sources):
            errs.append("%s: source_count=%s 但 sources 有 %d 条" % (rel, sc, len(sources)))
        for s in sources:
            er = s.get("evidence_ref") or {}
            sf = er.get("source_file")
            if sf and not (kds_lib.BASE / sf).exists():
                errs.append("%s: 来源文件不存在 %s" % (rel, sf))
        for m in (fm.get("topic_memberships") or []):
            tp = m.get("topic", "")
            if not (p.parent / tp).resolve().exists():
                errs.append("%s: topic_memberships 目标不存在 %s" % (rel, tp))
            if m.get("role") not in kds_lib.VALID_MEMBER_ROLES:
                errs.append("%s: topic_memberships.role=%r 不在白名单（可选：%s）"
                            % (rel, m.get("role"), "/".join(kds_lib.VALID_MEMBER_ROLES)))
        ms = fm.get("topic_memberships") or []
        if ms:
            n_prim = sum(1 for m in ms if m.get("primary") is True)
            if n_prim != 1:
                errs.append("%s: 有 %d 个 topic_memberships，但 primary: true 的有 %d 个——必须恰好 1 个"
                            % (rel, len(ms), n_prim))
        for r in (fm.get("relations") or []):
            tg = r.get("target", "")
            if tg and not (p.parent / tg).resolve().exists():
                errs.append("%s: 关系目标不存在 %s" % (rel, tg))
    return errs


def check_evidence():
    errs = []
    src_text = load_source_text()
    # 卡片索引：ku_id -> 卡片的 doc_id 集合
    cards = {}
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        ku = "units/" + p.relative_to(kds_lib.UNITS).as_posix().rsplit(".", 1)[0]
        srcs = fm.get("sources") or []
        doc_ids = [s.get("evidence_ref", {}).get("doc_id") for s in srcs]
        ext_ids = [s.get("evidence_ref", {}).get("doc_id") for s in srcs
                   if s.get("origin") == "external"]
        cards[ku] = {"path": p, "doc_ids": [d for d in doc_ids if d],
                     "ext_doc_ids": [d for d in ext_ids if d],
                     "draft": kds_lib.is_draft(fm)}

    seen_evidence_ids = set()
    total_rows = 0
    quote_use = {}
    local_ids = local_doc_ids()
    used_ext = {}
    for tp in sorted((kds_lib.BASE / "04-knowledge" / "evidence").rglob("*.md")):
        if tp.name == "README.md":
            continue
        for row in parse_evidence_table(tp):
            total_rows += 1
            eid = row["evidence_id"]
            ku = row["ku_id"]
            quote_use.setdefault((ku, normalize(row["original_quote"])), []).append(eid)
            if eid in seen_evidence_ids:
                errs.append("证据行 ID 重复：%s" % eid)
            seen_evidence_ids.add(eid)
            if ku not in cards:
                errs.append("%s: ku_id 无对应卡片 %s" % (kds_lib.rel(tp), ku))
                continue
            # source_id 一致性
            if row["source_id"] not in cards[ku]["doc_ids"]:
                errs.append("%s: source_id=%s 不在卡片 %s 的 sources 中" % (kds_lib.rel(tp), row["source_id"], ku))
            # 本地来源逐字核对；外部来源本地无全文，改查「可追溯性」
            if row["source_id"] in local_ids:
                if not normalize(row["original_quote"]) in src_text:
                    errs.append("%s: 逐字引文未在原文中找到（疑似改写）：%s"
                                % (eid, row["original_quote"][:40]))
            else:
                if row["accessed_date"] in ("", "—", "-"):
                    errs.append("%s: 外部来源 %s 缺 accessed_date（不可追溯）"
                                % (eid, row["source_id"]))
                if row["independence_group"].startswith("book_"):
                    errs.append("%s: 外部来源不得用 book_ 独立组（%s）"
                                % (eid, row["independence_group"]))
                used_ext.setdefault(ku, set()).add(row["source_id"])

    # 覆盖检查：每张真实卡都有证据表
    for ku, info in cards.items():
        if info["draft"]:
            continue
        ev_path = kds_lib.BASE / "04-knowledge" / "evidence" / (ku.split("/", 1)[1] + ".md")
        if not ev_path.exists():
            errs.append("%s: 缺少证据表 %s" % (ku, kds_lib.rel(ev_path)))

    dup = sum(1 for v in quote_use.values() if len(v) > 1)
    for ku, info in cards.items():
        if info["draft"]:
            continue
        used = used_ext.get(ku, set())
        marked = set(info.get("ext_doc_ids") or [])
        for d in sorted(used - marked):
            errs.append("%s: 证据引了外部来源 %s，但 sources 未标 origin: external"
                        % (ku, d))
        for d in sorted(marked - used):
            errs.append("%s: sources 标了 origin: external 的 %s，却没有任何证据行"
                        % (ku, d))
    if used_ext:
        print("  外部补足：%d 张卡引用 %d 个外部来源（本地无全文，只核可追溯性）"
              % (len(used_ext), len({d for v in used_ext.values() for d in v})))
    print("  证据行 %d 条，其中独立引文 %d 条（%d 组是同一句原文支撑卡上多个字段，不算新证据）"
          % (total_rows, len(quote_use), dup))
    return errs


DIMENSIONS_DIR = kds_lib.STRUCTURE / "dimensions"
CLAIM_OUTCOMES = ("supported", "partial", "unsupported", "unverifiable")


def valid_dimensions():
    """structure/dimensions 下真实存在的维度 slug 集合。"""
    return {p.stem for p in DIMENSIONS_DIR.glob("*.md") if p.name != "_template.md"}


def canon_field(name):
    """字段名归一：去空白、去掉末尾括号补充（「命名说明（重要）」→「命名说明」）。

    判读的 field 指「这条断言落在卡的哪个位置」，位置可以是 frontmatter 键、
    正文字段条目、证据表 field，也可以是卡内的 `##` 小节标题。括号里的补充
    （重要/图注/原文只在别处用「拉丁」）是说明不是名字，比对时去掉。
    """
    s = re.sub(r"\s+", "", str(name or ""))
    s = re.sub(r"[（(][^（）()]*[）)]$", "", s)
    return s


def declared_fields(card_path, fm):
    """一张卡「声明过的字段」——四个来源取并集：

    frontmatter 键（occupation 这类不在正文出现）、正文 `- **字段**:` 条目、
    该卡证据表的 field 列、卡内 `##` 小节标题。判读里的 field 必须落在并集内，
    否则就是判读记到了一个卡上没有的位置（笔误、字段改名后判读没跟着改、或凭空判读）。
    """
    fields = set(fm.keys())
    body = card_path.read_text(encoding="utf-8")
    for m in re.finditer(r"^\s*-\s*\*\*(.+?)\*\*\s*[:：]", body, re.M):
        fields.add(m.group(1).strip().rstrip("：:").strip())
    for m in re.finditer(r"^#{2,3}\s+(.+?)\s*$", body, re.M):
        fields.add(m.group(1).strip())
    ku = "units/" + card_path.relative_to(kds_lib.UNITS).as_posix().rsplit(".", 1)[0]
    ev = kds_lib.BASE / "04-knowledge" / "evidence" / (ku.split("/", 1)[1] + ".md")
    if ev.exists():
        for row in parse_evidence_table(ev):
            fields.add(row["field"])
    return {canon_field(f) for f in fields}


def check_claim_reviews():
    """判读层双向校验：卡 → 判读（漏了谁）、判读 → 卡（记的字段/结论站不站得住）。

    原来的检查只做「ku_id 存在 + outcome 在枚举内」，这等于只验了文件格式：
    把 113 条判读全部写偏也照样 0 错。双向校验补的是：

    1. 每张真实卡至少 1 条判读——否则整张卡的断言没人判过；
    2. 每条判读的 field 必须是该卡声明过的字段——防止判读记在空气上；
    3. outcome 与 source_reviews 的 verdict 不得互相矛盾（不能一边 supported
       一边 partial）；
    4. (ku_id, field) 至少一条判读；反过来，证据行有 field 却无人判读的只报提示，
       因为一条证据可能只是背景引文，不必单独立判。
    """
    errs, warns = [], []
    jl = kds_lib.BASE / "04-knowledge" / "evidence" / "_claim_reviews.jsonl"
    if not jl.exists():
        return ["判读文件缺失：%s" % kds_lib.rel(jl)], warns

    cards = {}
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        ku = "units/" + p.relative_to(kds_lib.UNITS).as_posix().rsplit(".", 1)[0]
        cards[ku] = {"path": p, "fm": fm, "draft": kds_lib.is_draft(fm)}

    claims = []
    seen_ids = set()
    for lineno, line in enumerate(jl.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            c = json.loads(line)
        except json.JSONDecodeError as e:
            errs.append("判读第 %d 行 JSON 解析失败：%s" % (lineno, e))
            continue
        claims.append(c)

    covered = set()          # (ku_id, field) 有判读的
    per_ku = {}
    # 证据行先载入：判读必须落在某条证据行上，否则"原文逐字支持"这句话没有可核的引文
    ev_fields = set()
    for p in sorted((kds_lib.BASE / "04-knowledge" / "evidence").rglob("*.md")):
        if p.name == "README.md":
            continue
        for row in parse_evidence_table(p):
            ev_fields.add((row["ku_id"], canon_field(row["field"])))
    for c in claims:
        cid = c.get("claim_id") or ""
        ku = c.get("ku_id")
        field = c.get("field") or ""
        claim = (c.get("claim") or "").strip()
        tag = cid or ("判读第 %s 行" % ku)
        if not cid:
            errs.append("%s: 缺 claim_id" % tag)
        elif cid in seen_ids:
            errs.append("claim_id 重复：%s" % cid)
        seen_ids.add(cid)
        if not claim:
            errs.append("%s: claim 文本为空" % tag)
        if ku not in cards:
            errs.append("%s: ku_id 无对应卡片 %s" % (tag, ku))
            continue
        if cards[ku]["draft"]:
            continue
        per_ku[ku] = per_ku.get(ku, 0) + 1
        fields = declared_fields(cards[ku]["path"], cards[ku]["fm"])
        if canon_field(field) not in fields:
            errs.append("%s: field=%r 不是 %s 声明过的字段或小节（判读对象不存在）" % (tag, field, ku))
        if (ku, canon_field(field)) not in ev_fields:
            errs.append("%s: field=%r 在 %s 的证据表里没有对应行——判读说支持，却没记下支撑它的那句原文"
                        % (tag, field, ku))
        covered.add((ku, canon_field(field)))
        outcome = c.get("outcome")
        if outcome not in CLAIM_OUTCOMES:
            errs.append("%s: outcome 非法：%r" % (tag, outcome))
        reviews = c.get("source_reviews") or []
        if not reviews:
            errs.append("%s: 缺 source_reviews（没有逐来源判读就等于没判）" % tag)
        verdicts = [r.get("verdict") for r in reviews]
        for v in verdicts:
            if v not in CLAIM_OUTCOMES:
                errs.append("%s: source_reviews verdict 非法：%r" % (tag, v))
        if outcome == "supported" and any(v in ("partial", "unsupported") for v in verdicts):
            errs.append("%s: outcome=supported 但逐来源判读存在 %s——结论与依据矛盾"
                        % (tag, "/".join(sorted(set(v for v in verdicts if v in ("partial", "unsupported"))))))
        if outcome == "partial" and verdicts and all(v == "supported" for v in verdicts):
            errs.append("%s: outcome=partial 但逐来源判读全为 supported——聚合结论与依据矛盾" % tag)

    # 卡 → 判读：真实卡一条判读都没有，说明整张卡没进判读层
    real = [ku for ku, i in cards.items() if not i["draft"]]
    naked = [ku for ku in sorted(real) if not per_ku.get(ku)]
    for ku in naked:
        errs.append("%s: 无任何判读陈述（整张卡未过判读层）" % ku)

    # 证据行 → 判读：只报提示
    uncovered = sorted(k for k in ev_fields if k[0] in cards and not cards[k[0]]["draft"] and k not in covered)
    for ku, f in uncovered:
        warns.append("%s: 证据行 field=%s 无判读（背景引文可不立判，但需确认）" % (ku, f))

    # 派生视图 _review.yml 必须与 jsonl 同源，否则下游读哪个都可能是旧结论
    yml = jl.with_name("_review.yml")
    if yml.exists():
        try:
            import yaml
            view = yaml.safe_load(yml.read_text(encoding="utf-8")) or {}
            ids = {cid for v in view.values() if isinstance(v, dict) for cid in v}
            jids = {c.get("claim_id") for c in claims}
            if ids != jids:
                errs.append("_review.yml 与 _claim_reviews.jsonl 不一致（yml %d 条 / jsonl %d 条，差集 %d）"
                            "——跑 build_review.py 重建派生视图"
                            % (len(ids), len(jids), len(ids ^ jids)))
        except Exception as e:
            errs.append("_review.yml 无法解析：%s" % e)
    else:
        errs.append("派生视图缺失：%s" % kds_lib.rel(yml))

    print("  判读陈述 %d 条，覆盖真实卡 %d/%d 张；证据行字段 %d 个，未判 %d 个"
          % (len(claims), len(per_ku), len(real), len(ev_fields), len(uncovered)))
    return errs, warns


def check_primary_placement():
    """主域 / 主维度必填，且主维度必须指向真实存在的维度文件。

    这两个字段决定卡片落在四个维度里的哪一个，但原来的校验器完全不看它们——
    40 张卡里曾有一张（三时代体系）两个字段都没写，六个脚本照样全 0。
    """
    errs = []
    dims = valid_dimensions()
    if not dims:
        errs.append("structure/dimensions 下没有维度文件，无法校验 primary_dimension")
    dist = {}
    n = 0
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None or kds_lib.is_draft(fm):
            continue
        n += 1
        r = kds_lib.rel(p)
        dom = fm.get("primary_domain")
        dim = fm.get("primary_dimension")
        if not dom:
            errs.append("%s: 缺 primary_domain" % r)
        if not dim:
            errs.append("%s: 缺 primary_dimension" % r)
        elif dims and dim not in dims:
            errs.append("%s: primary_dimension=%r 不是有效维度（可选：%s）"
                        % (r, dim, "、".join(sorted(dims))))
        dist[dim or "（未填）"] = dist.get(dim or "（未填）", 0) + 1
    print("  主维度分布（%d 张真实卡）：%s" % (n, "，".join("%s=%d" % (k, v) for k, v in sorted(dist.items()))))
    return errs


MATERIAL_RULES = {
    # sub_type -> (medium 里必须出现的词, 该 sub_type 声称的材质)
    "ceramic": (["陶", "黏土", "瓷"], "陶/黏土"),
    "bronze_vessel": (["青铜", "铜", "金属"], "青铜/金属"),
}


def check_material_vs_subtype():
    """材质型 sub_type 必须与卡内 medium 一致。

    枚举只能拦住"没见过的词"，拦不住"见过的词用错对象"——青铜鼎写 ceramic 时，
    ceramic 本身是完全合法的 work 子类型，所以加了枚举照样 0 错。这条跨字段规则
    才是真正能挡住那类错误的检查：帖陶器类标签，medium 里就得有陶。
    """
    errs = []
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None or fm.get("type") != "work":
            continue
        st = fm.get("sub_type")
        if st not in MATERIAL_RULES:
            continue
        need, claimed = MATERIAL_RULES[st]
        body = p.read_text(encoding="utf-8")
        m = re.search(r"^-\s*\*\*medium\*\*[:：]\s*(.+)$", body, re.M)
        medium = (m.group(1).strip() if m else "")
        if not medium:
            errs.append("%s: sub_type=%s 属材质类，但卡内没有 medium 字段可核" % (kds_lib.rel(p), st))
            continue
        if not any(w in medium for w in need):
            errs.append("%s: sub_type=%s 声称材质「%s」，但 medium=「%s」——材质与子类型不符"
                        % (kds_lib.rel(p), st, claimed, medium))
    return errs


def check_subtypes():
    """sub_type 必须落在 sub-types.yaml 的枚举内。

    真实卡不符合 = 错误（这是青铜鼎被记成 ceramic 却无人发现的漏洞）；
    草稿卡不符合 = 提示（草稿卡是未核实的模型产出，允许先用未来章节的词，
    但必须报出来，否则枚举表会被草稿悄悄改写）。
    """
    errs, warns = [], []
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        msg = kds_lib.sub_type_error(fm)
        if not msg:
            continue
        line = "%s: %s" % (kds_lib.rel(p), msg)
        (warns if kds_lib.is_draft(fm) else errs).append(line)
    n = sum(1 for p in kds_lib.find_cards() if kds_lib.parse_frontmatter(p))
    print("  sub_type 枚举：%d 张卡中，越界 %d 张（草稿另 %d 张，仅提示）" % (n, len(errs), len(warns)))
    # 单例值：只有 1 张真实卡支撑的子类型，不视同已验证（不写死在 yaml 里，避免与卡数脱节）
    cnt = {}
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None or kds_lib.is_draft(fm):
            continue
        k = "%s/%s" % (fm.get("type"), fm.get("sub_type"))
        cnt[k] = cnt.get(k, 0) + 1
    thin = sorted(k for k, v in cnt.items() if v == 1)
    if thin:
        print("  单例值 %d 个（仅 1 张真实卡，不作已验证）：%s" % (len(thin), "、".join(thin)))
    return errs, warns


def check_hierarchy():
    """结构层级 dimension → theme → topic：不许跳层、不许孤挂、不许跨维度乱接。

    Theme 的成立门槛是「多个 Topic 反复共现」，所以成员少于 2 个的 Theme 判错误；
    维度侧按 registry 的规则：proposed 至少 1 个 Theme，core 至少 2 个。
    """
    errs = []
    dims = {}
    for sp in sorted((kds_lib.STRUCTURE / "dimensions").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp) or {}
        dims[sp.stem] = fm.get("status") or "proposed"

    topics = {}
    for sp in sorted((kds_lib.STRUCTURE / "topics").glob("*.md")):
        fm = kds_lib.parse_frontmatter(sp) or {}
        topics[kds_lib.rel(sp)] = fm.get("dimension")

    covered = set()
    per_dim = {}
    theme_paths = sorted((kds_lib.STRUCTURE / "themes").glob("*.md"))
    for sp in theme_paths:
        fm = kds_lib.parse_frontmatter(sp)
        rel = kds_lib.rel(sp)
        if not fm:
            errs.append("%s: frontmatter 无法解析" % rel)
            continue
        d = fm.get("dimension")
        if d not in dims:
            errs.append("%s: dimension=%r 不是已注册维度" % (rel, d))
        per_dim[d] = per_dim.get(d, 0) + 1
        tl = fm.get("topics") or []
        if len(tl) < 2:
            errs.append("%s: 只组织 %d 个 Topic，Theme 的成立门槛是 ≥2" % (rel, len(tl)))
        for t in tl:
            target = (sp.parent / t).resolve()
            try:
                tid = target.relative_to(kds_lib.BASE).as_posix()
            except ValueError:
                tid = t
            if tid not in topics:
                errs.append("%s: 成员 Topic 不存在 %s" % (rel, t))
                continue
            covered.add(tid)
            if topics[tid] != d:
                errs.append("%s: 成员 %s 的维度是 %s，与 Theme 的 %s 不一致"
                            % (rel, t, topics[tid], d))

    for tid in topics:
        if tid not in covered:
            errs.append("%s: 不属于任何 Theme（层级链断了）" % tid)

    for d, st in dims.items():
        n = per_dim.get(d, 0)
        if n == 0:
            errs.append("维度 %s: 没有任何 Theme" % d)
        elif st == "core" and n < 2:
            errs.append("维度 %s: status=core 但只组织 %d 个 Theme（core 要求 ≥2）" % (d, n))

    print("  结构层级：%d 维度 / %d Theme / %d Topic；各维度 Theme 数 %s"
          % (len(dims), len(theme_paths), len(topics),
             {k: per_dim.get(k, 0) for k in dims}))
    return errs


def main():
    strict_semantic = "--semantic" in sys.argv
    card_errs = check_cards()
    ev_errs = check_evidence()
    rel_errs, rel_stats, rel_preds = check_relations.check()
    sub_errs, sub_warns = check_subtypes()
    mat_errs = check_material_vs_subtype()
    claim_errs, claim_warns = check_claim_reviews()
    place_errs = check_primary_placement()
    hier_errs = check_hierarchy()
    sem_errs = []
    if strict_semantic:
        # 手册 §10：--semantic 还要求每条陈述有核准的完整来源支持。
        # 语义门禁是独立脚本（semantic_review.py），这里只做串联，避免两套实现漂移。
        try:
            import semantic_review
            sem_errs, _sem_warns, _st = semantic_review.check(strict=True)
        except ImportError as exc:
            sem_errs = ["--semantic 需要 semantic_review.py：%s" % exc]
    errors = (card_errs + ev_errs + rel_errs + sub_errs + mat_errs
              + claim_errs + place_errs + hier_errs + sem_errs)
    drafts = sum(1 for p in kds_lib.find_cards()
                 if (kds_lib.parse_frontmatter(p) or {}).get("tags") and "model_draft" in (kds_lib.parse_frontmatter(p).get("tags") or []))
    print("机械检查完成：%d 张卡（含 %d 张草稿），机械错误 %d" % (len(kds_lib.find_cards()), drafts, len(errors)))
    print("  关系 %d 条，谓词 %d/%d 种被使用"
          % (rel_stats["n"], len([k for k in rel_stats["preds"] if k]), len(rel_preds)))
    for w in sub_warns:
        print("  [WARN] ", w)
    for w in claim_warns:
        print("  [WARN] ", w)
    for e in errors:
        print("  [ERR]", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
