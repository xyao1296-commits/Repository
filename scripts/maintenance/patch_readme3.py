# -*- coding: utf-8 -*-
"""README 计数与脚本清单同步到三件事完成后的实况。"""
import pathlib
import re
import subprocess
import sys

p = pathlib.Path("E:/知识库/my-agent/README.md")
s = p.read_text(encoding="utf-8")

REPL = [
    ("| 第五步：知识发现（KU→Topic→Dimension） | ✅ 完成 | 4 维度 + 13 Topic 结构节点（proposed）"
     "+ `discovery-ch01-02.md`、`discovery-ch03.md` 报告 |",
     "| 第五步：知识发现（KU→Topic→Theme→Dimension） | ✅ 完成 | 4 维度 + 7 Theme + 13 Topic 结构节点"
     "（均 proposed）+ `discovery-ch01-02.md`、`discovery-ch03.md` 报告；Theme 层建于 2026-12-03，"
     "规则见 `dimension-registry.md` §1.3 |"),

    ("| 第六步：机械脚本层（环境+脚本） | ✅ 完成 | Python 3.12 + PyYAML；`scripts/` 下 6 个脚本全部通过"
     "（check_pipeline 机械错误 0） |",
     "| 第六步：机械脚本层（环境+脚本） | ✅ 完成 | Python 3.13 + PyYAML；`scripts/` 下 9 个脚本 + 14 个单测全部通过"
     "（check_pipeline 机械错误 0，semantic_review 语义错误 0） |"),

    ("| 第七步：证据层 + 语义判读 | ✅ 完成 | 71 张证据表（179 条证据行，逐字引文 + claim_scope）"
     "+ `_review.yml` + `_claim_reviews.jsonl`（175 条判读，每条都必须落在一条证据行上） |",
     "| 第七步：证据层 + 语义判读 | ✅ 完成 | 71 张证据表（196 条证据行 / 186 条独立引文，逐字引文 + claim_scope）"
     "+ `_review.yml` + `_claim_reviews.jsonl`（194 条判读，每条带断言指纹，改正文或引文即失效） |"),

    ("- **脚本**（对应手册 `05-scripts/`，在 `scripts/` 下）：`validate.py`（格式校验）、"
     "`check_relations.py`（关系校验：谓词/domain-range/引文回原文）、`status.py`（状态派生）、"
     "`index.py`（索引）、`graph.py`（关系/图谱）、`structure_build.py`（结构索引）、"
     "`check_pipeline.py`（统一只读检查，已并入关系校验、sub_type 枚举、材质↔子类型一致性）。",
     "- **脚本**（对应手册 `05-scripts/`，在 `scripts/` 下）：`validate.py`（格式校验）、"
     "`check_relations.py`（关系校验：谓词/domain-range/引文回原文）、`status.py`（状态派生）、"
     "`index.py`（索引）、`graph.py`（关系/图谱）、`structure_build.py`（结构索引，含 Theme 反查）、"
     "`check_pipeline.py`（统一只读检查，已并入关系/sub_type/材质/判读/主维度/层级链/外部来源闭环）、"
     "`semantic_review.py`（语义审阅覆盖 + 断言指纹，`--stamp` 建基线、`--strict` 要求全 supported）、"
     "`refill_ledger.py`（未载字段补足台账）、`test_semantic_review.py`（单测）。"),

    ("- **图谱范围**：`graph.json` 只含 71 张 `source_backed` 卡（71 + 13 Topic + 4 Dimension = 88 节点 / 108 边）；",
     "- **图谱范围**：`graph.json` 只含 71 张 `source_backed` 卡（71 + 13 Topic + 7 Theme + 4 Dimension = 95 节点 / 129 边，"
     "层级边只走 `dimension → theme → topic` 一层，不设 topic→dimension 捷径）；"),
]
for a, b in REPL:
    assert a in s, a[:40]
    s = s.replace(a, b, 1)

# 补两段现状说明
anchor = "- **sub_type 现状**"
extra = ("- **Theme 层**：7 个 Theme 覆盖 13 个 Topic（`04-knowledge/structure/themes/`），"
         "`writing-systems` 同时属 T1、T2（多对多），其余各属一个；D4 只有 1 个 Theme，"
         "理由与补建条件见 `dimension-registry.md` §2。\n"
         "- **补足现状**：未载字段 64 处，已按 `03-processing/reports/refill-ledger.md` 分类——"
         "**外部可核实的 19 处已全部补入**（12 张卡 / 7 个外部源，均带 `origin: external` 与证据行），"
         "剩 22 处属原书范围但原文未写、42 处语义上无此属性。外部引文不逐字核对本地原文，"
         "改为校验 `accessed_date` + `origin` 双向闭环。\n")
assert anchor in s
s = s.replace(anchor, extra + anchor, 1)

p.write_text(s, encoding="utf-8")
print("README 已更新")
