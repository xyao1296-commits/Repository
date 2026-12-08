# 仓库说明

本仓库是「设计史知识蒸馏系统」的完整工作副本：领域契约、来源文本、证据与判读、知识卡、四层结构、关系与图谱，以及对应的门禁脚本和逐章生成脚本。

## 目录结构

| 路径 | 内容 |
|---|---|
| `01-domain/` | Domain / Dimension / Type / 命名与工作流契约 |
| `02-sources/design-history-textbook/` | 第 1—20 章清洗后的逐字来源文本；`registry.yml` 为来源登记表 |
| `03-processing/catalog/` | 各章准入分类账（admit / pending / reject） |
| `03-processing/reports/` | 各章发现报告、补足台账、关系留白记录 |
| `04-knowledge/units/` | 知识卡（8 类）与 `_index.json` |
| `04-knowledge/evidence/` | 逐字证据表、`_claim_reviews.jsonl` 判读主数据、`_review.yml` 派生视图 |
| `04-knowledge/structure/` | Dimension → Theme → Topic 挂载真源 |
| `04-knowledge/relations.json`、`graph.json` | 正式关系与图谱数据 |
| `05-outputs/` | 树图、力导图及预览截图（可由数据重建） |
| `scripts/` | 门禁、索引、图谱、判读与状态派生脚本 |
| `scripts/chapters/` | 第 3—20 章清洗脚本、建卡脚本及 tail 输出模块 |
| `scripts/maintenance/` | 搭建过程中的一次性修补与复查脚本（历史留档） |
| `docs/` | 系统复查报告 |

## 数据现状（2026-12-08）

- 真实卡 1647 张（`source_backed`），历史草稿卡 12 张（保留，不升级为事实）。
- 证据 5820 条，判读 5818 条（supported 5161 / partial 657）。
- 正式关系 337 条；4 维度 / 7 Theme / 252 Topic；`graph.json` 1910 节点 / 2248 边。
- 全部门禁通过；17 条 WARN 为早期章节字段命名漂移，按「留档不降级」原则保留。
- 图谱视图比 `relations.json` 少 1 条，端点为历史草稿卡 `hermann-muthesius → deutscher-werkbund`，保留不删。

## 脚本入口

环境：Python 3.12+，依赖 PyYAML。

```bash
python scripts/check_pipeline.py      # 统一机械检查
python scripts/check_relations.py     # 关系谓词 / domain-range / 引文回原文
python scripts/validate.py            # 卡片格式校验
python scripts/status.py              # 状态派生
python scripts/semantic_review.py     # 判读覆盖与断言指纹
python scripts/index.py               # 索引
python scripts/graph.py               # 关系与图谱数据
python scripts/structure_build.py     # 结构层索引
```

新增判读后需先 `python scripts/semantic_review.py --stamp` 建立指纹基线，再跑门禁。

## 不变量

1. 不编造：所有事实卡必须 `source_backed`，单来源、逐字引文可回查。
2. 引文断言：建卡脚本用 `q(line, quote)` 对清洗源逐字校验。
3. 关系受控：谓词须符合 `relation-types.md` 的 domain/range；留白关系只记录不建边。
4. 判读保留：`partial` 照实保留，留档不降级，不因门禁结果改判。
5. 历史任务不重跑：早期章节产物只保留与修复，不整体重建。
