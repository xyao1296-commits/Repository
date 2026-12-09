# -*- coding: utf-8 -*-
"""清理第24章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/20/MinerU_markdown_202612020100138_d8fefc9d.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch24-western-southern-europe-1900-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、页码造成的断句；合并后保留首行位置，删除续行。
# 括号/词组被图片或图注打断，按左半 + 右半原样接回，不补字、不改字。
fixed = {
    34: L(34).rstrip() + L(36).strip(),
    42: L(42).rstrip() + L(44).strip(),
    58: L(58).rstrip() + L(60).strip(),
    99: L(99).rstrip() + L(110).strip(),
    122: L(122).rstrip() + L(124).rstrip() + L(132).strip(),
    178: L(178).rstrip() + L(180).strip(),
    188: L(188).rstrip() + L(196).strip(),
    251: L(251).rstrip() + L(253).strip(),
    265: L(265).rstrip() + L(267).strip(),
    290: L(290).rstrip() + L(292).strip(),
    312: L(312).rstrip() + L(314).strip(),
    318: L(318).split("图24.12")[0].rstrip() + L(324).strip(),
    350: L(350).rstrip() + L(352).strip(),
    405: L(405).rstrip() + L(413).strip(),
    421: L(421).rstrip() + L(440).strip(),
    472: L(472).split("图 24.18")[0].rstrip() + L(478).strip(),
    502: L(502).rstrip() + L(515).strip(),
    517: L(517).rstrip() + L(519).strip(),
    544: L(544).rstrip() + L(559).strip(),
    569: L(569).rstrip() + L(571).strip(),
    585: L(585).split("图 24.23")[0].rstrip() + L(599).strip(),
    611: L(611).rstrip() + L(613).strip(),
    636: L(636).rstrip() + L(651).strip(),
    653: L(653).rstrip() + L(667).strip(),
    681: L(681).rstrip() + L(683).strip(),
    701: L(701).rstrip() + L(703).strip(),
    754: L(754).rstrip() + L(756).strip(),
    778: L(778).rstrip() + L(780).strip(),
    808: L(808).rstrip() + L(810).strip(),
    840: L(840).rstrip() + L(842).strip(),
    850: L(850).rstrip() + L(863).strip(),
}
remove = {36, 44, 60, 110, 124, 132, 180, 196, 253, 267, 292, 314, 324, 352,
          413, 440, 478, 515, 519, 559, 571, 599, 613, 651, 667, 683, 703,
          756, 780, 810, 842, 863}

# 图片占位、独立版权行；图注行内嵌版权信息裁到版权前。
# 外文影印行、字体样本行与图注照录保留但不建卡。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}
copyright_lines = {i for i, line in enumerate(raw, 1) if line.startswith("版权信息：")}


def trim_caption(line):
    if (line.startswith("图 24.") or line.startswith("图24.")) and "版权信息：" in line:
        return line.split("版权信息：")[0].rstrip()
    return line


header = [
    "# 第24章 西欧与南欧（1900—1939）",
    "",
    "> 来源原文（设计史教材第二十四章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 31 处跨图片/图注/页码断句（原 L0034+L0036、L0042+L0044、L0058+L0060、L0099+L0110、L0122+L0124+L0132、L0178+L0180、L0188+L0196、L0251+L0253、L0265+L0267、L0290+L0292、L0312+L0314、L0318+L0324、L0350+L0352、L0405+L0413、L0421+L0440、L0472+L0478、L0502+L0515、L0517+L0519、L0544+L0559、L0569+L0571、L0585+L0599、L0611+L0613、L0636+L0651、L0653+L0667、L0681+L0683、L0701+L0703、L0754+L0756、L0778+L0780、L0808+L0810、L0840+L0842、L0850+L0863，行号指原转写件）；去除图片占位链接及独立版权行。图注行内嵌版权信息裁到版权前。原文转写空格（如「一 直」「一步 一步」「平 面」「融人」「他他」类）、外文影印行与字体样本行（「# LUTETIA ROMEIN」「WANDER AUSSTELLUNG」「# Η ΠΑΝΑΓΙΑ ΜΑΖΙΤΟΥ」等）照录保留，但不据此建卡。参考文献书目保留，不作知识元。",
    "",
]

out = []
for i in range(1, n + 1):
    if i in img_lines or i in copyright_lines or i in remove:
        continue
    line = fixed.get(i, L(i))
    out.append(trim_caption(line).rstrip())

OUT.write_text("\n".join(header + out) + "\n", encoding="utf-8")
print("清洗完成：%d 行 -> %d 行，输出 %s" % (n, len(header) + len(out), OUT))
