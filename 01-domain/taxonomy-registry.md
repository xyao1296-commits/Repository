# Taxonomy Registry — 设计史知识元类型体系 v1.0

本文件定义「设计史」知识库的知识元类型注册规则。基础类型沿用通用 8 类；本文件对每类给出**设计史语境下的子类（sub_type）、边界判定与命名示例**。

## 一、设计原则

1. **基础类型先行**：8 类 knowledge unit，4 类 structure node。
2. **发现优先于预设**：新类型必须来自摄入、查询、审查中反复出现的结构性需求；不因单个案例新增类型。
3. **类型晋升有证据**：候选类型必须证明现有 8 类无法清晰表达其语义角色。
4. **迁移可恢复**：新增、合并、弃用类型须保留映射记录。
5. **领域可替换**：设计史是 8 类基础类型的一个实例领域，共享同一套生命周期与审查协议。

## 二、Knowledge Units（8 类基础类型）

| 目录 | type | 设计史语境中的角色 |
|------|------|------|
| `persons/` | `person` | 自然人行动者：设计师、设计理论家/批评家/史学家、建筑师、工程师、企业家、工匠、教育者 |
| `institutions/` | `institution` | 组织实体：设计学校、制造商/企业、设计事务所、博物馆、出版社/期刊、行业协会、政府机构 |
| `places/` | `place` | 地理空间：城市、区域、工厂/作坊、展览场馆、学校校园 |
| `works/` | `work` | 设计物/视觉与物质对象：家具、产品、海报、字体、纺织品、室内、交通工具、包装、陶瓷/玻璃/珠宝 |
| `publications/` | `publication` | 书目身份文本：宣言、专著、期刊、图录、教科书、专利、报告 |
| `terms/` | `term` | 稳定术语/概念：设计运动、风格、设计原则、材料概念、方法名 |
| `procedures/` | `procedure` | 可操作知识：制造工艺、材料技法、设计方法 |
| `events/` | `event` | 单一历史发生项：展览、博览会、创立、竞赛、发布、运动里程碑 |

## 三、Structure Nodes（4 类）

| 目录 | node_type | 角色 |
|------|-----------|------|
| `structure/domains/` | `domain` | Level 1 总问题域（当前：设计史） |
| `structure/dimensions/` | `dimension` | Level 2 分析维度（待涌现） |
| `structure/themes/` | `theme` | 稳定问题群（Level 3） |
| `structure/topics/` | `topic` | 可研究问题（Level 4，组织多类 KU 材料） |

> canonical hierarchy 为 `domain → dimension → theme → topic → KU`。
> structure node 不是 knowledge unit。一个对象可包含多个 unit 时提升为 structure node。

## 四、设计史边界判定顺序

遇到一个对象，按以下顺序判定（知识种类优先于对象种类）：

```
① 一词可下定义，是稳定的概念/运动/风格/原则？        → term
② 可重复、有角色与步骤的操作（工艺/方法）？           → procedure
③ 一次性、有起止时间与参与者（展览/创立/竞赛）？       → event
④ 是组织实体（学校/制造商/博物馆/协会）？             → institution
⑤ 是地理空间（城市/工厂/场馆/校园）？                 → place
⑥ 是可观看/使用/触摸的设计物（家具/海报/产品/室内）？  → work
⑦ 是文本，且已刊行、具书目身份？                      → publication
⑧ 单个自然人？                                       → person
```

### 设计史关键边界辨析

| 易混 | 判定 |
|---|---|
| **work vs term** | 一把具体的椅子（work）vs「椅子」这个类别/概念（term） |
| **work vs procedure** | 一件具体家具（work）vs 制造它的工艺（procedure，如曲木工艺） |
| **term vs procedure** | 一个设计原则/风格名（term，如「功能主义」）vs 具体怎么做（procedure，如「曲木成型」） |
| **institution vs place** | 学校/制造商（组织，institution）vs 其校舍/厂房（空间，place） |
| **event vs procedure** | 一次具体的博览会（event）vs 反复使用的策展/生产方法（procedure） |
| **批量产品 vs 单件作品** | 都是 work；用 `production_nature` 字段区分，不另设类型 |
| **设计师 vs 制造商** | 都是端点；work 卡用 `designer` 与 `manufacturer` 字段分别记录，二者常是不同实体 |

## 五、各类型子类（sub_type，受控枚举）

> 未列出的值一律非法。子类用于决定字段模板，可随来源材料增加——但新增必须先入候选队列，攒够同类再转正。

### person（人物）

`industrial_designer`（工业设计师）· `graphic_designer`（平面设计师）· `furniture_designer`（家具设计师）· `textile_designer`（纺织/图案设计师）· `fashion_designer`（服装设计师）· `interior_designer`（室内设计师）· `architect`（建筑师）· `engineer`（工程师）· `design_theorist`（设计理论家）· `design_critic`（设计批评家）· `design_historian`（设计史学家）· `entrepreneur`（企业家/制造商）· `craftsman`（工匠）· `educator`（教育者）· `patron`（赞助人）· `other`

### institution（机构）

