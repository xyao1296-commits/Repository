# Knowledge Unit 字段与存储契约 v1.0 — 设计史

本文件是 `04-knowledge/units/**/*.md` 的唯一字段与 frontmatter 存储权威。8 类 KU 为 `person`、`institution`、`place`、`work`、`publication`、`term`、`procedure`、`event`；structure node、claim 和 Cluster 不使用 KU `type`。

## 一、机械必需字段

缺失属于结构错误：

```yaml
title: 中文名（English Name）
name_en: English Name
type: person | institution | place | work | publication | term | procedure | event
sources:
  - <source-record>
created: YYYY-MM-DD
updated: YYYY-MM-DD
confidence: low | medium | high
consensus: confirmed | disputed | tentative
source_count: 1
last_verified: YYYY-MM-DD
review_due: YYYY-MM-DD
version: 1
```

推荐字段为 `sub_type`、`tags` 和 `evidence_status`。`sub_type` **不是自由字符串**——取值必须落在 `sub-types.yaml` 对应 type 的 `allowed` 列表内，`check_pipeline.py` 强制校验；材质类子类型（`ceramic`／`bronze_vessel`）还须与卡内 `medium` 一致（陶器标签配陶土，青铜标签配青铜），否则报错。新增值先改枚举表、再改卡。`verification_level` 在 `consensus != tentative` 时必须存在。`primary_domain`、`primary_dimension`、`primary_theme` 与 `topic_memberships` 是五级层级的目标字段；维度尚未建立前的缺失属于研究债务，不冒充结构错误。

## 二、可选字段组

可选字段只在有真实内容时写入；不得用空占位制造「完整」。空数组在 schema 明确允许集合值时合法。

```yaml
sub_type:
tags: []
disambiguation:
doc_id:

name_original:
language_original:
script_original:
name_latinized:
name_ascii:
name_zh:
aliases: []
authority_sources: []
translation_status:
translation_note:

evidence_status: unverified | source_backed | partially_verified | externally_verified | model_supported
verification_level: L1 | L2 | L3 | L4 | L5 | L6 | L7
verification_methods: []

primary_domain:
secondary_domains: []
primary_dimension:
secondary_dimensions: []
primary_theme:
secondary_themes: []
role_in_theme:
topic_memberships: []
hierarchy_scope_note:

relations: []
weak_associations: []
related: []              # 只作历史兼容，不是正式 relation 权威
conflicts: []            # 只作历史兼容；现行冲突记录在 work package
```

## 三、来源结构

`sources` 是来源绑定列表，`source_count` 必须等于实际去重后绑定的条目数：

```yaml
sources:
  - citation: "Chicago 17th 可引用条目"
    location: "chapter / page / figure / source span"
    evidence_ref:
      doc_id: "<来源目录标识>"
      source_file: "02-sources/<doc-id>/<真实文件路径>"
      chapter_id: "<章节标识>"
      chunk_id: null
```

- `evidence_ref.doc_id` 必须对应真实来源目录。
- `evidence_ref.source_file` 只能写真实存在的仓库路径，不得假设固定路径。
- 无法精确定位时不写伪路径，使用 `source_file_status: needs_precise_source_file` 并记录原因。
- 设计史来源常为教材章节、图版、厂商图录、专利文件、展览目录——`location` 须写明具体章节/图版号/页码，不写「某书」泛称。

## 四、名称与身份

- `name_en` 优先取自原始来源或可审查权威来源；不得只根据 slug 静默推断。
- 来源确无英文名时，可由 Agent 明确转写，并在 `translation_note` 或工作包 decision 记录依据与不确定性。
- `type` 是对象类别，不是唯一性依据；同一现实对象不得因类型标签差异重复建档。
- 文件命名、同名消歧和类型判断见 `01-domain/taxonomy-registry.md` 与 `01-domain/naming-conventions.md`。

## 五、类型专有内容（设计史适配核心）

下列字段是语义建构提示，不是全库统一必需字段。只有来源支持时才写入；缺失默认是内容债务，不是机械结构故障。

### person（人物）

设计史人物以「设计领域 + 代表设计 + 关联机构/企业」为核心：

