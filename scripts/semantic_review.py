# -*- coding: utf-8 -*-
"""语义审阅门禁（对应搭建手册 §10 的 semantic_review.py）。

机械校验（check_pipeline）回答「格式对不对」；本脚本回答「审阅过没有、审阅结论还成立不成立」。
两件事不能互相替代：一条判读可以格式完美而指向一个已经不存在的断言。

## 断言指纹

每条判读记一个 fingerprint，输入是四样东西：

    ku_id + 归一后的 field + 判读的 claim + **卡片上该字段的当前值** + 该字段全部引文

只要其中任一项变了（改了断言措辞、改了卡片字段、改了/加了引文），指纹就对不上，
该判读判为「已失效」。这样「改了正文忘了重审」不再能静默通过——
而 check_pipeline 只认 field 是否存在，改内容它是看不出来的。

指纹是基线，不是证明。--stamp 把当前状态写成基线，此后的任何改动都会失效；
它不能替你判断断言对不对，只能保证「没人偷偷改过东西」。

## 用法

    python -X utf8 -B scripts/semantic_review.py            # 校验
    python -X utf8 -B scripts/semantic_review.py --stamp     # 写入/刷新指纹（改过卡片后重审完再跑）
    python -X utf8 -B scripts/semantic_review.py --strict    # 非 supported 也算失败
"""
import argparse
import hashlib
import json
import re
import sys

import kds_lib
import check_pipeline

REVIEW_METHODS = ["LLM_semantic_reading", "human_reading", "cross_source_check"]
OUTCOMES = ["supported", "partial", "unsupported", "unverifiable"]


def evidence_root():
    return kds_lib.BASE / "04-knowledge" / "evidence"


def claims_path():
    return evidence_root() / "_claim_reviews.jsonl"


def ku_id_of(path):
    return "units/" + path.relative_to(kds_lib.UNITS).as_posix().rsplit(".", 1)[0]


def field_value(body, field):
    """取卡片上某字段的当前值。

    两种落点都要认：正文条目 `- **字段**: 值`，以及 `## 字段` 小节（判读允许指到小节）。
    取不到返回空串——空串进指纹，意味着「字段本来就没有值」，不是「没找到」。
    """
    target = check_pipeline.canon_field(field)
    for m in re.finditer(r"(?m)^\s*-\s*\*\*(.+?)\*\*\s*[:：]\s*(.*)$", body):
        if check_pipeline.canon_field(m.group(1)) == target:
            return m.group(2).strip()
    for m in re.finditer(r"(?m)^(#{2,4})\s+(.+?)\s*$", body):
        if check_pipeline.canon_field(m.group(2)) == target:
            start = m.end()
            nxt = re.search(r"(?m)^#{1,4}\s+", body[start:])
            end = start + nxt.start() if nxt else len(body)
            return body[start:end].strip()
    return ""


def fingerprint(ku_id, field, claim, value, quotes):
    """四元输入 → 16 位摘要。quotes 排序后参与，避免证据行顺序变化造成假失效。"""
    payload = "\n".join(
        [ku_id, check_pipeline.canon_field(field), claim or "", value, ""] + sorted(quotes))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def load_cards():
    """返回 {ku_id: {"path", "fm", "body"}}，只含非草稿卡。"""
    cards = {}
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None or kds_lib.is_draft(fm):
            continue
        cards[ku_id_of(p)] = {
            "path": p, "fm": fm, "body": p.read_text(encoding="utf-8"),
        }
    return cards


def load_evidence():
    """返回 {(ku_id, canon_field): [quote, ...]} 与全部证据行列表。"""
    by_field = {}
    rows = []
    ev = evidence_root()
    if not ev.exists():
        return by_field, rows
    for p in sorted(ev.rglob("*.md")):
        if p.name == "README.md":
            continue
        for row in check_pipeline.parse_evidence_table(p):
            rows.append(row)
            by_field.setdefault(
                (row["ku_id"], check_pipeline.canon_field(row["field"])), []).append(row["original_quote"])
    return by_field, rows


