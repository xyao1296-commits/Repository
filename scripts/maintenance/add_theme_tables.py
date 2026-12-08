# -*- coding: utf-8 -*-
"""给 4 个维度文件插入「所属 Theme」表，并在 registry 里修订 §1.3 的规则。

Theme 表按 theme 文件的 dimension 归组生成，不手写——免得和 theme 文件脱钩。
"""
import pathlib
import sys

BASE = pathlib.Path("E:/知识库/my-agent")
sys.path.insert(0, str(BASE / "scripts"))
import kds_lib  # noqa: E402

STRUCT = BASE / "04-knowledge/structure"

# 收集 theme
by_dim = {}
for sp in sorted((STRUCT / "themes").glob("*.md")):
    fm = kds_lib.parse_frontmatter(sp)
    if not fm:
        continue
    d = fm.get("dimension")
    topics = []
    for t in (fm.get("topics") or []):
        p = (sp.parent / t).resolve()
        tfm = kds_lib.parse_frontmatter(p) or {}
        topics.append(tfm.get("title") or p.stem)
    by_dim.setdefault(d, []).append((fm.get("code"), fm.get("title"), sp, topics))

for dp in sorted((STRUCT / "dimensions").glob("*.md")):
    slug = dp.stem
    themes = by_dim.get(slug, [])
    if not themes:
        print("跳过（无 Theme）", slug)
        continue
    s = dp.read_text(encoding="utf-8")
    if "## 所属 Theme" in s:
        head, rest = s.split("## 所属 Theme", 1)
        rest = rest.split("## 所属 Topic", 1)[1]
        s = head + "## 所属 Topic" + rest
    rows = ["## 所属 Theme", "",
            "| Theme | 成员 Topic | 编号 |", "|---|---|---|"]
    for code, title, path, topics in themes:
        link = "[%s](../themes/%s.md)" % (title, path.stem)
        rows.append("| %s | %s | %s |" % (link, "、".join(topics), code))
    rows.append("")
    block = "\n".join(rows) + "\n"
    marker = "## 所属 Topic"
    assert marker in s, slug
    s = s.replace(marker, block + marker, 1)
    dp.write_text(s, encoding="utf-8")
    print("插入 Theme 表:", slug, len(themes), "个")
