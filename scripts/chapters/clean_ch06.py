#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第6章 MinerU 转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/0afcaa6095fc6ba9915ab62dab2f2ef4/2026-12/Rec/470483aa2c2a1434/F/2/6.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch06-renaissance-ottoman.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


# 跨页/图注造成的断句；只合并不存在的换行，不补内容
fixed = {}
fixed[58] = L(58).split(" 图 6.01")[0].rstrip() + L(64).strip()   # 威尼斯军队皮 / 尔洛·德·梅蒂奇
fixed[104] = L(104).split(" 图 6.03")[0].rstrip() + L(110).strip()  # 典型的木质 / 折叠椅
fixed[181] = L(181).rstrip() + L(183).strip()                     # Peter Schöffer, 1425— / 1503年）
fixed[692] = L(692).rstrip() + L(694).strip()                     # 出生年不详一 / 1453年）
fixed[745] = L(745).rstrip() + L(767).strip()                     # 梅蒂奇出版社发行了一 / 份阿拉伯字模的使用说明
merged_away = {64, 110, 183, 694, 767}

# 图注行内嵌版权尾巴：图注保留，版权去掉
cap_cut = {}
for n, marker in ((383, "版权信息："), (751, "版权信息：")):
    if marker in L(n):
        cap_cut[n] = L(n).split(marker)[0].rstrip()

drop = {i for i, s in enumerate(lines, 1) if s.startswith("![")}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in merged_away:
        continue
    s = fixed.get(i, cap_cut.get(i, raw)).rstrip()
    if s.startswith("版权信息："):
        continue
    if i == 1:
        continue  # 封面图占位已由 drop 处理
    if s == "## 10) · 简介":
        s = "## ·简介"
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第6章 欧洲文艺复兴与奥斯曼帝国（1200—1750）",
    "",
    "> 来源原文（设计史教材第六章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页断句（L0058+L0064、L0104+L0110、L0181+L0183、L0692+L0694、L0745+L0767，行号指原转写件）、去除图片占位链接及独立版权行、去掉图注行内嵌版权尾巴、把章节编号「10)」还原为章节小节标题。原文中夹杂的拉丁文/法文影印页转写按原样保留，不据此建卡。跨页处原文本身缺失者（如 L0769 句末）照录不补写。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
