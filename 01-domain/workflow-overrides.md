# Domain Workflow Overrides — 设计史

本文件只保存「设计史」实例的领域级覆盖规则。通用 workflow、编码执行、升级与 Git 规则由总纲和相关 reference 定义，不在这里复制。

## 一、对象与层级

1. 当前基础对象为 8 类 KU、4 类 structure node 与 assertion/evidence 层；能用 `sub_type` 表达的问题不晋升为新类型。
2. canonical hierarchy 为 `domain → dimension → theme → topic → KU`。
3. 当前 Level 1 是「设计史」；Level 2 维度**待来源材料涌现**，不从信息图史领域移植 A–E 维度。
4. 新 KU 必须能映射完整五级字段；维度尚未建立前，层级字段（`primary_dimension` 等）可暂缺，但记录为研究债务，不冒充已完成。
5. Cluster 是发现候选，不是 structure node，不自动晋升。

## 二、设计史特有的对象边界

1. **设计师 ≠ 制造商**：`work` 卡的 `designer` 与 `manufacturer` 是不同端点，不因同名而合并；一件设计物的设计师与量产它的企业常是不同实体。
2. **批量 vs 单件**：`work` 用 `production_nature`（`mass_produced` / `unique` / `limited_edition` / `prototype` / `model`）区分生产性质；不因「是否量产」拆成两个类型。
3. **原作 vs 版本 vs 仿制**：设计史中同一设计有原作、量产版、复刻版、授权仿制，逐件用 `version_or_model` 字段记录，不合并。
4. **设计运动/风格**：作为 `term`（sub_type: design_movement / style）；运动内部的多人多作品谱系是 Theme/Topic 的候选，不是单个 KU。
5. **匿名/集体设计**：设计史大量存在匿名工匠、集体工作室、企业设计部门署名；`work` 的 `designer` 允许「匿名/集体/企业设计部」等非自然人表达，不强行指定单一天才作者。

## 三、候选与冲突

1. 每个候选必须检索现有 KU、claim、relation 和权威索引，识别既有目标、潜在重复与潜在冲突。
2. 重复/冲突筛查是候选决策的一部分；完整 reconcile 仅由可复现冲突信号触发。
3. 无法归类的对象进入 type、dimension、topic 或其他相应候选账本，不得直接扩张正式 taxonomy。

## 四、维度演化

1. 先判断新知识是否可由现有 Topic 承载，再考虑新增 Topic；多个 Topic 形成稳定问题群时新增 Theme，最后才考虑新增 Dimension 或 Domain。
2. 新维度候选至少需要 5 个不可归类 KU，或至少 2 个长期跨 Theme 且无法由现有结构解释的成熟 Theme。
3. 正式变更必须记录 evidence、boundary test、hierarchy impact、迁移映射和 unresolved items。

## 五、状态诚实

1. 运行信号（脚本输出/health/backlog）不替代语义阅读、类型判断、冲突裁决或层级挂载。
2. 来源材料未到位前，不得预填知识卡、不得预设维度、不得声称任何「已完成」的领域结论。
3. 覆盖证明、候选决策、正式写回、知识成熟度分别记录。
