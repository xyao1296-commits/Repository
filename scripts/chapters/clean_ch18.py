#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第18章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/14/MinerU_markdown_202612020059363_8b844fad.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch18-avant-garde-arts-literature.md")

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
    (11, [13], None, None),                        # 1897年首次 + 发表在英国杂志
    (78, [87], None, "版权信息：© Fine Art Images/SuperStock. © ADAGP, Paris and DACS, London 2014"),  # 成为向 + 杂志插图和海报设计的过渡
    (101, [109], None, None),                      # 诗集于 + 1913年出版
    (126, [204], None, None),                      # 立体派的雕塑， + 对雕塑作为一个形体
    (214, [415], None, None),                      # 比胜利女神更 + 美丽”，这个雕塑
    (434, [445], None, None),                      # 甚至如果必要的话 + 用二十种不同字体
    (459, [470, 483], None, None),                 # Ardengo + Soffici + Concert: Alfabeto
    (520, [531], None, None),                      # 十二篇跨国语言诗组成， + 都配有神秘的拼贴插图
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

# 图注行内嵌版权尾巴：图注保留，版权裁去
cap_cut = {}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if not st.startswith("图 18"):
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
    "# 第18章 先锋派的艺术与文学",
    "",
    "> 来源原文（设计史教材第十八章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注/影印插断句（原 L0011+L0013、L0078+L0087、L0101+L0109、L0126+L0204、L0214+L0415、L0434+L0445、L0459+L0470+L0483、L0520+L0531，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。原转写件的句末断落（如「这些艺术家以」「代表一整个」「是一个实」「在那里他」等）照录不补写、不调和；外文影印（法语诗歌 L0128—L0202、《费加罗报》影印 L0216—L0404、《拉谢巴》影印 L0461—L0493、达达封面字样 L0592）按原样保留，不据此建卡；参考文献书目跨页断行原样保留。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
