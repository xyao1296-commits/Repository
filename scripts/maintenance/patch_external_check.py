# -*- coding: utf-8 -*-
"""让校验器区分「本地有全文的来源」与「外部来源」。

原实现把所有证据引文都拿到本地 02-sources 里逐字查，外部补足的引文必然报错——
要么放开不查（等于不校验），要么分开查（本地逐字、外部要 accessed 与 origin 闭环）。
这里取后者。
"""
import pathlib

p = pathlib.Path("E:/知识库/my-agent/scripts/check_pipeline.py")
s = p.read_text(encoding="utf-8")

# 1) 注册表读取
anchor = 'def load_source_text():'
assert anchor in s
helper = '''def load_source_registry():
    """读 02-sources/registry.yml 的 sources 段。"""
    import yaml
    p = kds_lib.BASE / "02-sources" / "registry.yml"
    if not p.exists():
        return {}
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    return data.get("sources") or {}


def local_doc_ids():
    """本地有全文、可逐字核对的来源（kind: text）。其余按外部来源处理。"""
    return {k for k, v in load_source_registry().items() if (v or {}).get("kind") == "text"}


'''
s = s.replace(anchor, helper + anchor, 1)

# 2) check_cards 采集标注为 external 的 doc_id
old = ('        doc_ids = [s.get("evidence_ref", {}).get("doc_id") for s in (fm.get("sources") or [])]\n'
       '        cards[ku] = {"path": p, "doc_ids": [d for d in doc_ids if d], "draft": kds_lib.is_draft(fm)}')
new = ('        srcs = fm.get("sources") or []\n'
       '        doc_ids = [s.get("evidence_ref", {}).get("doc_id") for s in srcs]\n'
       '        ext_ids = [s.get("evidence_ref", {}).get("doc_id") for s in srcs\n'
       '                   if s.get("origin") == "external"]\n'
       '        cards[ku] = {"path": p, "doc_ids": [d for d in doc_ids if d],\n'
       '                     "ext_doc_ids": [d for d in ext_ids if d],\n'
       '                     "draft": kds_lib.is_draft(fm)}')
assert old in s
s = s.replace(old, new, 1)

# 3) 逐字核对分流
old = ('            # 逐字引文必须出现在原文\n'
       '            if not normalize(row["original_quote"]) in src_text:\n'
       '                errs.append("%s: 逐字引文未在原文中找到（疑似改写）：%s" % (eid, row["original_quote"][:40]))')
new = ('            # 本地来源逐字核对；外部来源本地无全文，改查「可追溯性」\n'
       '            if row["source_id"] in local_ids:\n'
       '                if not normalize(row["original_quote"]) in src_text:\n'
       '                    errs.append("%s: 逐字引文未在原文中找到（疑似改写）：%s"\n'
       '                                % (eid, row["original_quote"][:40]))\n'
       '            else:\n'
       '                if row["accessed_date"] in ("", "—", "-"):\n'
       '                    errs.append("%s: 外部来源 %s 缺 accessed_date（不可追溯）"\n'
       '                                % (eid, row["source_id"]))\n'
       '                if row["independence_group"].startswith("book_"):\n'
       '                    errs.append("%s: 外部来源不得用 book_ 独立组（%s）"\n'
       '                                % (eid, row["independence_group"]))\n'
       '                used_ext.setdefault(ku, set()).add(row["source_id"])')
assert old in s
s = s.replace(old, new, 1)

# 4) 初始化 local_ids 与 used_ext
old = ('    seen_evidence_ids = set()\n'
       '    total_rows = 0\n'
       '    quote_use = {}')
new = ('    seen_evidence_ids = set()\n'
       '    total_rows = 0\n'
       '    quote_use = {}\n'
       '    local_ids = local_doc_ids()\n'
       '    used_ext = {}')
assert old in s
s = s.replace(old, new, 1)

# 5) 闭环比对 + 统计，插在 check_evidence 返回前
old = ('    print("  证据行 %d 条，其中独立引文 %d 条'
       '（%d 组是同一句原文支撑卡上多个字段，不算新证据）"')
new = ('    for ku, info in cards.items():\n'
       '        if info["draft"]:\n'
       '            continue\n'
       '        used = used_ext.get(ku, set())\n'
       '        marked = set(info.get("ext_doc_ids") or [])\n'
       '        for d in sorted(used - marked):\n'
       '            errs.append("%s: 证据引了外部来源 %s，但 sources 未标 origin: external"\n'
       '                        % (ku, d))\n'
       '        for d in sorted(marked - used):\n'
       '            errs.append("%s: sources 标了 origin: external 的 %s，却没有任何证据行"\n'
       '                        % (ku, d))\n'
       '    if used_ext:\n'
       '        print("  外部补足：%d 张卡引用 %d 个外部来源（本地无全文，只核可追溯性）"\n'
       '              % (len(used_ext), len({d for v in used_ext.values() for d in v})))\n'
       '    print("  证据行 %d 条，其中独立引文 %d 条'
       '（%d 组是同一句原文支撑卡上多个字段，不算新证据）"')
assert old in s
s = s.replace(old, new, 1)

p.write_text(s, encoding="utf-8")
print("check_pipeline 已支持外部来源分流")
