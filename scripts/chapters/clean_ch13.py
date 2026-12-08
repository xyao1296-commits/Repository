#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第13章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/9/MinerU_markdown_202612020057111_5d9c7a1e.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch13-america.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut(n, marker, where):
    s = L(n)
    assert marker in s, "L%d 缺少标记 %s" % (n, marker[:70])
    if where == "tail":
        return s.split(marker)[0].rstrip()
    return s.split(marker, 1)[1].lstrip()


# 跨页/图注断句：只合并不存在的换行（人名、词内断），OCR 丢句造成的断落照录
# (前行, 后行, 前行裁掉的尾巴标记, 后行裁掉的前缀标记)
merges = [
    (21, 23, None, None),                        # 霍拉肖·格里诺 + （Horatio Greenough）
    (33, 35, None, None),                        # 只要这些东西能 + 够提高
    (37, 44, None, "版权信息：Alfred Eisenstaedt/Time & Life Pictures/Getty Images "),  # 家具制作者 + 是大卫·罗利
    (70, 72, None, None),                        # （George + Corliss
    (418, 420, None, None),                      # （General + Electric Company）
    (533, 534, " 图 13.17: 西尔斯·罗巴克公司，《消费者指南》，1898 年。",
     "版权信息：Winterthur Library: Printed Book and Periodical Collection "),  # 但在1837年 + 有了彩色印刷
    (629, 631, None, None),                      # (James + Gordon Bennett）
    (886, 888, None, None),                      # （Bertram + Grosvenor Goodhue
]

fixed, remove = {}, set()
for front, back, ftail, bprefix in merges:
    f = cut(front, ftail, "tail") if ftail else L(front).rstrip()
    b = cut(back, bprefix, "head") if bprefix else L(back).strip()
    fixed[front] = f + " " + b
    remove.add(back)

# 版权尾巴内嵌正文：裁版权前缀，保留正文（正文开头因 OCR 丢字的照录不改）
cp_cut = {
    176: "版权信息：©Victoria and Albert Museum, London ",
    619: "版权信息：Library of Congress, LC-USZ62-121642. LC-USZ62-121642 ",
    825: "版权信息：University of California Libraries ",
}
for i, marker in cp_cut.items():
    fixed[i] = cut(i, marker, "head")

# 图注行内嵌版权尾巴：图注保留，版权裁去（半角/全角冒号均处理）
cap_cut = {}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if not (st.startswith("图 13") or st.startswith("图13")):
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
    if i in (4, 5):
        continue  # 章节大标题由 header 提供
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第13章 美国（1840—1900）",
    "",
    "> 来源原文（设计史教材第十三章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注断句（L0021+L0023、L0033+L0035、L0037+L0044、L0070+L0072、L0418+L0420、L0533+L0534、L0629+L0631、L0886+L0888，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴，并将五处版权行内嵌的正文（L0176、L0534、L0619、L0825）保留。原文跨页造成的句末断落（如「除了农耕」「这两所」「报纸、杂志以及」「设计的那」「用在了他」等）照录不补写、不调和；英文影印页转写（报纸报头、广告传单、李维·斯特劳斯商标）与参考文献书目跨页断行按原样保留，不据此建卡。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
