# -*- coding: utf-8 -*-
"""字段契约补两节：断言指纹 / 层级链 / 外部补足。"""
import pathlib

p = pathlib.Path("E:/知识库/my-agent/knowledge-unit-field-contract.md")
s = p.read_text(encoding="utf-8")

old_tail = """6. **`_review.yml` 是派生视图**：由 `build_review.py` 从 jsonl 重建，两者 claim_id 集合必须一致，漂移即报错。

## 九、验收"""
new_tail = """6. **`_review.yml` 是派生视图**：由 `build_review.py` 从 jsonl 重建，两者 claim_id 集合必须一致，漂移即报错。
7. **每条判读带断言指纹**：`fingerprint` = `sha256(ku_id + field + claim + 卡片该字段当前值 + 该字段全部引文)` 前 16 位。改断言措辞、改卡片字段值、改或加引文，任一项都会让指纹失配，`semantic_review.py` 报「判读已失效」，须重审后 `--stamp`。指纹只保证「没人偷偷改过东西」，不判断断言对错——它不是证据，是封条。
8. **层级链不得跳层**：`dimension → theme → topic → KU`。每个 Topic 至少属一个 Theme；每个 Theme 至少 2 个 Topic（`proposed` 维度允许 1 个 Theme，`core` 要求 ≥2）；Theme 与成员 Topic 的维度必须一致。`check_pipeline.py` 逐项检查。
9. **`field` 的三级定位**（语义层判定）：卡上有同名位置 = 正常；只在证据表有 = 命名漂移（警告并计数，不算错）；两边都没有 = 判读指向空气（错误）。

## 九、外部补足（`origin: external`）

补足是从来源之外补缺口，因此必须能和原书来源分开，否则读者无法判断哪句话出自原书、哪句来自网络。

1. **来源登记**：每个外部来源先在 `02-sources/registry.yml` 登记，`kind: web`，带 `url` 与 `independence_group`（`wikimedia` / `independent_web` / `scholarly_independent`）。Wikipedia 与 Wikidata 同属 `wikimedia`，**不构成两个独立来源**。
2. **卡片标注**：在 `sources` 列表新增一条，写 `origin: external`、`accessed`、`evidence_ref.doc_id` 与 `url`。`source_count` 随之递增。
3. **证据行**：照常 9 列，`source_id` 用登记过的外部源，`accessed_date` 必填（空则判错），`independence_group` 不得用 `book_` 前缀。
4. **引文规范**：外部来源按需摘引，不改写、不把摘要冒充原文；本地来源仍须逐字核对。
5. **不晋级**：外部可查只补事实，不改 `evidence_status`——手册规定 `externally_verified` 仅人工赋值，脚本不得自动提升。
6. **双向闭环**：证据表引了外部源，卡片 `sources` 必须标 `origin: external`；标了 `origin: external` 却没有对应证据行，同样判错。两个方向都由 `check_pipeline.py` 检查。
7. **冲突就记冲突**：外部数字与原书或另一外部源不一致时，写进 `conflicts` 或 `limits`，两说并记，不取平均、不挑顺眼的那个（例：候姆皋弓长度 152 cm 与 64 英寸两说；圣阿舍利同名两地）。

## 十、验收"""
assert old_tail in s
s = s.replace(old_tail, new_tail, 1)
p.write_text(s, encoding="utf-8")
print("契约已补第九节")