def load_claims():
    p = claims_path()
    if not p.exists():
        return []
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            out.append(json.loads(line))
    return out


def write_claims(claims):
    claims_path().write_text(
        "\n".join(json.dumps(c, ensure_ascii=False) for c in claims) + "\n", encoding="utf-8")


def stamp():
    """给缺指纹的判读补指纹；已有且未失效的不动。返回 (新增, 保留)。"""
    cards = load_cards()
    by_field, _ = load_evidence()
    claims = load_claims()
    added = kept = 0
    for c in claims:
        ku = c.get("ku_id")
        field = c.get("field")
        quotes = by_field.get((ku, check_pipeline.canon_field(field)), [])
        card = cards.get(ku)
        value = field_value(card["body"], field) if card else ""
        fp = fingerprint(ku, field, c.get("claim"), value, quotes)
        if c.get("fingerprint") == fp:
            kept += 1
            continue
        c["fingerprint"] = fp
        c.setdefault("reviewed", True)
        c.setdefault("review_method", "LLM_semantic_reading")
        added += 1
    write_claims(claims)
    return added, kept


def check(strict=False):
    errs, warns = [], []
    stats = {}
    cards = load_cards()
    by_field, ev_rows = load_evidence()
    claims = load_claims()

    # ---- 1. 判读自身字段 ----
    seen = set()
    for c in claims:
        cid = c.get("claim_id") or "（无 id）"
        if not c.get("claim_id"):
            errs.append("判读缺 claim_id：%s" % json.dumps(c, ensure_ascii=False)[:60])
        elif c["claim_id"] in seen:
            errs.append("claim_id 重复：%s" % cid)
        seen.add(c.get("claim_id"))
        if not (c.get("claim") or "").strip():
            errs.append("%s: claim 为空，没有可审的对象" % cid)
        if c.get("outcome") not in OUTCOMES:
            errs.append("%s: outcome=%r 不在枚举内（%s）" % (cid, c.get("outcome"), "/".join(OUTCOMES)))
        if c.get("reviewed") is not True:
            errs.append("%s: 未标记 reviewed: true（审阅未完成）" % cid)
        if c.get("review_method") not in REVIEW_METHODS:
            errs.append("%s: review_method=%r 不在枚举内（%s）"
                        % (cid, c.get("review_method"), "/".join(REVIEW_METHODS)))
        if not c.get("source_reviews"):
            errs.append("%s: 无逐来源审阅结论" % cid)

    # ---- 2. 陈述 → 卡片 ----
    # 分三级，因为三种情形的修法完全不同：
    #   两边都没有       → 判读指向空气，错误
    #   只在证据表有     → 命名漂移：判读审的是引文，卡上断言用另一个名字承载，记警告并统计
    #   卡上有           → 正常
    drift = []
    for c in claims:
        ku = c.get("ku_id")
        if ku not in cards:
            errs.append("%s: ku_id=%r 无对应真实卡（草稿卡或已改名）" % (c.get("claim_id"), ku))
            continue
        field = c.get("field")
        target = check_pipeline.canon_field(field)
        card_fields = {check_pipeline.canon_field(k) for k in cards[ku]["fm"]}
        body = cards[ku]["body"]
        card_fields |= {check_pipeline.canon_field(m) for m in
                        re.findall(r"(?m)^\s*-\s*\*\*(.+?)\*\*", body)}
        card_fields |= {check_pipeline.canon_field(m) for m in
                        re.findall(r"(?m)^#{2,4}\s+(.+?)\s*$", body)}
        ev_fields = {f for (k, f) in by_field if k == ku}
        if target in card_fields:
            continue
        if target in ev_fields:
            drift.append((c.get("claim_id"), ku, field))
            warns.append("%s: field=%r 只在证据表有、卡上无同名位置（命名漂移，非错误）"
                         % (c.get("claim_id"), field))
        else:
            errs.append("%s: field=%r 在 %s 与证据表上均不存在（判读指向空气）"
                        % (c.get("claim_id"), field, ku))

    # ---- 3. 卡 → 陈述（每条证据行都要有判读）+ 指纹 ----
    covered = {(c.get("ku_id"), check_pipeline.canon_field(c.get("field"))) for c in claims}
    stale = 0
    for c in claims:
        ku = c.get("ku_id")
        field = c.get("field")
        key = (ku, check_pipeline.canon_field(field))
        quotes = by_field.get(key, [])
        if not quotes:
            errs.append("%s: 该断言没有对应证据行（引文为空）" % c.get("claim_id"))
        card = cards.get(ku)
        if card is None:
            continue
        value = field_value(card["body"], field)
        want = fingerprint(ku, field, c.get("claim"), value, quotes)
        got = c.get("fingerprint")
        if not got:
            errs.append("%s: 缺 fingerprint（跑 --stamp 建立基线）" % c.get("claim_id"))
        elif got != want:
            stale += 1
            errs.append("%s: 断言指纹失配——claim / 卡片字段 %r / 引文之一被改过，须重审后 --stamp"
                        % (c.get("claim_id"), field))

    no_claim = []
    for (ku, field) in sorted(by_field):
        if ku not in cards:
            continue
        if (ku, field) not in covered:
            no_claim.append((ku, field))
    for ku, field in no_claim:
        errs.append("%s: 证据行 field=%r 无任何判读（该断言未经审阅）" % (ku, field))

    # ---- 4. 派生视图同源 ----
    yml = evidence_root() / "_review.yml"
    if yml.exists():
        import yaml
        data = yaml.safe_load(yml.read_text(encoding="utf-8")) or {}
        yml_ids = {cid for v in data.values() if isinstance(v, dict) for cid in v}
        jsonl_ids = {c.get("claim_id") for c in claims}
        if yml_ids != jsonl_ids:
            errs.append("_review.yml 与 _claim_reviews.jsonl 不同源（差集 %d 条）"
                        % len(yml_ids ^ jsonl_ids))
    else:
        warns.append("_review.yml 不存在（证据行级审阅视图缺位）")

    # ---- 5. 结论分布与严格模式 ----
    from collections import Counter
    dist = Counter(c.get("outcome") for c in claims)
    if strict:
        for c in claims:
            if c.get("outcome") != "supported":
                errs.append("%s: outcome=%s，strict 模式要求全部 supported"
                            % (c.get("claim_id"), c.get("outcome")))

    stats.update({
        "cards": len(cards), "evidence_rows": len(ev_rows),
        "fields": len(by_field), "claims": len(claims),
        "covered_fields": len(covered & set(by_field)),
        "stale": stale, "dist": dict(dist), "drift": len(drift),
    })
    return errs, warns, stats


