# -*- coding: utf-8 -*-
"""清理第32章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/28/MinerU_markdown_202612020102283_31317bcc.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch32-near-east-middle-east-1900-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、空行造成的断句；左半 + 右半原样接回。
# sep=" " 用于英文人名/词组跨行（补一个半角空格）；sep="" 用于中文直接相接。
merges = [
    (27, 29, "", None),    # 凯末尔·阿塔图尔克在 + 1923年就任
    (168, 170, " ", None), # Mohammad + Ali）英文断句
    (194, 203, "", None),  # 埃 + 及的最早的铁路（跨图片L196+图注L199）
    (284, 289, " ", None), # Société Egyptienne de + Publicité）英文断句（跨图片L286）
    (328, 337, "", None),  # 这 + 里的作坊（跨图片L330+图注L333）
    (516, 526, "", None),  # 1894— + 1973）（跨图片L518+图注L522）
    (675, 685, " ", None), # Ze'ev + Raban）英文断句（跨图片L677）
    (721, 731, "", None),  # （图 + 32.35）（跨图片L723+图注L727）
    (994, 996, "", None),  # 容克斯与伊朗政府在 + 1932年结束合作关系
    (1004, 1006, "", None),# 成功管理市场和生产 + 现代化。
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

merge_desc = ("L0027+L0029、L0168+L0170、L0194+L0203、L0284+L0289、L0328+L0337、"
              "L0516+L0526、L0675+L0685、L0721+L0731、L0994+L0996、L1004+L1006")

lost = ("L0137「书中也有」（缺页续行缺失，后接图片与杂志小节标题，照录不合并）、"
        "L0615「罗宾曾设计过学校两个」（缺页续行缺失，与后段文字不相连，照录不合并）、"
        "L0797「构成所有」（后接希伯来字体样本行，续行缺失，照录不合并）")

scripts = ("L0802—L1168 的阿拉伯文/波斯文/希伯来文字体样本行（含 L0902 阿拉伯文小节标题、"
           "L0900/L1009 等转写异常行）照录不建卡")

header = [
    "# 第32章 近东及中东地区（1900—1939）",
    "",
    "> 来源原文（设计史教材第三十二章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 10 处跨图片/图注/空行断句（%s，行号指原转写件），其中英文断句补半角空格（Mohammad Ali、Société Egyptienne de Publicité、Ze'ev Raban），6 处跨图片与中段图注（L0194+L0203 吞图注L199、L0284+L0289、L0328+L0337 吞图注L333、L0516+L0526 吞图注L522、L0675+L0685、L0721+L0731 吞图注L727）；去除 49 个图片占位链接。原文转写空格（如「20世纪 20 年代」「设 计」类）照录不补写；转写缺页导致续行缺失的 %s 均照录不补写。%s。人名/年份转写异常照录不调和。参考文献与书目保留，不作知识元。" % (merge_desc, lost, scripts),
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
