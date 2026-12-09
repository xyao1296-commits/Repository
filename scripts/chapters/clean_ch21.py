#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第21章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/17/MinerU_markdown_202612020100007_ce02a577.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch21-weimar-germany.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def strip_tail(s, marker):
    i = s.find(marker)
    return s[:i].rstrip() if i >= 0 else s.rstrip()


# 跨图片/图注/页码插入的断句合并（行号指原转写件）
# 1: L31「…在1917年至」+ L33「1920年间…」
m31 = L(31).rstrip() + L(33).strip()
# 2: L56「…照片剪切 图2102…」裁图注 + L62「后粘贴在…」
m56 = strip_tail(L(56), " 图 2102：") + L(62).strip()
# 3: L124「…全新探索」+ L126「成果。」
m124 = L(124).rstrip() + L(126).strip()
# 4: L149「…探讨」+ L159「41 对比色…」去页码 41
m149 = L(149).rstrip() + L(159).strip().removeprefix("41 ")
# 5: L179「…别墅中就 版权信息…」裁版权 + L188「综合运用了…」
m179 = strip_tail(L(179), " 版权信息：") + L(188).strip()
# 6: L249「…但他们于 图21.14…」裁图注 + L256「1923 年在赛车…」
m249 = strip_tail(L(249), " 图 21.14：") + L(256).strip()
# 7: L326「…工程师沃 图21.19…」裁图注 + L331「尔特·博斯曼博士…」
m326 = strip_tail(L(326), " 图21.19：") + L(331).strip()
# 8: L363「…Friedlander-」+ L365「Wildenhain）…」
m363 = L(363).rstrip() + L(365).strip()
# 9: L369「黎曼学校（Riemann-」+ L371「Schule）…」
m369 = L(369).rstrip() + L(371).strip()
# 10: L379「…但」+ L381「梅组建了…」
m379 = L(379).rstrip() + L(381).strip()
# 11: L385「(Frankfurt 」+ L387「Register）…」
m385 = L(385).rstrip() + " " + L(387).strip()
# 12: L393「…公共」+ L402「标示系统…」
m393 = L(393).rstrip() + L(402).strip()
# 13: L408「…始自新」+ L416「艺术时期，1927年…」
m408 = L(408).rstrip() + L(416).strip()
# 14: L426「…（Andre Lurçat, 1894—1970）」+ L428「以及很可能…」
m426 = L(426).rstrip() + L(428).strip()
# 15: L499「…“乔治·特朗普」+ L501「特朗普（Trump…」；重复字照录
m499 = L(499).rstrip() + L(501).strip()
# 16: L515「…（César Domela, 」+ L517「1900—1992）、…」
m515 = L(515).rstrip() + " " + L(517).strip()
# 17: L532「…《汉堡画报》（Die 」+ L534「Hamburger Illustrierte）…」
m532 = L(532).rstrip() + " " + L(534).strip()
# 18: L552「…（如“Georg Trump’s 」+ L571「City”和“Signum”）…」
m552 = L(552).rstrip() + " " + L(571).strip()

fixed = {
    31: m31, 56: m56, 124: m124, 149: m149, 179: m179, 249: m249, 326: m326,
    363: m363, 369: m369, 379: m379, 385: m385, 393: m393, 408: m408,
    426: m426, 499: m499, 515: m515, 532: m532, 552: m552,
}
remove = {33, 62, 126, 159, 188, 256, 331, 365, 371, 381, 387, 402,
          416, 428, 501, 517, 534, 571}

# 图注行内嵌版权尾巴
CAPTIONS = {399, 456}


def clean_caption(s):
    i = s.find("版权信息：")
    if i > 0:
        s = s[:i].rstrip()
    return s


# 图片占位行 + 独立版权行
drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
drop |= {i for i, s in enumerate(lines, 1) if s.strip().startswith("版权信息：")}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in remove:
        continue
    s = fixed.get(i, raw).rstrip()
    if i in CAPTIONS:
        s = clean_caption(s)
    if i in (1, 2, 3):
        continue  # 章节大标题由 header 提供
    if not s.strip() and out and not out[-1].strip():
        continue
    out.append(s)

header = [
    "# 第21章 魏玛德国（1918—1933）",
    "",
    "> 来源原文（设计史教材第二十一章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 18 处跨图片/图注/页码插入的断句（原 L0031+L0033、L0056+L0062、L0124+L0126、L0149+L0159、L0179+L0188、L0249+L0256、L0326+L0331、L0363+L0365、L0369+L0371、L0379+L0381、L0385+L0387、L0393+L0402、L0408+L0416、L0426+L0428、L0499+L0501、L0515+L0517、L0532+L0534、L0552+L0571，行号指原转写件）；裁掉图注内嵌版权尾巴、去除图片占位链接及独立版权行。原 L0159 行首页码「41 」已剔除，但其余断落、疑误与空格（如「独一无二 二」「乔治·特朗普特朗普」「新 探索」等）照录不补写、不校正。外文影印行（「# ADOLF-DER ÜBERMENSCH」「SCHLUCKT GOLD UND REDET BLECH」）照录保留，但不据此建卡。参考文献书目跨页断行原样保留。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
