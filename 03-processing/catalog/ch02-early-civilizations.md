# 分类账 — 第二章「早期文明」

> 来源：`02-sources/design-history-textbook/ch02-early-civilizations.md`（doc_id: design-history-textbook）。
> 定位单位为节名。逐对象记录消歧/角色/类型/准入结论。

## 一、准入结论汇总（admit，共 17 张卡）

| 对象 | 类型/子类 | 说明 |
|---|---|---|
| 文明（civilization） | term / concept | 文本明确定义，建卡 |
| 楔形文字（cuneiform） | term / classification | 首个有记载文字，建卡 |
| 埃及象形文字（hieroglyphs） | term / classification | 建卡 |
| 腓尼基字母（Phoenician alphabet） | term / classification | 首个字母系统，建卡 |
| 甲骨文（oracle bone script） | term / classification | 中国首个文字，建卡 |
| 汉字（Chinese script） | term / classification | 语标系统，建卡 |
| 纸莎草纸（papyrus） | term / material | 建卡 |
| 三排桨座战船（trireme） | term / classification | 船型（类别），建卡 |
| 陶轮/制陶快轮（potter's wheel） | procedure / manufacturing_process | 第一个机械装置，建卡 |
| 范铸法（piece-mold casting） | procedure / manufacturing_process | 建卡 |
| 苏美尔圆柱印章（cylinder seal） | work / product | 建卡 |
| 吕底亚硬币（Lydian coin） | work / product | 建卡 |
| 埃及折叠椅（folding chair） | work / furniture | 首个可折叠家具，建卡 |
| 青铜鼎（bronze ding） | work / ceramic（礼器） | 建卡 |
| 《考工记》（Kao Gong Ji） | publication / monograph | 最早手工艺书，建卡 |
| 乌鲁克（Uruk） | place / city | 建卡 |
| 摩亨佐达罗（Mohenjo-Daro） | place / city | 建卡 |

## 二、pending（待决，暂不建卡）

| 对象 | 类型候选 | 待决原因 |
|---|---|---|
| 莎拉·艾兰（Sarah Allan） | person | 被引学者（二里头/夏朝理论），无生卒，与第一章 Stringer/Wolpoff 同口径 → pending |
| 克利萨斯王、居鲁士大帝、法老胡夫/基奥普斯、图坦卡蒙、王后赫特弗瑞丝 | person | 历史人物（context），仅作年代/情境定位，无实质陈述 |
| 双排桨快艇（bireme）、四排/五排桨座船 | term | 船型，与 trireme 同类；已建 trireme 作代表 |
| 死亡之书（Book of the Dead） | publication | 有实质陈述，本轮未建（卷轴形态+版本待核） |
| 丰收者陶罐、卡马瑞斯陶罐、印度河流域印模、牛车模型、簋、金文、线形文字A/B、大篆/小篆/楷书 | work/term | 有陈述但本轮未逐一建卡 |
| 苏美尔、埃及、印度河流域、中国、腓尼基、爱琴海等「文明/文化」实体 | structure node | 是跨多 KU 的问题域，属 Topic/Theme 层，不是单一 KU |
| 奥贝德、乌鲁克文化、哈拉帕、仰韶、大汶口、龙山、二里头、二里岗、商、周、奥尔梅克、瓮棺 | structure node / term | 文化/朝代，多为 Topic/Theme 层 |

## 三、reject（不建卡）

| 对象 | 原因 |
|---|---|
| 亨利·霍奇、杭间、郭秋惠、爱德华·卢西-史密斯、斯坦利·艾尔彭等 | 仅出现在「文献综述/著作/论文」书目，属 apparatus（被引书目作者） |

## 四、类型边界新发现（并入第四步审查）

1. **文明/文化实体**：本章大量出现「文明」（美索不达米亚、埃及、印度河流域、中国、腓尼基、爱琴海）与「文化」（仰韶、龙山、二里头、商、周等），它们是**跨多 KU 的问题域**，应作为 Topic/Theme（structure node）组织 KU，而非单一 KU。`civilization` 作为概念是 term，但具体文明实体不是 KU。
2. **work vs term（船型/器物类型）**：三排桨座战船、双排桨快艇是船型（类别），判 term；埃及折叠椅、圆柱印章是具名实物，判 work。印证第一章的「具名个体 vs 类别」边界规则。
3. **person 子类缺口再次出现**：莎拉·艾兰（学者）无对应 sub_type，继续支持 `scholar` 候选。

## 五、类型候选观察更新

- `scholar`（person）候选：第一章 3 例 + 第二章莎拉·艾兰 1 例 = 4 例，接近转正阈值。
- `tool_type`/`vehicle_type`（term，类别型器物）候选：船型（trireme/bireme）加入证据。
- 文明/文化实体 → 建议明确为「structure node（Topic/Theme）」，写入 workflow-overrides 的对象边界。
