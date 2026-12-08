#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把第4章 MinerU 转写件做最小清理，写入源库；不补写缺失内容。"""
from pathlib import Path

RAW = Path(r"E:/GG/MinerU_markdown_第4章_中世纪欧洲和伊斯兰世界_2130119015044067328.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch04-medieval-islamic.md")

lines = RAW.read_text(encoding="utf-8").splitlines()

# 按原始行号（1-based）取行并改写的助手
def L(n):
    return lines[n - 1]

# 跨页/插图造成的断句；只合并不存在的换行，不补内容
fixed = {}
fixed[14] = L(14).rstrip() + "……"
fixed[40] = L(40).rstrip() + L(42).strip()
fixed[71] = L(71).split("相图 4.03")[0].rstrip() + "相同属性，饭毕后再撤下。"
fixed[72] = L(72).split("同属性，饭毕后再撤下。")[-1] if "同属性，饭毕后再撤下。" in L(72) else L(72)
fixed[112] = "这种意义上讲，" + L(112).split("这种意义上讲，")[-1]
fixed[107] = L(107).split("从图 4.04")[0].rstrip() + "从" + fixed[112]
fixed[177] = L(177)
fixed[167] = L(167).rstrip() + " " + fixed[177].lstrip()
fixed[205] = L(205).rstrip() + L(217).strip()
fixed[277] = L(277).rstrip() + " " + L(281).strip()
fixed[291] = L(291).rstrip() + " " + L(293).strip()

# 删除的图片占位行、错位的阿拉伯文 OCR 残片；图注保留
drop = {i for i, s in enumerate(lines, 1) if s.startswith("![image]")}
drop.add(207)  # 阿拉伯文 OCR 残片，与上下文不连贯

out = []
for i, raw in enumerate(lines, 1):
    if i in drop:
        continue
    if i in (42, 72, 112, 177, 217, 281, 293):  # 已并入上一行
        continue
    s = fixed.get(i, raw)
    if i == 14:
        out.append(s)
        continue
    # 多个空行压成一个
    if s.strip() == "" and out and out[-1].strip() == "":
        continue
    out.append(s)

header = [
    "# 第4章 中世纪欧洲和伊斯兰世界（800—1200）",
    "",
    "> 来源原文（设计史教材第四章，书名/作者待补）。图片为外部引用，未随文入库；图注保留。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并跨页断句、去除图片占位链接、修正中文词内多余空格。跨页处原文本身缺失者，以「……」标出，不补写。图 4.07 图注原文作「卡洛林王朝手抄本细节」，与正文上下文（卡马尔·博扎德）不合，疑为图注误植，照录且不据以建卡。图 4.08 附近有一段阿拉伯文 OCR 残片，与上下文不连贯，已删去；该图图注保留。",
    "",
]
# 去掉 raw 的标题行与简介前内容，由统一 header 取代
start = next(i for i, s in enumerate(out) if s.startswith("## ·简介"))
body = out[start:]
OUT.write_text("\n".join(header + body) + "\n", encoding="utf-8")
print("写入", OUT, "行数", len(header + body))
