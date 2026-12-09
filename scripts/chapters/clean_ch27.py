# -*- coding: utf-8 -*-
"""清理第27章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/23/MinerU_markdown_202612020101708_86d53b71.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch27-italy-germany-ussr-portugal-1922-1940.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、页码或空行造成的断句；按左半 + 右半原样接回，不补字、不改字。
# 英文人名/词组跨行时中间补一个半角空格；中文人名与词组直接相接。
merges = [
    (27, 29, " "),    # 丹尼斯·道丹（Dennis Doordan）
    (116, 123, ""),   # 亚历山大·罗德钦科
    (127, 129, ""),   # “新版式”
    (179, 181, ""),   # 并邀请了其他建筑师
    (254, 256, " "),  # 帕沃尼（La Pavoni）
    (327, 329, " "),  # 文森佐·兰吉雅(Vincenzo Lancia)
    (417, 423, ""),   # 阿蒂利奥·罗西（Attilio Rossi）
    (511, 531, ""),   # 赫伯特·拜耶
    (559, 568, ""),   # 开始再次生产民用车
    (570, 572, " "),  # 布罗豪斯·德·格鲁特（Breuhaus de Groot）
    (659, 668, ""),   # 设定一个特定的主题
    (748, 750, " "),  # 何塞·斯图尔特·卡瓦海斯（José Stuart Carvalhais）
]

fixed = {}
remove = set()
for left, right, sep in merges:
    fixed[left] = L(left).rstrip() + sep + L(right).strip()
    remove.update(range(left + 1, right + 1))

# L550 正文末尾「城市之间的移」被同行内嵌图注截断，续行在 L555「动，促进」。
# 只对 L550 裁到图注前，再与 L555 接回；不补字。图注部分随裁切去除，L551-555 一并删除。
fixed[550] = L(550).split("图 27.27")[0].rstrip() + L(555).strip()
remove.update(range(551, 556))

# 图片占位、独立版权行；图注行内嵌版权信息裁到版权前。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}
copyright_lines = {i for i, line in enumerate(raw, 1) if line.startswith("版权信息：")}


def trim_caption(line):
    if ("图 27." in line or "图27." in line) and "版权信息：" in line:
        return line.split("版权信息：")[0].rstrip()
    return line


merge_desc = ("L0027+L0029、L0116+L0123、L0127+L0129、L0179+L0181、L0254+L0256、"
              "L0327+L0329、L0417+L0423、L0511+L0531、L0550+L0555、L0559+L0568、"
              "L0570+L0572、L0659+L0668、L0748+L0750")

lost = ("L0011「阻碍他实」、L0169「不断将他和其他人在新」、L0173「为应用艺术的发展」、"
        "L0366「但是」、L0572「有效地将跨」、L0620「苏联馆创」、L0624「这面照片拼」、"
        "L0633「这些设计使」、L0670「1937年苏联宪法特刊（」")

header = [
    "# 第27章 意大利、德国、苏联和葡萄牙（1922—1940）",
    "",
    "> 来源原文（设计史教材第二十七章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 13 处跨图片/图注/页码/空行断句（%s，行号指原转写件）；去除图片占位链接及独立版权行。图注行内嵌版权信息裁到版权前。原文转写空格（如「20年 代末」「大张旗 鼓」「设 计」「制 造」类）照录不补写；转写缺页导致续行缺失的 %s 均照录不补写。德文/英文影印行（L0513—L0527「Erfolge」「Tannenberg」、L0581「Ganz Deutschland hört den Führer」、L0664 英文字样）与字体样本行（L0419「A B C D…」）照录但不据此建卡。年份/人名转写异常（L0666 图注「DACS, RAO」、L0748「António Soares, 1894」跨行等）照录不调和。小节标题（L0360「广告」、L0616「宣传」、L0618「展览」）照录。参考文献书目保留，不作知识元。" % (merge_desc, lost),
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
