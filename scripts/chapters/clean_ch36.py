# -*- coding: utf-8 -*-
"""清理第36章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/32/MinerU_markdown_202612020102892_1dfd59de.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch36-asia-japan-1900-1937.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# L0448 正文行尾混入「图 36.12：亚洲快递，1934—1943。」图注，先剥离再与 L0454 接回。
assert L(448).endswith(" 图 36.12：亚洲快递，1934—1943。")
raw[447] = L(448)[:-len(" 图 36.12：亚洲快递，1934—1943。")]

# 跨图片/图注/空行造成的断句；左半 + 右半原样接回。
merges = [
    (265, 273, "", None),  # 他开始采用一种 + 更加现代化的广告技术（跨图片L267、图注L270—271）
    (275, 286, "", None),  # 首次有意暴露女性 + 身体的海报（跨图片L277、图注L281、版权L284）
    (352, 364, "", None),  # 秋原恭 + 次郎通过字体表达情感（跨「# · maVo」L354、图片L356、图注L360—361）
    (413, 417, "", None),  # 原村弘……他是 + 纳之、赫伯特·拜耶……（跨日文展覧會标题L415）
    (448, 454, "", None),  # 日本将侵占的中国东北 + 重新定义为日本工业的发展基地（跨版权L449、图片L451；图注已剥离）
    (478, 489, "", None),  # 保留土著工艺设计的基础上 + 打造设计新产品（跨图片L480、图注L484、版权L487）
    (519, 528, "", None),  # 抵制日本货 + 物的涌入（跨图片L521、图注L524、版权L526）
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

merge_desc = "L0265+L0273、L0275+L0286、L0352+L0364、L0413+L0417、L0448+L0454、L0478+L0489、L0519+L0528"

lost = ("L0227「竹久梦二……一些人称他是“现代的喜多川哥磨”和日本的图卢兹-劳特累克。竹久梦」后直接跳至新段，"
        "续行缺失，与后段不相连，照录不合并")

scripts = ("日文乐谱封面文字行（L0240「愛して頂載 ピックダ-民謠曲I」）与马沃封面文字行「# · maVo」（L0354，"
           "随断句合并吞掉）、日文展览标题行（L0415「島津又ネキノ新作品展覧會……」，随断句合并吞掉）照录不建卡；"
           "正文标题 L0003「第 36 章 亚洲: 日本」与 L0001「(1900--1937)」为同一标题的两行，照录；"
           "图36.12 图注混入正文行（L0448 尾），剥离后随断句吞掉，照录不建卡；"
           "参考文献书目及其下的文献综述/著作/论文/网络资料等保留不作知识元")

header = [
    "# 第36章 亚洲：日本（1900—1937）",
    "",
    "> 来源原文（设计史教材第三十六章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 7 处跨图片/图注/空行断句（%s，行号指原转写件），其中 L0448 尾部混入的图36.12图注先剥离再接回；去除 14 个图片占位链接。原文转写空格（如「20 世纪 30 年代」「新 闻报纸」类）照录不补写；转写缺页导致续行缺失的 %s。%s。正文至原转写件 L0551，参考文献 L0552 起保留，不作知识元。" % (merge_desc, lost, scripts),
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
