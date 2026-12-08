# 补足台账 — 未载字段清单

> 由 `scripts/refill_ledger.py` 生成，可重建。当前 102 处未载（真实卡 60 张）。
> 分类：**N/A** 语义上无此属性（保持未载即正确）／**EXT** 可外部核实／**SRC** 属原书范围但原文未写。
> 台账只定「该做哪件事」，不预写内容——内容须逐行读来源后写入，并带证据行与 `origin: external`。

## 一、总量

| 类别 | 条数 | 含义 |
|---|---|---|
| EXT | 0 | 待外部核实 |
| SRC | 29 | 待回原文确认 |
| N/A | 73 | 语义无值，不补 |

## 二、按类型 × 类别

| 类型 | EXT | SRC | N/A |
|---|---|---|---|
| person | 0 | 0 | 4 |
| place | 0 | 1 | 3 |
| procedure | 0 | 13 | 6 |
| publication | 0 | 13 | 0 |
| term | 0 | 1 | 0 |
| work | 0 | 1 | 60 |

## 三、逐条清单

| 卡片 | 类型 | 字段 | 类别 | 处理建议 |
|---|---|---|---|---|
| `units/places/pompeii` | place | 得名 | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/iron-casting` | procedure | constraints | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/levallois-technique` | procedure | constraints | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/levallois-technique` | procedure | example_works | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/levallois-technique` | procedure | operating_mechanism | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/levallois-technique` | procedure | period_developed | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/levallois-technique` | procedure | roles | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/levallois-technique` | procedure | successor_procedures | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/paper-making` | procedure | inputs | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/paper-making` | procedure | operating_mechanism | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/paper-making` | procedure | process_steps | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/piece-mold-casting` | procedure | constraints | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/screw-press` | procedure | period_developed | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/procedures/screw-press` | procedure | process_steps | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/publications/book-of-hours` | publication | author | SRC | 作者归属有争议或佚名，须专业文献 |
| `units/publications/book-of-kells` | publication | author | SRC | 作者归属有争议或佚名，须专业文献 |
| `units/publications/diamond-sutra` | publication | author | SRC | 作者归属有争议或佚名，须专业文献 |
| `units/publications/kao-gong-ji` | publication | author | SRC | 作者归属有争议或佚名，须专业文献 |
| `units/publications/kao-gong-ji` | publication | methodology | SRC | 属文本内容判断，须读原书，非外部事实 |
| `units/publications/kao-gong-ji` | publication | publisher | SRC | 古籍无现代出版项；书目字段不参与核验（手册 §6.4） |
| `units/publications/mechanics` | publication | publication_year | SRC | 成书年代须专业文献，通用网络源不可靠 |
| `units/publications/mechanics` | publication | publisher | SRC | 古籍无现代出版项；书目字段不参与核验（手册 §6.4） |
| `units/publications/pneumatics` | publication | publication_year | SRC | 成书年代须专业文献，通用网络源不可靠 |
| `units/publications/pneumatics` | publication | publisher | SRC | 古籍无现代出版项；书目字段不参与核验（手册 §6.4） |
| `units/publications/republic` | publication | publication_year | SRC | 成书年代须专业文献，通用网络源不可靠 |
| `units/publications/republic` | publication | publisher | SRC | 古籍无现代出版项；书目字段不参与核验（手册 §6.4） |
| `units/publications/wujing-zongyao` | publication | author | SRC | 作者归属有争议或佚名，须专业文献 |
| `units/terms/large-seal-script` | term | 年代 | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/works/sella-curulis` | work | year | SRC | 属原书范围但原文未写，须回原文确认 |
| `units/persons/archimedes` | person | nationality | N/A | 史前或族属不明人物，现代国籍概念不适用 |
| `units/persons/byzas` | person | birth_death | N/A | 传说人物，无可靠生卒年 |
| `units/persons/exekias` | person | birth_death | N/A | 生卒不详，仅有活跃期（见 period_active） |
| `units/persons/polykleitos` | person | birth_death | N/A | 生卒不详，仅有活跃期（见 period_active） |
| `units/places/olduvai-gorge` | place | administrative_context | N/A | 古代城址，现代行政区划不构成其属性 |
| `units/places/saint-acheul` | place | administrative_context | N/A | 古代城址，现代行政区划不构成其属性 |
| `units/places/saint-acheul` | place | period_active | N/A | 该字段指地点使用期；阿舍利文化年代是文化年代，填此不成立 |
| `units/procedures/glassblowing` | procedure | developed_by | N/A | 技术为长期累积，无单一发明者可归（得名地≠发明者） |
| `units/procedures/iron-casting` | procedure | developed_by | N/A | 技术为长期累积，无单一发明者可归（得名地≠发明者） |
| `units/procedures/levallois-technique` | procedure | developed_by | N/A | 技术为长期累积，无单一发明者可归（得名地≠发明者） |
| `units/procedures/piece-mold-casting` | procedure | developed_by | N/A | 技术为长期累积，无单一发明者可归（得名地≠发明者） |
| `units/procedures/potters-wheel` | procedure | developed_by | N/A | 技术为长期累积，无单一发明者可归（得名地≠发明者） |
| `units/procedures/woodblock-printing` | procedure | developed_by | N/A | 技术为长期累积，无单一发明者可归（得名地≠发明者） |
| `units/works/aeolipile` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/albarello` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/bronze-ding` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/bronze-ding` | work | production_nature | N/A | 原文未言量产与否，外部亦无据可改判 |
| `units/works/crosby-garrett-helmet` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/cylinder-seal` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/cylinder-seal` | work | manufacturer | N/A | 前工业单件制作，无制造商标识 |
| `units/works/cylinder-seal` | work | production_nature | N/A | 原文未言量产与否，外部亦无据可改判 |
| `units/works/egyptian-folding-chair` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/egyptian-folding-chair` | work | manufacturer | N/A | 前工业单件制作，无制造商标识 |
| `units/works/egyptian-folding-chair` | work | production_nature | N/A | 原文未言量产与否，外部亦无据可改判 |
| `units/works/gundestrup-cauldron` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/gunpowder-weapons` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/han-lacquerware` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/heavy-wheel-plough` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/holmgaard-bow` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/holmgaard-bow` | work | manufacturer | N/A | 前工业单件制作，无制造商标识 |
| `units/works/holmgaard-bow` | work | production_nature | N/A | 原文未言量产与否，外部亦无据可改判 |
| `units/works/holmgaard-bow` | work | version_or_model | N/A | 单件实物，无型号/版本概念 |
| `units/works/horse-collar` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/horse-collar` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/igbo-ukwu-bronzes` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/igloo` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/japanese-sword` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/jomon-pottery` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/jomon-pottery` | work | manufacturer | N/A | 前工业单件制作，无制造商标识 |
| `units/works/jomon-pottery` | work | production_nature | N/A | 原文未言量产与否，外部亦无据可改判 |
| `units/works/jomon-pottery` | work | version_or_model | N/A | 单件实物，无型号/版本概念 |
| `units/works/junk-ship` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/junk-ship` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/kismos-chair` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/kismos-chair` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/kismos-chair` | work | production_nature | N/A | 原文未言量产与否，外部亦无据可改判 |
| `units/works/lydian-coin` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/lydian-coin` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/mechanical-eagle` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/medieval-water-mill` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/medieval-water-mill` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/moche-vessel` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/paddle-wheel-warship` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/paddle-wheel-warship` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/portland-vase` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/seal-oil-lamp` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/sella-curulis` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/sella-curulis` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/sella-curulis` | work | production_nature | N/A | 原文未言量产与否，外部亦无据可改判 |
| `units/works/song-paper-money` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/spectacles` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/spinning-wheel-india` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/spinning-wheel-india` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/teotihuacan-molds` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/terracotta-army` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/thule-harpoon` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/trebuchet` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/trebuchet` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/viking-longship` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/viking-longship` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/water-mill` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |
| `units/works/water-mill` | work | medium | N/A | 原文只述形制未述材质 |
| `units/works/zapotec-urn` | work | designer | N/A | 史前或无名工匠制作，来源与外部均无署名者 |

