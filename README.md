# my-agent — 设计史知识蒸馏系统

> **仓库现状（2026-12-09）**：第 1—31 章已摄入，四层结构为 4 维度 / 7 Theme / 579 Topic，共 3392 张 `source_backed` 卡与 12 张历史草稿卡、11084 条证据、606 条正式关系。当前文件清单、脚本目录与复现入口见 `REPOSITORY.md`。下文进度表保留搭建过程记录，实时数据以 `04-knowledge/` 下文件为准。

> 基于「知识蒸馏系统」搭建的垂直领域实例。
> 当前阶段：**第二步完成 —— 可建卡的具体脚手架**（类型契约 + 空白卡模板 + 建卡提示词均已就位；仍未摄入任何来源，未建任何真实知识卡）。

## 一、领域

- **领域名称**：设计史（Design History）
- **核心研究对象**：设计物及其设计者、生产机构、工艺过程，以及设计与技术、经济、社会、文化的关系
- **来源材料**：待第三步提供设计史章节；目前尚未摄入任何来源

## 二、当前进度（状态诚实）

| 步骤 | 状态 | 产出 |
|---|---|---|
| 第一步：知识元类型 + 内容与字段 | ✅ 完成 | `01-domain/` + `knowledge-unit-field-contract.md` + `body-template.md` |
| 第二步：可建卡的具体脚手架 | ✅ 完成 | `04-knowledge/units/*/_template.md`（8 类空白卡）+ `02-sources/registry.yml` + `03-processing/catalog/` + `prompts.md` |
| 第二步补充：模型草稿卡 | ✅ 完成 | `04-knowledge/units/*/` 下 12 张草稿卡（全部标 `model_draft` + `unverified` + `sources: []`） |
| 第三步：工作流调整 | ✅ 完成 | `workflow.md`（五任务/管线/设计史专属调整）+ `relation-types.md`（设计史关系谓词） |
| 第三步（原计划）：设计史章节摄入 | 🔄 进行中 | 第 1 章「史前时代」15 张 + 第 2 章「早期文明」25 张 + 第 3 章「古典时期和早期拜占庭」31 张 + 第 4 章「中世纪欧洲和伊斯兰世界」30 张 + 第 5 章「亚洲、非洲和美洲」33 张 = 134 张真实卡（source_backed）；12 张草稿卡待后续章节核实 |
| 第四步：类型边界审查与发现 | ✅ 完成 | `03-processing/reports/ch01-type-boundary-review.md`（审查报告）+ 候选队列已更新 |
| 第五步：知识发现（KU→Topic→Theme→Dimension） | ✅ 完成 | 4 维度 + 7 Theme + 27 Topic 结构节点（均 proposed）+ `discovery-ch01-02.md`、`discovery-ch03.md`、`discovery-ch04.md`、`discovery-ch05.md` 报告；Theme 层建于 2026-12-03，规则见 `dimension-registry.md` §1.3 |
| 第六步：机械脚本层（环境+脚本） | ✅ 完成 | Python 3.13 + PyYAML；`scripts/` 下 9 个脚本 + 14 个单测全部通过（check_pipeline 机械错误 0，semantic_review 语义错误 0） |
| 第七步：证据层 + 语义判读 | ✅ 完成 | 134 张证据表（376 条证据行 / 366 条独立引文，逐字引文 + claim_scope）+ `_review.yml` + `_claim_reviews.jsonl`（374 条判读，每条带断言指纹，改正文或引文即失效） |

## 三、重要边界（不编造）

1. `04-knowledge/units/*/` 下现有 12 张**模型草稿卡**，全部标注 `tags: [model_draft]`、`evidence_status: unverified`、`sources: []`，并带「非来源核实」警示——**它们不是知识库事实**，第三步设计史章节到位后须逐条核实，不符的删除或改写。
2. 草稿卡内容来自模型内部知识，可能存在错误（年代、归属、承接关系等），已在每张卡「待核实」栏列出需核对项。
3. 层级结构（domain → dimension → theme → topic）是从知识中**涌现**的，维度不预设，也不从源系统（信息图史）移植 A–E 维度。
4. 类型系统沿用通用 8 类基础类型；无法归类的对象先进「类型候选观察队列」，不直接新增正式类型。

## 四、文件索引

