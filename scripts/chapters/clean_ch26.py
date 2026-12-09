# -*- coding: utf-8 -*-
"""清理第26章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/22/MinerU_markdown_202612020101086_3dd24d41.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch26-scandinavia-1917-1945.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、页码造成的断句；合并后保留首行位置，删除续行。
# 括号/词组被图片或图注打断，按左半 + 右半原样接回，不补字、不改字。
fixed = {
    23: L(23).rstrip() + L(34).strip(),
    50: L(50).rstrip() + " " + L(68).strip(),
    85: L(85).split("图26.06")[0].rstrip() + L(91).strip(),
    93: L(93).rstrip() + L(95).strip(),
    101: L(101).rstrip() + L(103).strip(),
    140: L(140).rstrip() + L(150).strip(),
    172: L(172).rstrip() + " " + L(174).strip(),
    242: L(242).rstrip() + L(252).strip(),
    284: L(284).rstrip() + " " + L(286).strip(),
    308: L(308).rstrip() + L(319).strip(),
    341: L(341).rstrip() + L(350).strip(),
    376: L(376).rstrip() + L(378).strip(),
}
remove = set()
for left, right in [(23, 34), (50, 68), (85, 91), (93, 95), (101, 103),
                    (140, 150), (172, 174), (242, 252), (284, 286),
                    (308, 319), (341, 350), (376, 378)]:
    remove.update(range(left + 1, right + 1))

# 图片占位、独立版权行；图注行内嵌版权信息裁到版权前。
# 图注、© 行与年份/人名转写异常照录保留但不据此建卡。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}
copyright_lines = {i for i, line in enumerate(raw, 1) if line.startswith("版权信息：")}


def trim_caption(line):
    if line.startswith("图 26.") and "版权信息：" in line:
        return line.split("版权信息：")[0].rstrip()
    return line


merge_desc = ("L0023+L0034、L0050+L0068、L0085+L0091、L0093+L0095、L0101+L0103、"
              "L0140+L0150、L0172+L0174、L0242+L0252、L0284+L0286、L0308+L0319、"
              "L0341+L0350、L0376+L0378")

header = [
    "# 第26章 斯堪的纳维亚（1917—1945）",
    "",
    "> 来源原文（设计史教材第二十六章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 12 处跨图片/图注/页码断句（%s，行号指原转写件）；去除图片占位链接及独立版权行。图注行内嵌版权信息裁到版权前。原文转写空格（如「设 计」「投 资商」「工 业企业」「社 会」「身 份」类）照录不补写；转写缺页导致续行缺失的 L0211「由阿玛斯·林格伦（Armas」、L0361「同年，在重新设计专业杂志《建筑师》（Arkitekten）时，」照录不补写；年份/人名异常（图26.08 图注「1993 年」、L0242「1993系列」、L0038「Uno Åhrén, 1897—199」、L0080 图注「伊莱克斯 PLC.」等）照录不调和。© 行照录保留但不据此建卡。参考文献书目保留，不作知识元。" % merge_desc,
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