```yaml
birth_death:              # 生卒年
nationality:              # 国籍/文化背景（历史政治归属与今国籍分写）
design_discipline: []     # 设计领域：industrial / graphic / furniture / textile / fashion / interior ...
occupation: []            # 身份标签：设计师/理论家/批评家/建筑师/工程师/企业家/工匠/教育者
education:                # 教育与师承（学校、导师、训练，不把现代学位硬套历史人物）
associated_institutions: []  # 关联机构/企业/学校（任职、任教、合作、创立）
contribution_scope:       # 贡献范围（与后世应用、误归区分）
representative_works: []  # 代表设计（链接到 work 卡）
key_publications: []      # 代表著述/宣言（链接到 publication 卡）
influenced_by: []         # 受谁影响（师承/风格来源，关系强度与证据相称）
influences: []            # 影响了谁（区分直接影响、相似性与后人评价）
```

### institution（机构）

机构需区分「学校（教育）/制造商（生产）/博物馆（收藏）/协会（行业）」不同职能：

```yaml
official_name:            # 机构正式名称及原语
institution_type:         # 实际组织性质，与 sub_type 对应
location:                 # 所在地（机构 ≠ 同名建筑/城市）
active_period:            # 存续/活动时期，日期含义写明（成立/开放/停办）
parent_institution:       # 上级/隶属机构
founders: []              # 创立者
functions: []             # 实际职能（教学/生产/收藏/出版/行业组织），不写「重要机构」套话
products_or_collections: []  # 制造商的产品线/品牌，或博物馆的馆藏方向
curriculum: []            # 学校课程/教学方向（仅学校适用）
associated_persons: []    # 相关人物（设计师/教员/创始人，说明关系）
associated_works: []      # 相关设计物（生产/收藏/展出/委托）
```

### place（地点）

```yaml
modern_name:              # 现用地名
historical_names: []      # 历史称谓及年代/范围
place_type:               # 城市/区域/工厂/作坊/展览场馆/校园
coordinates:              # 坐标（区域与线路不强行变成单点）
spatial_scope:            # 本条采用的地理范围与定义来源
administrative_context:   # 行政归属及时期
period_active:            # 作为设计中心/生产地/办学地的活跃时期（与研究重点时期区分）
related_events: []        # 相关展览/活动/事件
associated_institutions: []  # 相关机构
```

### work（作品/设计物）—— 设计史最核心类型

设计史 work 的关键：**设计师与制造商分列、生产性质明确、有功能**：

```yaml
title_original:           # 原题名及题名变体
designer: []              # 设计师（个人/团队/匿名/企业设计部；不强行指定单一作者）
manufacturer: []          # 制造商/生产企业（与设计师分列，常是不同实体）
year:                     # 设计/生产年份（设计年、投产年、版本年分别记录）
medium: []                # 材料/媒介（材质、技法）
production_method: []     # 生产工艺（链接 procedure）
function:                 # 功能/用途（设计物与纯艺术对象的关键区别）
production_nature:        # mass_produced / unique / limited_edition / prototype / model
version_or_model:         # 型号/版本（原作/量产版/复刻版/授权仿制逐件区分）
dimensions:               # 尺寸 + 单位 + 测量对象
format:                   # 形制/版式/载体
collection:               # 现藏/保管（原作、版本、复制品分开）
image_assets: []          # 真实图像文件/链接及版本
visual_features: []       # 可观察特征（造型、色彩、结构、图形编码）
intended_user:            # 预期使用者/受众
cultural_context:         # 创作/生产/消费的文化条件
design_analysis:          # 设计分析（构图/功能/编码/机制，写明分析归属）
```

### publication（出版物）

```yaml
title_original:           # 原题名
author: []                # 作者/编者/责任者
publication_year:         # 出版年（版本年与印刷年分开）
publisher:                # 出版机构
language:                 # 语言
doi:                      # DOI（如有）
isbn:                     # ISBN（对应版本）
worldcat:                 # OCLC/WorldCat 记录（未查到不生成号码）
archive_url:              # 馆藏/数字档案链接
edition:                  # 版次
journal:                  # 期刊名（论文）
volume_issue:             # 卷期
pages:                    # 页码
core_arguments: []        # 核心论点（图录不强行虚构总论点）
methodology:              # 研究/编制方法
key_concepts_introduced: []  # 来源可证明的概念贡献
impact:                   # 接收/影响（保留具名证言及时间）
```

### term（术语）

