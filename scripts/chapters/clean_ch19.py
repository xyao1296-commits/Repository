#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第19章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/15/MinerU_markdown_202612020059836_9443e30b.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch19-first-world-war.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


# 跨图片/版权插入的断句合并（行号指原转写件）
# 链1：L31 正文断在顿号，图注19.02内嵌，续句在 L44 版权前缀之后
s31 = L(31)
i = s31.find(" 图 19.02")
assert i > 0
body31 = s31[:i].rstrip()
cap1902 = s31[i:].strip()
s44 = L(44).split("版权信息：© The Art Archive/Alamy ", 1)[1].strip()
merged31 = body31 + s44

# 链2：L48「在德国成」+ L55 版权前缀后「立了…（Junkers」+ L57「J1）型…」
s48 = L(48).rstrip()
s55 = L(55).split("版权信息：© Museum of Flight/CORBIS ", 1)[1].rstrip()
s57 = L(57).strip()
merged48 = s48 + s55 + " " + s57

# 链3：L92「（Luddendorf」+ L94「Fund）。」
s92 = L(92).rstrip()
s94 = L(94).strip()
merged92 = s92 + " " + s94

fixed = {31: merged31, 48: merged48, 92: merged92}
extra_after = {31: [cap1902]}
remove = {44, 55, 57, 94}

# L66 版权前缀裁去，正文独立成段
prefix66 = "版权信息：Library of Congress, LC-DIG-gghain-02131 "
assert prefix66 in L(66)
fixed[66] = L(66).split(prefix66, 1)[1].strip()

# 图片占位行与纯版权行
drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
drop |= {38, 87, 102}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in remove:
        continue
    s = fixed.get(i, raw).rstrip()
    if i in (1, 2, 3):
        continue  # 章节大标题由 header 提供
    if not s.strip() and out and not out[-1].strip():
        continue
    out.append(s)
    for x in extra_after.get(i, []):
        out.append(x)
        out.append("")

header = [
    "# 第19章 第一次世界大战（1914—1918）",
    "",
    "> 来源原文（设计史教材第十九章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨图片/版权插入的断句（原 L0031+L0044、L0048+L0055+L0057、L0092+L0094，行号指原转写件）、把内嵌于正文的图注 19.02 提为独立行、裁掉行内版权前缀、去除图片占位链接及独立版权行。原转写件的句末断落（如 L0080 末尾「艺术家约瑟夫·彭内尔（Joseph Pennell, 1857—1926年）」后接图片占位、句未续完）照录不补写、不调和；参考文献书目跨页断行原样保留。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## · 简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
