# -*- coding: utf-8 -*-
"""清理第34章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/30/MinerU_markdown_202612020102743_79073a17.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch34-asia-india-burma-others-1900-1945.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片/图注/空行造成的断句；左半 + 右半原样接回。
# sep=" " 用于英文人名跨行（补一个半角空格）；sep="" 用于中文直接相接。
merges = [
    (47, 49, "", None),   # 加尔各答的抵制英国货运动"商店数量 + 已大大增加。（空行断句）
    (81, 91, " ", None),  # 勒·柯布西耶（Le + Corbusier）（跨图片L83+图注L87+版权L88）
    (208, 216, "", None), # 将神话与当代故事结合的 + 策略是为了同时迎合印度与英国的受众（跨图片L210+图注L213+版权L214）
    (254, 263, " ", None),# 海报设计师拜德·维斯瓦纳坦（Bide + Viswanathan（跨图片L256+图注L260）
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

merge_desc = "L0047+L0049、L0081+L0091、L0208+L0216、L0254+L0263"

lost = ("L0009「以克服来自」、L0021「铁犁和木料压榨机的出现，木」、L0035「企业将工匠们集合在一」、"
        "L0224「展现出了另一种不」、L0271「（图34」、L0272「虎标万金油成为了亚洲」、"
        "L0284「不甚重要的艺」、L0286「允许香港生产商将他们的」、L0292「美国史密斯兄弟止咳水（Smith B」"
        "等为跨页续行缺失（与后段不相连），照录不合并")

scripts = ("正文孟加拉文/英文的商标、月历字体样本行（L0189、L0191、L0200—L0201、L0226—L0228）照录不建卡；"
           "L0197 为疑似 OCR 串入的无关财务数据行，夹于图片与图注之间，照录不建卡；"
           "参考文献书目保留不作知识元")

header = [
    "# 第34章 亚洲：印度、缅甸及其他地区（1900—1945）",
    "",
    "> 来源原文（设计史教材第三十四章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 4 处跨图片/图注/空行断句（%s，行号指原转写件），其中英文人名断句补半角空格（Le Corbusier、Bide Viswanathan），3 处跨图片与中段图注（L0081+L0091 吞图片L83、图注L87、版权L88；L0208+L0216 吞图片L210、图注L213、版权L214；L0254+L0263 吞图片L256、图注L260）；去除 10 个图片占位链接。原文转写空格（如「20 世纪 30 年代」「其他 香港」类）照录不补写；转写缺页导致续行缺失的 %s。%s。正文至原转写件 L0297，参考文献 L0298 起保留，不作知识元。" % (merge_desc, lost, scripts),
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
