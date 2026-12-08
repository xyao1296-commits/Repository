# 关系谓词契约 — 设计史 v1.4

> 设计史知识元之间的关系谓词（受控）。谓词的 domain/range 是强制表，不匹配的关系不建。
> 禁止泛关联：`related_to`、`associated_with` 一律禁止。
> 本文件定义的是关系**类型**，不含任何实际关系实例。

## 一、谓词总表

| 谓词 | domain → range | 含义 | 反向 |
|---|---|---|---|
| `designer_of` | person → work | 设计师设计了某设计物 | `designed_by` |
| `created_by` | work → person | 某物由某人创作（非设计师创作者通用） | `creator_of` |
| `manufactured_by` | work → institution | 某设计物由某制造商生产 | `manufactures` |
| `produced_via` | work → procedure | 某设计物用某工艺生产 | `used_to_produce` |
| `designed_for` | work → person/institution | 为某委托方/品牌设计 | `commissioned` |
| `founder_of` | person → institution | 创办某机构 | `founded_by` |
| `member_of` | person → institution | 成员/任职 | `has_member` |
| `taught_at` | person → institution | 在某机构任教 | `had_teacher` |
| `directed_by` | institution → person | 由某人执掌（校长/主管） | `director_of` |
| `trained_by` | person → person | 师承 | `trained` |
| `studied_at` | person → institution | 就读于 | `educated` |
| `influenced_by` | person → person | 受某人影响 | `influenced` |
| `authored_by` | publication → person | 著作/宣言作者 | `author_of` |
| `published_by` | publication → institution | 出版机构 | `publisher_of` |
| `proposed_by` | term → person | 术语/原则提出者 | `proposed` |
| `exemplified_by` | term → work | 术语体现于某作品（风格/原则的实例） | `example_of` |
| `part_of_movement` | person/work → term | 属于某设计运动/风格 | `movement_contains` |
| `predecessor_of` | procedure → procedure | 前身工艺 | `successor_of` |
| `located_at` | work/institution/event → place | 位置/所在地 | `location_of` |
| `exhibited_at` | work → event | 某设计物在某展览/博览会展出 | `exhibited` |
| `participated_in` | person/institution → event | 参与某事件 | `had_participant` |
| `organized_by` | event → person/institution | 事件组织者 | `organized` |
| `named_after` | term/place → place/term/person | 名称得自某地/某词/某人 | `gave_name_to` |
| `derived_from` | work/term/procedure → work/term/procedure | 形制或技术承袭自另一件（须有承袭语句） | `source_of` |
| `succeeded_by` | term → term | 分类或工艺序列上的后继 | `preceded_by` |
| `part_of` | term/work → term | 同一分类体系内的层级包含（书体 ∈ 文字系统；器物 ∈ 某考古文化） | `has_part` |
| `documented_in` | work/procedure → publication | 某设计物/工艺见于某文献的记载 | `documents` |

## 二、设计史专属谓词说明

### 2.1 生产/创作三分（设计史核心）

| 谓词 | 区分 |
|---|---|
| `designer_of`（person → work） | 设计者（构想/造型） |
| `manufactured_by`（work → institution） | 制造商（量产/生产） |
| `produced_via`（work → procedure） | 工艺（怎么造出来的） |

> 一件设计物可以同时有三个端点：设计师（谁想的）、制造商（谁造的）、工艺（怎么造的）。不得混为一谈，也不得因同名合并。

### 2.2 年代与角色限定

每条关系必须带 `time` 与 `role`，不能从端点日期推导：
- `member_of` 需写任职起止；`taught_at` 需写任教起止；`directed_by` 需写任期。
- `manufactured_by` 需写生产年代（量产版 ≠ 原作的制造者）。

### 2.3 禁止泛关联

- `related_to` / `associated_with` 一律禁止。
- 同一来源共现、同一章节提及、同属某 Topic，都不自动成为正式关系。
- 设计运动（term）内部的「多人多作品谱系」是 Theme/Topic 的候选，不是单条关系。

### 2.4 语料驱动新增（v1.1）

