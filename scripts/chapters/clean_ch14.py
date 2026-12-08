#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第14章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/10/MinerU_markdown_202612020058496_3255b8ed.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch14-canada-australia-new-zealand.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut(n, marker, where):
    s = L(n)
    assert marker in s, "L%d 缺少标记 %s" % (n, marker[:70])
    if where == "tail":
        return s.split(marker)[0].rstrip()
    return s.split(marker, 1)[1].lstrip()


# 跨页/图注断句：只合并不存在的换行（人名、词内断、被图注插断的句子）
# (前行, 后行, 前行裁掉的尾巴标记, 后行裁掉的前缀标记)
merges = [
    (13, 23, " 图 14.01：因纽特木架蒙皮船和单人划子，1877 年左右。", None),
    (25, 27, None, None),                         # 一夜之间没了 + 工作。
    (76, 77, " 图 14.04: 多伦多工业展览会，获奖名册封面，1885 年。",
     "版权信息：Canadian National Exhibition Archives, Prize List Collection, 1885 "),
    (154, 171, None, None),                        # 回飞镖 + 14.07）
    (173, 175, None, None),                        # John Wrathall Bull, 1804— + 1886年）
    (191, 198, " 图 14.09: 垦荒犁，素描，1876 年。", None),
    (218, 220, None, None),                        # 约翰·拉斯金的影响是 + 19世纪后期...
    (262, 268, None, "版权信息：Monash University Library, Rare Books Collection "),  # 《悉 + 尼潘趣》
    (274, 284, None, None),                        # The Australian + Sketcher）
    (360, 369, None, "版权信息：Special Collections, University of Maryland Libraries "),  # 却几乎 + 没有为这一目标...
    (377, 379, None, None),                        # （New + Zealander）
    (431, 433, None, None),                        # Crystal Palace to + the Great War）
    (560, 566, None, None),                        # St. Lucia, Queensland: + Queensland...
    (621, 627, None, None),                        # A Survey + of Australian Comic Art
]

fixed, remove = {}, set()
for front, back, ftail, bprefix in merges:
    f = cut(front, ftail, "tail") if ftail else L(front).rstrip()
    b = cut(back, bprefix, "head") if bprefix else L(back).strip()
    fixed[front] = f + " " + b
    remove.add(back)

# 图注行内嵌版权尾巴：图注保留，版权裁去
cap_cut = {}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if not st.startswith("图 14"):
        continue
    for m in ("版权信息: ", "版权信息："):
        if m in st:
            cap_cut[i] = st.split(m)[0].rstrip()
            break

# 图片行；独立版权行（裁掉前缀后为空者）
drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
for i, s in enumerate(lines, 1):
    st = s.strip()
    for m in ("版权信息：", "版权信息:"):
        if st.startswith(m) and not st.split(m, 1)[1].strip():
            drop.add(i)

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
    "# 第14章 加拿大、澳大利亚和新西兰（1300—1900）",
    "",
    "> 来源原文（设计史教材第十四章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注断句（L0013+L0023、L0025+L0027、L0076+L0077、L0154+L0171、L0173+L0175、L0191+L0198、L0218+L0220、L0262+L0268、L0274+L0284、L0360+L0369、L0377+L0379、L0431+L0433、L0560+L0566、L0621+L0627，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。原文跨页造成的句末断落（如「维多利」「它于1882年前后在墨尔本附近开」「历次」「引入了一个陶瓷设计和装饰的」等）照录不补写、不调和；英文影印页转写（L0387—L0419）与参考文献书目跨页断行按原样保留，不据此建卡。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