| 文件 | 职责 |
|---|---|
| `01-domain/taxonomy-registry.md` | 8 类 KU 类型体系、子类、边界判定、生命周期 |
| `01-domain/domain-registry.md` | Level 1 Domain：设计史 |
| `01-domain/naming-conventions.md` | 命名规范（设计史示例） |
| `01-domain/workflow-overrides.md` | 领域覆盖规则（设计师≠制造商、批量vs单件等） |
| `01-domain/dimension-registry.md` | Level 2 维度（初始为空，待涌现） |
| `knowledge-unit-field-contract.md` | 字段与存储契约（各类型专有字段） |
| `body-template.md` | 正文模板（各类型核心内容提示） |
| `04-knowledge/units/<type>/_template.md` | 8 类空白知识卡模板（第三步直接填） |
| `02-sources/registry.yml` | 来源登记表（待第三步登记） |
| `03-processing/catalog/README.md` | 分类账（admit/pending/reject） |
| `prompts.md` | 建卡提示词（阅读提炼/准入/建卡/证据/判读/发现/补足） |
| `workflow.md` | 工作流（五个语义任务/管线/设计史专属调整） |
| `relation-types.md` | 关系谓词契约（设计史谓词 + domain/range） |
| `sub-types.yaml` | `sub_type` 枚举注册表（按 type 分组的闭集，含 1 例值登记与可疑类目） |

## 五、运行环境与脚本

- **Python**：`C:\Users\Lenvovo\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe`（3.12.14，已装 PyYAML 6.0.4）。
- **脚本**（对应手册 `05-scripts/`，在 `scripts/` 下）：`validate.py`（格式校验）、`check_relations.py`（关系校验：谓词/domain-range/引文回原文）、`status.py`（状态派生）、`index.py`（索引）、`graph.py`（关系/图谱）、`structure_build.py`（结构索引，含 Theme 反查）、`check_pipeline.py`（统一只读检查，已并入关系/sub_type/材质/判读/主维度/层级链/外部来源闭环）、`semantic_review.py`（语义审阅覆盖 + 断言指纹，`--stamp` 建基线、`--strict` 要求全 supported）、`refill_ledger.py`（未载字段补足台账）、`test_semantic_review.py`（单测）。跑法：`& $py scripts/<name>.py`。
- **关系层现状**：`relations.json` 445 条（谓词 25/27，状态 evidence_backed=433 / needs_evidence=5 / weak_inference=7）；剩余缺口见 `03-processing/reports/relations-backlog.md`（第 6 条哈尔斯塔特→拉坦诺留档不建，理由见该文件 §6.2）。
- **图谱范围**：`graph.json` 2383 节点 / 2829 边，只含 2082 张 `source_backed` 卡；12 张草稿卡保留在 `units/` 与 `_index.json`，**不进图谱**，文件里 `draft_cards_excluded: 12` 可直接核对。图谱视图显示 2082 知识元 / 444 可见关系，比 `relations.json` 少 1 条，端点为历史草稿卡 `hermann-muthesius → deutscher-werkbund`，按「留档不升级」保留。
- **Theme 层**：7 个 Theme 覆盖 290 个 Topic（`04-knowledge/structure/themes/`），多对多挂载见各 Theme 文件；D4 只有 1 个 Theme，理由与补建条件见 `dimension-registry.md` §2。
- **补足现状**：未载字段 102 处，已按 `03-processing/reports/refill-ledger.md` 分类——**外部可核实的 19 处已全部补入**（12 张卡 / 7 个外部源，均带 `origin: external` 与证据行），剩 29 处属原书范围但原文未写、73 处语义上无此属性。外部引文不逐字核对本地原文，改为校验 `accessed_date` + `origin` 双向闭环。
- **sub_type 现状**：枚举见 `sub-types.yaml`（8 类 / 55 值，2026-12-09 按第 22 章语料补入 16 个已见值）；`check_pipeline` 对真实卡越界报错、草稿卡越界仅提示，并每次打印「单例值」（仅 1 张真实卡支撑的子类型，当前 8 个）；材质类子类型（ceramic / bronze_vessel）另做 medium 一致性检查。

## 六、下一步（证据层）

1. 你把设计史章节放到 `02-sources/`，我登记到 `registry.yml`；
2. 用 `prompts.md` 的提示词逐段阅读提炼 → 准入判定 → 填入对应类型的空白卡模板；
3. 每条内容带来源定位与证据，绝不从模型记忆编造。