`design_school`（设计学校）· `art_school`（艺术学校）· `manufacturer`（制造商/生产企业）· `company`（公司/品牌方）· `studio`（工作室）· `consultancy`（设计事务所/咨询）· `museum`（博物馆）· `gallery`（画廊）· `publisher`（出版社）· `periodical`（期刊编辑部）· `guild`（行会）· `professional_association`（行业协会）· `government_body`（政府机构）· `research_institute`（研究机构）· `other`

### place（地点）

`city`（城市）· `region`（区域）· `country`（国家）· `factory`（工厂）· `workshop`（作坊）· `exhibition_venue`（展览场馆）· `school_campus`（学校校园）· `market`（市场/集市）· `district`（街区）· `other`

### work（作品/设计物）

`furniture`（家具）· `product`（产品）· `graphic`（平面/图形）· `poster`（海报）· `typography`（字体/排印）· `textile`（纺织品）· `fashion`（服装）· `interior`（室内）· `vehicle`（交通工具）· `appliance`（电器/器具）· `packaging`（包装）· `ceramic`（陶瓷）· `glass`（玻璃）· `jewelry`（珠宝）· `toy`（玩具）· `other`

### publication（出版物）

`manifesto`（宣言）· `monograph`（专著）· `journal`（期刊/论文）· `periodical`（定期刊物）· `catalogue`（图录/目录）· `textbook`（教科书）· `essay`（论文/短文）· `report`（报告）· `edited_volume`（文集）· `patent`（专利）· `manuscript`（未刊手稿）· `other`

### term（术语）

`design_movement`（设计运动）· `style`（风格）· `design_principle`（设计原则）· `concept`（概念）· `material`（材料概念）· `technique_name`（技法名）· `theoretical_framework`（理论框架）· `classification`（分类名）· `other`

### procedure（规程）

`manufacturing_process`（制造工艺）· `material_technique`（材料技法）· `design_method`（设计方法）· `workflow`（工作流程）· `analytical_method`（分析方法）· `other`

### event（事件）

`exhibition`（展览）· `fair`（博览会）· `founding`（创立/成立）· `competition`（竞赛/竞标）· `launch`（发布/投产）· `congress`（大会）· `movement_milestone`（运动里程碑）· `other`

## 六、废弃类型映射（通用，沿用）

| 旧 type | 新 type |
|---------|---------|
| `concept` | `term` |
| `technique` | `procedure` 或 `term` |
| `case` | `event` 或 structure node |
| `idea` | `term` 或 claim 层 |

## 七、类型候选观察队列

以下为设计史可能出现的结构性需求，**当前只观察，不新增类型/子类**。分两类：理论观察（未摄入前）与证据观察（第一章摄入后）。

### 7.1 证据观察（第一章「史前时代」摄入后）

| 候选子类 | 目标 type | 证据 | 晋升阈值 |
|---|---|---|---|
| `scholar`（学者/考古学家） | person | 托姆森、威尔逊、利基 3 例考古学家现用 `other` | 再攒 2–3 例即可转正 |
| `tool_type`（工具类型） | term（或 work 的 `tool`） | 手斧、扁斧、镰刀为类别、无个体定位 | 先定 work/term 边界规则 |
| `archaeological_site`（考古遗址）/ `geological_feature`（自然地貌） | place | 奥杜韦峡谷现用 `region`，不够贴切 | 洞穴绘画节补全后确认 |
| `archaeological_industry`（考古学文化/石器工业） | term | 奥杜韦、阿舍利现用 `classification` | 已 2 例，可接近转正 |
| `material_technique`（材料技法，与 `manufacturing_process` 区分） | procedure | 勒瓦卢瓦为石核打制，非工业制造 | 观察 |

详见 `03-processing/reports/ch01-type-boundary-review.md`。

### 7.2 理论观察（未摄入前）

| 候选对象 | 观察 | 当前处置 |
|---|---|---|
| 专利（patent） | 设计史大量涉及专利文件 | 先作 `publication` 的 `sub_type: patent` |
| 未刊档案/设计草图（sketch/archive） | 未刊材料频现 | 先作 `publication` 的 `sub_type: manuscript`；若反复无法归类再观察 |
| 原型/模型（prototype/model） | 设计过程产物 | 作 `work`，用 `production_nature: prototype/model` 表达 |
| 设计运动（movement） | 运动是跨多 KU 的问题群 | 作 `term`（sub_type: design_movement）或提升为 Theme/Topic |

### 7.3 边界规则候选（待采纳）

1. **work vs term（工具类器物）**：具名个体（出土地/年代/馆藏）→ work；器物类别/工具类型（无个体定位）→ term。
2. **term 子类拆分**：`classification` 拆为 `classification_system` 与 `archaeological_industry`。
3. **person 增 `scholar`**；**place 增 `archaeological_site`/`geological_feature`**；**procedure 增 `material_technique`**。

## 八、类型生命周期

```text
candidate -> needs_evidence -> ready_for_review -> approved -> active | merged | split | deprecated
```

新增、拆分、合并、弃用类型必须保留映射记录，KU 不因类型调整而复制。
