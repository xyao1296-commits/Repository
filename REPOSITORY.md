# 仓库说明

本仓库是「设计史知识蒸馏系统」的完整工作副本：领域契约、来源文本、证据与判读、知识卡、四层结构、关系与图谱，以及对应的门禁脚本和逐章生成脚本。

## 目录结构

| 路径 | 内容 |
|---|---|
| `01-domain/` | Domain / Dimension / Type / 命名与工作流契约 |
| `02-sources/design-history-textbook/` | 第 1—26 章清洗后的逐字来源文本；`registry.yml` 为来源登记表 |
| `03-processing/catalog/` | 各章准入分类账（admit / pending / reject） |
| `03-processing/reports/` | 各章发现报告、补足台账、关系留白记录 |
| `04-knowledge/units/` | 知识卡（8 类）与 `_index.json` |
| `04-knowledge/evidence/` | 逐字证据表、`_claim_reviews.jsonl` 判读主数据、`_review.yml` 派生视图 |
| `04-knowledge/structure/` | Dimension → Theme → Topic 挂载真源 |
| `04-knowledge/relations.json`、`graph.json` | 正式关系与图谱数据 |
| `05-outputs/` | 树图、力导图及预览截图（可由数据重建） |
| `scripts/` | 门禁、索引、图谱、判读与状态派生脚本 |
| `scripts/chapters/` | 第 3—26 章清洗脚本、建卡脚本、tail 输出模块及分块校验脚本 |
| `scripts/maintenance/` | 搭建过程中的一次性修补与复查脚本（历史留档） |
| `docs/` | 系统复查报告 |

## 数据现状（2026-12-09）

