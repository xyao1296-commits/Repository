# -*- coding: utf-8 -*-
"""第二十二章建卡、证据、判读、关系、话题。引文逐字取自 ch22 清理件，行号按引文自动定位。"""
from __future__ import annotations

import json
import pathlib
import sys

BASE = pathlib.Path(r"E:/知识库/my-agent")
SRC = BASE / "02-sources/design-history-textbook/ch22-france-1918-1939.md"
LINES = SRC.read_text(encoding="utf-8").splitlines()
UNITS = BASE / "04-knowledge/units"
EVID = BASE / "04-knowledge/evidence"
STRUCT = BASE / "04-knowledge/structure"
CAT = BASE / "03-processing/catalog"
REPORTS = BASE / "03-processing/reports"
DOC = "design-history-textbook"
SRCFILE = "02-sources/design-history-textbook/ch22-france-1918-1939.md"
CHAPTER = "ch22-france-1918-1939"
DATE = "2026-12-09"

T0 = "postwar-france-economy-luxury"
T1 = "sad-1925-exposition"
T2 = "art-deco-style-and-workshops"
T3 = "department-store-design-studios"
T4 = "french-luxury-furniture"
T5 = "fashion-and-eileen-gray"
T6 = "de-stijl-and-aubette"
T7 = "esprit-nouveau-purism"
T8 = "paris-dada"
T9 = "uam-and-werkbund-1930"
T10 = "arts-menagers-salon"
T11 = "french-railway-design"
T12 = "french-automobile-design"
T13 = "french-aviation-design"
T14 = "colonial-exposition-1931"
T15 = "ocean-liners"
T16 = "paris-1937-exposition"
T17 = "fashion-illustration-vu-photography"
T18 = "modern-posters"
T19 = "trademarks-logos"
T20 = "typography-peignot"

D1 = "visual-information-symbols"
D2 = "materials-craft-manufacture"
D3 = "objects-systems-design"
D4 = "design-knowledge-concepts"

ROLE = {"term": "term_anchor", "work": "representative_work", "person": "key_person",
        "procedure": "procedure", "publication": "source_publication", "place": "geographical_context",
        "institution": "key_institution", "event": "key_event"}


def ln(quote):
    hits = [i + 1 for i, line in enumerate(LINES) if quote in line]
    assert len(hits) == 1, "引文定位不唯一（%d 处）：%s" % (len(hits), quote[:90])
    return hits[0]


def q(line_no, text):
    line = LINES[line_no - 1]
    assert text in line, "第%d行找不到引文：%s" % (line_no, text[:90])
    return text


def rel(pred, target, target_type, role, quote, note, confidence="high",
        source="explicit", status="evidence_backed_relation"):
    line = ln(quote)
    return dict(relation_type=pred, target=target, target_type=target_type, role=role,
                note=note, confidence=confidence, relation_source=source,
                review_status=status,
                evidence_ref=dict(doc_id=DOC, source_file=SRCFILE, line=line,
                                  quote=q(line, quote)))


def C(slug, typ, sub, title, en, dim, topic, section, zh, endesc, fields, ev,
      limits, related, relations=None, claims=None):
    return dict(slug=slug, type=typ, sub_type=sub, title=title, name_en=en, dim=dim,
                topic=topic, section=section, desc_zh=zh, desc_en=endesc, fields=fields,
                ev=ev, claims=claims or [], limits=limits, related=related,
                relations=relations or [])


def CK(slug, typ, sub, title, en, dim, topic, section, zh, endesc, rows,
       limits, related, relations=None, claims=None):
    expanded = [(field, ln(quote), quote) for field, quote in rows]
    fields = [(field, quote) for field, _line, quote in expanded]
    ev = [(field, line, quote, "source_claim") for field, line, quote in expanded]
    return C(slug, typ, sub, title, en, dim, topic, section, zh, endesc, fields,
             ev, limits, related, relations, claims)


CARDS = []

for _chunk in ("gen_ch22_cards_1.py", "gen_ch22_cards_2.py", "gen_ch22_cards_3.py",
               "gen_ch22_cards_4.py", "gen_ch22_cards_5.py"):
    exec(compile(pathlib.Path(__file__).with_name(_chunk).read_text(encoding="utf-8"),
                 _chunk, "exec"), globals())

exec(compile(pathlib.Path(__file__).with_name("gen_ch22_tail.py").read_text(encoding="utf-8"),
             "gen_ch22_tail.py", "exec"), globals())
