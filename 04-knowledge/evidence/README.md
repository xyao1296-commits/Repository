# 证据层（Evidence）

本目录保存知识元的证据记录与语义判读。系统铁律：**有值必有证据**，每条知识陈述必须回溯到来源的逐字引文（`original_quote`），状态由证据派生。

## 一、结构

| 文件 | 粒度 | 内容 |
|---|---|---|
| `<type>/<slug>.md` | 证据行级 | 9 列证据表（逐字段/逐陈述） |
| `_review.yml` | 证据行级判读 | evidence_id → claim_ids / stance / support_review |
| `_claim_reviews.jsonl` | 陈述句级判读 | claim_id → outcome（supported/partial/unsupported/unverifiable） |
| `_support_bundles.yml` | 组合级判读 | 多证据合证（暂空，单源阶段无组合） |

## 二、证据表 9 列

```
| evidence_id | ku_id | field | source_id | source_span | original_quote | claim_scope | independence_group | accessed_date |
```

- `evidence_id`：全局唯一，`evd-<slug>-<NNN>`
- `ku_id`：卡片路径（相对 `04-knowledge/`，如 `units/terms/design`）
- `source_id`：精确等于卡 `sources[].evidence_ref.doc_id`
- `source_span`：可回访定位（本章为节名；原文是粘贴件，无行号）
- `original_quote`：**原书来源逐字必填**，不改写、不反译
- `accessed_date`：外部来源必填；原书来源写 `—`

## 三、claim_scope 五级

| 级别 | 能证明什么 |
|---|---|
| `entity_identity_only` | 只证明对象存在/身份 |
| `basic_fact` | 一个基本事实（年代、地点） |
| `bibliographic_fact` | 书目信息 |
| `source_claim` | 来源里这样说了（来源的直接陈述） |
| `interpretive_claim` | 解释性主张（作者的分析/判断） |

## 四、independence_group

| 分组 | 成员 |
|---|---|
| `book_<doc_id>` | 某本原书（同书不同章节同组，不算独立来源） |
| `wikimedia` | Wikipedia、Wikidata |
| `authority_record` | 权威规范档 |
| `scholarly_independent` | 独立学术著作 |
| `archive_original` | 档案原件 |
| `independent_web` | 独立非学术网页 |

## 五、当前状态

- **来源**：`design-history-textbook`（设计史教材，书名待补），第 1、2 章。
- **independence_group 统一为 `book_design-history-textbook`**：全部 30 张卡来自同一本书，是单源，不构成独立印证。
- **accessed_date**：原书来源，写 `—`。
- **单源封顶 `source_backed`**：本次证据层不产生 `partially_verified`/`externally_verified`（需 ≥2 个独立分组）。
- 12 张 `model_draft` 草稿卡无来源，不在证据层范围（`sources: []`，`unverified`）。

## 六、语义判读三件套

审阅完成 ≠ 支持成立。`partial` / `unsupported` / `unverifiable` 仍须修订或补证。详见 `_review.yml`、`_claim_reviews.jsonl`。
