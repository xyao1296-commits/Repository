#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第8章 MinerU 转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/4/8.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch08-industrial-revolution.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut_prefix(n, prefix):
    s = L(n).strip()
    assert s.startswith(prefix), "L%d 缺少前缀：%s" % (n, prefix[:50])
    return s[len(prefix):].lstrip()


# 跨页/图注/影印页断句：把后半句首段拼到前半句尾，后半行删除；不补内容
# (前行号, 后行号, 后行裁掉的前缀, 前行是否裁掉内嵌版权尾巴)
merges = [
    (99, 112, None, False),      # 德比郡/（Derbyshire）
    (151, 393, None, False),     # 印刷一次，而/非先经铜质 —— 中间隔 Caslon 样张
    (395, 415, "版权信息：Beinecke Rare Book and Manuscript Library, Yale University ", False),  # 比威克/本人
    (421, 423, None, False),     # 家族或/企业
    (427, 438, "版权信息：Courtesy The Newberry Library, Chicago, ruggles_24_01 ", False),  # 为查/尔斯·狄更斯
    (446, 462, None, False),     # 在1803年发/明了粗黑体
    (604, 606, None, False),     # Nouvelle/Typographie
    (678, 687, None, True),      # 常用黄铜制成，/底部有水龙头 —— 前行裁版权尾巴
    (701, 711, "版权信息：Mary Evans Picture Library/Alamy ", False),  # 白人奴/隶主
    (737, 739, None, False),     # Jethro Wood,/1774
    (777, 786, None, False),     # 但19/世纪早期 —— 中间隔 Ho for Kansas 传单
    (788, 800, None, False),     # Darius/Wells —— 中间隔木刻字体样本
]

fixed = {}
remove = set()
for front, back, bprefix, fcut in merges:
    f = L(front).rstrip()
    if fcut:
        f = f.split("版权信息：")[0].rstrip()
    b = L(back).strip()
    if bprefix:
        b = cut_prefix(back, bprefix)
    fixed[front] = f + " " + b
    remove.add(back)

# 图注行内嵌版权尾巴：图注保留，版权去掉
cap_cut = {}
for n in (538, 665):
    if "版权信息：" in L(n):
        cap_cut[n] = L(n).split("版权信息：")[0].rstrip()

drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
drop |= {i for i, s in enumerate(lines, 1) if s.strip().startswith("版权信息：")}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in remove:
        continue
    s = fixed.get(i, cap_cut.get(i, raw)).rstrip()
    if i == 1:
        continue  # 章节标题行由 header 提供
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第8章 欧洲与美国的工业革命（1750—1830）",
    "",
    "> 来源原文（设计史教材第八章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印页断句（L0099+L0112、L0151+L0393、L0395+L0415、L0421+L0423、L0427+L0438、L0446+L0462、L0604+L0606、L0678+L0687、L0701+L0711、L0737+L0739、L0777+L0786、L0788+L0800，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴及断句行版权尾巴。卡斯隆字体样张、剧院传单、彩票、《Ho for Kansas》传单等影印页转写按原样保留，不据此建卡。原文本身缺失或句末断落处（如 L0007「成功地从烧」、L0141「投入的」+L0143「卡斯隆的精力」、L0145「在随后的」+L0147「巴斯克维尔」、L0610「分别是冲切」、L0625「皮埃尔·莱内」、L0753 鲍德温人名、L0757 菲奇人名、L0769/L0771/L0802 句末断落）照录不补写。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## · 起源于英国"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
