# -*- coding: utf-8 -*-
"""清理第22章源件；行号指原始转写件。"""
from pathlib import Path

RAW = Path(r"D:/xwechat_files/wxid_ex80gr0emdqm12_864f/msg/attach/9e20f478899dc29eb19741386f9343c8/2026-12/Rec/3f05d2ed52c7d4c4/F/18/MinerU_markdown_202612020100166_cdc28c8f.md")
OUT = Path(r"E:/知识库/my-agent/02-sources/design-history-textbook/ch22-france-1918-1939.md")

raw = RAW.read_text(encoding="utf-8").splitlines()
n = len(raw)


def L(no):
    return raw[no - 1]


def strip_tail(s, marker):
    return s.split(marker, 1)[0].rstrip() if marker in s else s


# 跨图片、图注、页码与书目跨页造成的断句；合并后保留首行位置，删除续行。
fixed = {
    105: L(105).rstrip() + " " + L(112).strip(),
    196: L(196).rstrip() + " " + L(198).strip(),
    202: L(202).rstrip() + L(204).strip(),
    289: L(289).rstrip() + L(307).strip(),
    387: L(387).rstrip() + L(389).strip(),
    448: L(448).rstrip() + " " + L(449).strip(),
    455: L(455).rstrip() + " " + L(456).strip() + " " + L(457).strip(),
    500: L(500).rstrip() + L(506).strip(),
    580: L(580).rstrip() + " " + L(584).strip(),
    590: L(590).rstrip() + " " + L(592).strip(),
}
remove = {112, 198, 204, 307, 389, 449, 456, 457, 506, 584, 592}

# 图片占位、独立版权行与版权续行；外文影印行照录保留但不建卡。
img_lines = {i for i, line in enumerate(raw, 1) if line.lstrip().startswith("![](images/")}
copyright_lines = {
    i for i, line in enumerate(raw, 1)
    if line.startswith("版权信息：") or line.strip() == "www.cassandre.fr"
}

header = [
    "# 第22章 法国（1918—1939）",
    "",
    "> 来源原文（设计史教材第二十二章，书名/作者待补）。图片为外部引用，未随文入库；图注保留，图注内嵌版权信息裁去。",
    "",
    "> 转写说明：本文由 PDF 转 Markdown 工具输出，已做最小清理——合并 10 处跨图片/图注/页码与书目跨页断句（原 L0105+L0112、L0196+L0198、L0202+L0204、L0289+L0307、L0387+L0389、L0448+L0449、L0455+L0456+L0457、L0500+L0506、L0580+L0584、L0590+L0592，行号指原转写件）；去除图片占位链接及独立版权行。原 L0311 句首断落「们的力量相对薄弱」照录不补写；其余断落、疑误与空格照录不补写、不校正。外文影印行（「# IL A GAGNÉ!」「Director: LUCIEL VOGEL」「PhotoCAD: Mo 184-07-2023」等）照录保留，但不据此建卡。参考文献书目保留，不作知识元。",
    "",
]

out = []
for i in range(1, n + 1):
    if i in img_lines or i in copyright_lines or i in remove:
        continue
    line = fixed.get(i, L(i))
    out.append(line.rstrip())

OUT.write_text("\n".join(header + out) + "\n", encoding="utf-8")
print("清洗完成：%d 行 -> %d 行，输出 %s" % (n, len(header) + len(out), OUT))
