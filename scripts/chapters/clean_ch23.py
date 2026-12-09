# -*- coding: utf-8 -*-
"""清理第23章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/19/MinerU_markdown_202612020100854_1324bdf4.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch23-britain-1918-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、页码与书目跨页造成的断句；合并后保留首行位置，删除续行。
fixed = {
    74: L(74).rstrip() + L(76).strip(),
    122: L(122).rstrip() + L(124).strip(),
    142: L(142).rstrip() + L(144).strip(),
    164: L(164).rstrip() + L(166).strip(),
    170: L(170).split("图 23.07")[0].rstrip() + L(179).strip(),
    254: L(254).rstrip() + L(265).strip(),
    325: L(325).rstrip() + L(333).strip(),
    347: L(347).split("'MONOTYPE'")[0].rstrip() + L(358).strip(),
    364: L(364).split("'MONOTYPE'")[0].rstrip() + L(372).strip(),
    382: L(382).rstrip() + L(393).strip(),
    430: L(430).rstrip() + L(441).strip(),
    463: L(463).rstrip() + L(465).strip(),
    609: L(609).rstrip() + L(615).strip(),
    683: L(683).rstrip() + L(685).strip(),
    699: L(699).rstrip() + L(701).strip(),
    719: L(719).rstrip() + L(723).strip(),
    753: L(753).rstrip() + L(759).strip(),
}
remove = {76, 124, 144, 166, 179, 265, 333, 358, 372, 393, 441, 465, 615, 685, 701, 723, 759}

# 图片占位、独立版权行；外文影印行、字体样本行与图注照录保留但不建卡。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}
copyright_lines = {
    i for i, line in enumerate(raw, 1)
    if line.startswith("版权信息：")
}

header = [
    "# 第23章 英国（1918—1939）",
    "",
    "> 来源原文（设计史教材第二十三章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 17 处跨图片/图注/页码与书目跨页断句（原 L0074+L0076、L0122+L0124、L0142+L0144、L0164+L0166、L0170+L0179、L0254+L0265、L0325+L0333、L0347+L0358、L0364+L0372、L0382+L0393、L0430+L0441、L0463+L0465、L0609+L0615、L0683+L0685、L0699+L0701、L0719+L0723、L0753+L0759，行号指原转写件）；去除图片占位链接及独立版权行。原 L0006 句首断落「的持续年份是1926年至1933年。」照录不补写；其余断落、疑误、空格与外文影印/字体样本行（「EVERYWHERE YOU GO」「'MONOTYPE' GILL SANS...」「# CHRYSLER65」「# GUINNESS」等）照录保留，但不据此建卡。参考文献书目保留，不作知识元。",
    "",
]

out = []
for i in range(1, n + 1):
    if i in img_lines or i in copyright_lines or i in remove:
        continue
    line = fixed.get(i, L(i))
    out.append(line.rstrip())

OUT.write_text("\n".join(header + out) + "\n", encoding="utf-8")
print("清洗完成：%d 行 -> %d 行，输出 %s" % (n, len(header) + len(out), OUT))
