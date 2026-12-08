#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第7章 MinerU 转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/3/7.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch07-cultural-exchanges.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


# 跨页/图注/影印页造成的断句：把后半句首段拼到前半句尾，后半行去掉该段；不补内容
def cut_prefix(n, prefix):
    s = L(n).strip()
    assert s.startswith(prefix), "L%d 缺少前缀：%s" % (n, prefix[:40])
    return s[len(prefix):].lstrip()


fixed = {}
fixed[39] = L(39).rstrip() + "16）。"                       # 头枕「（彩图 」+ L0052「16）。」
fixed[52] = cut_prefix(52, "16）。")
fixed[96] = L(96).rstrip() + "Guamán Poma de Ayala，约1535—约1616年）"  # 人名跨影印页
fixed[162] = cut_prefix(162, "Guamán Poma de Ayala，约1535—约1616年）")
fixed[287] = L(287).rstrip() + "双侧分栏格式，报头则使用大号字体置顶。"  # 跨《独立宣言》影印页
fixed[369] = cut_prefix(369, "双侧分栏格式，报头则使用大号字体置顶。")
fixed[375] = L(375).rstrip() + "扩展至三个分栏。"            # 跨图注断句
fixed[386] = cut_prefix(386, "扩展至三个分栏。")
fixed[480] = L(480).rstrip() + "作的水平。"                 # 跨页 + 页眉页码「165」
fixed[482] = cut_prefix(482, "165 作的水平。")
fixed[507] = L(507).rstrip() + "Koetsu, 1558—1637年）"       # 人名跨页
fixed[509] = cut_prefix(509, "Koetsu, 1558—1637年）")
fixed[513] = L(513).rstrip() + "书籍几乎全书都是图片。"      # 跨日文影印页断句
fixed[527] = cut_prefix(527, "かし衣き所とわれてきけまえ痛い 书籍几乎全书都是图片。")

# 图注行内嵌版权尾巴：图注保留，版权去掉
cap_cut = {}
for n, marker in ((132, "版权信息："),):
    if marker in L(n):
        cap_cut[n] = L(n).split(marker)[0].rstrip()

drop = {i for i, s in enumerate(lines, 1) if s.startswith("![")}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop:
        continue
    s = fixed.get(i, cap_cut.get(i, raw)).rstrip()
    if s.startswith("版权信息："):
        continue
    if i == 4:
        continue  # 章节标题行由 header 提供
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第7章 文化的交汇（1200—1750）",
    "",
    "> 来源原文（设计史教材第七章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印页断句（L0039+L0052、L0096+L0162、L0287+L0369、L0375+L0386、L0480+L0482、L0507+L0509、L0513+L0527，行号指原转写件）、去除图片占位链接及独立版权行、去掉图注行内嵌版权尾巴、去掉误入正文的页眉页码（L0482「165」）。拉丁文/纳瓦特尔文/日文影印页转写按原样保留，不据此建卡。原文本身缺失或句末断落处照录不补写。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
