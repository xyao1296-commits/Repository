# -*- coding: utf-8 -*-
"""块10：T39 新西兰平面设计与出版（画刊、插画师、私人出版社）。"""

CARDS += [
    PK("nz-illustrated-magazine", "publication", "periodical", "《新西兰画刊》", "The New Zealand Illustrated Magazine", T39,
       "1899年起月刊出版至1905年，特色为诗歌小说与著名艺术家的绘画，代表插画师特雷弗·劳埃德。",
       "A monthly published 1899-1905 featuring poetry, fiction and paintings by notable artists, with Trevor Lloyd as its representative illustrator.",
       [("period", "《新西兰画刊》（The New Zealand Illustrated Magazine），该杂志从1899年开始以月刊的形式出版，仅维持到1905年"),
        ("content", "《画刊》的特色在于诗歌、短篇小说以及由一些新西兰著名作家写的文章，还有由著名艺术家和插画师所创作的绘画"),
        ("illustrator", "该杂志的代表性插画师是艺术家特雷弗·劳埃德（Trevor Lloyd, 1863—1937）")],
       "生卒年照录。", []),

    PK("trevor-lloyd", "person", "graphic_designer", "特雷弗·劳埃德", "Trevor Lloyd", T39,
       "插画师平面艺术家漫画家，据说第一个绘制代表新西兰的鹬鸵卡通形象，对毛利文化感兴趣并用毛利图案作边框装饰。",
       "An illustrator, graphic artist and cartoonist said to be the first to draw a kiwi cartoon representing NZ; interested in Maori culture, he used Maori motifs for page borders.",
       [("kiwi", "据说他是第一个绘制鹬鸵的卡通形象，并以该形象代表新西兰的人"),
        ("style", "尽管后来曾为《新西兰先驱报》的周六增刊创作了不少钢笔和水笔速写，但劳埃德的早期作品大多都 还是线描和淡彩画"),
        ("maori", "劳埃德对毛利文化特别感兴趣，经常使用毛利的图案以及新西兰的动植物图形进行《每周新闻》页面中的边框装饰")],
       "生卒年与“据说”表述照录。", []),

    PK("frances-hodgkins", "person", "other", "弗朗西斯·霍奇金斯", "Frances Hodgkins", T39,
       "新西兰第一批现代画家之一，为《新西兰画刊》撰稿的插画师。",
       "One of New Zealand's first modern painters, an illustrator contributing to The New Zealand Illustrated Magazine.",
       [("contributor", "其他为《新西兰画刊》撰稿的插画师还包括新西兰第一批现代画家之一弗朗西斯·霍奇金斯（Frances Hodgkins, 1869—1947）")],
       "生卒年照录。", []),

    PK("andrew-kennaway-henderson", "person", "graphic_designer", "安德鲁·肯纳威·亨德森", "Andrew Kennaway Henderson", T39,
       "商业与平版印刷画家，创办幽默杂志《乐趣》，1936年起编辑激进政治文学杂志《明天》，1940年因审查被关停。",
       "A commercial and lithographic painter who founded the humour magazine Fun and edited the radical political and literary magazine Tomorrow, shut down in 1940 by censorship.",
       [("lithographer", "安德鲁·肯纳威·亨德森（Andrew Kennaway Henderson, 1879—1960），他于1904年开始担任《周刊》（The Weekly Press）的商业与平版印刷画家"),
        ("fun", "亨德森还曾撰写、绘制并出版了两期插画幽默杂志《乐趣》（Fun），并持续出版了两年"),
        ("tomorrow", "1936年在工党赢得全国大选后不久，他开始编辑和经营一本激进的政治与文学杂志《明天》（Tomorrow），于1940年被关停，成为了审查制度的受害者")],
       "生卒年照录。", []),

    PK("unicorn-press", "institution", "publisher", "独角兽出版社", "Unicorn Press", T39,
       "罗瑞与霍洛维离开大学后成为合伙人的出版社，出版梅森、萨格森等新西兰著名作家的诗歌小说散文。",
       "A press whose partnership Lowry and Holloway joined after leaving the university, publishing poetry, fiction and essays by notable NZ writers.",
       [("partners", "随后，他俩离开了这所大学，成为了独角兽出版社（Unicorn Press）的合伙人"),
        ("authors", "这家出版社开始出版由新西兰著名作家，如 R.A.K. 梅森（R.A.K.Mason）、弗兰克·萨格森（Frank Sargeson）和罗德里克·芬利森")],
       "出版社沿革照录。", []),

    PK("robert-lowry-fine-printing", "person", "other", "罗伯特·罗瑞", "Robert Lowry", T39,
       "精细印刷核心人物，曾为文学杂志《 Phoenix》印刷员，后出版实验印刷书籍《天空是一个帽贝》，混排字体线描与文字。",
       "A central figure in fine printing, a printer for the literary magazine Phoenix, who later published experimental books mixing type, line drawings and text.",
       [("role", "这些印刷业的核心人物是罗伯特·罗瑞（Robert Lowry, 1912—1963）"),
        ("phoenix", "他首次表现出对于精细印刷的兴趣，是在他还是四期《凤凰》（Phoenix）杂志的印刷员时"),
        ("experimental", "其中最著名的是 A.R.D. 费尔本（A.R.D.Fairburn）写的《天空是一个帽贝》（The sky is a limpet）")],
       "生卒年照录。", []),

    PK("caxton-press-ch31", "institution", "publisher", "卡克斯顿出版社", "Caxton Press", T39,
       "诗人格洛弗与艺术家本斯曼在克莱斯特彻奇运营的私人出版社，本斯曼设计首字母章节标题等装饰元素与插图。",
       "A private press in Christchurch run by poet Denis Glover and artist Leo Bensemann, who designed initials, chapter headings and decorative illustrations.",
       [("origin", "20世纪30年代格洛弗在坎特伯雷大学上学时组织了一个印刷俱乐部，并命名为卡克斯顿俱乐部出版社（Caxton Club Press）"),
        ("independence", "后来由于和校方产生矛盾，出版社搬离校园并改名为卡克斯顿出版社（Caxton Press）"),
        ("bensemann", "作为一位平面艺术家，本斯曼设计了大量的装饰元素，例如首字母、章节标题和装饰结尾")],
       "出版社沿革照录。", []),
]
