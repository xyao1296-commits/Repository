# -*- coding: utf-8 -*-
"""清理第29章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/25/MinerU_markdown_202612020101461_3c26bc42.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch29-latin-america-cuba-mexico-brazil-1900-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、外文字体样本或空行造成的断句；按左半 + 右半原样接回，不补字、不改字。
# 英文人名/词组跨行时中间补一个半角空格；中文人名与词组、中文书名号与英文括号直接相接。
# 第4项 strip：右半行开头混入的印刷页码，先剥离再接。
merges = [
    (50, 52, "", None),    # 成立了子公司
    (152, 154, " ", None), # 埃拉迪奥·里瓦达拉（Eladio Rivadulla）
    (162, 164, " ", None), # 国家旅游公司（Corporacion Nacional de Turismo）
    (232, 251, "", None),  # 印制，包括轮转印刷机（跨外文字体样本+图片+图29.05）
    (270, 272, " ", None), # 阿特纳多罗·佩雷斯·索托（Atenedoro Pérezy Soto, 1883—1960）
    (274, 276, "", None),  # 创办《木偶》（Fantoche）
    (316, 318, "", None),  # 绘制的壁画中普及
    (339, 341, "", None),  # 博塔斯编辑（Editorial Botas）主要出版
    (347, 349, "", None),  # 工人和革命家的形象
    (351, 360, "", None),  # 与Ediciones Estridentista的其他出版物（跨字体样本+图片+图29.08）
    (422, 431, "", "491 "),# 共产党的官方喉舌（跨图片+图29.13；右半混入页码491）
    (508, 510, "", None),  # 但仅完成了五架
    (565, 567, "", None),  # 出版书屋（...）曾在20世纪30年代
    (604, 613, " ", None), # 希尔德·韦伯（Hilde Weber, 1913—1994）（跨图片+图29.17）
    (619, 621, " ", None), # 翁贝托·德拉·拉塔（Umberto della Latta, 1883—1961）
    (636, 638, "", None),  # 杰拉尔·奥瑟夫（Geraldo Orthof，1903—？）中文全角逗号
    (642, 644, "", None),  # 其他几个机构的基础上成立的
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

merge_desc = ("L0050+L0052、L0152+L0154、L0162+L0164、L0232+L0251、L0270+L0272、"
              "L0274+L0276、L0316+L0318、L0339+L0341、L0347+L0349、L0351+L0360、"
              "L0422+L0431、L0508+L0510、L0565+L0567、L0604+L0613、L0619+L0621、"
              "L0636+L0638、L0642+L0644")

lost = ("L0008「而熟练工」、L0036「也曾」、L0046「干预了古巴」、"
        "L0184「在选举中击败」、L0536「齐高」、L0623「五花八门」")

header = [
    "# 第29章 拉丁美洲：古巴、墨西哥和巴西（1900—1939）",
    "",
    "> 来源原文（设计史教材第二十九章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 17 处跨图片/图注/外文字体样本/空行断句（%s，行号指原转写件），其中 L0422+L0431 右半剥离混入的印刷页码「491」；去除 18 个图片占位链接。原文转写空格（如「20世纪 30 年代」「设 计」类）照录不补写；转写缺页导致续行缺失的 %s 均照录不补写。外文字体样本行（L0234—L0242「EL MUNDO | LUSTRADO」、L0353「CRISOL REVISTADECRITICA」）照录但不据此建卡。小节标题照录。人名/年份转写异常照录不调和。参考文献书目保留，不作知识元。" % (merge_desc, lost),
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
