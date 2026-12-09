# -*- coding: utf-8 -*-
"""清理第35章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/31/MinerU_markdown_202612020102615_e0e99b6d.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch35-asia-china-siam-1900-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片/图注/空行造成的断句；左半 + 右半原样接回。
# sep=" " 用于英文人名跨行（补一个半角空格）；sep="" 用于中文直接相接。
merges = [
    (31, 33, "", None),   # 通商口岸相继确立，并于 + 1895年起向外国投资者开放（空行断句）
    (203, 205, " ", None),# 王梓濂（Wang + Zilian，生卒不详）（空行断句，英文补空格）
    (246, 248, "", None), # 这本杂志自1934年出现，至 + 1937年日本侵华后停刊（空行断句）
    (276, 285, "", None), # 有着强烈的 + 直觉。（跨图片L278+图注L282）
    (336, 350, "", None), # 并鼓励人们购买 + 由本地艺术家和工匠制作的产品（跨图片L338+图注L341-348）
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

merge_desc = "L0031+L0033、L0203+L0205、L0246+L0248、L0276+L0285、L0336+L0350"

lost = ("L0167「画家徐咏青（Xu Yongqing, 1880—」后直接跳至新段、生卒年及后续内容缺页，与后段不相连，照录不合并")

scripts = ("图35.12 图注中的繁体中文目录行（L0341—L0346「我創作木刻的經過……劉著」类）随断句合并吞掉、照录不建卡；"
           "正文标题 L0004「第 35 章 亚洲：中国和暹罗」与 L0005「(1900—1939)」为同一标题的两行，照录；"
           "参考文献书目及其下的文献综述/著作/论文/网络资料等保留不作知识元")

header = [
    "# 第35章 亚洲：中国和暹罗（1900—1939）",
    "",
    "> 来源原文（设计史教材第三十五章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 5 处跨图片/图注/空行断句（%s，行号指原转写件），其中英文人名断句补半角空格（Wang Zilian），2 处跨图片与中段图注（L0276+L0285 吞图片L278、图注L282；L0336+L0350 吞图片L338、图注L341—L348）；去除 13 个图片占位链接。原文转写空格（如「20 世纪 30 年代」「其他 香港」类）照录不补写；转写缺页导致续行缺失的 %s。%s。正文至原转写件 L0369，参考文献 L0370 起保留，不作知识元。" % (merge_desc, lost, scripts),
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
