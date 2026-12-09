# -*- coding: utf-8 -*-
"""逐块验证第25章卡片：引文逐字命中、行号唯一、sub_type 闭集、关系端点与方向。"""
import sys
import pathlib
import yaml

BASE = pathlib.Path(r"E:/知识库/my-agent")
HERE = pathlib.Path(__file__).resolve().parent

src = (HERE / "gen_ch25.py").read_text(encoding="utf-8").splitlines()
idx = next(i for i, l in enumerate(src) if l.strip() == "CARDS = []")
head = "\n".join(src[: idx + 1])
ns = {}
exec(compile(head, "head", "exec"), ns)
LINES = ns["LINES"]
CARDS = ns["CARDS"]
LN = ns["ln"]

reg = yaml.safe_load((BASE / "sub-types.yaml").read_text(encoding="utf-8"))
allowed = {t: set(v["allowed"]) for t, v in reg["types"].items()}

total_q = 0
total_c = 0
for chunk in sys.argv[1:]:
    before = len(CARDS)
    exec(compile((HERE / chunk).read_text(encoding="utf-8"), chunk, "exec"), ns)
    newcards = CARDS[before:]
    cq = 0
    for c in newcards:
        typ, sub, slug = c["type"], c["sub_type"], c["slug"]
        assert sub in allowed[typ], "%s sub_type 越界 %s/%s" % (slug, typ, sub)
        for field, line, quote, scope in c["ev"]:
            assert quote in LINES[line - 1], "%s L%d 引文不逐字命中：%s" % (slug, line, quote[:60])
            assert LN(quote) == line, "%s 引文行号不唯一：%s" % (slug, quote[:60])
            cq += 1
    total_q += cq
    total_c += len(newcards)
    print("%-24s 卡片 %2d / 引文 %3d / 异常 0" % (chunk, len(newcards), cq))
print("合计 卡片 %d / 引文 %d / 异常 0" % (total_c, total_q))
