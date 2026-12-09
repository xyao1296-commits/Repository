# -*- coding: utf-8 -*-
"""清理第31章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/27/MinerU_markdown_202612020101795_61d41960.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch31-commonwealth-canada-australia-new-zealand-1900-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、空行造成的断句；左半 + 右半原样接回。
# sep=" " 用于英文人名/词组跨行（补一个半角空格）；sep="" 用于中文直接相接。
merges = [
    (77, 79, "", None),    # 但其木工企业还是得以 + 保留
    (134, 136, "", None),  # 据说就是他于 + 1897年发明了第一辆加拿大汽油车
    (223, 225, " ", None), # Highland + Gathering（英文断句）
    (231, 233, "", None),  # Leonard Richmond,1889— + 1965）
    (243, 245, "", None),  # Roger Couillard, 1910— + 1999）
    (354, 363, "", None),  # 此外，由女性 + 创造的发明（跨图片L356+英文标题L359+图注L361）
    (438, 447, " ", None), # Art + Training Institute（跨图注L444，英文断句）
    (455, 465, "", None),  # 公司名称 + 和装饰飞镖（跨图片L457+图注L461）
    (480, 482, " ", None), # Walter + Jardine（英文断句）
    (528, 530, " ", None), # The + Australian Woman's Mirror（英文断句）
    (570, 579, "", None),  # 旋转圆筒 + 组成的复杂系统（跨图片L572+图注L576）
]

fixed = {}
remove = set()
for left, right, sep, strip in merges:
    rtext = L(right).strip()
    if strip:
        assert rtext.startswith(strip), "页码剥离失败 L%d：%s" % (right, rtext[:40])
        rtext = rtext[len(strip):]
    fixed[left] = L(left).rstrip() + sep + rtext
    remove.update(range(left + 1, right + 1))

# 图片占位行；图注行保留（除被断句合并吞掉的中段图注）。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}

merge_desc = ("L0077+L0079、L0134+L0136、L0223+L0225、L0231+L0233、L0243+L0245、"
              "L0354+L0363、L0438+L0447、L0455+L0465、L0480+L0482、"
              "L0528+L0530、L0570+L0579")

lost = ("L0387「法国对其殖」（缺页续行缺失，与后段文字不相连，照录不合并）、"
        "L0416「也给艺术」（续行缺失）、L0486「几近赤裸的年长土」（续行缺失，"
        "其后 L0488 混入无关的股票公告文本，照录不建卡）、L0562「并为之设计了」（续行缺失）")

header = [
    "# 第31章 英联邦国家：加拿大、澳大利亚和新西兰（1900—1939）",
    "",
    "> 来源原文（设计史教材第三十一章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 11 处跨图片/图注/空行断句（%s，行号指原转写件），其中英文断句补半角空格（Highland Gathering、Art Training Institute、Walter Jardine、The Australian Woman's Mirror），4 处跨图片与中段图注（L0354+L0363 吞图注L361、L0438+L0447 吞图注L444、L0455+L0465 吞图注L461、L0570+L0579 吞图注L576）；去除 14 个图片占位链接。原文转写空格（如「20世纪 20 年代」「设 计」类）照录不补写；转写缺页导致续行缺失的 %s 均照录不补写。L0488 为混入的无关股票公告文本，照录但不据此建卡。外文字体样本行（L0359「FIRST AUSTRALIAN EXHIBITION OF WOMEN'S WORK.」、L0490「WALKABOUT AUSTRALIA AND THE SOUTH SEAS」）与小节标题（含 L0656「## (604) 平面设计」混入页码604）照录。人名/年份转写异常照录不调和。参考文献与书目保留，不作知识元。" % (merge_desc, lost),
    "",
]

out = []
for i in range(1, n + 1):
    if i in img_lines or i in remove:
        continue
    line = fixed.get(i, L(i))
    out.append(line.rstrip())

OUT.write_text("\n".join(header + out) + "\n", encoding="utf-8")
print("清洗完成：%d 行 -> %d 行，输出 %s" % (n, len(header) + len(out), OUT))
