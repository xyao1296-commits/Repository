# -*- coding: utf-8 -*-
"""卡片格式校验：必需字段 / 类型 / 目录一致 / 枚举 / 来源路径。"""
import sys
import kds_lib


def main():
    errors, warnings, drafts = [], [], 0
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        rel = kds_lib.rel(p)
        if fm is None:
            errors.append("%s: frontmatter 无法解析" % rel)
            continue
        if kds_lib.is_draft(fm):
            drafts += 1
            # 草稿卡只校验身份字段与类型
            t = fm.get("type")
            if t not in kds_lib.VALID_TYPES:
                errors.append("%s: 非法 type=%s" % (rel, t))
            elif p.parent.name != kds_lib.TYPE_DIRS[t]:
                errors.append("%s: type=%s 应在 %s/ 目录" % (rel, t, kds_lib.TYPE_DIRS[t]))
            continue
        # 真实卡：全量校验
        for f in kds_lib.REQUIRED_FIELDS:
            if f not in fm:
                errors.append("%s: 缺少必需字段 %s" % (rel, f))
        t = fm.get("type")
        if t not in kds_lib.VALID_TYPES:
            errors.append("%s: 非法 type=%s" % (rel, t))
        elif p.parent.name != kds_lib.TYPE_DIRS[t]:
            errors.append("%s: type=%s 应在 %s/ 目录" % (rel, t, kds_lib.TYPE_DIRS[t]))
        if fm.get("evidence_status") not in kds_lib.VALID_EVIDENCE:
            errors.append("%s: 非法 evidence_status=%s" % (rel, fm.get("evidence_status")))
        if fm.get("consensus") not in kds_lib.VALID_CONSENSUS:
            errors.append("%s: 非法 consensus=%s" % (rel, fm.get("consensus")))
        if fm.get("confidence") not in kds_lib.VALID_CONFIDENCE:
            errors.append("%s: 非法 confidence=%s" % (rel, fm.get("confidence")))
        sc = fm.get("source_count")
        sources = fm.get("sources") or []
        if isinstance(sc, int) and sc != len(sources):
            errors.append("%s: source_count=%s 但 sources 有 %d 条" % (rel, sc, len(sources)))
        for s in sources:
            er = s.get("evidence_ref") or {}
            sf = er.get("source_file")
            if sf and not (kds_lib.BASE / sf).exists():
                errors.append("%s: 来源文件不存在 %s" % (rel, sf))

    total = len(kds_lib.find_cards())
    print("共检查 %d 张卡（含 %d 张草稿卡）；错误 %d" % (total, drafts, len(errors)))
    for e in errors:
        print("  [ERR]", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
