# -*- coding: utf-8 -*-
"""关系层校验：谓词在受控表内 / 目标存在 / domain-range 匹配 / 证据引文逐字回原文。

relations.json 是派生文件，所以这里校验的是卡片 frontmatter 里的源关系；
顺带统计谓词使用覆盖，关系层退化成空壳时立刻能看出来。
"""
import re
import sys

import kds_lib

PRED_RE = re.compile(r"^\| `([a-z_]+)` \| ([a-z/]+) → ([a-z/]+) \|", re.M)
VALID_STATUS = ["evidence_backed_relation", "needs_evidence", "weak_inference", "conflict"]
VALID_SOURCE = ["explicit", "inferred", "external", "unspecified"]


def normalize(s):
    s = re.sub(r"\s+", "", s)
    for a, b in [("\u201c", '"'), ("\u201d", '"'), ("\u2018", "'"), ("\u2019", "'"),
                 ("\u300c", '"'), ("\u300d", '"')]:
        s = s.replace(a, b)
    return s


def load_predicates():
    """从 relation-types.md 的谓词总表解析 domain/range。"""
    text = (kds_lib.BASE / "relation-types.md").read_text(encoding="utf-8")
    preds = {}
    for m in PRED_RE.finditer(text):
        preds[m.group(1)] = (m.group(2).split("/"), m.group(3).split("/"))
    return preds


def check():
    errs, stats = [], {"n": 0, "preds": {}, "status": {}}
    preds = load_predicates()
    if not preds:
        errs.append("relation-types.md: 谓词总表解析为空")
    src_cache = {}

    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        rels = fm.get("relations") or []
        if not rels:
            continue
        subj_type = fm.get("type")
        for r in rels:
            stats["n"] += 1
            pred = r.get("relation_type")
            stats["preds"][pred] = stats["preds"].get(pred, 0) + 1
            stats["status"][r.get("review_status")] = stats["status"].get(r.get("review_status"), 0) + 1
            where = "%s → %s" % (kds_lib.rel(p), r.get("target"))
            # 1) 谓词受控
            if pred not in preds:
                errs.append("%s: 谓词不在受控表 %s" % (where, pred))
                continue
            # 2) 目标存在 + 类型
            tgt = (p.parent / (r.get("target") or "")).resolve()
            if not tgt.exists():
                errs.append("%s: 目标不存在" % where)
                continue
            tgt_fm = kds_lib.parse_frontmatter(tgt)
            if tgt_fm is None:
                errs.append("%s: 目标卡片 frontmatter 无法解析" % where)
                continue
            dom, rng = preds[pred]
            if subj_type not in dom:
                errs.append("%s: domain 不匹配（%s 要求 %s）" % (where, subj_type, "/".join(dom)))
            if tgt_fm.get("type") not in rng:
                errs.append("%s: range 不匹配（%s 要求 %s，实际 %s）"
                            % (where, pred, "/".join(rng), tgt_fm.get("type")))
            if r.get("target_type") and r.get("target_type") != tgt_fm.get("type"):
                errs.append("%s: target_type=%s 与目标卡 type=%s 不一致"
                            % (where, r.get("target_type"), tgt_fm.get("type")))
            # 2b) 同质承袭：derived_from 放宽到 procedure 后，只许同类相传，
            #     不允许 procedure→work 这类跨质（否则与 produced_via 重叠）
            if pred == "derived_from" and subj_type != tgt_fm.get("type"):
                errs.append("%s: derived_from 要求同质承袭（%s → %s）"
                            % (where, subj_type, tgt_fm.get("type")))
            # 3) 状态枚举 / 语义字段
            if r.get("review_status") not in VALID_STATUS:
                errs.append("%s: review_status 非法 %s" % (where, r.get("review_status")))
            if r.get("relation_source") not in VALID_SOURCE:
                errs.append("%s: relation_source 非法 %s" % (where, r.get("relation_source")))
            if r.get("confidence") not in kds_lib.VALID_CONFIDENCE:
                errs.append("%s: confidence 非法 %s" % (where, r.get("confidence")))
            if not any(r.get(k) for k in ("time", "role", "note")):
                errs.append("%s: time/role/note 至少需一项" % where)
            # 4) 证据：引文逐字回原文 + 落在所指行
            er = r.get("evidence_ref") or {}
            sf, line, quote = er.get("source_file"), er.get("line"), er.get("quote")
            if not sf or not quote:
                errs.append("%s: 缺 evidence_ref.source_file 或 quote" % where)
                continue
            fp = kds_lib.BASE / sf
            if not fp.exists():
                errs.append("%s: 证据来源文件不存在 %s" % (where, sf))
                continue
            if sf not in src_cache:
                src_cache[sf] = fp.read_text(encoding="utf-8").splitlines()
            lines = src_cache[sf]
            if normalize(quote) not in normalize("\n".join(lines)):
                errs.append("%s: 引文未在原文中找到（疑似改写）%s" % (where, quote[:30]))
            elif isinstance(line, int) and 1 <= line <= len(lines):
                if normalize(quote) not in normalize(lines[line - 1]):
                    errs.append("%s: 引文不在所标 L%04d" % (where, line))
    return errs, stats, preds


def main():
    errs, stats, preds = check()
    used = {k: v for k, v in stats["preds"].items() if k}
    print("关系 %d 条；谓词 %d/%d 种被使用；状态 %s"
          % (stats["n"], len(used), len(preds),
             ", ".join("%s=%d" % (k, v) for k, v in sorted(stats["status"].items()))))
    if errs:
        print("关系层错误 %d：" % len(errs))
        for e in errs:
            print("  [ERR]", e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