前 22 条谓词是从现代设计史（设计师／制造商／运动／机构）推出来的。第 1–2 章是史前与早期文明，实际句式是「得名于」「演变为」「取代了」「属于某体系」，一条都接不上，所以 `relations.json` 长期只有 1 条。v1.1 按 §5 的转正规则补 4 条，门槛是「原文实例 ≥5 条」，每条都给出可复算的行号（括号内为两端均已建卡、因而实际落库的条数）。

| 谓词 | 原文实例 | 出处（章-行） | 落库 |
|---|---|---|---|
| `named_after` | 7 | ch01 L0037 得名于、L0041 名字起源于、L0053 命名源于；ch02 L0077 来源于（hieros+glyphein）、L0079 得名于（同名植物）、L0079 来源于（demos）、L0103 得名于（弥诺斯王） | 2（另有 1 条待补：奥瑞纳→奥瑞纳克） |
| `derived_from` | 6 | ch02 L0029 发源于（象形文字→楔形）、L0043 秉承于（印章→硬币）、L0067 直接促进了（腓尼基→希腊字母、腓尼基→罗马字母）、L0109 后来的版本（线形文字A→B）、L0145 沿用（商→周技术）、L0151 铸造方式和青铜一样（范铸→铁铸） | 4 |
| `succeeded_by` | 6 | ch01 L0041 之后的新式工具、L0051 演变而来（阿舍利→莫斯特）；ch02 L0057 取代了（单排→双排桨）、L0059 取代了（双排→三排桨）、L0139 之后的二里岗、L0145 继商朝之后 | 8 |
| `part_of` | 5 | ch02 L0157 甲骨文、金文；L0159 大篆；L0163 小篆、楷书（同属「中国汉字」一节的书体序列） | 5 |

三条使用约束：

- `named_after` 只记名称来源。阿舍利工具的**名称**来自法国圣阿舍利，工具本身**发展于非洲**（L0041）——名称地与起源地分离，不得据 `named_after` 反推起源。
- `part_of` 易退化成万能边，只许用于「同一分类体系内的层级包含」，且 note 必须写明是哪个体系。
- `derived_from` 的 domain/range 在 v1.2 放宽到含 `procedure`（原为 work/term）。依据是 L0151「铸造方式和青铜一样，是倒入陶范中塑形的」——这是**工艺→工艺**的技术承袭，原表无法表达，只能强行把工艺写成 term 才能落库，那等于改类型迁就谓词。放宽只加 `procedure`，不放宽到 person/place；work↔procedure 之间的「用某工艺生产」仍用 `produced_via`，两条边不互替。
- 承接上一条：`derived_from` **只许同质**——work→work、term→term、procedure→procedure，不许 procedure→work 这类跨质。跨质承袭会与 `produced_via`（work→procedure）语义重叠，等于给同一件事开两个口子。此约束由 `scripts/check_relations.py` 强制（`derived_from 要求同质承袭`），已做反向测试：注入 procedure→work 报错退出 1。

### 2.5 语料驱动新增（v1.3）

第 3 章出现两类前 26 条谓词接不上的关系，按「先有实例、再动契约」的顺序处理：

| 谓词 | 改动 | 原文实例 | 落库 |
|---|---|---|---|
| `part_of` | range 由 `term` 扩到 `term/work` | ch03 L0119「拉坦诺文化后期的金属制品古讷斯楚普大锅」；ch02 L0157/L0159/L0163 书体序列 5 例；ch04 L0135 库法体 ∈ 阿拉伯书法 | 8 |
| `documented_in` | 新增（work/procedure → publication） | ch03 L0135「首次出现在他所著的《气体力学》一书中的水磨」、L0047「在《力学》一书中，希罗描述了螺旋压榨机……」；ch04 L0092「例如诵读福音书时头部会转向执事的机械鹰」；ch05 L0069「《梦溪笔谈》手稿中记载了毕昇……发明的活字印刷术」、L0055「火药的配方最早被记录于1044年出版的《武经总要》」 | 5（已转正） |

两条使用约束：

