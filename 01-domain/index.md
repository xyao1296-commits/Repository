# 领域配置总入口

本目录保存「设计史」这一垂直领域的可替换配置。通用规则以系统总纲（`AGENTS.md`）为权威；本目录只定义设计史这一实例领域的类型、边界与命名偏好。

## 一、当前领域

- **领域名称**：设计史（Design History）
- **核心研究对象**：设计物、设计者、生产机构、工艺过程，以及设计与技术、经济、社会、文化的关系
- **当前知识规模**：0（尚未摄入任何来源；不预设任何数量）
- **当前 hierarchy**：尚未建立（domain 已定，dimension/theme/topic 待涌现）
- **基础类型覆盖**：8/8（定义完成，尚未有实例）
- **当前 Level 2 维度**：无（不预设）

## 二、配置文件

| 文件 | 职责 |
|---|---|
| `taxonomy-registry.md` | 知识元类型体系：8 类基础类型、子类、边界判定、候选类型与晋升规则 |
| `domain-registry.md` | Level 1 Domain：设计史 |
| `naming-conventions.md` | 目录/文件/Skill 命名规范 |
| `workflow-overrides.md` | 设计史领域的对象、候选、层级演化与状态诚实覆盖规则 |
| `dimension-registry.md` | Level 2 维度体系（初始为空，维度从知识中涌现） |

## 三、当前执行约束

1. 不直接新增正式类型。新类型先进入类型候选观察队列。
2. 不直接新增正式 Level 2 维度。维度从设计史来源材料中涌现，不从其他领域移植。
3. 能作为 `sub_type` 解决的问题，不晋升为新 `type`。
4. 能作为 Topic 或 Theme 解决的问题，不晋升为新 Dimension。
5. 类型或维度晋升必须写明 evidence、boundary test、hierarchy impact 与 unresolved items。
6. 若通用规则与本领域配置出现可复现冲突，按总纲优先级解释并触发系统升级，不长期保留两套活跃规则。
