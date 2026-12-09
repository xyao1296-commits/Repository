# -*- coding: utf-8 -*-
"""清理第28章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/24/MinerU_markdown_202612020101995_83a3ca43.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch28-united-states-1917-1941.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、页码或空行造成的断句；按左半 + 右半原样接回，不补字、不改字。
# 英文人名/词组跨行时中间补一个半角空格；中文人名与词组直接相接。
merges = [
    (143, 145, ""),   # 斯图尔特·戴维斯…维托德·戈登 和亨利·比林斯 列举
    (267, 269, ""),   # “美国气息”，与 “曼哈顿”的设计相似
    (357, 359, " "),  # 伊士曼·柯达（Eastman Kodak）
    (369, 371, " "),  # 埃格蒙特·阿伦斯（Egmont Arens）
    (442, 444, " "),  # 马乔里·斯图尔特·乔伊娜（Marjorie Stuart Joyner）
    (540, 542, " "),  # 勒·巴伦·克罗斯尔（Le Baron Carrossiers）
    (590, 592, ""),   # （图 28.18）中文图号相连
    (699, 701, " "),  # 布卢姆菲尔德山(Bloomfield Hills)
    (813, 815, ""),   # 广告促销 的商品
    (947, 949, " "),  # 维金出版社（Viking Press）
    (1035, 1037, ""), # “卡贝尔”体（Kabel） 和“吉尔·桑斯”体
]

fixed = {}
remove = set()
for left, right, sep in merges:
    fixed[left] = L(left).rstrip() + sep + L(right).strip()
    remove.update(range(left + 1, right + 1))

# 图片占位、独立版权行；图注行内嵌版权信息裁到版权前。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}
copyright_lines = {i for i, line in enumerate(raw, 1) if line.startswith("版权信息：")}


def trim_caption(line):
    if ("图 28." in line or "图28." in line) and "版权信息：" in line:
        return line.split("版权信息：")[0].rstrip()
    return line


merge_desc = ("L0143+L0145、L0267+L0269、L0357+L0359、L0369+L0371、L0442+L0444、"
              "L0540+L0542、L0590+L0592、L0699+L0701、L0813+L0815、L0947+L0949、"
              "L1035+L1037")

lost = ("L0012「杜邦实验室发明的其他合成」、L0481「到了20世纪30年代，福特公司」、"
        "L0524「那么强大的影」、L0650「制定了新」、L0705「罗伯特·斯旺森（Robert」、"
        "L0984「并」")

header = [
    "# 第28章 美国（1917—1941）",
    "",
    "> 来源原文（设计史教材第二十八章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 11 处跨图片/图注/页码/空行断句（%s，行号指原转写件）；去除图片占位链接及独立版权行。图注行内嵌版权信息裁到版权前。原文转写空格（如「20世纪 20 年代」「设 计」类）照录不补写；转写缺页导致续行缺失的 %s 均照录不补写。英文字体样本行（L0986—L1028「1/2 PRICE SALE」「BURN DRAMATIC FINISHING」「A B C D E F」等）与外文标题行（L0789「COME TOUR THE FUTURE」）照录但不据此建卡。年份/人名转写异常照录不调和。小节标题（L0811「广告」等）照录。参考文献书目保留，不作知识元。" % (merge_desc, lost),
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
