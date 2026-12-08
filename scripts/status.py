# -*- coding: utf-8 -*-
"""状态派生（简化版）：依据 sources 存在性推导 evidence_status，报告与实际值差异。

注意：完整状态派生需 9 列证据表 + independence_group + 语义判读三件套（证据回填步骤）。
当前简化规则：sources 为空 → unverified；sources ≥1 → source_backed（单源封顶）。
默认只报告；--fix 回写实际值（暂未实现，待证据层建立后补齐）。
"""
import sys
import kds_lib


def derive(fm):
    if kds_lib.is_draft(fm):
        return "unverified"
    sources = fm.get("sources") or []
    return "unverified" if not sources else "source_backed"


def main():
    fix = "--fix" in sys.argv
    mismatches = []
    for p in kds_lib.find_cards():
        fm = kds_lib.parse_frontmatter(p)
        if fm is None:
            continue
        actual = fm.get("evidence_status")
        expected = derive(fm)
        if actual != expected:
            mismatches.append((kds_lib.rel(p), actual, expected))
    print("状态差异：%d 处" % len(mismatches))
    for rel, actual, expected in mismatches:
        print("  [DIFF] %s: 实际=%s 期望=%s" % (rel, actual, expected))
    if fix:
        print("  --fix 暂未实现（待证据层建立后补齐）")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