- `part_of` 用于 `work` 时**只许**「器物归属某考古文化/类型群」，note 必须点明是哪一文化；不许拿它记「某物属于某人收藏」（无此谓词）或「某物在某地」（用 `located_at`）。术语之间的用法不变，仍是同一分类体系的层级包含。
- `documented_in` 只记「某文献记载了某物/某工艺」，**不记作者**（作者用 `authored_by`），不记收藏与出土。引文必须含「一书中／所著／记载」这类记述语句，仅有同段共现不算。
- **转正记录**：`documented_in` 观察期起于 v1.3，当时 3 例（第 3 章 2 例 + 第 4 章机械鹰 1 例），低于 §2.4 的「新谓词 ≥5 条实例」门槛。第 5 章补入 2 例（毕昇活字印刷术记载于《梦溪笔谈》、宋代火药武器配方记载于《武经总要》），累计 5 例，达到门槛，自 v1.4 起转正，不再列观察期。仍受上文约束：只记「某文献记载某物/某工艺」，不记作者、收藏与出土。

## 三、关系记录字段

```yaml
relations:
  - relation_type: designer_of
    target: ../works/wassily-chair-b3-1925.md
    target_type: work
    time: 1925
    role: 设计师
    note: "关系语义说明"
    evidence_ref: "<来源定位>"
    confidence: medium
    relation_source: explicit
    review_status: evidence_backed_relation
```

最低要求：
- `relation_type` 必须属于本受控表；`target` 必须存在且满足 domain/range。
- `time`、`role` 或 `note` 至少说明关系的具体范围。
- `evidence_ref` 或明确的 `needs_evidence` 状态至少存在一个。

## 四、审查状态

| review_status | 含义 |
|---|---|
| `evidence_backed_relation` | 证据和语义已审查 |
| `needs_evidence` | 语义可能成立但证据不足 |
| `weak_inference` | 仅候选信号 |
| `conflict` | 存在方向、对象或证据冲突 |

## 五、候选关系池

新谓词先入候选池，攒够 ≥5 条或跨 3 来源再评估转正。当前观察（不新增，先观察）：

| 候选谓词 | 观察 |
|---|---|
| `patented_by`（work → person） | 专利归属，先观察是否与 `designed_for`/`created_by` 重叠 |
| `retailed_by`（work → institution） | 零售/经销关系，先观察是否需要 |
| `reissued_by`（work → institution） | 复刻/再版生产，先观察是否并入 `manufactured_by` |
| `written_on`（term → term/material） | 现有 2 例（ch02 L0031 楔形文字刻于湿黏土、L0079 象形文字书于纸莎草纸），不足 5，暂不转正；`papyrus` 卡在等它 |
| `inscribed_on`（term → work） | 现有 1 例（ch02 L0157「金文是指后来雕镌在鼎等青铜器上的文字」），且 `金文` 尚未建卡 |
| `originated_in`（term → place） | 现有 4 例「发源于」（ch02 L0071/L0103/L0135 等），但 3 例的主语是文明实体——本系统已判定文明实体不作 KU（见分类账「不建卡」），故缺 domain 端点，先挂起 |
| `used_for`（work → term） | 原文多为「可能用作」「推测用于」（L0093 折凳「最有可能用作军官的便椅」），模态词太弱，暂不转正 |

## 六、变更记录

| 版本 | 变更 | 依据 |
|---|---|---|
| v1.0 | 22 条谓词，面向现代设计史 | 初始契约 |
| v1.1 | 新增 `named_after`／`derived_from`／`succeeded_by`／`part_of` 共 4 条（22 → 26） | 第 1–2 章语料，各 ≥5 条实例，见 §2.4；原 22 条在史前/早期文明语料上只有 3 条可用 |
| v1.3 | 谓词 26 → 27：新增 `documented_in`（work/procedure → publication，2 实例，**未达 5 例门槛**）；`part_of` 的 range 由 term→term 放宽为 term/work→term；补 4 张端点卡（拜占斯、康斯坦丁、菲隆《气体力学》、希罗《力学》），关系 28 → 33 | 第 3 章 L0119 器物归属考古文化、L0135／L0047 文献记载，均在前表无谓词可用；见 `03-processing/reports/relations-backlog.md` 第四、五节 |
| v1.2 | 谓词总数不变（26），`derived_from` 的 domain/range 由 work/term 放宽为 work/term/**procedure**；补 10 张端点卡后关系由 9 条增至 23 条 | L0151 铁铸承范铸是 procedure→procedure 承袭，原表无处安放；另有 14 条关系此前断于端点未建卡，见 `03-processing/reports/relations-backlog.md` |