def main():
    ap = argparse.ArgumentParser(description="语义审阅覆盖与失效判读检查")
    ap.add_argument("--stamp", action="store_true", help="写入/刷新断言指纹基线")
    ap.add_argument("--strict", action="store_true", help="非 supported 结论也算失败")
    args = ap.parse_args()

    if args.stamp:
        added, kept = stamp()
        print("指纹基线：更新 %d 条，沿用 %d 条" % (added, kept))
        print("注意：--stamp 只记当前状态，不判断断言对错；改过内容必须先重审。")

    errs, warns, st = check(strict=args.strict)
    print("真实卡 %d 张 / 证据行 %d 条 / 证据字段 %d 个 / 判读 %d 条"
          % (st["cards"], st["evidence_rows"], st["fields"], st["claims"]))
    print("字段覆盖 %d/%d；结论分布 %s；失效判读 %d 条；命名漂移 %d 条"
          % (st["covered_fields"], st["fields"], st["dist"], st["stale"], st["drift"]))
    for w in warns:
        print("  [WARN] ", w)
    for e in errs[:40]:
        print("  [ERR] ", e)
    if len(errs) > 40:
        print("  ... 另有 %d 条错误" % (len(errs) - 40))
    print("语义审阅：%d 条错误" % len(errs))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
