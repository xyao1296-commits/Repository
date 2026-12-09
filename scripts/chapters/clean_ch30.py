# -*- coding: utf-8 -*-
"""清理第30章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/26/30.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch30-chile-argentina-colombia-venezuela-uruguay-1900-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、空行造成的断句；左半 + 右半原样接回。
# sep=" " 用于英文人名/词组跨行（补一个半角空格）；sep="" 用于中文直接相接。
# 第 77+86 项跨图片 L79 与图注 L83（图30.01），中段图注随合并吞掉。
merges = [
    (1, 5, "", None),      # 标题三行：第30章 拉丁美洲：智利、阿根廷、/ 哥伦比亚、委内瑞拉和乌拉土 / (1900)… 1939)
    (47, 49, " ", None),   # the Dirección General de Industrias Fabriles
    (67, 69, "", None),    # 而不是为工业 + 生产准备应用艺术家
    (77, 86, "", None),    # 任职长达 + 20 多年（跨图片+图30.01图注）
    (109, 111, " ", None), # Luis Fernando Rojas
    (144, 146, "", None),  # 另两家成立于 + 1936年
    (170, 172, " ", None), # Luis Oviedo
    (205, 207, "", None),  # 展览后，他们继续在 + 阿根廷工作
    (265, 267, " ", None), # El Mundo Argentino
    (412, 414, " ", None), # Juan de Guruceaga
    (480, 482, " ", None), # Mueblería Caviglia
    (502, 504, " ", None), # Cercle et Carré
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

# 图片占位行；图注行保留（除被断句合并吞掉的中段图注 L83）。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}

merge_desc = ("L0001+L0005、L0047+L0049、L0067+L0069、L0077+L0086、L0109+L0111、"
              "L0144+L0146、L0170+L0172、L0205+L0207、L0265+L0267、L0412+L0414、"
              "L0480+L0482、L0502+L0504")

lost = ("L0037「大多数铸造厂已」、L0041「Fabrica Chilena de Aviones」（括号未闭合）、"
        "L0273「里夫蒙特（Privat Livemont）设计的」")

header = [
    "# 第30章 拉丁美洲：智利、阿根廷、哥伦比亚、委内瑞拉和乌拉圭（1900—1939）",
    "",
    "> 来源原文（设计史教材第三十章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 12 处跨图片/图注/空行断句（%s，行号指原转写件），其中英文断句补半角空格（Industrias Fabriles、Luis Fernando Rojas、Luis Oviedo、El Mundo Argentino、Juan de Guruceaga、Mueblería Caviglia、Cercle et Carré），L0077+L0086 跨图片与图30.01图注；去除 7 个图片占位链接。原文转写空格（如「20世纪 20 年代」「设 计」类）照录不补写；转写缺页导致续行缺失的 %s 均照录不补写。外文字体样本行（L0321「THROUGH THE GAILLARD CUT TO MADURO'S SOUVENIR STORE」）照录但不据此建卡。小节标题（含 L0448「## 548 美术圈」）照录。人名/年份转写异常照录不调和。参考文献与书目保留，不作知识元。" % (merge_desc, lost),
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
