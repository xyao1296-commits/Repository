# 知识元正文模板 v1.0 — 设计史

> 只适用于 8 类 KU：person / institution / place / work / publication / term / procedure / event。

## 一、通用结构

所有 KU 正文至少包含：

1. `## 描述` 或 `## 定义`
2. `## 核心内容`
3. `## 在层级体系中的位置`
4. `## 相关知识元`
5. `## 验证状态`
6. `## 参考文献`

`## 相关知识元` 是兼容展示章节；正式关系以 relation index 与 frontmatter `relations` 镜像为准。

## 二、通用模板

```markdown
## 描述

<1-3 句中文精确描述，说明对象边界与本体系相关性。>

## 核心内容

<按类型填写专有字段；不得用空泛摘要替代对象内容。>

## 在层级体系中的位置

- primary_domain: design-history
- primary_dimension: （待维度涌现）
- primary_theme:
- topic_memberships:
- role_in_theme:
- scope_note:

## 相关知识元

- [中文名（关系说明）](../<type>/<slug>.md)

## 验证状态

- evidence_status:
- verification_level:
- last_verified:
- no-data / external_lookup:
- limits:

## 参考文献

1. <Chicago 17th citation>
```

## 三、类型专有内容提示

### person

```markdown
## 核心内容

- **name_original**:
- **name_zh**:
- **birth_death**:
- **design_discipline**:
- **occupation**:
- **nationality**:
- **education**:
- **associated_institutions**:
- **contribution_scope**:
- **representative_works**:
- **key_publications**:
```

### institution

```markdown
## 核心内容

- **official_name**:
- **institution_type**:
- **location**:
- **active_period**:
- **parent_institution**:
- **founders**:
- **functions**:
- **products_or_collections**:   # 制造商写产品线/品牌；博物馆写馆藏方向
- **curriculum**:                # 仅学校适用
- **associated_persons**:
- **associated_works**:
```

### place

```markdown
## 核心内容

- **modern_name**:
- **historical_names**:
- **place_type**:
- **coordinates**:
- **spatial_scope**:
- **administrative_context**:
- **period_active**:
- **related_events**:
- **associated_institutions**:
```

### work —— 设计史核心模板

```markdown
## 描述

<说明这是可观看/使用/触摸的设计物；区分设计者与制造商、原作与量产版。>

## 核心内容

- **title_original**:
- **designer**:
- **manufacturer**:
- **year**:
- **medium**:
- **production_method**:
- **function**:
- **production_nature**:        # mass_produced / unique / limited_edition / prototype / model
- **version_or_model**:
- **dimensions**:
- **format**:
- **collection**:
- **image_assets**:
- **visual_features**:
- **intended_user**:
- **cultural_context**:
- **design_analysis**:
```

### publication

```markdown
## 核心内容

- **title_original**:
- **author**:
- **publication_year**:
- **publisher**:
- **language**:
- **doi**:
- **isbn**:
- **edition**:
- **core_arguments**:
- **methodology**:
- **key_concepts_introduced**:
- **impact**:
```

### term

```markdown
## 定义

<术语定义、适用边界与本领域语境。>

## 核心内容

- **term_original**:
- **term_zh**:
- **definition**:
- **scope_note**:
- **sub_type**:                 # design_movement / style / design_principle / concept / material
- **proposed_by**:
- **proposed_period**:
- **broader_terms**:
- **narrower_terms**:
- **related_terms**:
- **distinctions**:
- **examples**:
- **historical_context**:
```

### procedure

```markdown
## 描述

<说明这是可执行、可复用或可传授的操作性知识（工艺/方法）。>

## 核心内容

- **action_name**:
- **period_developed**:
- **developed_by**:
- **inputs**:
- **materials_used**:
- **process_steps**:
- **outputs**:
- **operating_mechanism**:
- **constraints**:
- **roles**:
- **example_works**:
- **predecessor_procedures**:
- **successor_procedures**:
- **significance**:
```

### event

```markdown
## 描述

<说明时间、地点、参与者与发生项边界。>

## 核心内容

- **date**:
- **location**:
- **participants**:
- **cause**:
- **process**:
- **result**:
- **associated_works**:
- **associated_publications**:
- **source_basis**:
```

## 四、易错清单

1. 禁止使用旧类型 ideas / concepts / techniques / cases。
2. 禁止把 claim 写成 KU 正文。
3. 禁止把 structure node（dimension/theme/topic）写成 KU 正文。
4. 禁止将 `related` 当作正式关系证据。
5. 禁止因 Wikipedia / Wikidata 无结果删除或否定 KU。
6. 禁止输出中的解释性概括直接回填为 KU 事实。
7. 设计史特有条目：禁止把**设计师与制造商**合并为一人；禁止把**批量产品与单件原作**合并为一件；禁止把**设计年代、投产年代、版本年代**混写成一个年份。
