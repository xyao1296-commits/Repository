#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第17章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/13/MinerU_markdown_202612020058805_580aaef9.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch17-euro-american-modern-design.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut(n, marker, where):
    s = L(n)
    assert marker in s, "L%d 缺少标记 %s" % (n, marker[:70])
    if where == "tail":
        return s.split(marker)[0].rstrip()
    return s.split(marker, 1)[1].lstrip()

# 跨页/图注/影印插断句：(前行, [后行...], 前行裁掉的尾巴标记, 后行裁掉的前缀标记)
merges = [
    (25, [34], None, None),                        # 戴姆勒生年：Daimler, + 1834—1900年
    (42, [44], None, None),                        # 罗西永生年：Rossillon, + 1867—1946年
    (112, [121], " 版权信息：Mary Evans Picture Library/Alamy", None),  # 福特流水线 + 组装线
    (157, [159], None, None),                      # 皮金 + 的新哥特主义和拉斯金
    (262, [277], " 图 17.13: 卢西恩·伯恩哈德，西文粗体字字体，小册子，1913 年。", None),  # 克林格尔 + （Jugend）
    (324, [328], None, "bemoos-"),                 # 新艺术带来 + 了新的样式（德文影印前段另存）
    (356, [358], None, None),                      # 审美和谐 + 的理念
    (395, [406], None, None),                      # 1913年成立 + 的欧米茄工坊
    (422, [435], None, None),                      # 商业插画行业或 + 学术派画家
    (443, [450], None, None),                      # 皮克要求他去设 + 计地铁标志
    (452, [454], None, None),                      # J. H. Mason, + 1875—1951年
    (506, [513], None, None),                      # 爱德华·彭菲尔德（Edward + Penfield）
    (527, [537], None, None),                      # 格奥尔格·詹森（Georg + Jensen
    (658, [673], None, None),                      # 设置刳刨机制定大小 + 用自动文字切割器
    (714, [734], None, None),                      # 伊丽莎白·科 + 尔威（Elizabeth Colwell
]

fixed, remove = {}, set()
for front, backs, ftail, bprefix in merges:
    f = cut(front, ftail, "tail") if ftail else L(front).rstrip()
    parts = [f]
    for j, back in enumerate(backs):
        bp = bprefix if (j == 0 and bprefix) else None
        b = cut(back, bp, "head") if bp else L(back).strip()
        parts.append(b)
        if back == 328:
            # 德文小说影印前段照录保留，不并入正文续句
            fixed[328] = cut(back, "bemoos-", "tail") + "bemoos-"
        else:
            remove.add(back)
    fixed[front] = " ".join(parts)

# 图注行内嵌版权尾巴：图注保留，版权裁去
cap_cut = {}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if not (st.startswith("图 17") or st.startswith("图17") or st.startswith("图：17")):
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
    "# 第17章 欧美现代设计（1900—1917）",
    "",
    "> 来源原文（设计史教材第十七章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印插断句（原 L0025+L0034、L0042+L0044、L0112+L0121、L0157+L0159、L0262+L0277、L0324+L0328、L0356+L0358、L0395+L0406、L0422+L0435、L0443+L0450、L0452+L0454、L0506+L0513、L0527+L0537、L0658+L0673、L0714+L0734，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。原转写件的句末断落（如「1915」「它的设计者」「（Peignot &」等）照录不补写、不调和；外文影印（德文小说段落 L0326—L0328、海报内英文 L0424/L0429、字样样本 L0445/L0660—L0668/L0675—L0710/L0716—L0730）按原样保留，不据此建卡；参考文献书目跨页断行原样保留。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
