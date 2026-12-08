#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成交互式知识图谱（05-outputs/knowledge-graph.html）。

数据全部来自 04-knowledge 下的真源：
  structure/dimensions, structure/themes, structure/topics,
  units/*, relations.json
不写死任何计数，重复运行结果一致。
"""
from __future__ import annotations

import json
import os
import re
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KB = os.path.join(ROOT, '04-knowledge')
OUT_DIR = os.path.join(ROOT, '05-outputs')

TYPE_LABEL = {
    'term': '术语', 'work': '作品', 'person': '人物', 'place': '地点',
    'procedure': '工艺', 'publication': '文献', 'event': '事件',
    'institution': '机构', 'family': '家族', 'archive': '档案',
}
DIR_TYPE = {
    'terms': 'term', 'works': 'work', 'persons': 'person', 'places': 'place',
    'procedures': 'procedure', 'publications': 'publication',
    'events': 'event', 'institutions': 'institution', 'families': 'family',
}

PRED_LABEL = {
    'designer_of': '设计了', 'created_by': '创作者', 'manufactured_by': '制造',
    'produced_via': '采用工艺', 'designed_for': '为…设计', 'founder_of': '创办',
    'member_of': '成员', 'taught_at': '任教于', 'directed_by': '执掌',
    'trained_by': '师承', 'studied_at': '就读于', 'influenced_by': '影响',
    'authored_by': '作者', 'published_by': '出版', 'proposed_by': '提出',
    'exemplified_by': '体现于', 'part_of_movement': '属于运动',
    'predecessor_of': '前身', 'located_at': '位于', 'exhibited_at': '展出',
    'participated_in': '参与', 'organized_by': '组织', 'named_after': '得名于',
    'derived_from': '承袭自', 'succeeded_by': '后继', 'part_of': '属于',
    'documented_in': '见于',
}


def parse(path: str) -> tuple[str, str]:
    text = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    m = re.match(r'^---\n(.*?)\n---', text, re.S)
    if not m:
        return '', text
    return m.group(1), text[m.end():]


def field(yaml: str, key: str) -> str:
    m = re.search(r'^' + key + r':[ \t]*(.*)$', yaml, re.M)
    if not m:
        return ''
    return m.group(1).strip().strip('"').strip("'")


def section(body: str, name: str) -> str:
    m = re.search(r'^##[ \t]*' + name + r'[ \t]*\n(.*?)(?=^##[ \t]|\Z)', body, re.S | re.M)
    return m.group(1) if m else ''


def line_value(text: str, key: str) -> str:
    m = re.search(r'\*\*' + key + r'[^*]*\*\*[ \t]*[:：]?[ \t]*(.+)', text)
    return m.group(1).strip() if m else ''


def short_title(title: str) -> str:
    title = title.strip().strip('"')
    return re.split(r'[（(]', title)[0].strip()


def load_dimensions() -> list[dict]:
    out = []
    d = os.path.join(KB, 'structure', 'dimensions')
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.md') or fn.startswith('_'):
            continue
        y, b = parse(os.path.join(d, fn))
        out.append({
            'id': 'dim:' + fn[:-3],
            'code': field(y, 'code') or fn[:2].upper(),
            'label': field(y, 'title'),
            'name_en': field(y, 'name_en'),
            'problem': line_value(b, '核心问题'),
            'axis': line_value(b, '分析轴'),
            'status': field(y, 'status'),
        })
    out.sort(key=lambda x: x['code'])
    return out


def load_themes(dims: list[dict]) -> list[dict]:
    out = []
    d = os.path.join(KB, 'structure', 'themes')
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.md') or fn.startswith('_'):
            continue
        y, b = parse(os.path.join(d, fn))
        topics = [os.path.basename(t)[:-3] for t in re.findall(r'-[ \t]*(\.\./topics/[\w./-]+\.md)', y)]
        out.append({
            'id': 'theme:' + fn[:-3],
            'code': field(y, 'code'),
            'label': field(y, 'title'),
            'name_en': field(y, 'name_en'),
            'dim': 'dim:' + field(y, 'dimension'),
            'topics': topics,
            'problem': line_value(b, '问题群'),
            'status': field(y, 'status'),
        })
    order = {d['id']: i for i, d in enumerate(dims)}
    out.sort(key=lambda t: (order.get(t['dim'], 99), t['code']))
    return out


def load_topics(themes: list[dict], dims: list[dict]) -> list[dict]:
    d = os.path.join(KB, 'structure', 'topics')
    tmp = {}
    for fn in sorted(os.listdir(d)):
        if not fn.endswith('.md') or fn.startswith('_'):
            continue
        y, b = parse(os.path.join(d, fn))
        tmp[fn[:-3]] = {
            'id': 'topic:' + fn[:-3],
            'label': field(y, 'title'),
            'name_en': field(y, 'name_en'),
            'dim': 'dim:' + field(y, 'dimension'),
            'question': line_value(b, '研究问题'),
            'status': field(y, 'status'),
        }
    # 主题归属：按 T 编号先后，第一个为主归属，其余为辅助归属
    for t in themes:
        for slug in t['topics']:
            if slug not in tmp:
                continue
            node = tmp[slug]
            node.setdefault('themes', [])
            node['themes'].append({'id': t['id'], 'code': t['code'], 'primary': len(node['themes']) == 0})
    for node in tmp.values():
        node.setdefault('themes', [])
        node['primaryTheme'] = node['themes'][0]['id'] if node['themes'] else ''
    order = {x['id']: i for i, x in enumerate(dims)}
    return sorted(tmp.values(), key=lambda x: (order.get(x['dim'], 99), x['label']))


def load_units() -> tuple[list[dict], list[dict]]:
    units, drafts = [], []
    base = os.path.join(KB, 'units')
    for dirname in sorted(os.listdir(base)):
        d = os.path.join(base, dirname)
        if not os.path.isdir(d):
            continue
        utype = DIR_TYPE.get(dirname, dirname)
        for fn in sorted(os.listdir(d)):
            if not fn.endswith('.md') or fn.startswith('_'):
                continue
            p = os.path.join(d, fn)
            y, b = parse(p)
            title = field(y, 'title')
            status = field(y, 'evidence_status')
            if 'model_draft' in y:
                drafts.append({'id': f'ku:{dirname}/{fn[:-3]}', 'label': short_title(title), 'title': title,
                               'type': utype, 'typeLabel': TYPE_LABEL.get(utype, utype)})
                continue
            memberships = []
            for m in re.finditer(
                    r'-[ \t]*topic:[ \t]*([\w./-]+\.md)[ \t]*\n[ \t]*role:[ \t]*([\w-]+)[ \t]*\n[ \t]*primary:[ \t]*(\w+)', y):
                memberships.append({
                    'id': 'topic:' + os.path.basename(m.group(1))[:-3],
                    'role': m.group(2),
                    'primary': m.group(3).lower() == 'true',
                })
            if not memberships:
                for m in re.finditer(r'-[ \t]*topic:[ \t]*([\w./-]+\.md)', y):
                    memberships.append({'id': 'topic:' + os.path.basename(m.group(1))[:-3], 'role': '', 'primary': True})
            body_text = section(b, '定义') or section(b, '描述')
            summary = line_value(body_text, '中文')
            core = section(b, '核心内容')
            fields = []
            for m in re.finditer(r'^-[ \t]*\*\*(.+?)\*\*[:：][ \t]*(.*)$', core, re.M):
                fields.append([m.group(1).strip(), m.group(2).strip()])
            verify = section(b, '验证状态')
            limits = ''
            m = re.search(r'^-[ \t]*limits:[ \t]*(.+)$', verify, re.M)
            if m:
                limits = m.group(1).strip()
            sources = []
            for m in re.finditer(r'citation:[ \t]*"?([^"\n]+)"?[ \t]*\n[ \t]*location:[ \t]*"?([^"\n]+)"?', y):
                sources.append([m.group(1).strip(), m.group(2).strip()])
            units.append({
                'id': f'ku:{dirname}/{fn[:-3]}',
                'path': f'04-knowledge/units/{dirname}/{fn}',
                'type': utype,
                'typeLabel': TYPE_LABEL.get(utype, utype),
                'label': short_title(title),
                'title': title.strip().strip('"'),
                'name_en': field(y, 'name_en'),
                'sub_type': field(y, 'sub_type'),
                'dim': 'dim:' + field(y, 'primary_dimension'),
                'evidence': status,
                'consensus': field(y, 'consensus'),
                'confidence': field(y, 'confidence'),
                'source_count': field(y, 'source_count'),
                'summary': summary,
                'fields': fields,
                'limits': limits,
                'sources': sources,
                'topics': memberships,
                'dir': dirname,
            })
    return units, drafts


def load_relations(units: list[dict]) -> list[dict]:
    path = os.path.join(KB, 'relations.json')
    if not os.path.exists(path):
        return []
    raw = json.load(open(path, encoding='utf-8')).get('relations', [])
    index = {}
    for u in units:
        index[os.path.normpath(u['path']).replace('\\', '/')] = u['id']
    out = []
    for r in raw:
        s = os.path.normpath(r['subject']).replace('\\', '/')
        o = os.path.normpath(os.path.join(os.path.dirname(s), r['object'])).replace('\\', '/')
        if s not in index or o not in index:
            continue
        out.append({
            's': index[s], 't': index[o],
            'p': r['predicate'],
            'label': PRED_LABEL.get(r['predicate'], r['predicate']),
            'note': (r.get('note') or '').strip(),
            'role': (r.get('role') or '').strip(),
            'time': (r.get('time') or '').strip(),
        })
    return out


def build_data() -> dict:
    """从 04-knowledge 真源构建图谱数据；供树图与力导图共用。"""
    dims = load_dimensions()
    themes = load_themes(dims)
    topics = load_topics(themes, dims)
    units, drafts = load_units()
    rels = load_relations(units)

    topic_by_id = {t['id']: t for t in topics}

    for u in units:
        u['topics'] = [m for m in u['topics'] if m['id'] in topic_by_id]
        for m in u['topics']:
            m['label'] = topic_by_id[m['id']]['label']
        if not any(m['primary'] for m in u['topics']) and u['topics']:
            u['topics'][0]['primary'] = True

    ku_by_dim = {d['id']: 0 for d in dims}
    for u in units:
        if u['dim'] in ku_by_dim:
            ku_by_dim[u['dim']] += 1
    for d in dims:
        d['ku_count'] = ku_by_dim.get(d['id'], 0)
        d['themes'] = [t['id'] for t in themes if t['dim'] == d['id']]
        d['topic_count'] = len([t for t in topics if t['dim'] == d['id']])

    primary = sum(1 for u in units for m in u['topics'] if m['primary'])
    aux = sum(1 for u in units for m in u['topics'] if not m['primary'])

    return {
        'generated': str(date.today()),
        'root': {'label': '设计史', 'sub': 'Domain → Dimension → Theme → Topic → Knowledge Unit'},
        'stats': {
            'ku': len(units), 'dim': len(dims), 'theme': len(themes), 'topic': len(topics),
            'rel': len(rels), 'primary': primary, 'aux': aux, 'draft': len(drafts),
        },
        'dims': dims, 'themes': themes, 'topics': topics, 'kus': units,
        'rels': rels, 'drafts': drafts,
        'predicates': PRED_LABEL,
    }


def main() -> None:
    data = build_data()

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, 'knowledge-graph-data.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    html = TEMPLATE.replace('/*__DATA__*/', json.dumps(data, ensure_ascii=False, separators=(',', ':')))
    out_path = os.path.join(OUT_DIR, 'knowledge-graph.html')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)

    s = data['stats']
    print(f"知识元 {s['ku']}（草稿 {s['draft']} 未准入）")
    print(f"维度 {s['dim']} / 主题 {s['theme']} / 话题 {s['topic']}")
    print(f"归属 {s['primary']} 主 + {s['aux']} 辅；正式关系 {s['rel']}")
    print('→', out_path)


