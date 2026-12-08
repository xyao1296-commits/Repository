#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第12章微信转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/8/12.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch12-art-nouveau.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


def cut(n, marker, where):
    s = L(n)
    assert marker in s, "L%d 缺少标记 %s" % (n, marker[:60])
    if where == "tail":
        return s.split(marker)[0].rstrip()
    return s.split(marker, 1)[1].lstrip()


# 跨页/图注断句：前后拼接语义完整才合并；OCR 丢句造成的病句断落不合并、照录
# (前行, 后行, 前行裁掉的尾巴标记, 后行裁掉的前缀标记)
merges = [
    (41, 48, None, None),                        # 伊斯特列克（Charles + Eastlake）
    (75, 84, None, None),                        # 展览中所展 + 示的非洲部落工艺品
    (94, 102, None, None),                       # 乔治·莱曼（Georges Lemmen, + 1865—1916年）
    (106, 115, " 图 12.05:", None),              # 以及普 + 瑞沃特·利弗曼特（裁图注尾巴）
    (225, 227, None, None),                      # 培诺特公司 + （Peignot et Cie）
    (231, 233, None, None),                      # 美国女演员莎 + 有贝恩哈特
    (237, 246, " 图 12.12：", None),             # 从她的香烟上 + 飘出的缕缕青烟（裁图注尾巴）
    (276, 278, None, None),                      # Scheltema en + Holkema's Boekhandel
    (298, 307, None, "版权信息：Brotch Travel/Alamy "),  # 方格子，也被维 + 也纳人（裁版权前缀）
    (443, 445, None, None),                      # （Wurttemberg + Metalware Fatory
    (457, 459, None, None),                      # 献给艺术而不 + 是宗教的现代寺庙
    (487, 503, " 版权信息：The Art Archive/Alamy", None),  # 疗养院为 + 其他公共区域（裁版权尾巴）
    (621, 629, None, None),                      # 包括巴勒莫 + （Palermo）
]

fixed, remove = {}, set()
for front, back, ftail, bprefix in merges:
    f = cut(front, ftail, "tail") if ftail else L(front).rstrip()
    b = cut(back, bprefix, "head") if bprefix else L(back).strip()
    fixed[front] = f + " " + b
    remove.add(back)

# 图注行内嵌版权尾巴：图注保留，版权去掉（半角/全角冒号均处理）
cap_cut = {}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if not st.startswith("图 ") and not st.startswith("图12"):
        continue
    for m in ("版权信息: ", "版权信息："):
        if m in st:
            cap_cut[i] = st.split(m)[0].rstrip()
            break

# 图片行；独立版权行（裁掉前缀后为空者）
drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
for i, s in enumerate(lines, 1):
    st = s.strip()
    if st.startswith("版权信息："):
        rest = st.split("版权信息：", 1)[1].strip()
        if not rest:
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
    "# 第12章 新艺术和装饰的冲动（1890—1914）",
    "",
    "> 来源原文（设计史教材第十二章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页/图注断句（L0041+L0048、L0075+L0084、L0094+L0102、L0106+L0115、L0225+L0227、L0231+L0233、L0237+L0246、L0276+L0278、L0298+L0307、L0443+L0445、L0457+L0459、L0487+L0503、L0621+L0629，行号指原转写件）、去除图片占位链接及独立版权行、裁掉图注行内嵌版权尾巴。原文跨页造成的句末断落（如「象征主义画家如奥迪隆·雷东」「包括奥·凡·瑞赛博格（Téo」「没有人能够在他之」等）照录不补写、不调和；德文影印页转写（艾克曼体、博科林体、伯恩斯体样例）与参考文献书目跨页断行按原样保留，不据此建卡。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## · 简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
