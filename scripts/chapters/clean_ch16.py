#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第16章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/12/16.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch16-asia-africa-preindustrial.md")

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
# (前行, [后行...], 前行裁掉的尾巴标记, 后行裁掉的前缀标记)
merges = [
    (26, [33], None, "版权信息：© Victoria and Albert Museum, London "),  # 兵变给 + 英国的侵占造成了挑战
    (45, [61], None, None),                        # 罗耶尔去世，印 + 度装饰美学
    (96, [105], None, "版权信息：Illustrated London News Ltd/Mary Evans "),  # 基思，印度 + 中心纪念馆馆长
    (133, [135], None, None),                      # Kashinash + Mistry
    (144, [162], None, None),                      # 1878年，巴各 + 吉同他的几名学生
    (164, [185], None, None),                      # 沙坤塔拉妈 + 妈的后面还画了一头奶牛
    (222, [233], None, "版权信息：Mary Evans Picture Library/Alamy "),  # 感受到它 + 的光环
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

# 图注行内嵌版权尾巴：图注保留，版权裁去（L81/L199/L261 等）
cap_cut = {}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if not (st.startswith("图 16") or st.startswith("图16")):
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
    "# 第16章 亚非地区及前工业化国家（1750—1900）",
    "",
    "> 来源原文（设计史教材第十六章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注插断句（L0026+L0033、L0045+L0061、L0096+L0105、L0133+L0135、L0144+L0162、L0164+L0185、L0222+L0233，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。原转写件跨页造成的句末断落（如「这一术语之所」等）照录不补写、不调和；英文机车图注（原 L0047—L0051）、皮尔斯广告英文引文（原 L0227—L0229）、法文巧克力广告词（原 L0279—L0283）按原样保留，不据此建卡；参考文献书目跨页断行原样保留。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## · 简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
