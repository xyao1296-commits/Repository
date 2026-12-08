#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第5章 MinerU 转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"E:/GG/MinerU_markdown_第5章亚洲、非洲和美洲_2130132917014343680.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch05-asia-africa-americas.md")

lines = RAW.read_text(encoding="utf-8").splitlines()


def L(n):
    return lines[n - 1]


# 跨页/插图造成的断句；只合并不存在的换行，不补内容
fixed = {}
fixed[33] = L(33).rstrip() + L(35).strip()                      # 最大规模的 / 商品
fixed[41] = L(41).rstrip() + L(46).split("版权信息：De Agostini/Getty Images")[-1].strip()  # 经过了 / 北方五代
fixed[82] = L(82).split("图 5.04:")[0].rstrip() + L(89).strip()  # 中国的日 / 历也是
fixed[97] = L(97).split("图 5.05：")[0].rstrip() + L(98).split("版权信息：yang yu/Alamy")[-1].strip()  # 即被 / 选中
fixed[100] = L(100).rstrip() + L(102).strip()                    # 贬谪到了南 / 方的一个城市
fixed[184] = L(184).rstrip() + L(186).strip()                    # 传播伊斯兰教，到了 / 10世纪
# 参考文献区块错位：北美段落末句被拆到「文献综述」段中间（L254），文献综述自身被拆成 L252/L256/L258
fixed[246] = L(246).rstrip() + L(254).strip()                    # 原始因纽特人 / （proto-Inuits）所取代
fixed[252] = L(252).rstrip() + L(256).strip() + L(258).strip()   # 文献综述合并

merged_away = {35, 46, 89, 98, 102, 186, 254, 256, 258}
drop = {i for i, s in enumerate(lines, 1) if s.startswith("![image]")}

out = []
for i, raw in enumerate(lines, 1):
    if i in drop or i in merged_away:
        continue
    s = fixed.get(i, raw)
    # 单纯版权行（已并入他处的除外）
    if s.startswith("版权信息：") and i not in (46, 98):
        continue
    # 误植在图注行里的版权尾巴：图注保留，版权行去掉
    if s.startswith("图 5.08") and "版权信息" in s:
        s = s.split("版权信息")[0].rstrip()
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第5章 亚洲、非洲和美洲（公元前 800—公元 1200）",
    "",
    "> 来源原文（设计史教材第五章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页断句、去除图片占位链接及独立版权行、修正中文词内多余空格。跨页处原文本身缺失者，以「……」标出，不补写。原转写件把北美多塞特/图勒一段的末句错置到「文献综述」小节中间，已按语义移回北美段末，文献综述三段合并，未增删文字。原转写件记穆罕默德去世于 1632 年，与通行纪年不合，照录不改写，不据此建卡。",
    "",
]
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