```yaml
term_original:            # 原文术语
term_original_language:   # 原文语言
term_zh:                  # 中文学术译名（避免过宽译名抹去技术区别）
academic_translation_status: confirmed | provisional | disputed | machine_suggested
definition:               # 定义与必要特征（不用单件例子代替概念）
scope_note:               # 适用范围、排除项、边界
sub_type:                 # design_movement / style / design_principle / concept / material ...
proposed_by: []           # 提出者（有证据才写）
proposed_period:          # 形成/使用时期（不把最早见例当确定发明年）
broader_terms: []         # 上位概念
narrower_terms: []        # 下位概念
related_terms: []         # 邻近概念
distinctions: []          # 与易混概念/对象的区别
examples: []              # 有来源的实例（实例特征不全升为定义）
historical_context:       # 历史环境与使用情境
```

### procedure（规程）

```yaml
action_name:              # 方法的动作对象及目标（回答「要做什么」）
name_en:                  # 英文名（优先 gerund 形式）
period_developed:         # 发展/成熟/流行时期（分别判断）
developed_by: []          # 实践者/提出者/发展者（证据充分才认定唯一发明者）
inputs: []                # 所需材料/信息/前提
materials_used: []        # 材料与工具及适用年代
process_steps:            # 有序步骤（动作 + 结果 + 工具）
outputs: []               # 产出的实体/数据/图形
operating_mechanism:      # 输入经操作如何产生结果（procedure 的核心知识）
constraints: []           # 使用条件、局限与参数范围（不编造统一数值）
roles: []                 # 参与角色及分工
example_works: []         # 应用实例（作品与方法区分）
predecessor_procedures: []  # 前身工艺（只有比较依据时明确为邻近比较）
successor_procedures: []  # 后续/替代工艺（保留地区、时期、用途限定）
significance:             # 方法带来的具体能力与历史作用
```

### event（事件）

```yaml
date:                     # 起止/精确日期及精度（date_range）
location:                 # 发生地点
participants: []          # 参与人/组织/机构及角色
cause:                    # 来源支持的起因/背景（解释不自动等于因果）
process:                  # 按时间/阶段展开的过程
result:                   # 已知结果（区分即时结果与后续影响）
associated_works: []      # 相关设计物（展出/发布/竞赛获奖）
associated_publications: []  # 相关报告/图录/文献
source_basis:             # 支撑时间、参与、过程、结果的不同证据
```

## 六、文件与正文边界

1. 每个 KU 只有一组起止 `---` frontmatter，文件编码为 UTF-8。
2. 字段推荐顺序为身份 → 分类 → 来源 → 层级 → relation → 生命周期 → 验证。
3. 正文从 `## 描述`/`## 定义` 开始，不残留第二段 YAML。
4. 正文与 frontmatter 的验证状态不得冲突。
5. 字段、来源路径和 relation 涉及不同语义，正式修订先形成 exact change-set，再跑门禁。

## 七、状态诚实

无人工工作流下，新建 KU 不得直接写为 `confirmed` 或 `externally_verified`。推荐初始状态为 `confidence: medium`、`consensus: tentative`、`evidence_status: source_backed`；证据不足时保留 `needs_evidence`、`external_not_found`、`unresolved` 或 `deferred`。单一来源、QID 或脚本分数不得自动晋级。

## 八、判读与归属的可验证性

1. **每条判读都要有一条证据行**：`_claim_reviews.jsonl` 里的 `(ku_id, field)` 必须能在该卡证据表中找到对应行。判读写「原文逐字支持」，而证据表没有记下支撑它的那句原文，这条判读就无法复核，`check_pipeline.py` 直接判错。
2. **判读的 `field` 必须是卡上真实存在的位置**：frontmatter 键、正文 `- **字段**:` 条目、`##` 小节标题三选一（括号补充在比对时归一）。
3. **`outcome` 不得与逐来源 `verdict` 矛盾**：`supported` 不能配 `partial` 判读，`partial` 也不能配全 `supported` 的逐来源判读。
4. **`topic_memberships[].role` 取白名单值**：`key_person` / `representative_work` / `term_anchor` / `procedure` / `geographical_context` / `source_publication`。新增取值先改 `kds_lib.VALID_MEMBER_ROLES` 再改卡，不得直接写同义词。
5. **主属恰好一个**：`topic_memberships` 非空时，`primary: true` 必须且只能有一个；非主属显式写 `primary: false`。
6. **`_review.yml` 是派生视图**：由 `build_review.py` 从 jsonl 重建，两者 claim_id 集合必须一致，漂移即报错。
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

## 十、验收

- 必需字段、枚举、type/目录与 source path 通过审计脚本。
- `source_count` 与真实绑定来源一致。
- `required_field_missing` 不新增；推荐字段和类型专有内容缺口进入研究债务。
- 层级映射、relation mirror 和验证正文不与各自权威索引冲突。
