#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第10章 MinerU 转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/6/10.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch10-arts-and-crafts.md")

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
    (11, 13, None, None),                    # 他 + 在认同克莱尔
    (59, 61, None, None),                    # 露西（Lucy + Faulkner
    (63, 82, None, None),                    # 佣金的价格机 + 制方面（隔图注/版权）
    (86, 88, None, None),                    # Morris & + Co.）
    (196, 205, None, "版权信息：Beinecke Rare Book and Manuscript Library, Yale University "),  # 一份大胆 + 的出版物
    (223, 225, None, None),                  # （图 + 10.08）
    (252, 254, None, None),                  # 安布罗斯·希尔 + （Ambrose Heal
    (258, 260, None, None),                  # Essex House + Press
    (328, 342, None, "版权信息：The Art Archive/Alamy 版权信息：Beinecke Rare Book and Manuscript Library, Yale University "),  # 修 + 昔底德（隔英文影印页）
    (353, 355, None, None),                  # Doves + Bible
    (359, 365, None, None),                  # 罗马数 + 字、独创（隔英文影印页）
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
for n in (235, 284):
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
        continue  # 章节大标题由 header 提供
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第10章 手工艺理想与艺术运动：英国及其他地区（1861—1915）",
    "",
    "> 来源原文（设计史教材第十章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印页断句（L0011+L0013、L0059+L0061、L0063+L0082、L0086+L0088、L0196+L0205、L0223+L0225、L0252+L0254、L0258+L0260、L0328+L0342、L0353+L0355、L0359+L0365，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。两处英文影印页转写（《闪亮平原的故事》《圣诗集·创世纪》）按原样保留，不据此建卡。原文本身句末断落处（如 L0119「没有什么创造性值得分享」后仅列第一条规则、L0143「海」后接 L0144 续写等）照录不补写、不调和。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
