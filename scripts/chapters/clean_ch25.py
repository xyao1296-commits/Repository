# -*- coding: utf-8 -*-
"""清理第25章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/21/MinerU_markdown_202612020100016_13a514ec.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch25-central-eastern-europe-1900-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、页码造成的断句；合并后保留首行位置，删除续行。
# 括号/词组被图片或图注打断，按左半 + 右半原样接回，不补字、不改字。
fixed = {
    65: L(65).rstrip() + L(67).strip(),
    84: L(84).rstrip() + " " + L(93).strip(),
    158: L(158).rstrip() + L(169).strip(),
    173: L(173).rstrip() + L(175).strip(),
    189: L(189).rstrip() + L(191).strip(),
    201: L(201).rstrip() + L(210).strip(),
    326: L(326).rstrip() + L(328).strip(),
    340: L(340).rstrip() + L(349).strip(),
    397: L(397).rstrip() + L(407).strip(),
    413: L(413).rstrip() + L(423).strip(),
    429: L(429).rstrip() + L(439).strip(),
    490: L(490).rstrip() + L(492).strip(),
    569: L(569).rstrip() + " " + L(571).strip(),
    579: L(579).rstrip() + L(588).strip(),
    692: L(692).rstrip() + L(703).strip(),
    733: L(733).rstrip() + " " + L(735).strip(),
    760: L(760).split("版权信息：")[0] + L(769).strip(),
    787: L(787).rstrip() + L(789).strip(),
}
remove = set()
for left, right in [(65, 67), (84, 93), (158, 169), (173, 175), (189, 191),
                    (201, 210), (326, 328), (340, 349), (397, 407), (413, 423),
                    (429, 439), (490, 492), (569, 571), (579, 588), (692, 703),
                    (733, 735), (760, 769), (787, 789)]:
    remove.update(range(left + 1, right + 1))

# 图片占位、独立版权行；图注行内嵌版权信息裁到版权前。
# 外文影印行、字体样本行与图注照录保留但不建卡。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}
copyright_lines = {i for i, line in enumerate(raw, 1) if line.startswith("版权信息：")}


def trim_caption(line):
    if (line.startswith("图 25.") or line.startswith("图25.")) and "版权信息：" in line:
        return line.split("版权信息：")[0].rstrip()
    return line


merge_desc = ("L0065+L0067、L0084+L0093、L0158+L0169、L0173+L0175、L0189+L0191、"
              "L0201+L0210、L0326+L0328、L0340+L0349、L0397+L0407、L0413+L0423、"
              "L0429+L0439、L0490+L0492、L0569+L0571、L0579+L0588、L0692+L0703、"
              "L0733+L0735、L0760+L0769、L0787+L0789")

header = [
    "# 第25章 中欧和东欧（1900—1939）",
    "",
    "> 来源原文（设计史教材第二十五章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 18 处跨图片/图注/页码断句（%s，行号指原转写件）；去除图片占位链接及独立版权行。图注行内嵌版权信息裁到版权前。原文转写空格（如「怀 疑」「尖角字母的 背景」「麦尔咖 啡」类）、开篇缺页断句（L0009「对城市生活大部分特征的怀」、L0025「乌拉基斯拉」、L0455「支持者之一」、L0676「其他事情」）照录不补写；独立外文影印行与字体样本行（「# K<|content_end|>」「«KOIT» on ainuke maarahvale…」等）照录保留，但不据此建卡。参考文献书目保留，不作知识元。" % merge_desc,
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
