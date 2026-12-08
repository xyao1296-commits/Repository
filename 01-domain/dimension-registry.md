# Dimension Registry — 维度体系成长注册表（设计史）

本文件定义「设计史」Level 2 维度的注册规则。**当前没有任何正式维度**——维度必须从摄入来源后的知识中涌现，不从其他领域移植。

## 一、设计原则

1. **发现优先于预设**：维度不是搭建系统时预先列出的分类框，而是在无法归类的知识元、跨主题问题反复出现后才成立的稳定分析轴。
2. **先 Topic、再 Theme、后 Dimension**：具体问题能作为既有 Theme 下的 Topic 时不新增 Theme；能作为 Level 3 Theme 表达时不新增 Level 2 Dimension。
3. **维度必须有组织能力**：一个 Level 2 维度必须能组织出 Theme——`proposed` 阶段允许先有 1 个（语料不足时强行拆分会把一个问题群切成两半），晋升 `core` 前须稳定组织 **≥2** 个 Level 3 Theme；每个 Theme 须组织 ≥2 个 Topic。
4. **演化可追溯**：新增、拆分、合并、弃用维度都必须保留旧编号与迁移说明。

## 二、当前维度（proposed，第 1–3 章涌现）

> 以下 4 个维度由 71 张真实卡（第 1–3 章）语义涌现，状态为 `proposed`（候选），待后续章节累积确认。**不是**从信息图史 A–E 维度移植来的。

| 代码 | 中文 | 英文 | 核心问题 | 状态 | Theme | Topic |
|---|---|---|---|---|---|---|
| D1 | 视觉信息与符号系统 | Visual Information & Symbolic Systems | 如何用视觉符号承载意义与价值？ | proposed | 2（T1、T2） | 3 |
| D2 | 材料、工艺与制造技术 | Materials, Craft & Manufacturing | 如何把原材料（石/黏土/金属）加工成器物？ | proposed | 2（T3、T4） | 4 |
| D3 | 器物、功能与复杂系统 | Objects, Function & Complex Systems | 设计物与船只、城市等复杂系统的形式功能如何组织？ | proposed | 2（T5、T6） | 4 |
| D4 | 设计概念与知识制度 | Design Concepts & Knowledge Institutions | 如何界定「设计」，并分类、记录、传承设计知识？ | proposed | 1（T7） | 2 |

> 完整涌现依据见 `03-processing/reports/discovery-ch01-02.md`、`discovery-ch03.md`。4 个维度均为候选，待后续章节（工业革命、现代设计等）验证拆分/合并/新增。
>
> Theme 层（Level 3）建于 2026-12-03，7 个 Theme 覆盖 13 个 Topic，见 `04-knowledge/structure/themes/`。**D4 只有 1 个 Theme（T7）**：该维度目前只有 2 个 Topic，正好构成一个问题群；要凑第 2 个只能把这两个 Topic 再拆一遍，属人为切分，故不做。待出现设计教育、设计批评、专利与标准等材料、可支撑独立问题群时再分第 2 个 Theme，条件满足后 D4 才具备晋升 `core` 的资格。

## 三、维度生命周期

| 状态 | 含义 | 允许操作 |
|---|---|---|
| `core` | 稳定核心维度 | 正常承载 Theme、Topic 与知识元 |
| `proposed` | 候选维度 | 可建候选 Theme/Topic 并在文件内标 `status: proposed`；不写入对外正式 hierarchy，不据此宣称结构已定型 |
| `pilot` | 试运行维度 | 可建立临时映射和样本 Theme/Topic |
| `core_candidate` | 准备晋升 | 需通过 evolve-hierarchy 与 evidence/boundary 审查 |
| `split_candidate` | 准备拆分 | 需定义拆分边界和迁移影响 |
| `merge_candidate` | 准备合并 | 需说明重叠原因与旧编号映射 |
| `deprecated` | 不再扩展 | 保留历史链接，不再新增 Theme/Topic |

## 四、新维度候选条件

候选维度必须同时满足：

1. 至少 5 个知识元无法自然归入现有维度，或至少 2 个成熟 Theme 长期横跨多个维度且无法被现有维度解释。
2. 该候选不是新增 Topic 或 Theme 即可解决的问题。
3. 候选维度有独立核心问题，且与既有维度互不重叠。
4. 至少能组织 2 个 Level 3 Theme。
5. 每个候选 Theme 至少包含可操作 Topic，并具备理论、实证与文献支撑。
6. 有完整迁移计划：编号、链接、主题归属、索引、历史版本。

## 五、当前观察

尚未摄入来源，无观察样本。第三步来源材料到位、开始阅读提炼后，再开始记录候选信号。

## 六、变更记录

- 2026-12-03：建立设计史维度注册表；确认当前无正式维度，维度待来源涌现。
- 2026-12-03：第 3 章摄入后建 Theme 层（7 个），修订 §1.3——维度组织能力按状态分级：`proposed` 允许 1 个 Theme，`core` 要求 ≥2；同步修订 §3 `proposed` 的允许操作，原文「不修改正式 hierarchy」与已建 7 个候选 Theme 的事实冲突，改为「可建候选结构、不据此宣称定型」。D4 只有 1 个 Theme 的理由与补建条件记于 §2。
