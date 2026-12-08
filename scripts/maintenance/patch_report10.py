# -*- coding: utf-8 -*-
"""审查报告追加第十节：三处脚手架缺口已补，原第十节顺延为十一。"""
import pathlib

p = pathlib.Path("C:/Users/Lenvovo/WorkBuddy/2026-12-03-16-55-01/review-e-my-agent.md")
s = p.read_text(encoding="utf-8")

new_sec = """## 十、三处脚手架缺口已补（2026-12-03 深夜）

第九节前的实跑发现第 8、9、10 步各缺一块，本轮三件并排补齐。

### 10.1 `semantic_review.py`（对应手册 §10）

原仓库没有这个脚本，单测 0 个——第 8 步只有机械闸，没有语义闸。新脚本做四件事：

| 检查 | 不通过 |
|---|---|
| 每条证据行都有判读；每条判读都落在真实卡上 | 错误 |
| `reviewed: true`、`review_method` 在枚举内、`source_reviews` 非空 | 错误 |
| **断言指纹**：`sha256(ku_id+field+claim+卡片字段当前值+该字段全部引文)` | 错误（判读失效） |
| `_review.yml` 与 jsonl 同源 | 错误 |

指纹是关键：`check_pipeline` 只认「field 存不存在」，改正文内容它看不出来。加了指纹后，改断言措辞、改卡片字段值、改或加引文，三者任一都会让判读失效。`--stamp` 建基线，`--strict` 要求全部 supported（串联为 `check_pipeline.py --semantic`）。

**单测 14 个**（`scripts/test_semantic_review.py`）：指纹的三种敏感性、引文顺序无关性、`field_value` 两种落点、端到端 fixture 的「干净通过／改字段值被抓／改引文被抓／缺 reviewed 被抓／field 两边都没有被抓／只在证据表有仅警告」。

### 10.2 Theme 层（对应手册 §9 五层）

原状态：4 维度直接挂 13 个 Topic，`structure/themes/` 目录不存在，而 `dimension-registry.md` §3 自己要求「一个维度至少组织 2 个 Theme」——规则与实况冲突。

现建 7 个 Theme：

| 维度 | Theme | 成员 Topic |
|---|---|---|
| D1 | T1 文字系统的发明与书写技术 | writing-systems、signs-and-lettering |
| D1 | T2 所有权、权威与价值的符号化 | symbols-authority-value、writing-systems（交叉） |
| D2 | T3 石器与陶器：材料成型的最早技术 | stone-tool-making、pottery-and-wheel |
| D2 | T4 铸造、匠人与发明 | bronze-casting、greek-craft-and-invention |
| D3 | T5 器物形制与日用设计 | furniture-and-objects、iron-age-and-byzantium |
| D3 | T6 工程系统与营造 | ships-and-cities、roman-engineering-and-craft |
| D4 | T7 设计概念的界定与知识系统化 | concept-of-design、systematization-of-design-knowledge |

`structure_build.py` 输出 `themes` 并反查 `topic.themes`（单一真源在 theme 文件的 `topics` 列表，不两边手写）；`graph.py` 加 theme 节点与 `part_of_theme` / `part_of_dimension` 两级边，**不加** topic→dimension 捷径，避免两条路径并存。

新校验 `check_hierarchy()`：Theme 成员 <2 判错、Topic 不属于任何 Theme 判错、Theme 与成员维度不一致判错、`core` 维度 <2 Theme 判错。注入三种错误全部拦下（退出码 1），还原后 0。

**D4 只有 1 个 Theme，我没有凑第 2 个。** 该维度只有 2 个 Topic，正好构成一个问题群；拆成两个 Theme 属于人为切分。改的是规则不是数据：`§1.3` 改为「`proposed` 允许 1 个 Theme，晋升 `core` 前须 ≥2」，并把「待设计教育、设计批评、专利与标准等材料出现再分」写进 §2。顺带修了 §3 里 `proposed`「不修改正式 hierarchy」与已建 7 个候选 Theme 的直接矛盾。

### 10.3 补足（对应手册 §10 第 10 步）

原状态：80 处「未载」、`origin: external` 一条没有、补足任务为空。

`refill_ledger.py` 把 80 处按「能不能补、该找谁补」分成三类，输出 `03-processing/reports/refill-ledger.md`（可重建）：**EXT 19 / SRC 22 / N/A 39**。台账只定「该做哪件事」，不预写内容。

19 处 EXT 已全部补齐，落在 12 张卡、7 个外部来源：

- 坐标 5 处（庞贝、拜占庭、君士坦丁堡、奥杜韦、圣阿舍利）
- 生卒／活跃期 4 处（康斯坦丁 272–337；埃克塞基亚斯与波留克列特斯生卒不详，只补活跃期，`birth_death` 保持未载）
- 今名 2 处（拜占庭／君士坦丁堡 → 伊斯坦布尔）
- 其他 8 处（奥杜韦异名与年代、候姆皋弓收藏地与尺寸、三部书的原文语言）

`check_pipeline` 相应改成**分流核对**：本地来源仍逐字查原文，外部来源改查可追溯性（`accessed_date` 必填、`independence_group` 不得用 `book_`），并加双向闭环——引了外部源却没标 `origin: external` 判错，标了却没有证据行也判错。注入三类错误全部拦下。

### 10.4 外部来源照出的四个坑

1. **候姆皋弓长度两说**：World Archery 作 64 英寸（≈163 cm），Sachers 报告作 152 cm。两说并记，没有取平均。
2. **有两个 Saint-Acheul**：亚眠市内的圣阿舍利区（阿舍利文化命名地，49.8787/2.3288）与索姆省同名市镇（50.1914/2.1644，在亚眠以北 37 公里）。维基专门写了一句「不要与…混淆」。若照市镇坐标填，卡上「郊区（亚眠）」就直接错了。已把区别写进 `limits`。
3. **生卒不详 ≠ 资料缺失**：埃克塞基亚斯、波留克列特斯只有活跃期。硬填一个「约前 545—前 530」进 `birth_death` 是把活跃期冒充生卒，故新增 `period_active` 条目、`birth_death` 仍标未载，台账里归 N/A。
4. **《气体力学》同名的两本**（上一轮已记）：菲隆本与希罗本，外部核实时再次撞上，仍只建菲隆本。

### 10.5 第九节遗留的两条已清零

- `bronze-inscriptions / 书体序列上下文` 的引文与 `evd-large-seal-script-004` 完全相同，讲的是大篆的命运，**归错卡且重复**，删除。
- `large-seal-script / 前序文字` 确有其事，卡上补「前序文字」条目、证据行 field 改名对齐、补判读一条。

### 10.6 补完后的实况

| 项 | 补前 | 补后 |
|---|---|---|
| 脚本 / 单测 | 6 / 0 | 9 / 14 |
| Theme | 0 | 7（13 Topic 全覆盖） |
| 图谱 | 88 节点 108 边 | **95 节点 129 边** |
| 证据行 | 179 | **196**（独立引文 186） |
| 判读 | 175 | **194**（190 supported + 4 partial） |
| 未载字段 | 80 | **64**（EXT 0 / SRC 22 / N/A 42） |
| 外部来源 | 0 | **7**（12 张卡） |

七项门禁全 0：`check_pipeline`（含层级链与外部闭环）、`semantic_review`、`validate`、`status`、`graph`、`structure_build`、`index`；`unittest` 14 passed；`check_pipeline --semantic` 仍报 4 条 partial——这是它该报的（手册：审阅完成 ≠ 支持成立），不为了变绿去改判读。

### 10.7 仍未解决

- 22 处 SRC：属原书范围但原文未写，补它等于扩大来源，须回原文或另找权威文献。
- 17 处判读 field 命名漂移（只在证据表有同名，如「related」「得名」）：语义层报警告并计数，未做全库重命名。
- 42 处 N/A 保持「未载」是对的，但它们是卡片上「信息不全」的观感来源，是否改成「此属性不适用」的显式写法，需要单独立规。

## 十一、我没查的"""

s = s.replace("## 十、我没查的", new_sec, 1)
p.write_text(s, encoding="utf-8")
print("报告已加第十节")
