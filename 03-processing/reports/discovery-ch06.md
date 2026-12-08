# 知识发现报告 — 第六章

> 数据口径：`source_backed` 卡 45 张；新话题 11 个；关系写在卡片 frontmatter。

## 一、章节结构

### 文艺复兴技术观与劳动分工（design-knowledge-concepts，3 KU）

**研究问题**：培根、伽利略与佩蒂怎样把机械、比例和工序拆分变成可讨论的设计知识？

成员：bacon-mechanical-arts、galileo-scaling-law、petty-division-of-labor。

### 意大利工坊与素描（materials-craft-manufacture，5 KU）

**研究问题**：工坊、disegno 与铜铸、绘画、造船如何共同支撑意大利艺术生产？

成员：disegno、verrocchio-candelabrum、leonardo-engineer、venice-arsenal-line、cassone-chest。

### 航海贸易与船型（objects-systems-design，3 KU）

**研究问题**：卡拉维尔、克拉克与快速平底船怎样把船体设计转化为贸易能力？

成员：caravel、carrack、fluitschip。

### 法国皇家制造（materials-craft-manufacture，4 KU）

**研究问题**：从塞里尼盐罐到科博特法规与布勒镶嵌，王室赞助怎样塑造生产与风格？

成员：cellini-salt-cellar、colbert-system、boulle-marquetry、marquetry-inlay。

### 英国市场家具（materials-craft-manufacture，4 KU）

**研究问题**：面向个人市场的英国家具怎样把舒适、抽屉与储藏变成新的设计问题？

成员：english-market-demand、english-fashionable-chair、tallboy-chest、english-storage-chest。

### 印刷与宗教改革（visual-information-symbols，6 KU）

**研究问题**：雕版、活字、凹雕与宣传册如何改变文字与图像的传播？

成员：woodblock-printing-renaissance、gutenberg-system、forty-two-line-bible、intaglio-engraving、nuremberg-chronicle、luther-cranach-pamphlets。

### 文艺复兴字体设计（visual-information-symbols，7 KU）

**研究问题**：简森、格里夫、托里与加拉蒙怎样让字体脱离手抄传统而成为独立的排版设计？

成员：jenson-roman-type、aldine-press、chancery-cursive、griffo-italic、hypnerotomachia-layout、tory-champ-fleury、garamond-roman。

### 印刷业与媒体（objects-systems-design，3 KU）

**研究问题**：印刷工厂、跨国出版企业与报纸如何形成新的制造与信息组织？

成员：caxton-press、plantin-polyglot-bible、newspaper-17c。

### 奥斯曼宫廷工艺（materials-craft-manufacture，3 KU）

**研究问题**：皇家艺人团体、saz 风格与伊兹尼克陶瓷如何组织生产并转移装饰主题？

成员：ehl-i-hiref、saz-style、iznik-tiles。

### 奥斯曼武器与船舶（objects-systems-design，3 KU）

**研究问题**：弯刀、射石炮与海军军械厂怎样把金属工艺和外来船型转为帝国能力？

成员：yatagan、great-turkish-bombard、ottoman-shipyards。

### 奥斯曼书法与印刷（visual-information-symbols，4 KU）

**研究问题**：迪瓦尼体、图格拉与阿拉伯文字体怎样在权威符号和知识传播之间取得平衡？

成员：diwani-script、tughra、muteferrika-press、arabic-type-rome。

## 二、跨话题与跨章

- 欧洲早期雕版印刷 → 古腾堡活字体系按 `predecessor_of` 记工艺前身；原文对中国情形用「由雕版改进而来」、对欧洲只说「受到影响」，不写成同一条承袭。
- 尚书院草体 → 格里夫斜体字按 `derived_from` 记同质字形承袭；「第一人」为原文限定。
- 卡索奈长箱 → 英国无双柜式储藏箱按 `derived_from` 记形制承袭；原文只说「意大利原型」，未点名具体箱件，置信度 medium。
- 布勒镶嵌家具 → 镶嵌细工按 `produced_via` 记工艺；奥斯曼 saz 风格 → 伊兹尼克瓷砖按 `exemplified_by` 记风格实例，两条都不与承袭边混用。
- 威尼斯军械厂与奥斯曼海军军械厂同属分工与水道/船坞组织，但原文未给承袭语句，不建跨帝国关系。

## 三、原文不确定处（未调和）

| 位置 | 问题 | 处理 |
|---|---|---|
| L0009 | 文艺复兴是否为「急剧决裂」受到质疑 | 照录争论，不站队 |
| L0055/L0313 | 灯台年代 1468 年与图注 1468—1469 年 | 两说并列，不调和 |
| L0163/L0183 | 舍弗生卒年跨页断开 | 合并断行，不补年 |
| L0273/L0315 | 简森字体「被认为是最出众」、可能与古腾堡合作 | 判读 partial 或仅作背景 |
| L0371/L0433 | 《鲜花遍野》跨页断开，中间为拉丁文影印页 | 按原句合并引用，不补写缺失内容 |
| L0544 | 伊兹尼克陶工「完全不同风格」与 saz 出现在瓷砖上 | 两说并列，未调和 |
| L0562 | 君士但丁堡/康斯坦丁国王混用 | 照录，不校正 |
| L0596/L0604 | 阿拉伯语字模说明 1592 年正文与 1591 年图注 | 两说并列，不调和 |
| L0606 | 句末在跨页处缺失 | 照录不补写 |

## 四、状态诚实

全部新卡为单来源 `source_backed`、`confidence: medium`、`consensus: tentative`；
关系均带逐字证据行，不把学者评价写成事实。判读中的 partial 保留，不为变绿改判。
