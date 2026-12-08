---
title: "马克沁机枪"
name_en: "Maxim Gun"
type: work
sub_type: product
evidence_status: source_backed
consensus: tentative
confidence: medium
sources:
  - citation: "设计史教材（书名、作者待补），第 19 章「第一次世界大战（1914—1918）」"
    location: "「武器与火炮」一节"
    evidence_ref:
      doc_id: design-history-textbook
      source_file: "02-sources/design-history-textbook/ch19-first-world-war.md"
      chapter_id: ch19-first-world-war
      source_span: "「武器与火炮」"
source_count: 1
created: 2026-12-08
updated: 2026-12-08
last_verified: 2026-12-08
review_due: 2027-12-08
version: 1
primary_domain: design-history
primary_dimension: objects-systems-design
topic_memberships:
  - topic: ../../structure/topics/wwi-machine-guns.md
    role: representative_work
    primary: true
relations:
  - relation_type: manufactured_by
    target: ../institutions/vickers-sons.md
    target_type: institution
    role: 收购方关联生产
    note: work→institution，原文为「收购了一家公司，该公司生产」，维克斯本体未直接生产，按收购方关联记，confidence medium。
    confidence: medium
    relation_source: explicit
    review_status: evidence_backed_relation
    evidence_ref:
      doc_id: design-history-textbook
      source_file: 02-sources/design-history-textbook/ch19-first-world-war.md
      line: 17
      quote: 1896年，维克斯父子公司收购了一家公司，该公司生产制造了19世纪广泛使用的马克沁机枪
---

## 描述

**中文：** 原文记其为19世纪广泛使用的机枪；维克斯父子公司1896年收购一家生产该枪的公司；马克沁机枪经减重与高强度合金组件改进，德国生产的一个型号称「机枪08」，几乎是对之前武器的直接复制。

**English:** The Maxim gun was widely used in the nineteenth century and copied as the Maschinengewehr 08.

## 核心内容

- **usage**: 该公司生产制造了19世纪广泛使用的马克沁机枪
- **improvement**: 这种枪机通过减轻重量、引入由高强度金属合金制成的组件来改进设计
- **german_copy**: 德国生产的马克沁机枪的一个型号被称为“机枪08”（Maschinengewehr 08），这几乎是对之前武器的直接复制

## 相关知识元

- [维氏机枪](../works/vickers-machine-gun.md)
- [机枪08](../works/maschinengewehr-08.md)

## 验证状态

- evidence_status: source_backed（单来源）
- verification_level: 未填
- limits: 第16章已有 `maxim-gun` 卡，按来源分卡不覆盖。
