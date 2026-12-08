#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第15章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/11/MinerU_markdown_202612020058181_c2e20972.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch15-other-regions-industrialization.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut(n, marker, where):
    s = L(n)
    assert marker in s, "L%d 缺少标记 %s" % (n, marker[:70])
    if where == "tail":
        return s.split(marker)[0].rstrip()
    return s.split(marker, 1)[1].lstrip()


# 跨页/图注断句：只合并不存在的换行（人名、词内断、被图/图注插断的句子）
# 中间行的图片/版权照常规 drop，影印页文字（西班牙语诗歌、阿拉伯文）照录保留
# (前行, [后行...], 前行裁掉的尾巴标记, 后行裁掉的前缀标记)
merges = [
    (51, [220], None, None),                          # 鲁拉斯：刊头、装 + 饰性边框（中间为图15.02西班牙语影印）
    (246, [248], None, None),                         # 卡尔商标：拼合在一 + 起
    (267, [269], None, None),                         # 面孔和面具：Carasy + Caretas
    (291, [298], None, "版权信息：Library of Congress, LC-USZC4-14282 "),  # 人力车：最突出的就 + 是jinrikisha
    (320, [322], None, None),                         # 瓦版：读卖瓦版实为其 + 前身
    (402, [408, 410], " 图 15.07:《点石斋画报》，封面。", None),  # 点石斋：公司，+ 并开始... + 15.07）
    (436, [438], None, None),                         # 关伟农：生产 + 的，以药品居多
    (477, [482], " 图 15.10：《描述埃及》，第 5 卷，狮身人面像和孟菲斯金字塔，1809 年。", None),  # 埃及学院也 + 出版了两种法文刊物
]

fixed, remove = {}, set()
for front, backs, ftail, bprefix in merges:
    f = cut(front, ftail, "tail") if ftail else L(front).rstrip()
    parts = [f]
    for j, back in enumerate(backs):
        bp = bprefix if (j == 0 and bprefix) else None
        b = cut(back, bp, "head") if bp else L(back).strip()
        parts.append(b)
        remove.add(back)
    fixed[front] = " ".join(parts)

# 波斯语：L0529 开头为阿拉伯文影印尾巴，裁去后接 L0495
i529 = L(529).find("波斯语词汇。而这又")
assert i529 > 0
fixed[495] = L(495).rstrip() + " " + L(529)[i529:].strip()
remove.add(529)

# 波斯段落末句被参考文献章节插断：L0539 + L0545 中的波斯续文，文献综述留在 L0545
s545 = L(545)
i545 = s545.find("用。Sani")
assert i545 > 0
fixed[539] = L(539).rstrip() + " " + s545[i545:].strip()
fixed[545] = s545[:i545].rstrip()

# 图注行内嵌版权尾巴：图注保留，版权裁去
cap_cut = {}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if not st.startswith("图 15"):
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
    if i in (1, 2, 3):
        continue  # 章节大标题由 header 提供
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第15章 其他各个地区的初步工业化（1750—1900）",
    "",
    "> 来源原文（设计史教材第十五章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印插断句（L0051+L0220、L0246+L0248、L0267+L0269、L0291+L0298、L0320+L0322、L0402+L0408+L0410、L0436+L0438、L0477+L0482、L0495+L0529、L0539+L0545，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。原转写件跨页造成的句末断落（如「译」「由土耳其语词汇取代阿拉伯语和」等）照录不补写、不调和；图15.02 西班牙语骷髅诗影印转写（原 L0053—L0219）、图15.03 葡萄牙语对话影印（原 L0232—L0234）、阿拉伯文影印（原 L0501—L0528）按原样保留，不据此建卡；参考文献书目跨页断行原样保留。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