- 真实卡 3079 张（`source_backed`），历史草稿卡 12 张（保留，不升级为事实）。
- 证据行 9989 条，判读 9987 条（supported 8645 / partial 1342）。
- 正式关系 577 条；4 维度 / 7 Theme / 460 Topic；`graph.json` 3550 节点 / 4128 边。
- 全部门禁通过；17 条 WARN 为早期章节字段命名漂移，按「留档不降级」原则保留。
- 图谱视图比 `relations.json` 少 1 条，端点为历史草稿卡 `hermann-muthesius → deutscher-werkbund`，保留不删。
- 第 21 章「魏玛德国（1918—1933）」：清洗件 503 行，修复 18 处跨图片/图注/页码断句；新增 171 张卡、449 条证据/判读、17 个 Topic、72 条正式关系。引文行号按最终清洗件整体重映射；3 条方向不合规关系已按谓词域改为 person→institution 或 event→person，2 条无合规谓词的刊载/封面关系只留证据不建边。
- 第 22 章「法国（1918—1939）」：清洗件 588 行，合并 10 处跨图注/页码与书目跨页断句；新增 264 张卡、584 条证据/判读、21 个 Topic、36 条正式关系。引文按整行唯一自动定位；按谓词域修正 4 处关系方向（杜南师承菅原、作者/创办/总监回到 publication/event 侧），`term→term` 风格旁证只留 related 不建边。`sub-types.yaml` 按本章语料补入 16 个已见值（先改注册表，再建卡）。
- 第 23 章「英国（1918—1939）」：清洗件 735 行，合并 17 处跨图注/页码与书目跨页断句；新增 274 张卡、619 条证据/判读、17 个 Topic、24 条正式关系。源件开篇缺页导致句首断落，照录不补写；外文影印与字体样本行照录不建卡。`sub-types.yaml` 无新增；补建埃里克·吉尔卡以承接排版关系，并为陶瓷类作品补 `medium` 字段。年代并列与殖民主义表述均照录不调和。
- 第 24 章「西欧与南欧（1900—1939）」：清洗件 1133 行（正文至 798 行、其后为书目），合并约 32 处跨图注/页码与书目跨页断句；新增 129 张卡、436 条证据/判读、28 个 Topic、42 条正式关系。覆盖荷兰、比利时、瑞士、西班牙、希腊五地区。引文按整行唯一自动定位；按谓词域修正 16 条方向错误（work→person 统一用 `created_by`，`authored_by`/`part_of_movement` 移到 publication/person 主体侧），2 条无合规谓词的创立运动/自指关系只留 related 不建边。1925 巴黎展与哈特菲尔德的端点关系沿用第 22、21 章既有卡，不重复建卡。原文转写空格、句首断字、政治/战争表述照录不调和。
- 第 25 章「中欧和东欧（1900—1939）」：清洗件 1006 行（原始 1134 行），合并 18 处跨图注/页码/书目断句，其中泰格图片诗段落断句修正为 L0201+L0210；新增 157 张卡、455 条证据/判读、35 个 Topic、22 条正式关系。覆盖捷克斯洛伐克、波兰、奥地利、匈牙利、南斯拉夫、罗马尼亚、爱沙尼亚与拉脱维亚七地区。生成器采用主脚本 + 11 个分块卡片 + tail 输出模块，每块引文经 `validate_ch25_chunk.py` 逐字/唯一/sub_type 校验（合计 157 卡 / 455 引文 / 0 异常）。修复生成脚本两处结构性缺陷：常量表漏 `T34` 导致 `TOPIC_META` 构建 `NameError`，以及 T7 起常量 slug 与 Topic 标题语义错位（按卡片块与 TOPIC_META 的 35 项编号重写常量）。门禁前按谓词域删除 3 条 `founder_of→publication`、1 条机构卡自指、1 条 `event→event` 的 `exhibited_at`，并将 2 条指向不存在端点的关系改指既有 ch24 卡（密斯、利西茨基）。`sub-types.yaml` 无新增。原文爱沙尼亚语海报影印、转写空格与政治表述照录不调和。
- 第 26 章「斯堪的纳维亚（1917—1945）」：清洗件 412 行（原始 507 行），合并 12 处跨图片/图注/页码断句，其中 3 处英文断句补空格（Johan Christian Bjerknes、Andreas Grøn Olufsen、Purkersdorf Sanatorium）；新增 176 张卡、565 条证据/判读、26 个 Topic、27 条正式关系。覆盖瑞典、丹麦、挪威、芬兰与北欧平面设计。生成器采用主脚本 + 10 个分块卡片 + tail 输出模块，每块引文经 `validate_ch26_chunk.py` 逐字/唯一/sub_type 校验（合计 176 卡 / 565 引文 / 0 异常）。门禁前按谓词域删除 8 条方向错误或端点缺失关系（person 侧误用 `created_by`/`authored_by`/`derived_from`/`directed_by`、不存在的皇家美术学院端点），将 3 个芬兰工艺 Topic 维度由 D2 归为 D3 以匹配 artefact-form Theme，并为 4 张 ceramic 工作卡补 `medium` 字段。`sub-types.yaml` 无新增。原文转写空格、转写缺页续行缺失（L0211、L0361）、年份/人名异常（1993年、1997—199、1994—1958 等）、种族优越论表述与战争表述照录不调和、不美化。
- 第 27 章「意大利、德国、苏联和葡萄牙（1922—1940）」：清洗件 1340 行（原始 1443 行），合并 13 处跨图片/图注/页码断句，其中 5 处英文断句补空格（Dennis Doordan、La Pavoni、Vincenzo Lancia、Breuhaus de Groot、José Stuart Carvalhais）；新增 146 张卡、577 条证据/判读、28 个 Topic、7 条正式关系。覆盖意大利（法西斯主义、未来主义、产业与设计、商业平面、奥利维蒂）、德国（纳粹宣传、字体之争、工业与重整军备）、苏联（五年计划、展览与出版物、消费品与交通）、葡萄牙（第一共和国广告、新国家体制、1940 年世博会）。生成器采用主脚本 + 12 个分块卡片 + tail 输出模块，每块引文经 `validate_ch27_chunk.py` 逐字/唯一/sub_type 校验（合计 146 卡 / 577 引文 / 0 异常）。报告段两处续行缺失引文（「这面照片拼」「这些设计使」）因命中转写说明行不唯一，改用更长的连续片段定位。`sub-types.yaml` 无新增。原文转写空格、转写缺页续行缺失、德文/英文影印与字体样本行、年份/人名异常（迪奥戈·德·马塞「1889—195」、力比将斯基行首缺名）及法西斯/纳粹/大清洗/殖民等政治与战争表述均照录不调和、不美化。
- 第 28 章「美国（1917—1941）」：清洗件 2043 行（原始 2090 行），合并 11 处跨图片/图注/空行断句，其中 6 处英文断句补空格（Eastman Kodak、Egmont Arens、Marjorie Stuart Joyner、Le Baron Carrossiers、Bloomfield Hills、Viking Press）；新增 115 张卡、484 条证据/判读、36 个 Topic、10 条正式关系。覆盖工业崛起与新政、设计推广与博物馆、欧洲移民现代主义者与MoMA批评、大批量家具与餐具玻璃纺织、工业设计四先驱（盖迪斯/德雷夫斯/罗维/提革）、富勒、女性与有色人种设计师、设计职业与教育（卡耐基/克兰布鲁克/新包豪斯/黑山）、两届世博会、广告杂志书籍平面、汽车火车飞机、政府海报项目。生成器采用主脚本 + 13 个分块卡片 + 关系注入 + tail 输出模块，每块引文经 `validate_ch28_chunk.py` 逐字/唯一/sub_type 校验（合计 115 卡 / 484 引文 / 0 异常）。关系端点初用裸 slug 被门禁判「目标不存在」，改为 `../<type_dir>/<slug>.md` 相对路径后通过。报告段 6 处续行缺失引文改用含前文的更长片段定位。`sub-types.yaml` 无新增。原文转写空格、英文字体样本行、年份/人名异常及日本侵华、种族隔离、法西斯/纳粹等政治与战争表述均照录为历史文本，不赞同、不美化。

## 脚本入口

环境：Python 3.12+，依赖 PyYAML。

```bash
python scripts/check_pipeline.py      # 统一机械检查
python scripts/check_relations.py     # 关系谓词 / domain-range / 引文回原文
python scripts/validate.py            # 卡片格式校验
python scripts/status.py              # 状态派生
python scripts/semantic_review.py     # 判读覆盖与断言指纹
python scripts/index.py               # 索引
python scripts/graph.py               # 关系与图谱数据
python scripts/structure_build.py     # 结构层索引
python scripts/graph_view.py          # 树形图谱视图
python scripts/graph_force.py         # 力导向图谱视图
```

新增判读后需先 `python scripts/semantic_review.py --stamp` 建立指纹基线，再跑门禁。

## 不变量

1. 不编造：所有事实卡必须 `source_backed`，单来源、逐字引文可回查。
2. 引文断言：建卡脚本用 `q(line, quote)` 对清洗源逐字校验。
3. 关系受控：谓词须符合 `relation-types.md` 的 domain/range；留白关系只记录不建边。
4. 判读保留：`partial` 照实保留，留档不降级，不因门禁结果改判。
5. 历史任务不重跑：早期章节产物只保留与修复，不整体重建。
