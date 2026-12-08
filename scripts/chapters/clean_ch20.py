#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第20章 MinerU 转写件做最小清理，写入源库；断落照录，不补写。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/16/20.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch20-soviet-union.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


# 跨图片/版权插入的断句合并（行号指原转写件）
# 链1：L51「刻画从」+ L53「事各种活动」
m51 = L(51).rstrip() + L(53).strip()

# 链2：L66「…有的来自蜡纸版，有」+ L81 版权/图注后「的来自亚麻油毡版。…」
# L81 开头即为续句，但该行同时含马雅科夫斯基生卒年断落「1893—19」——原样保留
m66 = L(66).rstrip() + L(81).strip()

# 链3：L85「…这样沿途可」+ L87「以与人们直接交流。…」
m85 = L(85).rstrip() + L(87).strip()

# 链4：L89「…皇家瓷」+ L98 版权/图注后「器工厂（Imperial Porcelain Factory）。…」
m89 = L(89).rstrip() + L(98).strip()

# 链5：L146「…拉温斯基」+ L148「（1893—1968），…」
m146 = L(146).rstrip() + L(148).strip()

# 链6：L180「…申请进入」+ L182「某一个系继续学习。」
m180 = L(180).rstrip() + L(182).strip()

# 链7：L219「…纳德日达·拉玛诺娃」+ L221「（Nedezda Lamanova…」
m219 = L(219).rstrip() + L(221).strip()

# 链8：L293「…（GUM」+ L295「Department Store）和…」
m293 = L(293).rstrip() + " " + L(295).strip()

# 链9：L303「…粗体文字」+ L312 图注/版权后「文案和两侧的大感叹号。」
m303 = L(303).rstrip() + L(312).strip()

# 链10：L320「…（Lev」+ L322「Kuleshov）作为…」
m320 = L(320).rstrip() + " " + L(322).strip()

# 链11：L344「…新经济政策实行时」+ L352 版权后「期的所有文学…」
m344 = L(344).rstrip() + L(352).strip()

# 链12：L356「…蒙太奇照」+ L367 俄文影印/图注/版权后「片的使用激发了…」
m356 = L(356).rstrip() + L(367).strip()

# 链13：L369「…塞奇·森金（Sergei」+ L382 图注/版权后「Senkin, 1894—1963）合作，…」
m369 = L(369).rstrip() + " " + L(382).strip()

# 链14：L398「…颁布法令，宣布了一」+ L400「项专门为儿童…」
m398 = L(398).rstrip() + L(400).strip()

fixed = {
    51: m51, 66: m66, 85: m85, 89: m89, 146: m146, 180: m180, 219: m219,
    293: m293, 303: m303, 320: m320, 344: m344, 356: m356, 369: m369, 398: m398,
}
# 被合并掉的续句行
remove = {53, 81, 87, 98, 148, 182, 221, 295, 312, 322, 352, 367, 382, 400}

# 图注行：保留图注文字，去掉行内「版权信息：...」尾巴
CAPTIONS = {20, 43, 59, 77, 94, 118, 139, 160, 196, 235, 262, 309, 349, 364, 375, 390, 391}


def clean_caption(s):
    i = s.find("版权信息：")
    if i > 0:
        s = s[:i].rstrip()
    return s


# 图片占位行 + 纯版权行 + 俄文影印块（L72-73、L358 单字形印样）
drop = {i for i, s in enumerate(lines, 1) if s.lstrip().startswith("![")}
drop |= {i for i, s in enumerate(lines, 1) if s.strip().startswith("版权信息：")}
drop |= {24, 44, 78, 96, 350, 379, 391}
# 俄文影印块（照录保留但不建卡：作为独立行原样保留，见下方说明）

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in remove:
        continue
    s = fixed.get(i, raw).rstrip()
    if i in CAPTIONS:
        s = clean_caption(s)
    if i in (1, 2, 3):
        continue  # 章节大标题由 header 提供
    if not s.strip() and out and not out[-1].strip():
        continue
    out.append(s)

header = [
    "# 第20章 苏联（1905—1928）",
    "",
    "> 来源原文（设计史教材第二十章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 14 处跨图片/版权插入的断句（原 L0051+L0053、L0066+L0081、L0085+L0087、L0089+L0098、L0146+L0148、L0180+L0182、L0219+L0221、L0293+L0295、L0303+L0312、L0320+L0322、L0344+L0352、L0356+L0367、L0369+L0382、L0398+L0400，行号指原转写件）；裁掉图注内嵌版权尾巴、去除图片占位链接及独立版权行。俄文影印字样（俄语句行、ПРО ЭТО 等）与西里尔字母样本照录保留，但不据此建卡。原转写件的句末断落（如马雅科夫斯基生卒年「1893—19」、L0081 处断笔）照录不补写、不调和；参考文献书目跨页断行原样保留。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## · 1905"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
