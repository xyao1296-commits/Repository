# 类型边界审查报告 — 第一章「史前时代」

> 审查对象：第一章摄入产生的 13 张真实卡 + 分类账（admit/pending/reject）。
> 目的：检验 8 类知识元类型体系对真实设计史材料的边界是否站得住；发现需要调整的子类与边界规则。
> 本报告是类型演化的输入，不改变任何知识卡内容。

## 一、结论摘要

1. **8 类基础类型完全够用，无需新增第 9 类**——第一章没有出现无法归入 8 类的对象。
2. **发现 4 处子类缺口**（person / work / place / term），均属于「缺一个更贴切的 sub_type」，不是类型错误。
3. **发现 1 条边界规则需明确**：史前设计的「工具类型」（手斧/扁斧/镰刀）与「具名个体作品」（候姆皋弓/绳文陶罐）如何区分 work 与 term。
4. **确认 1 条边界判断正确**：第一章无「一次性事件」，语言发端/迁徙/定居等过程不建 event 卡，归 Topic/Theme 候选——event 类型边界未被污染。

## 二、逐类型边界审查

| 类型 | 建卡数 | 边界表现 | 发现的问题 |
|---|---|---|---|
| term | 5 | 基本正常 | 子类 `classification` 把「考古学文化」（奥杜韦/阿舍利）与「分类体系」（三时代体系）混在一起 |
| procedure | 1 | 正常 | 勒瓦卢瓦判 procedure 正确（文本有「系统的方法」操作描述）；但 `manufacturing_process` 子类偏工业，史前打制更近 `material_technique` |
| person | 3 | 正常 | 托姆森/威尔逊/利基是考古学家，用 `other` 兜底，暴露 `scholar` 子类缺口 |
| work | 2 | 正常 | 候姆皋弓用 `product`、绳文陶罐用 `ceramic` 可套用；但「工具」类器物无对应子类 |
| place | 2 | 需调整 | 奥杜韦峡谷用 `region`、圣阿舍利用 `district`；峡谷/遗址类无贴切子类 |
| publication | 0 | 正常 | 芒福德《人类进化过程》等是被引书目（apparatus，reject），本章无研究对象级出版物 |
| event | 0 | 正常（确认） | 过程/主题不建 event 卡 |

## 三、近边界案例详解

### 3.1 work vs term：工具类型还是具名作品？（最重要）

第一章有两个清晰对照：

| 对象 | 判定 | 依据 |
|---|---|---|
| 候姆皋弓、绳文陶罐 | work | 具名、有年代（约公元前 9000 年／绳文时代）、可定位为个体实物 |
| 手斧、扁斧、镰刀 | 文本以「类型/种类」叙述，无具体个体 | 更近 term（器物类别），或需新 work 子类 |

**问题**：史前设计大量产出的是「工具类型」（心形/锥形/卵形手斧、扁斧、镰刀），而非具名个体作品。8 类体系的 `work` 是围绕「可观看/使用的具体设计物」设计的，工业设计史适用；但史前工具是**类别**，不是个体。

**建议边界规则**：
- 有出土地/年代/馆藏、可定位为个体的实物 → work；
- 无个体定位的器物类别/工具类型 → term（sub_type: tool_type / artefact_type）。

### 3.2 term 内部子类：三种「term」混在一个 `classification` 下

| 卡片 | 实际语义 | 现用 sub_type | 建议 |
|---|---|---|---|
| 三时代体系 | 分类体系（classificatory scheme） | classification | `classification_system` |
| 奥杜韦文化、阿舍利 | 考古学文化/石器工业（archaeological industry） | classification | `archaeological_industry` |
| 设计、史前 | 概念（concept） | concept | concept（已正确） |

### 3.3 person：考古学家/学者落进 `other`

托姆森、威尔逊、利基都是考古学家，`person` 子类表里全是设计师/建筑师/理论家等，无「学者」。设计史文本必然大量引用非设计师的学者（考古学家、人类学家、历史学家）。

### 3.4 place：峡谷/遗址落进 `region`/`district`

奥杜韦峡谷是自然地貌兼考古遗址，圣阿舍利是郊区。设计史 place 子类（城市/工厂/展览场馆/校园）没有「遗址/自然地貌」。

## 四、类型候选观察（有证据）

| 候选 | 类型 | 证据（第一章） | 建议子类 | 晋升阈值 |
|---|---|---|---|---|
| scholar / archaeologist | person | 托姆森、威尔逊、利基（3 例考古学家） | `scholar`（可细分 archaeologist/anthropologist/historian） | 再攒 2–3 例学者即可转正 |
| tool / artefact_type | work 或 term | 手斧、扁斧、镰刀（类别，无个体定位） | 若归 term：`tool_type`；若归 work：`tool` | 需先定 work/term 边界规则 |
| archaeological_site / geological_feature | place | 奥杜韦峡谷（峡谷/遗址）、洞穴（拉斯科等 pending） | `archaeological_site`、`geological_feature` | 洞穴绘画节补全后可确认 |
| archaeological_industry / culture | term | 奥杜韦、阿舍利 | 拆分 `classification` → `classification_system` + `archaeological_industry` | 已 2 例，可接近转正 |
| material_technique（细化） | procedure | 勒瓦卢瓦（石核打制，非工业制造） | 与 `manufacturing_process` 区分 | 观察 |

## 五、边界规则建议（待采纳）

1. **work vs term（工具类器物）**：具名个体（出土地/年代/馆藏）→ work；器物类别/工具类型（无个体定位）→ term（sub_type: tool_type）。
2. **term 子类拆分**：`classification` 拆为 `classification_system`（分类体系）与 `archaeological_industry`（考古学文化/石器工业）；`design_movement`/`style`/`design_principle` 保持。
3. **person 增 `scholar`**：设计史文本引用非设计师学者时，用 `scholar` 而非 `other`。
4. **place 增 `archaeological_site` 与 `geological_feature`**：史前遗址/自然地貌用。
5. **procedure 细化**：`material_technique`（打制/成型技法）与 `manufacturing_process`（工业制造工艺）区分。

## 六、未改动

- 以上均为**候选与建议**，尚未正式写入 taxonomy 的子类枚举——按「先入候选队列，攒够同类再转正」原则，待后续章节证据累积后再转正。
- 8 类基础类型、字段契约、关系谓词均无改动。
