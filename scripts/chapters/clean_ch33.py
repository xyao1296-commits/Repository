# -*- coding: utf-8 -*-
"""清理第33章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/29/MinerU_markdown_202612020102339_80b5f9db.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch33-africa-1900-1945.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


# 跨图片、图注、空行造成的断句；左半 + 右半原样接回。
# sep=" " 用于英文人名/词组跨行（补一个半角空格）；sep="" 用于中文直接相接。
merges = [
    (18, 20, " ", None),   # 威廉·奥姆斯比-戈尔（William + Ormsby-Gore）
    (117, 119, " ", None), # 迈克尔·卡迪尤 + (Michael Cardew, 1901—1983)
    (212, 220, "", None),  # 不同地区。作为 + 的黎波里塔尼亚"真实"生活（跨图片L214+图注L217+版权L218）
    (228, 230, " ", None), # （Muslim School of Indigenous + Arts and Crafts）
    (325, 327, " ", None), # 出版的杂志Iwe + Irohim 于1859年发行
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

merge_desc = ("L0018+L0020、L0117+L0119、L0212+L0220、L0228+L0230、L0325+L0327")

lost = ("L0127「原因之一」（句子语义到此收束，下一行为新主题，照录不合并）、"
        "L0365「发行的《共产主义」（书名跨页续行缺失，与后段不相连，照录不合并）、"
        "L0375「采用了南非女性」（句子跨页续行缺失，与后段不相连，照录不合并）")

scripts = "正文外文（法/意/德文）书名、刊名、人名转写异常照录不调和；图片为外部引用未入库，图注保留"

header = [
    "# 第33章 非洲（1900—1945）",
    "",
    "> 来源原文（设计史教材第三十三章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 5 处跨图片/图注/空行断句（%s，行号指原转写件），其中英文断句补半角空格（William Ormsby-Gore、Michael Cardew、Muslim School of Indigenous Arts and Crafts、Iwe Irohim），1 处跨图片与中段图注（L0212+L0220 吞图片L214、图注L217、版权L218）；去除 12 个图片占位链接。原文转写空格（如「20 世纪 30 年代」「的黎波里」类）照录不补写；转写缺页导致续行缺失的 %s 均照录不补写。%s。正文至原转写件 L0466，参考文献 L0467 起保留，不作知识元。" % (merge_desc, lost, scripts),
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
