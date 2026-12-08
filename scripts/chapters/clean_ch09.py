#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第9章 MinerU 转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/5/9.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch09-exhibition-era.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut_prefix(n, prefix):
    s = L(n).strip()
    assert s.startswith(prefix), "L%d 缺少前缀：%s" % (n, prefix[:50])
    return s[len(prefix):].lstrip()


# 跨页/图注/影印页断句：把后半句首段拼到前半句尾，后半行删除；不补内容
# (前行号, 后行号, 前行裁掉的内嵌尾巴标记, 后行裁掉的前缀)
merges = [
    (44, 46, None, None),                    # 约翰·贝尔（John + Bell，生卒年不详）
    (52, 59, " 图 9.02:", None),             # 对于普金来说，哥特 + 式风格；裁内嵌图注
    (71, 81, None, None),                    # 理由是它 + 不适合于现代产品（中间隔水晶宫图注）
    (173, 179, " 图 9.06：", None),           # 改 + 进从中世纪...；裁内嵌图注
    (199, 249, None, "版权信息：Library of Congress, LC-USZ62-115113 "),  # 抵制图片合成广告 + 的背景下（隔画报影印页）
    (251, 267, None, None),                  # 弗雷德里 + 克·沃克（隔海报图注影印页）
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
for n in (279,):
    if "版权信息：" in L(n):
        cap_cut[n] = L(n).split("版权信息：")[0].rstrip()

drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
drop |= {i for i, s in enumerate(lines, 1) if s.strip().startswith("版权信息：")}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in remove:
        continue
    s = fixed.get(i, cap_cut.get(i, raw)).rstrip()
    if i in (1, 3):
        continue  # 章节标题行由 header 提供
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第9章 博览会时代：英国（1830—1900）",
    "",
    "> 来源原文（设计史教材第九章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印页断句（L0044+L0046、L0052+L0059、L0071+L0081、L0173+L0179、L0199+L0249、L0251+L0267，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴及断句行版权尾巴。自行车广告、《伦敦新闻画报》创刊号社论与汉堡火灾报道等影印页转写按原样保留，不据此建卡。原文本身缺失或句末断落处（如 L0009「法国和」、L0048「它规避了历史上已经存在」、L0083「设计了议会大厦的建」、L0087「他们将伊丽莎白时代的装饰」、L0089「如展」、L0099「这导致了课程设置」、L0103「欧文·琼斯」、L0111「《阿尔汉布拉宫的平面、立面、截面与细节》」、L0119「最好的装饰总」、L0125「为欧文·琼斯」、L0129「在1862年他」、L0147 开头「的标准」、L0147「在 18」、L0189「米勒和理查德（Miller & Richa」、L0191「逐」、L0286+L0290 被正文 L0288 隔断的英文书名）照录不补写、不调和。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## · 简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