TEMPLATE = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>知识图谱 · 设计史知识结构</title>
<style>
:root{
  --ink:#16202f; --ink-2:#39485c; --muted:#6b7a90; --faint:#93a1b5;
  --line:#e2e8f0; --line-2:#cfd9e6; --bg:#f4f6f9; --card:#fff;
  --navy:#17395c; --blue:#2f5d93; --blue-2:#4a7bb5;
  --green:#3f8f6b; --rel:#8b97a8; --hit:#d98324;
  --shadow:0 1px 2px rgba(16,32,56,.04), 0 8px 24px rgba(16,32,56,.06);
}
*{box-sizing:border-box}
html,body{height:100%}
body{
  margin:0;background:var(--bg);color:var(--ink);
  font:14px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
  display:flex;flex-direction:column;overflow:hidden;-webkit-font-smoothing:antialiased;
}
header{padding:18px 28px 10px;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex:0 0 auto}
.eyebrow{font-size:11.5px;letter-spacing:.14em;color:var(--faint);text-transform:uppercase;margin-bottom:5px}
h1{margin:0;font-size:24px;line-height:1.2;letter-spacing:-.01em;font-weight:650;color:var(--navy)}
h1 .sep{color:#b9c6d8;font-weight:400;margin:0 6px}
.stats{margin-top:8px;font-size:12.5px;color:var(--muted);display:flex;flex-wrap:wrap}
.stats b{color:var(--ink-2);font-weight:600}
.stats .dot{margin:0 8px;color:#c9d4e2}
.tag{font-size:11.5px;color:#2f6b52;background:#e8f4ee;border:1px solid #cbe6da;border-radius:999px;padding:4px 11px;white-space:nowrap}

.toolbar{flex:0 0 auto;display:flex;align-items:center;gap:13px;flex-wrap:wrap;padding:0 28px 11px}
.search{position:relative;flex:0 0 286px}
.search svg{position:absolute;left:11px;top:50%;transform:translateY(-50%);opacity:.45}
.search input{width:100%;height:34px;border:1px solid var(--line-2);background:#fff;border-radius:8px;padding:0 12px 0 33px;font-size:13px;color:var(--ink);outline:none;transition:border-color .15s,box-shadow .15s}
.search input:focus{border-color:var(--blue-2);box-shadow:0 0 0 3px rgba(74,123,181,.12)}
.search input::placeholder{color:#9aa8bb}
.chk{display:inline-flex;align-items:center;gap:6px;font-size:12.5px;color:var(--ink-2);cursor:pointer;user-select:none;white-space:nowrap}
.chk input{appearance:none;width:14px;height:14px;border:1.5px solid #b9c6d6;border-radius:4px;margin:0;position:relative;cursor:pointer;background:#fff;transition:.15s}
.chk input:checked{background:var(--blue);border-color:var(--blue)}
.chk input:checked::after{content:"";position:absolute;left:4px;top:1px;width:4px;height:8px;border:solid #fff;border-width:0 1.8px 1.8px 0;transform:rotate(42deg)}
.btn{height:32px;padding:0 12px;border:1px solid var(--line-2);background:#fff;border-radius:7px;font-size:12.5px;color:var(--ink-2);cursor:pointer;transition:.15s;white-space:nowrap}
.btn:hover{border-color:var(--blue-2);color:var(--blue)}
.btn.on{background:var(--blue);border-color:var(--blue);color:#fff}
.spacer{flex:1 1 auto}
.legend{display:flex;align-items:center;gap:15px;font-size:11.5px;color:var(--muted);flex-wrap:wrap}
.lg{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.lg i{display:inline-block;width:24px;height:0;border-top:1.6px solid var(--rel);position:relative}
.lg i.arrow::after{content:"";position:absolute;right:-1px;top:-3.5px;border:3.5px solid transparent;border-left-color:var(--rel);border-right:0}
.lg i.green{border-top-color:var(--green)}
.lg i.green::after{border-left-color:var(--green)}
.lg i.dash{border-top-style:dashed;border-top-color:var(--green)}
.lg i.dash::after{border-left-color:var(--green)}

main{flex:1 1 auto;display:grid;grid-template-columns:minmax(0,1fr) 390px;min-height:0;border-top:1px solid var(--line)}
.stage{position:relative;min-width:0;overflow:hidden;cursor:grab;
  background:radial-gradient(circle at 1px 1px,#d9e1ec 1px,transparent 0) 0 0/22px 22px,linear-gradient(180deg,#fbfcfe 0%,#f6f8fb 100%)}
.stage.grabbing{cursor:grabbing}
svg{display:block;width:100%;height:100%}
.hint{position:absolute;left:16px;bottom:104px;font-size:11px;color:#93a1b5;background:rgba(255,255,255,.85);padding:4px 9px;border-radius:6px;pointer-events:none}
.zoomctl{position:absolute;right:16px;bottom:108px;display:flex;flex-direction:column;gap:1px;background:#fff;border:1px solid var(--line-2);border-radius:8px;overflow:hidden;box-shadow:var(--shadow);z-index:3}
.zoomctl button{width:30px;height:27px;border:0;background:#fff;color:var(--ink-2);font-size:15px;cursor:pointer;line-height:1}
.zoomctl button:hover{background:#eef3fa;color:var(--blue)}

.unmounted{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(255,255,255,.72),#fff 38%);border-top:1px solid #e6ecf4;padding:9px 18px 10px;z-index:2}
.um-h{font-size:11px;color:var(--muted);display:flex;align-items:baseline;gap:7px;margin-bottom:7px}
.um-h b{font-size:12px;color:var(--ink-2);font-weight:600}
.um-h span{color:#a3aec0}
.um-list{display:flex;flex-wrap:wrap;gap:5px;max-height:52px;overflow:hidden}
.um-chip{font-size:11px;color:#8493a8;background:#f6f8fb;border:1px solid #e6ecf4;border-radius:5px;padding:2px 7px;white-space:nowrap}
.um-chip i{display:inline-block;width:5px;height:5px;border-radius:50%;margin-right:4px;vertical-align:1px}

aside{background:#fff;border-left:1px solid var(--line);overflow-y:auto;padding:20px 22px 40px}
aside::-webkit-scrollbar{width:9px}
aside::-webkit-scrollbar-thumb{background:#d7dfea;border-radius:9px;border:2px solid #fff}
.p-empty h2{margin:0 0 4px;font-size:16.5px;color:var(--navy);font-weight:640}
.p-empty p{margin:9px 0 0;font-size:12.5px;color:var(--muted);line-height:1.7}
.p-empty .rule{height:1px;background:var(--line);margin:16px 0}
.sum{display:grid;grid-template-columns:1fr 1fr;gap:9px;margin-top:14px}
.sum div{background:#f7f9fc;border:1px solid #e8eef6;border-radius:8px;padding:9px 11px}
.sum b{display:block;font-size:18px;color:var(--navy);font-weight:650;line-height:1.2}
.sum span{font-size:11px;color:var(--muted)}
.dimlist{margin-top:12px;display:flex;flex-direction:column;gap:2px}
.dimlist button{display:flex;align-items:center;gap:9px;width:100%;text-align:left;background:none;border:0;border-radius:6px;padding:7px 8px;cursor:pointer;font-size:12.5px;color:var(--ink-2)}
.dimlist button:hover{background:#f2f6fc;color:var(--blue)}
.dimlist .c{font-size:10.5px;color:#fff;background:var(--blue);border-radius:4px;padding:1px 5px;font-weight:600}
.dimlist .n{margin-left:auto;color:var(--faint);font-size:11px}

.p-head{display:flex;align-items:center;gap:7px;flex-wrap:wrap;margin-bottom:9px}
.badge{font-size:10.5px;padding:2px 7px;border-radius:4px;background:#eef2f8;color:#4a5d78;border:1px solid #e0e7f1}
.badge.type{background:#f3f0fb;color:#63509b;border-color:#e4dcf5}
.badge.ok{background:#eaf5ef;color:#2f6b52;border-color:#cfe8db}
h2.p-title{margin:0 0 4px;font-size:19px;line-height:1.32;color:var(--navy);font-weight:650}
.p-sub{font-size:11.5px;color:var(--faint);margin-bottom:12px;font-style:italic}
.crumb{display:flex;flex-wrap:wrap;align-items:center;gap:4px;font-size:11.5px;margin:10px 0 2px}
.crumb a{color:var(--blue-2);cursor:pointer;text-decoration:none;border-bottom:1px dotted #b9cde6}
.crumb a:hover{color:var(--blue);border-bottom-color:var(--blue)}
.crumb .s{color:#c2cddc}
h3.sec{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--faint);margin:19px 0 7px;font-weight:600}
.p-body{font-size:13px;line-height:1.75;color:var(--ink-2);margin:0}
.kv{display:grid;grid-template-columns:88px 1fr;gap:6px 10px;font-size:12.5px;line-height:1.6}
.kv dt{color:var(--faint);font-size:11.5px;padding-top:1px}
.kv dd{margin:0;color:var(--ink-2)}
.kv dd.miss{color:#a8b3c3}
.rellist{display:flex;flex-direction:column;gap:0}
.rel{display:block;width:100%;text-align:left;background:none;border:0;border-left:2px solid #e6edf6;padding:7px 0 7px 10px;cursor:pointer;font-size:12.5px;color:var(--ink-2);line-height:1.5}
.rel:hover{border-left-color:var(--blue-2);background:#f8fafd}
.rel .p{color:var(--green);font-size:11px;background:#edf7f2;border-radius:3px;padding:1px 5px;margin-right:5px;white-space:nowrap}
.rel .dir{color:#b0bccd;font-size:10.5px;margin-left:4px}
.rel .note{display:block;color:var(--faint);font-size:11px;margin-top:2px}
.members{display:flex;flex-direction:column;gap:1px}
.members button{display:flex;align-items:center;gap:8px;background:none;border:0;text-align:left;padding:5px 6px;border-radius:5px;cursor:pointer;font-size:12.5px;color:var(--ink-2)}
.members button:hover{background:#f2f6fc;color:var(--blue)}
.members .d{width:6px;height:6px;border-radius:50%;flex:0 0 6px}
.members .r{margin-left:auto;font-size:10px;color:#a9b5c6}
.src{font-size:11.5px;color:var(--muted);line-height:1.6;padding-left:10px;border-left:2px solid #eef2f8}
.limits{margin-top:8px;font-size:11.5px;color:#8a6a3a;background:#fdf8ef;border:1px solid #f3e6cd;border-radius:6px;padding:8px 10px;line-height:1.6}
.cta{margin-top:14px;display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--blue);cursor:pointer;border:1px solid #d8e4f2;background:#f7fafd;border-radius:6px;padding:6px 10px}
.cta:hover{background:#eef5fc}
footer{flex:0 0 auto;font-size:11px;color:#93a1b5;padding:6px 28px;border-top:1px solid var(--line);background:#fff;display:flex;gap:12px;align-items:center}
footer b{color:var(--ink-2);font-weight:600}
.node{cursor:pointer}
.node rect{transition:filter .12s,stroke .12s}
.node:hover rect{filter:drop-shadow(0 3px 8px rgba(23,57,92,.16))}
.node text{pointer-events:none;user-select:none}
.node.hit rect{stroke:var(--hit)!important;stroke-width:2.2!important}
.node.faded{opacity:.16}
.edge{fill:none;stroke-linecap:round}
.edge.faded{opacity:.07}
.rel-label{font-size:9.5px;fill:#7c8899;paint-order:stroke;stroke:#f7f9fc;stroke-width:3px;stroke-linejoin:round;pointer-events:none}
@media (max-width:1180px){main{grid-template-columns:1fr 328px}}
</style>
</head>
<body>

<header>
  <div>
    <div class="eyebrow">设计史 · 知识蒸馏</div>
    <h1>知识图谱<span class="sep">·</span>设计史知识结构</h1>
    <div class="stats" id="stats"></div>
  </div>
  <div class="tag">全部 source_backed</div>
</header>

<div class="toolbar">
  <div class="search">
    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4.3-4.3"/></svg>
    <input id="q" type="search" placeholder="搜索知识元、主题、话题或类型" autocomplete="off">
  </div>
  <label class="chk"><input type="checkbox" id="cb-rel" checked><span>正式关系</span></label>
  <label class="chk"><input type="checkbox" id="cb-pri" checked><span>主归属</span></label>
  <label class="chk"><input type="checkbox" id="cb-aux" checked><span>辅助归属</span></label>
  <label class="chk"><input type="checkbox" id="cb-hier" checked><span>主题层级</span></label>
  <button class="btn" id="expand">全部展开</button>
  <button class="btn" id="collapse">收起到主题</button>
  <button class="btn" id="reset">重置视图</button>
  <div class="spacer"></div>
  <div class="legend">
    <span class="lg"><i class="arrow"></i>正式关系</span>
    <span class="lg"><i class="green arrow"></i>主归属</span>
    <span class="lg"><i class="dash"></i>辅助归属</span>
  </div>
</div>

<main>
  <section class="stage" id="stage">
    <svg id="svg"></svg>
    <div class="hint">点主题展开话题 · 点话题展开知识元 · 滚轮缩放 · 拖空白平移 · 拖节点移位</div>
    <div class="zoomctl"><button id="zin" title="放大">+</button><button id="zout" title="缩小">−</button><button id="zfit" title="适应窗口">⤢</button></div>
    <div class="unmounted">
      <div class="um-h"><b>未准入图谱的知识元（12）</b><span>model_draft · 非来源核实，不计入统计与关系</span></div>
      <div class="um-list" id="umlist"></div>
    </div>
  </section>
  <aside id="panel"></aside>
</main>

<footer id="foot"></footer>

<script>
const DATA = /*__DATA__*/;
const NS = 'http://www.w3.org/2000/svg';
const $ = s => document.querySelector(s);
const svg = $('#svg'), stage = $('#stage'), panel = $('#panel');

const TYPE_COLOR = {term:'#7b68c9',work:'#c08a3e',person:'#3f7fbf',place:'#3f9d7a',procedure:'#b3655c',publication:'#7d8794',event:'#b07a2a',institution:'#6a7fb5'};
const SZ = {root:{w:140,h:42},dim:{w:178,h:46},theme:{w:180,h:60},topic:{w:162,h:52},ku:{w:132,h:32}};
const GAP = {dim:30,theme:22,topic:16,ku:6};
const PITCH = 138, ROW = 46;
const esc = s => String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

/* ---------- 建树 ---------- */
const byId = {}, parentOf = {};
DATA.dims.forEach(d => byId[d.id] = Object.assign({}, d, {type:'dim', children:[]}));
DATA.themes.forEach(t => byId[t.id] = Object.assign({}, t, {type:'theme', children:[]}));
DATA.topics.forEach(t => byId[t.id] = Object.assign({}, t, {type:'topic', children:[]}));
DATA.kus.forEach(k => byId[k.id] = Object.assign({}, k, {type:'ku', children:[], kuType:k.type, kuLabel:k.typeLabel}));
const root = {id:'root', type:'root', label:DATA.root.label, children:[]};

DATA.dims.forEach(d => root.children.push(byId[d.id]));
DATA.themes.forEach(t => (byId[t.dim] ? byId[t.dim].children : root.children).push(byId[t.id]));
DATA.topics.forEach(t => { const p = byId[t.primaryTheme]; if(p) p.children.push(byId[t.id]); });
DATA.kus.forEach(k => {
  const m = k.topics.find(x=>x.primary) || k.topics[0];
  if(m && byId[m.id]) byId[m.id].children.push(byId[k.id]);
});
const nodes = [root];
(function walk(n){ (n.children||[]).forEach(c=>{ parentOf[c.id]=n.id; nodes.push(c); walk(c); }); })(root);

/* 节点副标题：话题数 / 卡数 */
function counts(n){
  if(n.type==='theme'){
    const t = n.children.length;
    return {t, k: n.children.reduce((s,x)=>s+x.children.length,0)};
  }
  if(n.type==='topic') return {t:0, k:n.children.length};
  return null;
}

/* ---------- 展开状态 ---------- */
const st = {k:1, x:0, y:0, sel:null, q:'', rel:true, pri:true, aux:true, hier:true, openT:new Set(), openP:new Set()};
function kidsOf(n){
  if(n.type==='theme') return st.openT.has(n.id) ? n.children : [];
  if(n.type==='topic') return st.openP.has(n.id) ? n.children : [];
  return n.children || [];
}
function visibleNodes(){
  const out=[]; (function walk(n){ out.push(n); kidsOf(n).forEach(walk); })(root); return out;
}
function rows(){
  const hasP = st.openP.size > 0, hasT = st.openT.size > 0;
  if(hasP) return {root:24,dim:130,theme:242,topic:356,ku:430};
  if(hasT) return {root:48,dim:200,theme:362,topic:520};
  return {root:78,dim:296,theme:516};
}

/* ---------- 布局 ---------- */
let Y = rows();
function measure(n){
  const kids = kidsOf(n);
  if(n.type === 'ku' || !kids.length){
    n.w = SZ[n.type].w; n.h = SZ[n.type].h; n.blockW = n.w; n.cols = 1; n.rows = 1; return;
  }
  kids.forEach(measure);
  if(n.type === 'topic'){
    const c = kids.length > 6 ? 2 : 1;
    n.cols = c; n.rows = Math.ceil(kids.length / c);
    n.blockW = Math.max(SZ.topic.w, (c-1)*PITCH + SZ.ku.w);
  } else {
    const g = GAP[n.type] || 16;
    n.blockW = kids.reduce((s,k)=>s+k.blockW,0) + g*(kids.length-1);
    n.cols = 1; n.rows = 1;
  }
  n.w = SZ[n.type].w; n.h = SZ[n.type].h;
}
function place(n, left){
  n.cx = left + n.blockW/2;
  n.y = Y[n.type]; n.w = n.w || SZ[n.type].w; n.h = n.h || SZ[n.type].h;
  const kids = kidsOf(n);
  if(!kids.length) return;
  if(n.type === 'topic'){
    const cx0 = n.cx - (n.cols-1)*PITCH/2;
    kids.forEach((k,i)=>{
      const c = Math.floor(i/n.rows), r = i % n.rows;
      place(k, cx0 + c*PITCH - SZ.ku.w/2);
      k.cx = cx0 + c*PITCH; k.y = Y.ku + r*ROW;
    });
  } else {
    let cur = left, g = GAP[n.type] || 16;
    kids.forEach(k=>{ place(k,cur); cur += k.blockW + g; });
  }
}
let VIS = [], BOUNDS = {x0:0,x1:0,y0:0,y1:0};
function layout(){
  Y = rows();
  measure(root); place(root, 0);
  VIS = visibleNodes();
  let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;
  VIS.forEach(n=>{ x0=Math.min(x0,n.cx-n.w/2); x1=Math.max(x1,n.cx+n.w/2); y0=Math.min(y0,n.y); y1=Math.max(y1,n.y+n.h); });
  BOUNDS = {x0,x1,y0,y1};
  return BOUNDS;
}

/* ---------- SVG ---------- */
const gView = document.createElementNS(NS,'g');
const gHier = document.createElementNS(NS,'g');
const gRel  = document.createElementNS(NS,'g');
const gNode = document.createElementNS(NS,'g');
gView.append(gHier, gRel, gNode); svg.append(gView);
const defs = document.createElementNS(NS,'defs');
defs.innerHTML =
  '<marker id="ar-pri" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3f8f6b"/></marker>'+
  '<marker id="ar-rel" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#8b97a8"/></marker>';
svg.insertBefore(defs, gView);

const els = new Map();
let edgeEls = [];

function wrap(s, n, maxLines){
  s = String(s||'');
  if(s.length <= n || maxLines < 2) return [s.length>n ? s.slice(0,n-1)+'…' : s];
  const mid = s.length/2;
  let best = -1, bestScore = 1e9;
  for(let i=0;i<s.length-1;i++){
    if('：:，,、·；;'.includes(s[i])){
      const sc = Math.abs(i+1-mid);
      if(sc < bestScore){ bestScore = sc; best = i; }
    }
  }
  let cut = best >= 0 ? best+1 : Math.ceil(s.length/2);
  if(s.length - cut < 2) cut = Math.max(1, s.length-2);
  if(cut > n) cut = n;
  const a = s.slice(0,cut), b = s.slice(cut);
  if(b.length > n) return [a, b.slice(0,n-1)+'…'];
  return [a, b];
}
function paint(){
  gNode.innerHTML=''; els.clear();
  VIS.forEach(n=>{
    const g = document.createElementNS(NS,'g');
    g.setAttribute('class','node'); g.dataset.id = n.id;
    const r = document.createElementNS(NS,'rect');
    r.setAttribute('x', n.cx - n.w/2); r.setAttribute('y', n.y);
    r.setAttribute('width', n.w); r.setAttribute('height', n.h); r.setAttribute('rx', n.type==='ku'?6:8);
    let fill='#fff', stroke='#d8e0ea', color='#243449', fs=12, weight=500;
    if(n.type==='root'){ fill='#17395c'; stroke='#17395c'; color='#fff'; fs=14; weight=650; }
    else if(n.type==='dim'){ fill='#2f5d93'; stroke='#2f5d93'; color='#fff'; fs=13; weight=600; }
    else if(n.type==='theme'){ fill='#e8f0fa'; stroke='#a9c1dd'; color='#17395c'; fs=12; weight=600; }
    else if(n.type==='topic'){ fill='#fbfdff'; stroke='#c3d1e3'; color='#2b4763'; fs=12; weight=500; }
    else { fill='#fff'; stroke='#dde5ef'; color='#33445c'; fs=11; weight=500; }
    r.setAttribute('fill', fill); r.setAttribute('stroke', stroke);
    g.appendChild(r);

    if(n.type==='ku'){
      const dot = document.createElementNS(NS,'circle');
      dot.setAttribute('cx', n.cx - n.w/2 + 9); dot.setAttribute('cy', n.y + n.h/2); dot.setAttribute('r', 2.6);
      dot.setAttribute('fill', TYPE_COLOR[n.kuType] || '#94a3b8');
      g.appendChild(dot);
    }

    const sub = (n.type==='theme' || n.type==='topic');
    const c = sub ? counts(n) : null;
    const areaH = n.h - (sub ? 18 : 0);
    const maxChars = n.type==='ku' ? 9 : (n.type==='dim' ? 12 : (n.type==='theme' ? 13 : 12));
    const lines = n.type==='root' ? [n.label] : wrap(n.label, maxChars, 2);
    const lh = fs + 2.4;
    const total = (lines.length-1)*lh;
    lines.forEach((ln,i)=>{
      const t = document.createElementNS(NS,'text');
      t.setAttribute('x', n.type==='ku' ? n.cx + 4 : n.cx);
      t.setAttribute('y', n.y + areaH/2 - total/2 + i*lh + 1);
      t.setAttribute('text-anchor','middle'); t.setAttribute('dominant-baseline','middle');
      t.setAttribute('font-size', fs); t.setAttribute('font-weight', weight); t.setAttribute('fill', color);
      t.textContent = ln;
      g.appendChild(t);
    });
    if(sub){
      const open = n.type==='theme' ? st.openT.has(n.id) : st.openP.has(n.id);
      const t = document.createElementNS(NS,'text');
      t.setAttribute('x', n.cx); t.setAttribute('y', n.y + n.h - 10);
      t.setAttribute('text-anchor','middle'); t.setAttribute('font-size', 9.5); t.setAttribute('fill','#7a8da6');
      const txt = n.type==='theme' ? `${c.t} 话题 · ${c.k} 卡` : `${c.k} 卡`;
      t.textContent = txt + (open ? '  ▾' : '  ▸');
      g.appendChild(t);
    }

    const title = document.createElementNS(NS,'title');
    title.textContent = n.type==='ku' ? `${n.title}｜${n.kuLabel}` : (n.label + (n.code?`（${n.code}）`:''));
    g.appendChild(title);
    g.addEventListener('click', e=>{ e.stopPropagation(); clickNode(n); });
    g.addEventListener('dblclick', e=>{ e.stopPropagation(); focusNode(n.id); });
    gNode.appendChild(g);
    els.set(n.id, g);
  });
  drawEdges();
}

function clickNode(n){
  if(n.type==='theme'){
    st.openT.has(n.id) ? st.openT.delete(n.id) : st.openT.add(n.id);
    relayout(false); fitTo(n.id);
  } else if(n.type==='topic'){
    st.openP.has(n.id) ? st.openP.delete(n.id) : st.openP.add(n.id);
    relayout(false); fitTo(n.id);
  }
  select(n.id);
}

function edgePath(a,b){
  return `M${a.cx},${a.y+a.h} L${b.cx},${b.y}`;
}
function relPath(a,b){
  const ax=a.cx, ay=a.y+a.h/2, bx=b.cx, by=b.y+b.h/2;
  const dx=Math.abs(bx-ax), dy=Math.abs(by-ay);
  if(dx < 30 && dy > 8){
    const mx = ax + 44;
    return `M${ax},${ay} C${mx},${ay} ${mx},${by} ${bx},${by}`;
  }
  const k = Math.max(36, dx*0.28);
  return `M${ax},${ay} C${ax+(bx>ax?k:-k)},${ay} ${bx-(bx>ax?k:-k)},${by} ${bx},${by}`;
}
function drawElbow(n){
  const kids = kidsOf(n);
  if(!kids.length) return;
  const busY = n.y + n.h + 12;
  const cols = [];
  kids.forEach(k=>{
    let col = cols.find(c=>Math.abs(c.cx - k.cx) < 1);
    if(!col){ col = {x:k.cx, kids:[]}; cols.push(col); }
    col.kids.push(k);
  });
  cols.forEach(c=>{
    c.kids.sort((a,b)=>a.y-b.y);
    c.spine = Math.min.apply(null, c.kids.map(k=>k.cx - k.w/2)) - 9;
  });
  const sp0 = Math.min.apply(null, cols.map(c=>c.spine));
  const sp1 = Math.max.apply(null, cols.map(c=>c.spine));
  const bx0 = Math.min(sp0, n.cx), bx1 = Math.max(sp1, n.cx);
  let d = `M${n.cx},${n.y+n.h} L${n.cx},${busY} M${bx0},${busY} L${bx1},${busY}`;
  cols.forEach(c=>{
    const last = c.kids[c.kids.length-1];
    d += ` M${c.spine},${busY} L${c.spine},${last.y+last.h/2}`;
    c.kids.forEach(k=>{ d += ` M${c.spine},${k.y+k.h/2} L${k.cx-k.w/2},${k.y+k.h/2}`; });
  });
  const p = document.createElementNS(NS,'path');
  p.setAttribute('class','edge pri');
  p.setAttribute('stroke','#4f9d7a'); p.setAttribute('stroke-width','1.1');
  p.setAttribute('stroke-linejoin','round');
  p.setAttribute('d', d);
  gHier.appendChild(p); edgeEls.push({el:p, kind:'pri'});
}

function drawEdges(){
  gHier.innerHTML=''; gRel.innerHTML=''; edgeEls=[];
  const vis = new Set(VIS.map(n=>n.id));

  VIS.forEach(n=>{
    if(n.type === 'topic'){ drawElbow(n); return; }
    kidsOf(n).forEach(c=>{
      const p = document.createElementNS(NS,'path');
      p.setAttribute('class','edge hier');
      p.setAttribute('stroke','#d3dfec'); p.setAttribute('stroke-width',1.2);
      p.setAttribute('d', edgePath(n,c));
      gHier.appendChild(p); edgeEls.push({el:p, kind:'hier'});
    });
  });

  DATA.kus.forEach(k=>{
    if(!vis.has(k.id)) return;
    k.topics.filter(m=>!m.primary).forEach(m=>{
      const t = byId[m.id];
      if(!t || !vis.has(t.id)) return;
      const p = document.createElementNS(NS,'path');
      p.setAttribute('class','edge aux');
      p.setAttribute('stroke','#3f8f6b'); p.setAttribute('stroke-width',1.3);
      p.setAttribute('stroke-dasharray','5 4'); p.setAttribute('marker-end','url(#ar-pri)');
      p.setAttribute('d', relPath(t, byId[k.id]));
      gHier.appendChild(p); edgeEls.push({el:p, kind:'aux'});
    });
  });
  DATA.topics.forEach(t=>{
    (t.themes||[]).filter(m=>!m.primary).forEach(m=>{
      const th = byId[m.id], tn = byId[t.id];
      if(!th || !tn || !vis.has(tn.id) || !vis.has(th.id)) return;
      const p = document.createElementNS(NS,'path');
      p.setAttribute('class','edge aux');
      p.setAttribute('stroke','#3f8f6b'); p.setAttribute('stroke-width',1.3);
      p.setAttribute('stroke-dasharray','5 4');
      p.setAttribute('d', `M${th.cx},${th.y+th.h} C${th.cx},${th.y+th.h+26} ${tn.cx},${tn.y-26} ${tn.cx},${tn.y}`);
      gHier.appendChild(p); edgeEls.push({el:p, kind:'aux'});
    });
  });

  DATA.rels.forEach(r=>{
    if(!vis.has(r.s) || !vis.has(r.t)) return;
    const a = byId[r.s], b = byId[r.t];
    const p = document.createElementNS(NS,'path');
    p.setAttribute('class','edge rel-edge');
    p.setAttribute('stroke','#8b97a8'); p.setAttribute('stroke-width',1.2);
    p.setAttribute('marker-end','url(#ar-rel)'); p.setAttribute('opacity','.72');
    p.setAttribute('d', relPath(a,b));
    const ti = document.createElementNS(NS,'title');
    ti.textContent = `${a.label} ${r.label} ${b.label}${r.note?'\n'+r.note:''}`;
    p.appendChild(ti);
    gRel.appendChild(p); edgeEls.push({el:p, kind:'rel'});
    const lb = document.createElementNS(NS,'text');
    lb.setAttribute('class','rel-label');
    lb.setAttribute('x',(a.cx+b.cx)/2); lb.setAttribute('y',(a.y+a.h+b.y)/2 - 2);
    lb.setAttribute('text-anchor','middle'); lb.textContent = r.label;
    gRel.appendChild(lb); edgeEls.push({el:lb, kind:'rel-label'});
  });
  applyFilters();
}

/* ---------- 变换 ---------- */
function apply(){
  gView.setAttribute('transform', `translate(${st.x},${st.y}) scale(${st.k})`);
  gRel.querySelectorAll('.rel-label').forEach(t=> t.style.display = st.k > 0.82 ? '' : 'none');
}
function fit(){
  const W = stage.clientWidth, H = stage.clientHeight - 96;
  const bw = Math.max(1, BOUNDS.x1-BOUNDS.x0), bh = Math.max(1, BOUNDS.y1-BOUNDS.y0);
  const pad = 44;
  const k = Math.min((W-pad*2)/bw, (H-pad*2)/bh, 1.15);
  st.k = Math.max(k, 0.16);
  st.x = (W - bw*st.k)/2 - BOUNDS.x0*st.k;
  st.y = (H - bh*st.k)/2 - BOUNDS.y0*st.k + 8;
  apply();
}
function relayout(refit){
  layout(); paint();
  if(refit) fit();
}
function boundsOf(n){
  let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;
  (function walk(m){
    x0=Math.min(x0,m.cx-m.w/2); x1=Math.max(x1,m.cx+m.w/2);
    y0=Math.min(y0,m.y); y1=Math.max(y1,m.y+m.h);
    kidsOf(m).forEach(walk);
  })(n);
  return {x0,x1,y0,y1};
}
function fitBounds(b, maxK){
  const W = stage.clientWidth, H = stage.clientHeight - 96, pad = 56;
  const bw = Math.max(1, b.x1-b.x0), bh = Math.max(1, b.y1-b.y0);
  const k = Math.min((W-pad*2)/bw, (H-pad*2)/bh, maxK || 1.15);
  st.k = Math.max(k, 0.16);
  st.x = (W - bw*st.k)/2 - b.x0*st.k;
  st.y = (H - bh*st.k)/2 - b.y0*st.k;
  apply();
}
function fitTo(id){
  const n = byId[id]; if(!n) return;
  const b = boundsOf(n);
  let p = parentOf[id], steps = 0;
  while(p && steps < 1){
    const a = byId[p];
    if(a && a.type !== 'root'){
      b.x0 = Math.min(b.x0, a.cx-a.w/2); b.x1 = Math.max(b.x1, a.cx+a.w/2);
      b.y0 = Math.min(b.y0, a.y); b.y1 = Math.max(b.y1, a.y+a.h);
    }
    p = parentOf[p]; steps++;
  }
  fitBounds(b, 1.05);
}
function zoomAt(f, cx, cy){
  const k2 = Math.max(0.12, Math.min(2.8, st.k*f));
  const r = k2/st.k;
  st.x = cx - (cx-st.x)*r; st.y = cy - (cy-st.y)*r; st.k = k2;
  apply();
}
svg.addEventListener('wheel', e=>{
  e.preventDefault();
  const r = svg.getBoundingClientRect();
  zoomAt(e.deltaY < 0 ? 1.12 : 1/1.12, e.clientX-r.left, e.clientY-r.top);
}, {passive:false});

let drag = null;
stage.addEventListener('pointerdown', e=>{
  if(e.target.closest('.node') || e.target.closest('.unmounted')) return;
  stage.classList.add('grabbing');
  drag = {mode:'pan', sx:e.clientX, sy:e.clientY, ox:st.x, oy:st.y};
  try{ stage.setPointerCapture(e.pointerId); }catch(_){}
});
svg.addEventListener('pointerdown', e=>{
  const g = e.target.closest('.node');
  if(!g) return;
  const n = byId[g.dataset.id];
  drag = {mode:'node', n, sx:e.clientX, sy:e.clientY, ox:n.cx, oy:n.y, moved:false};
  e.stopPropagation();
});
window.addEventListener('pointermove', e=>{
  if(!drag) return;
  if(drag.mode === 'pan'){
    st.x = drag.ox + (e.clientX-drag.sx); st.y = drag.oy + (e.clientY-drag.sy); apply();
  } else {
    const dx = (e.clientX-drag.sx)/st.k, dy = (e.clientY-drag.sy)/st.k;
    if(Math.abs(dx)+Math.abs(dy) > 2) drag.moved = true;
    drag.n.cx = drag.ox + dx; drag.n.y = drag.oy + dy;
    const g = els.get(drag.n.id);
    if(g){
      const n = drag.n;
      g.querySelector('rect').setAttribute('x', n.cx-n.w/2);
      g.querySelector('rect').setAttribute('y', n.y);
      g.querySelectorAll('text').forEach(t=>{
        t.setAttribute('x', n.type==='ku' ? n.cx+4 : n.cx);
      });
      const c = g.querySelector('circle'); if(c) c.setAttribute('cy', n.y+n.h/2);
      gNode.appendChild(g);
      drawEdges();
    }
  }
});
window.addEventListener('pointerup', ()=>{ drag=null; stage.classList.remove('grabbing'); });

/* ---------- 过滤 ---------- */
function applyFilters(){
  const map = {hier:st.hier, pri:st.pri, aux:st.aux, rel:st.rel, 'rel-label':st.rel};
  edgeEls.forEach(o=>{ o.el.style.display = map[o.kind] === false ? 'none' : ''; });
}
$('#cb-rel').onchange = e=>{ st.rel = e.target.checked; applyFilters(); };
$('#cb-pri').onchange = e=>{ st.pri = e.target.checked; applyFilters(); };
$('#cb-aux').onchange = e=>{ st.aux = e.target.checked; applyFilters(); };
$('#cb-hier').onchange = e=>{ st.hier = e.target.checked; applyFilters(); };
$('#zin').onclick = ()=> zoomAt(1.2, stage.clientWidth/2, (stage.clientHeight-96)/2);
$('#zout').onclick = ()=> zoomAt(1/1.2, stage.clientWidth/2, (stage.clientHeight-96)/2);
$('#zfit').onclick = fit;
$('#expand').onclick = ()=>{ DATA.themes.forEach(t=>st.openT.add(t.id)); DATA.topics.forEach(t=>st.openP.add(t.id)); relayout(true); };
$('#collapse').onclick = ()=>{ st.openT.clear(); st.openP.clear(); relayout(true); select('root'); };
$('#reset').onclick = ()=>{
  st.openT.clear(); st.openP.clear(); st.sel=null; st.q=''; $('#q').value='';
  clearHit(); relayout(true); renderEmpty();
};

function clearHit(){
  document.querySelectorAll('.node').forEach(g=>g.classList.remove('hit','faded'));
  document.querySelectorAll('.edge').forEach(p=>p.classList.remove('faded'));
}
function openAncestors(id){
  let p = parentOf[id];
  while(p){
    const n = byId[p];
    if(n.type==='theme') st.openT.add(p);
    if(n.type==='topic') st.openP.add(p);
    p = parentOf[p];
  }
}
function matches(n, q){
  const hay = [n.label, n.title, n.name_en, n.kuLabel, n.type, n.sub_type, n.summary, n.code, n.question, n.problem].filter(Boolean).join(' ').toLowerCase();
  return hay.includes(q);
}
$('#q').addEventListener('input', e=>{
  const q = e.target.value.trim().toLowerCase();
  st.q = q; clearHit();
  if(!q){ relayout(true); return; }
  const hits = nodes.filter(n=> n.type!=='root' && matches(n,q));
  if(!hits.length){ relayout(true); return; }
  hits.forEach(n=> openAncestors(n.id));
  relayout(false);
  clearHit();
  const hitIds = new Set(hits.map(n=>n.id));
  nodes.forEach(n=>{
    const g = els.get(n.id); if(!g) return;
    if(hitIds.has(n.id)) g.classList.add('hit'); else g.classList.add('faded');
  });
  if(hits.length === 1){ const n = byId[hits[0].id]; focusNode(n.id, 0.95); }
  else { fit(); }
});

/* ---------- 面板 ---------- */
function pathOf(n){
  if(n.type==='ku'){
    const m = n.topics.find(x=>x.primary) || n.topics[0];
    const tp = m ? byId[m.id] : null;
    const th = tp ? byId[tp.primaryTheme] : null;
    const dm = n.dim ? byId[n.dim] : null;
    return {dm, th, tp};
  }
  if(n.type==='topic'){
    const th = byId[n.primaryTheme];
    return {dm: th?byId[th.dim]:null, th, tp:n};
  }
  if(n.type==='theme') return {dm: byId[n.dim], th:n, tp:null};
  return {dm:n, th:null, tp:null};
}
function crumb(p){
  const bits = [];
  if(p.dm) bits.push(`<a data-go="${p.dm.id}">${esc(p.dm.code)} ${esc(p.dm.label)}</a>`);
  if(p.th) bits.push(`<a data-go="${p.th.id}">${esc(p.th.code)} ${esc(p.th.label)}</a>`);
  if(p.tp && p.tp.type === 'topic') bits.push(`<a data-go="${p.tp.id}">${esc(p.tp.label)}</a>`);
  return bits.join('<span class="s">›</span>');
}
function relBlock(n){
  const out = DATA.rels.filter(r=>r.s===n.id || r.t===n.id);
  if(!out.length) return '<p class="p-body" style="color:#9aa8bb;font-size:12px">暂无正式关系。孤立不等于无意义——关系须有原文语句支持，未达门槛不建边。</p>';
  return '<div class="rellist">' + out.map(r=>{
    const other = r.s===n.id ? byId[r.t] : byId[r.s];
    const dir = r.s===n.id ? '→ 出' : '← 入';
    return `<button class="rel" data-go="${other.id}"><span class="p">${esc(r.label)}</span>${esc(other.label)}<span class="dir">${dir}</span>${r.note?`<span class="note">${esc(r.note)}</span>`:''}</button>`;
  }).join('') + '</div>';
}
function renderEmpty(){
  const s = DATA.stats;
  panel.innerHTML = `
    <div class="p-empty">
      <h2>选择一个节点</h2>
      <p>左侧是设计史知识库的五层结构：<b>设计史 → 维度 → 主题 → 话题 → 知识元</b>。默认停在「维度 · 主题」层，点主题展开话题，点话题展开知识元。</p>
      <div class="sum">
        <div><b>${s.ku}</b><span>知识元</span></div>
        <div><b>${s.rel}</b><span>正式关系</span></div>
        <div><b>${s.theme}</b><span>主题 / ${s.topic} 话题</span></div>
        <div><b>${s.primary}<span style="font-size:12px">+${s.aux}</span></b><span>主归属 / 辅助归属</span></div>
      </div>
      <div class="rule"></div>
      <p style="margin-top:0"><b>怎么读这张图</b><br>
      实线是层级与主归属，绿色虚线是辅助归属（同一知识元被第二个话题复用），灰色曲线是原文支持的正式关系。主题归属只用于导航，不代表结论互相支持。</p>
      <div class="rule"></div>
      <h3 class="sec" style="margin-top:0">四个维度</h3>
      <div class="dimlist">
        ${DATA.dims.map(d=>`<button data-go="${d.id}"><span class="c">${esc(d.code)}</span>${esc(d.label)}<span class="n">${d.themes.length} 主题 · ${d.ku_count} 卡</span></button>`).join('')}
      </div>
    </div>`;
}
function select(id){
  const n = byId[id]; if(!n) return;
  st.sel = id;
  if(n.type==='ku') renderKU(n); else if(n.type==='topic') renderTopic(n);
  else if(n.type==='theme') renderTheme(n); else if(n.type==='dim') renderDim(n);
  else renderEmpty();
  panel.scrollTop = 0;
}
function renderKU(n){
  const p = pathOf(n);
  const fields = (n.fields||[]).filter(f=>f[0] && f[1]).slice(0, 9);
  panel.innerHTML = `
    <div class="p-head">
      <span class="badge type">${esc(n.kuLabel)}</span>
      ${n.sub_type?`<span class="badge">${esc(n.sub_type)}</span>`:''}
      <span class="badge ok">${esc(n.evidence||'source_backed')}</span>
    </div>
    <h2 class="p-title">${esc(n.title)}</h2>
    ${n.name_en?`<div class="p-sub">${esc(n.name_en)}</div>`:''}
    <div class="crumb">${crumb(p)}</div>
    ${n.summary?`<h3 class="sec">定义</h3><p class="p-body">${esc(n.summary)}</p>`:''}
    ${fields.length?`<h3 class="sec">核心字段</h3><dl class="kv">${fields.map(f=>`<dt>${esc(f[0])}</dt><dd class="${/^未载/.test(f[1])?'miss':''}">${esc(f[1])}</dd>`).join('')}</dl>`:''}
    <h3 class="sec">关系</h3>${relBlock(n)}
    ${n.sources&&n.sources.length?`<h3 class="sec">来源</h3><div class="src">${n.sources.map(s=>`${esc(s[0])}<br><span style="color:#9aa8bb">${esc(s[1])}</span>`).join('<hr style="border:0;border-top:1px dashed #e8eef6;margin:8px 0">')}</div>`:''}
    ${n.limits?`<div class="limits"><b>边界</b>：${esc(n.limits)}</div>`:''}
    <h3 class="sec">所属话题</h3>
    <div class="members">${n.topics.map(m=>{
      const t = byId[m.id]; if(!t) return '';
      return `<button data-go="${t.id}"><span class="d" style="background:${m.primary?'#3f8f6b':'#b9c6d6'}"></span>${esc(t.label)}<span class="r">${m.primary?'主归属':'辅助'}</span></button>`;
    }).join('')}</div>`;
}
function renderTopic(n){
  const p = pathOf(n);
  const kids = n.children || [];
  panel.innerHTML = `
    <div class="p-head"><span class="badge type">话题</span><span class="badge">${esc(n.status||'proposed')}</span></div>
    <h2 class="p-title">${esc(n.label)}</h2>
    ${n.name_en?`<div class="p-sub">${esc(n.name_en)}</div>`:''}
    <div class="crumb">${crumb(p)}</div>
    ${n.question?`<h3 class="sec">研究问题</h3><p class="p-body">${esc(n.question)}</p>`:''}
    <h3 class="sec">成员知识元（${kids.length}）</h3>
    <div class="members">${kids.map(k=>`<button data-go="${k.id}"><span class="d" style="background:${TYPE_COLOR[k.kuType]||'#94a3b8'}"></span>${esc(k.label)}<span class="r">${esc(k.kuLabel)}</span></button>`).join('')}</div>
    ${(n.themes||[]).length>1?`<h3 class="sec">主题归属</h3><p class="p-body" style="font-size:12px">该话题同时挂在 ${n.themes.map(m=>esc(byId[m.id]?byId[m.id].code+' '+byId[m.id].label:m.id)).join('、')} 下；主归属为 ${esc(byId[n.primaryTheme]?.code||'')}，其余画作辅助虚线。</p>`:''}
    <div class="cta" data-expand="${n.id}">${st.openP.has(n.id)?'收起该话题的知识元':'展开该话题的 '+kids.length+' 张知识元'}</div>`;
}
function renderTheme(n){
  const p = pathOf(n);
  const kids = n.children || [];
  panel.innerHTML = `
    <div class="p-head"><span class="badge type">主题</span><span class="badge">${esc(n.code||'')}</span><span class="badge">${esc(n.status||'proposed')}</span></div>
    <h2 class="p-title">${esc(n.label)}</h2>
    ${n.name_en?`<div class="p-sub">${esc(n.name_en)}</div>`:''}
    <div class="crumb">${crumb(p)}</div>
    ${n.problem?`<h3 class="sec">问题群</h3><p class="p-body">${esc(n.problem)}</p>`:''}
    <h3 class="sec">成员话题（${kids.length}）</h3>
    <div class="members">${kids.map(k=>`<button data-go="${k.id}"><span class="d" style="background:#2f5d93"></span>${esc(k.label)}<span class="r">${(k.children||[]).length} 卡</span></button>`).join('')}</div>
    <div class="cta" data-expand="${n.id}">${st.openT.has(n.id)?'收起该主题的话题':'展开该主题的 '+kids.length+' 个话题'}</div>`;
}
function renderDim(n){
  const kids = n.children || [];
  panel.innerHTML = `
    <div class="p-head"><span class="badge type">维度</span><span class="badge">${esc(n.code||'')}</span><span class="badge">${esc(n.status||'proposed')}</span></div>
    <h2 class="p-title">${esc(n.label)}</h2>
    ${n.name_en?`<div class="p-sub">${esc(n.name_en)}</div>`:''}
    ${n.problem?`<h3 class="sec">核心问题</h3><p class="p-body">${esc(n.problem)}</p>`:''}
    ${n.axis?`<h3 class="sec">分析轴</h3><p class="p-body">${esc(n.axis)}</p>`:''}
    <h3 class="sec">主题与话题</h3>
    <div class="members">${kids.map(t=>`<button data-go="${t.id}"><span class="d" style="background:#2f5d93"></span>${esc(t.code)} ${esc(t.label)}<span class="r">${(t.children||[]).length} 话题</span></button>`).join('')}</div>
    <p class="p-body" style="font-size:12px;color:#6b7a90;margin-top:14px">本维度合计 ${n.ku_count} 张知识元卡、${kids.length} 个主题、${n.topic_count} 个话题。</p>`;
}
panel.addEventListener('click', e=>{
  const ex = e.target.closest('[data-expand]');
  if(ex){ const n = byId[ex.dataset.expand]; if(n){ clickNode(n); } return; }
  const a = e.target.closest('[data-go]');
  if(a){ const n = byId[a.dataset.go]; if(n){ openAncestors(n.id); relayout(false); select(n.id); 
    if(a.closest('.crumb')) focusNode(n.id, Math.max(st.k, 0.85)); else fitTo(n.id); } }
});

function focusNode(id, k){
  const n = byId[id]; if(!n) return;
  const W = stage.clientWidth, H = stage.clientHeight - 96;
  st.k = k || Math.min(Math.max(st.k, 0.6), 1.15);
  st.x = W/2 - n.cx*st.k; st.y = H/2 - (n.y+n.h/2)*st.k;
  apply();
}

/* ---------- 启动 ---------- */
const s = DATA.stats;
$('#stats').innerHTML =
  `<b>${s.ku}</b> 个知识元<span class="dot">·</span><b>${s.dim}</b> 个维度<span class="dot">·</span><b>${s.theme}</b> 个主题<span class="dot">·</span><b>${s.topic}</b> 个话题<span class="dot">·</span><b>${s.rel}</b> 条正式关系<span class="dot">·</span><b>${s.primary}</b> 主归属<span class="dot">·</span><b>${s.aux}</b> 辅助归属`;
$('#foot').innerHTML =
  `<span>数据生成 <b>${DATA.generated}</b></span><span>|</span><span>全部 ${s.ku} 张卡 <b>source_backed</b></span><span>|</span><span>另有 <b>${s.draft}</b> 张 model_draft 草稿卡未准入，不计入统计</span><span style="margin-left:auto">04-knowledge/structure · relations.json</span>`;
document.querySelector('.um-h b').textContent = `未准入图谱的知识元（${DATA.drafts.length}）`;
$('#umlist').innerHTML = DATA.drafts.map(d=>`<span class="um-chip"><i style="background:${TYPE_COLOR[d.type]||'#94a3b8'}"></i>${esc(d.label)}</span>`).join('');

relayout(true); renderEmpty();
window.addEventListener('resize', ()=>{ relayout(false); fit(); });
window.addEventListener('keydown', e=>{ if(e.key === 'Escape'){ st.sel=null; renderEmpty(); clearHit(); $('#q').value=''; st.q=''; relayout(true); } });
</script>
</body>
</html>
'''


if __name__ == '__main__':
    main()
