# -*- coding: utf-8 -*-
"""semantic_review 的单测。

重点不是覆盖率，而是把「指纹确实会因为改东西而失效」钉死——
一个永远匹配的指纹等于没有指纹，这类校验最容易写成形式主义。
"""
import json
import pathlib
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import kds_lib
import semantic_review as sr


CARD = """---
title: "测试瓶（Test Flask）"
name_en: "Test Flask"
type: work
sub_type: product
confidence: medium
consensus: tentative
source_count: 1
created: 2026-12-03
updated: 2026-12-03
last_verified: 2026-12-03
review_due: 2027-12-03
version: 1
---

## 核心内容

- **年代**: 约公元前 100 年
- **材质**: 玻璃

## 命名说明（重要）

以出土地命名，原文未给其他名称。
"""

EVIDENCE = """# 证据

| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
|---|---|---|---|---|---|---|---|---|
| evd-flask-001 | units/works/flask | 年代 | src-a | L1 | 约公元前100年 | basic_fact | book_src-a | — |
"""


def build_fixture(root):
    """在 root 下造一个最小可跑库：1 卡 / 1 证据行 / 1 判读。"""
    units = root / "04-knowledge" / "units" / "works"
    evid = root / "04-knowledge" / "evidence" / "works"
    units.mkdir(parents=True)
    evid.mkdir(parents=True)
    (units / "flask.md").write_text(CARD, encoding="utf-8")
    (evid / "flask.md").write_text(EVIDENCE, encoding="utf-8")

    fp = sr.fingerprint(
        "units/works/flask", "年代", "该瓶年代约为公元前 100 年",
        "约公元前 100 年", ["约公元前100年"])
    claim = {
        "claim_id": "claim-flask-001", "ku_id": "units/works/flask",
        "field": "年代", "claim": "该瓶年代约为公元前 100 年",
        "outcome": "supported", "reviewed": True,
        "review_method": "LLM_semantic_reading", "fingerprint": fp,
        "source_reviews": [{"source_id": "src-a", "verdict": "supported", "reason": "原文支持"}],
    }
    (root / "04-knowledge" / "evidence" / "_claim_reviews.jsonl").write_text(
        json.dumps(claim, ensure_ascii=False) + "\n", encoding="utf-8")
    return claim


