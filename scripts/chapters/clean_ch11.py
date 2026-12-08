#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第11章微信转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/7/11.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch11-exhibitions-beyond-britain.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut_prefix(n, prefix):
    s = L(n).strip()
    assert s.startswith(prefix), "L%d 缺少前缀：%s" % (n, prefix[:60])
    return s[len(prefix):].lstrip()


# 跨页/图注/影印页断句：把后半句首段拼到前半句尾，后半行删除；不补内容
# (前行号, 后行号, 前行裁掉的内嵌尾巴标记, 后行裁掉的前缀)
merges = [
    (18, 24, None, "版权信息：The Art Gallery Collection/Alamy "),  # 广场 + 的疏通（隔图注/版权）
    (72, 82, None, None),                    # 谢雷特 + 作为一名印刷工的儿子（隔彩图图注）
    (92, 94, None, None),                    # 人物形体逐渐 + 到19世纪80年代晚期
    (176, 182, None, "版权信息：Victoria and Albert Museum, London "),  # 一些 + 组装，而女性（隔图注版权）
    (250, 260, None, None),                  # 跟欧 + 洲任何国家的一样好（隔图注）
    (276, 278, None, None),                  # （Nuova + Illustrazione Universale）
    (302, 314, None, None),                  # 大约从 + 1863年开始（隔法文影印页与图注）
    (336, 360, None, None),                  # 能够提供更 + 低的用户占用率（隔英文广告影印页）
    (376, 378, None, None),                  # 到19世纪开始时 + 早在1837年
    (396, 414, None, None),                  # 《希腊号角》 + （Salpinx Hellenike）（隔希腊文影印页）
    (422, 424, None, None),                  # The Steel Dynasty That + Armed the Nazis（文献综述跨页）
    (450, 456, None, None),                  # Great Exhibitions and + World's Fairs（书目跨页）
    (526, 528, None, None),                  # Oxford and Cambridge, MA: + Basil Blackwell（书目跨页）
]

fixed = {}
remove = set()
for front, back, ftail, bprefix in merges:
    f = L(front).rstrip()
    if ftail:
        assert ftail in f, "L%d 缺少尾巴标记 %s" % (front, ftail)
        f = f.split(ftail)[0].rstrip()
    b = L(back).strip()
    if bprefix:
        b = cut_prefix(back, bprefix)
    fixed[front] = f + " " + b
    remove.add(back)

# 图注行内嵌版权尾巴：图注保留，版权去掉
cap_cut = {}
for n in (110,):
    if "版权信息：" in L(n):
        cap_cut[n] = L(n).split("版权信息：")[0].rstrip()

drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
drop |= {i for i, s in enumerate(lines, 1) if s.strip().startswith("版权信息：")}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in remove:
        continue
    s = fixed.get(i, cap_cut.get(i, raw)).rstrip()
    if i == 4:
        continue  # 章节大标题由 header 提供
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第11章 博览会时代：英国之外的欧洲（1830—1900）",
    "",
    "> 来源原文（设计史教材第十一章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印页断句（L0018+L0024、L0072+L0082、L0092+L0094、L0176+L0182、L0250+L0260、L0276+L0278、L0302+L0314、L0336+L0360、L0376+L0378、L0396+L0414、L0422+L0424、L0450+L0456、L0526+L0528，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。法文「Machine à écrire danoise.」、爱立信英文广告传单与希腊文影印页转写按原样保留，不据此建卡。原文本身句末断落处照录不补写、不调和。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## · 简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