class FingerprintTest(unittest.TestCase):
    def test_field_value_reads_bullet(self):
        self.assertEqual(sr.field_value(CARD, "年代"), "约公元前 100 年")

    def test_field_value_reads_section_with_suffix(self):
        # 判读允许指到小节，且括号后缀要归一
        self.assertEqual(sr.field_value(CARD, "命名说明"), "以出土地命名，原文未给其他名称。")

    def test_field_value_missing_is_empty(self):
        self.assertEqual(sr.field_value(CARD, "馆藏"), "")

    def test_claim_change_breaks_fingerprint(self):
        q = ["约公元前100年"]
        a = sr.fingerprint("units/works/flask", "年代", "甲", "值", q)
        b = sr.fingerprint("units/works/flask", "年代", "乙", "值", q)
        self.assertNotEqual(a, b)

    def test_card_value_change_breaks_fingerprint(self):
        q = ["约公元前100年"]
        a = sr.fingerprint("units/works/flask", "年代", "甲", "约公元前 100 年", q)
        b = sr.fingerprint("units/works/flask", "年代", "甲", "约公元前 200 年", q)
        self.assertNotEqual(a, b)

    def test_quote_change_breaks_fingerprint(self):
        a = sr.fingerprint("units/works/flask", "年代", "甲", "值", ["约公元前100年"])
        b = sr.fingerprint("units/works/flask", "年代", "甲", "值", ["约公元前100年", "另一句"])
        self.assertNotEqual(a, b)

    def test_quote_order_does_not_break_fingerprint(self):
        # 证据行顺序调整不该造成假失效
        a = sr.fingerprint("u", "f", "c", "v", ["A", "B"])
        b = sr.fingerprint("u", "f", "c", "v", ["B", "A"])
        self.assertEqual(a, b)


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self._saved = (kds_lib.BASE, kds_lib.UNITS, kds_lib.STRUCTURE)
        kds_lib.BASE = self.tmp
        kds_lib.UNITS = self.tmp / "04-knowledge" / "units"
        kds_lib.STRUCTURE = self.tmp / "04-knowledge" / "structure"

    def tearDown(self):
        kds_lib.BASE, kds_lib.UNITS, kds_lib.STRUCTURE = self._saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_clean_fixture_passes(self):
        build_fixture(self.tmp)
        errs, _warns, stats = sr.check()
        self.assertEqual(errs, [], errs)
        self.assertEqual(stats["claims"], 1)
        self.assertEqual(stats["stale"], 0)

    def test_edited_card_field_is_detected(self):
        build_fixture(self.tmp)
        p = self.tmp / "04-knowledge" / "units" / "works" / "flask.md"
        p.write_text(p.read_text(encoding="utf-8").replace("约公元前 100 年", "约公元前 200 年"),
                     encoding="utf-8")
        errs, _warns, stats = sr.check()
        self.assertEqual(stats["stale"], 1)
        self.assertTrue(any("指纹失配" in e for e in errs), errs)

    def test_edited_quote_is_detected(self):
        build_fixture(self.tmp)
        p = self.tmp / "04-knowledge" / "evidence" / "works" / "flask.md"
        p.write_text(p.read_text(encoding="utf-8").replace("约公元前100年", "约公元前1000年"),
                     encoding="utf-8")
        errs, _warns, stats = sr.check()
        self.assertEqual(stats["stale"], 1)
        self.assertTrue(any("指纹失配" in e for e in errs), errs)

    def test_missing_reviewed_flag_is_error(self):
        claim = build_fixture(self.tmp)
        claim.pop("reviewed")
        jp = self.tmp / "04-knowledge" / "evidence" / "_claim_reviews.jsonl"
        jp.write_text(json.dumps(claim, ensure_ascii=False) + "\n", encoding="utf-8")
        errs, _warns, _stats = sr.check()
        self.assertTrue(any("reviewed" in e for e in errs), errs)

    def test_field_absent_everywhere_is_error(self):
        claim = build_fixture(self.tmp)
        claim["field"] = "天上掉下来的字段"
        jp = self.tmp / "04-knowledge" / "evidence" / "_claim_reviews.jsonl"
        jp.write_text(json.dumps(claim, ensure_ascii=False) + "\n", encoding="utf-8")
        errs, _warns, _stats = sr.check()
        self.assertTrue(any("均不存在" in e for e in errs), errs)

    def test_field_only_in_evidence_is_warning_not_error(self):
        # 命名漂移：卡上没有同名条目，但证据表里有——记警告，不拦门禁
        claim = build_fixture(self.tmp)
        claim["field"] = "年代/形制"
        jp = self.tmp / "04-knowledge" / "evidence" / "_claim_reviews.jsonl"
        jp.write_text(json.dumps(claim, ensure_ascii=False) + "\n", encoding="utf-8")
        ep = self.tmp / "04-knowledge" / "evidence" / "works" / "flask.md"
        ep.write_text(ep.read_text(encoding="utf-8").replace("| 年代 |", "| 年代/形制 |"),
                      encoding="utf-8")
        errs, warns, stats = sr.check()
        self.assertEqual(stats["drift"], 1)
        self.assertFalse(any("均不存在" in e for e in errs), errs)
        self.assertFalse(any("无任何判读" in e for e in errs), errs)
        self.assertTrue(any("命名漂移" in w for w in warns), warns)

    def test_evidence_row_without_claim_is_error(self):
        build_fixture(self.tmp)
        jp = self.tmp / "04-knowledge" / "evidence" / "_claim_reviews.jsonl"
        jp.write_text("", encoding="utf-8")
        errs, _warns, _stats = sr.check()
        self.assertTrue(any("无任何判读" in e or "证据行" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
