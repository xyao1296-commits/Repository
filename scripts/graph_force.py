#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成力导向知识图谱（05-outputs/knowledge-graph-force.html）。

与 graph_view.py 共用 build_data()，所以两层视图的统计口径、关系与
未准入卡完全一致；区别只在布局算法：这里用力导向而不是树形展开。
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import graph_view  # noqa: E402

OUT_DIR = graph_view.OUT_DIR


def main() -> None:
    data = graph_view.build_data()
    os.makedirs(OUT_DIR, exist_ok=True)

    with open(os.path.join(OUT_DIR, 'knowledge-graph-data.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    html = FORCE_TEMPLATE.replace(
        '/*__DATA__*/', json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    )
    out_path = os.path.join(OUT_DIR, 'knowledge-graph-force.html')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)

    s = data['stats']
    print(f"力导图：{s['ku']} 知识元 / {s['rel']} 关系 / {s['draft']} 草稿未准入")
    print('→', out_path)


FORCE_TEMPLATE = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>知识图谱 · 力导向视图</title>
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
.seg{display:inline-flex;border:1px solid var(--line-2);border-radius:7px;overflow:hidden;background:#fff}
.seg .btn{border:0;border-right:1px solid var(--line-2);border-radius:0;height:32px}
.seg .btn:last-child{border-right:0}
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
.node circle.core{stroke:#fff;stroke-width:1.4;transition:stroke .12s,stroke-width .12s}
.node:hover circle.core{stroke:#17395c;stroke-width:2}
.node circle.halo{fill:none;stroke:#d98324;stroke-width:0;opacity:0}
.node.hit circle.halo{stroke-width:2.2;opacity:1}
.node.sel circle.halo{stroke:#2f5d93;stroke-width:2.4;opacity:1}
.node.pinned circle.core{stroke-dasharray:2 2}
.node text{pointer-events:none;user-select:none;font-size:10.5px;fill:#4a5d78;paint-order:stroke;stroke:#f7f9fc;stroke-width:3px;stroke-linejoin:round}
.node.level-0 text,.node.level-1 text{font-size:12px;font-weight:600;fill:#17395c}
.node.level-2 text{font-size:11px;font-weight:600;fill:#2f5d93}
.node.level-3 text{font-size:10.5px;fill:#3f5d80}
.label-ku{display:none}
.show-ku-label .label-ku,.node.hit .label-ku,.node.sel .label-ku{display:block}
.node.faded{opacity:.14}
.edge{fill:none;stroke-linecap:round;pointer-events:none}
.edge.hier{stroke:#d3dfec;stroke-width:1.2}
.edge.pri{stroke:#4f9d7a;stroke-width:1.4}
.edge.aux{stroke:#4f9d7a;stroke-width:1.3;stroke-dasharray:5 4}
.edge.rel{stroke:#8b97a8;stroke-width:1.2;opacity:.72}
.edge.faded{opacity:.07}
.rel-label{font-size:9.5px;fill:#7c8899;paint-order:stroke;stroke:#f7f9fc;stroke-width:3px;stroke-linejoin:round;pointer-events:none;display:none}
@media (max-width:1180px){main{grid-template-columns:1fr 328px}}
</style>
</head>
<body>

<header>
  <div>
    <div class="eyebrow">设计史 · 知识蒸馏 · 力导向</div>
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
  <label class="chk"><input type="checkbox" id="cb-hier" checked><span>层级连接</span></label>
  <div class="seg">
    <button class="btn on" data-scope="all">全部</button>
    <button class="btn" data-scope="skeleton">骨架</button>
    <button class="btn" data-scope="core">核心</button>
  </div>
  <button class="btn" id="shuffle">重新排布</button>
  <button class="btn" id="fit">适应窗口</button>
  <div class="spacer"></div>
  <div class="legend">
    <span class="lg"><i class="arrow"></i>正式关系</span>
    <span class="lg"><i class="green arrow"></i>主归属</span>
    <span class="lg"><i class="dash"></i>辅助归属</span>
    <span class="lg"><i></i>层级</span>
  </div>
</div>

<main>
  <section class="stage" id="stage">
    <svg id="svg"></svg>
    <div class="hint">拖节点可固定 · 双击节点解除固定 · 滚轮缩放 · 拖空白平移</div>
    <div class="zoomctl"><button id="zin" title="放大">+</button><button id="zout" title="缩小">−</button><button id="zfit" title="适应窗口">⤢</button></div>
    <div class="unmounted">
      <div class="um-h"><b>未准入图谱的知识元</b><span>model_draft · 非来源核实，不计入统计与关系</span></div>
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

const TYPE_COLOR = {term:'#7b68c9',work:'#c08a3e',person:'#3f7fbf',place:'#3f9d7a',procedure:'#b3655c',publication:'#7d8794',event:'#b07a2a',institution:'#6a7fb5',family:'#8b7bb8',archive:'#718096'};
const LEVEL_COLOR = {0:'#17395c',1:'#2f5d93',2:'#7fa8d4',3:'#b6cbe3'};
const esc = s => String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const el = tag => document.createElementNS(NS, tag);

/* ---------- 固定种子，保证每次打开位置一致 ---------- */
let seed = 20261203;
function rnd(){ seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }

/* ---------- 建节点 ---------- */
const nodes = [], links = [], byId = {}, parentOf = {};
function addNode(o){
  const n = Object.assign({vx:0, vy:0, fixed:false, x:0, y:0}, o);
  nodes.push(n); byId[n.id] = n; return n;
}
function addLink(s, t, kind, extra){
  if(!byId[s] || !byId[t]) return;
  const l = Object.assign({s, t, kind}, extra||{});
  links.push(l); return l;
}

const centers = {};
DATA.dims.forEach((d,i)=>{
  const a = -Math.PI/2 + i*2*Math.PI/DATA.dims.length;
  centers[d.id] = {x:Math.cos(a)*285, y:Math.sin(a)*235};
});
DATA.themes.forEach((t,i)=>{
  const base = centers[t.dim] || {x:0,y:0};
  const peers = DATA.themes.filter(x=>x.dim===t.dim);
  const j = peers.findIndex(x=>x.id===t.id);
  const a = -Math.PI/2 + j*2*Math.PI/Math.max(1,peers.length);
  centers[t.id] = {x:base.x + Math.cos(a)*88, y:base.y + Math.sin(a)*70};
});
DATA.topics.forEach((t,i)=>{
  const base = centers[t.primaryTheme] || centers[t.dim] || {x:0,y:0};
  centers[t.id] = {x:base.x + ((i%3)-1)*30, y:base.y + ((i%4)-1.5)*24};
});
DATA.kus.forEach((k,i)=>{
  const m = k.topics.find(x=>x.primary) || k.topics[0];
  const base = centers[m ? m.id : ('dim:'+String(k.dim).replace(/^dim:/,''))] || {x:0,y:0};
  centers[k.id] = {x:base.x + (rnd()-.5)*96, y:base.y + (rnd()-.5)*78};
});

addNode({id:'root', type:'domain', level:0, label:DATA.root.label, r:25, color:LEVEL_COLOR[0], cluster:null, anchor:{x:0,y:0}});
DATA.dims.forEach(d=>{
  const c = centers[d.id];
  addNode({id:d.id, type:'dim', level:1, label:d.label, code:d.code, problem:d.problem, axis:d.axis, status:d.status, ku_count:d.ku_count, theme_count:d.themes.length, r:19, color:LEVEL_COLOR[1], cluster:d.id, anchor:c});
  parentOf[d.id] = 'root';
  addLink('root', d.id, 'hier');
});
DATA.themes.forEach(t=>{
  const c = centers[t.id];
  addNode({id:t.id, type:'theme', level:2, label:t.label, code:t.code, name_en:t.name_en, problem:t.problem, status:t.status, r:15, color:LEVEL_COLOR[2], cluster:t.dim, anchor:c});
  parentOf[t.id] = t.dim;
  addLink(t.dim, t.id, 'hier');
});
DATA.topics.forEach(t=>{
  const c = centers[t.id], th = byId[t.primaryTheme];
  addNode({id:t.id, type:'topic', level:3, label:t.label, name_en:t.name_en, question:t.question, status:t.status, themes:t.themes, primaryTheme:t.primaryTheme, r:11, color:LEVEL_COLOR[3], cluster:th?th.cluster:t.dim, anchor:c});
  parentOf[t.id] = th ? th.id : t.dim;
  if(th) addLink(th.id, t.id, 'hier');
});
DATA.kus.forEach(k=>{
  const c = centers[k.id], m = k.topics.find(x=>x.primary) || k.topics[0];
  const tp = m ? byId[m.id] : null;
  const n = addNode({
    id:k.id, type:'ku', level:4, label:k.label, title:k.title, name_en:k.name_en,
    kuType:k.type, kuLabel:k.typeLabel, sub_type:k.sub_type, evidence:k.evidence,
    summary:k.summary, fields:k.fields, limits:k.limits, sources:k.sources, topics:k.topics,
    r:7.5, color:TYPE_COLOR[k.type] || '#94a3b8', cluster:tp?tp.cluster:k.dim, anchor:c
  });
  parentOf[n.id] = tp ? tp.id : null;
});

DATA.kus.forEach(k=>{
  k.topics.forEach(m=>{
    if(!byId[m.id]) return;
    addLink(m.id, k.id, m.primary ? 'pri' : 'aux', {role:m.role});
  });
});
DATA.topics.forEach(t=>{
  (t.themes||[]).filter(m=>!m.primary).forEach(m=>{ if(byId[m.id]) addLink(m.id, t.id, 'aux'); });
});
DATA.rels.forEach(r=>{
  addLink(r.s, r.t, 'rel', {label:r.label, predicate:r.p, note:r.note, role:r.role});
});
nodes.forEach(n=>{
  n.x = n.anchor.x + (rnd()-.5)*24;
  n.y = n.anchor.y + (rnd()-.5)*24;
});

/* ---------- 状态与过滤 ---------- */
const st = {scope:'all', rel:true, pri:true, aux:true, hier:true, k:1, x:0, y:0, sel:null, q:'', alpha:1};
let activeNodes = [], activeLinks = [], drag = null;

function nodeVisible(n){
  if(st.scope === 'core') return n.level <= 2;
  if(st.scope === 'skeleton') return n.level <= 3;
  return true;
}
function linkVisible(l){
  const a = byId[l.s], b = byId[l.t];
  if(!a || !b || !nodeVisible(a) || !nodeVisible(b)) return false;
  if(l.kind === 'hier') return st.hier;
  if(l.kind === 'pri') return st.pri;
  if(l.kind === 'aux') return st.aux;
  if(l.kind === 'rel') return st.rel;
  return true;
}
function refreshActive(){
  activeNodes = nodes.filter(nodeVisible);
  activeLinks = links.filter(linkVisible);
}
function reheat(v){ st.alpha = Math.max(st.alpha, v || .75); }

/* ---------- SVG 元素 ---------- */
const gView = el('g'), gLink = el('g'), gLabel = el('g'), gNode = el('g');
gView.append(gLink, gLabel, gNode); svg.append(gView);
const defs = el('defs');
defs.innerHTML =
  '<marker id="ar-pri" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#3f8f6b"/></marker>'+
  '<marker id="ar-rel" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#8b97a8"/></marker>';
svg.insertBefore(defs, gView);

nodes.forEach(n=>{
  const g = el('g');
  g.setAttribute('class', 'node level-' + n.level);
  g.dataset.id = n.id;
  const halo = el('circle'); halo.setAttribute('class','halo'); halo.setAttribute('r', n.r + 4);
  const c = el('circle'); c.setAttribute('class','core'); c.setAttribute('r', n.r); c.setAttribute('fill', n.color);
  const t = el('text');
  t.setAttribute('text-anchor','middle');
  t.setAttribute('y', n.r + (n.level===0?18:14));
  t.textContent = n.label;
  if(n.level === 4) t.setAttribute('class','label-ku');
  const tip = el('title');
  tip.textContent = n.level===4 ? (n.title + '｜' + n.kuLabel) : (n.label + (n.code ? '（'+n.code+'）' : ''));
  g.append(halo, c, t, tip);
  g.addEventListener('click', e=>{ e.stopPropagation(); if(!drag || !drag.moved) select(n.id); });
  g.addEventListener('dblclick', e=>{ e.stopPropagation(); n.fixed = false; g.classList.remove('pinned'); reheat(); });
  gNode.appendChild(g);
  n.el = g; n.circle = c; n.text = t;
});

links.forEach(l=>{
  const p = el('path');
  p.setAttribute('class','edge ' + l.kind);
  if(l.kind === 'rel') p.setAttribute('marker-end','url(#ar-rel)');
  else if(l.kind === 'pri' || l.kind === 'aux') p.setAttribute('marker-end','url(#ar-pri)');
  const tip = el('title');
  tip.textContent = l.kind === 'rel'
    ? (byId[l.s].label + ' ' + l.label + ' ' + byId[l.t].label + (l.note ? '｜'+l.note : ''))
    : (l.kind === 'pri' ? '主归属' : l.kind === 'aux' ? '辅助归属' : '层级连接');
  p.appendChild(tip);
  gLink.appendChild(p);
  l.el = p;
  if(l.kind === 'rel'){
    const lb = el('text'); lb.setAttribute('class','rel-label'); lb.textContent = l.label;
    gLabel.appendChild(lb); l.labelEl = lb;
  }
});

/* ---------- 力学模拟 ---------- */
function step(){
  const a = st.alpha;
  if(a <= 0.008) return;
  const vis = activeNodes;
  for(let i=0;i<vis.length;i++){
    const A = vis[i];
    for(let j=i+1;j<vis.length;j++){
      const B = vis[j];
      let dx = B.x - A.x, dy = B.y - A.y;
      let d2 = dx*dx + dy*dy;
      if(d2 < 0.01){ dx = (rnd()-.5)*2; dy = (rnd()-.5)*2; d2 = dx*dx + dy*dy + .01; }
      const d = Math.sqrt(d2), ux = dx/d, uy = dy/d;
      const min = A.r + B.r + 9;
      const f = (1500/(d2+90) + (d < min ? (min-d)*.055 : 0)) * a;
      A.vx -= ux*f; A.vy -= uy*f; B.vx += ux*f; B.vy += uy*f;
    }
  }
  activeLinks.forEach(l=>{
    const A = byId[l.s], B = byId[l.t];
    let len = 90, k = .018;
    if(l.kind === 'hier'){ len = A.level===0 ? 150 : 105; k = .022; }
    else if(l.kind === 'pri'){ len = 58; k = .028; }
    else if(l.kind === 'aux'){ len = 88; k = .014; }
    else if(l.kind === 'rel'){ len = 76; k = .016; }
    const dx = B.x-A.x, dy = B.y-A.y, d = Math.hypot(dx,dy) || 1;
    const f = (d - len) * k * a, ux = dx/d, uy = dy/d;
    A.vx += ux*f; A.vy += uy*f; B.vx -= ux*f; B.vy -= uy*f;
  });
  vis.forEach(n=>{
    if(n.fixed){ n.vx = n.vy = 0; return; }
    if(n.anchor && n.level > 0){
      n.vx += (n.anchor.x - n.x) * .0028 * a;
      n.vy += (n.anchor.y - n.y) * .0028 * a;
    }
    n.vx -= n.x * .0011 * a;
    n.vy -= n.y * .0011 * a;
    n.vx *= .84; n.vy *= .84;
    const sp = Math.hypot(n.vx, n.vy);
    if(sp > 16){ n.vx = n.vx/sp*16; n.vy = n.vy/sp*16; }
    n.x += n.vx; n.y += n.vy;
  });
  st.alpha *= .986;
}

function endpoints(l){
  const A = byId[l.s], B = byId[l.t];
  let dx = B.x-A.x, dy = B.y-A.y, d = Math.hypot(dx,dy) || 1;
  const ux = dx/d, uy = dy/d;
  return {x1:A.x+ux*A.r, y1:A.y+uy*A.r, x2:B.x-ux*B.r, y2:B.y-uy*B.r, ux, uy, d};
}
function edgePath(l){
  const e = endpoints(l);
  if(l.kind !== 'rel') return `M${e.x1},${e.y1} L${e.x2},${e.y2}`;
  const mx = (e.x1+e.x2)/2 - e.uy*14, my = (e.y1+e.y2)/2 + e.ux*14;
  l.mx = mx; l.my = my;
  return `M${e.x1},${e.y1} Q${mx},${my} ${e.x2},${e.y2}`;
}
function render(){
  activeLinks.forEach(l=>{ l.el.setAttribute('d', edgePath(l)); });
  activeNodes.forEach(n=>{ n.el.setAttribute('transform', `translate(${n.x},${n.y})`); });
  links.forEach(l=>{
    if(!l.labelEl) return;
    l.labelEl.setAttribute('x', l.mx || (byId[l.s].x+byId[l.t].x)/2);
    l.labelEl.setAttribute('y', (l.my || (byId[l.s].y+byId[l.t].y)/2) - 3);
  });
}
function loop(){ step(); render(); requestAnimationFrame(loop); }

/* ---------- 变换 ---------- */
function apply(){
  gView.setAttribute('transform', `translate(${st.x},${st.y}) scale(${st.k})`);
  svg.classList.toggle('show-ku-label', st.k > 1.05);
}
function fit(){
  if(!activeNodes.length) return;
  let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;
  activeNodes.forEach(n=>{ x0=Math.min(x0,n.x-n.r-30); x1=Math.max(x1,n.x+n.r+30); y0=Math.min(y0,n.y-n.r-30); y1=Math.max(y1,n.y+n.r+30); });
  const W = stage.clientWidth, H = stage.clientHeight - 96, pad = 36;
  const k = Math.min((W-pad*2)/(x1-x0), (H-pad*2)/(y1-y0), 1.15);
  st.k = Math.max(.16, k);
  st.x = (W - (x1-x0)*st.k)/2 - x0*st.k;
  st.y = (H - (y1-y0)*st.k)/2 - y0*st.k;
  apply();
}
function zoomAt(f, cx, cy){
  const k2 = Math.max(.12, Math.min(2.8, st.k*f)), r = k2/st.k;
  st.x = cx - (cx-st.x)*r; st.y = cy - (cy-st.y)*r; st.k = k2; apply();
}
function focusNode(id, k){
  const n = byId[id]; if(!n) return;
  const W = stage.clientWidth, H = stage.clientHeight - 96;
  st.k = k || Math.max(st.k, .85);
  st.x = W/2 - n.x*st.k; st.y = H/2 - n.y*st.k; apply();
}
svg.addEventListener('wheel', e=>{
  e.preventDefault();
  const r = svg.getBoundingClientRect();
  zoomAt(e.deltaY < 0 ? 1.12 : 1/1.12, e.clientX-r.left, e.clientY-r.top);
}, {passive:false});

/* ---------- 交互 ---------- */
stage.addEventListener('pointerdown', e=>{
  if(e.target.closest('.node')) return;
  stage.classList.add('grabbing');
  drag = {mode:'pan', sx:e.clientX, sy:e.clientY, ox:st.x, oy:st.y, moved:false};
  try{ stage.setPointerCapture(e.pointerId); }catch(_){}
});
svg.addEventListener('pointerdown', e=>{
  const g = e.target.closest('.node'); if(!g) return;
  const n = byId[g.dataset.id];
  const r = svg.getBoundingClientRect();
  drag = {mode:'node', n, sx:e.clientX, sy:e.clientY, gx:(e.clientX-r.left-st.x)/st.k, gy:(e.clientY-r.top-st.y)/st.k, ox:n.x, oy:n.y, moved:false};
  e.stopPropagation();
});
window.addEventListener('pointermove', e=>{
  if(!drag) return;
  if(Math.abs(e.clientX-drag.sx)+Math.abs(e.clientY-drag.sy) > 3) drag.moved = true;
  if(drag.mode === 'pan'){
    st.x = drag.ox + (e.clientX-drag.sx); st.y = drag.oy + (e.clientY-drag.sy); apply();
  } else {
    const r = svg.getBoundingClientRect();
    drag.n.x = (e.clientX-r.left-st.x)/st.k;
    drag.n.y = (e.clientY-r.top-st.y)/st.k;
    drag.n.fixed = true; drag.n.vx = drag.n.vy = 0;
    drag.n.el.classList.add('pinned');
    reheat(.55);
  }
});
window.addEventListener('pointerup', ()=>{ drag = null; stage.classList.remove('grabbing'); });

function applyFilters(){
  refreshActive();
  nodes.forEach(n=>{ n.el.style.display = nodeVisible(n) ? '' : 'none'; });
  links.forEach(l=>{ l.el.style.display = linkVisible(l) ? '' : 'none'; });
  document.querySelectorAll('.node').forEach(g=>g.classList.remove('hit','faded'));
  refreshSelection();
  reheat(.6);
}
$('#cb-rel').onchange = e=>{ st.rel = e.target.checked; applyFilters(); };
$('#cb-pri').onchange = e=>{ st.pri = e.target.checked; applyFilters(); };
$('#cb-aux').onchange = e=>{ st.aux = e.target.checked; applyFilters(); };
$('#cb-hier').onchange = e=>{ st.hier = e.target.checked; applyFilters(); };
document.querySelectorAll('[data-scope]').forEach(b=>{
  b.onclick = ()=>{
    document.querySelectorAll('[data-scope]').forEach(x=>x.classList.remove('on'));
    b.classList.add('on'); st.scope = b.dataset.scope;
    if(st.sel && !nodeVisible(byId[st.sel])) st.sel = null;
    applyFilters(); fit();
    if(st.sel) renderPanel(); else renderEmpty();
  };
});
$('#shuffle').onclick = ()=>{
  nodes.forEach(n=>{
    if(n.fixed) return;
    n.x = n.anchor.x + (rnd()-.5)*180;
    n.y = n.anchor.y + (rnd()-.5)*150;
    n.vx = n.vy = 0;
  });
  reheat(1);
};
$('#fit').onclick = fit;
$('#zfit').onclick = fit;
$('#zin').onclick = ()=> zoomAt(1.2, stage.clientWidth/2, (stage.clientHeight-96)/2);
$('#zout').onclick = ()=> zoomAt(1/1.2, stage.clientWidth/2, (stage.clientHeight-96)/2);

function matches(n, q){
  const hay = [n.label, n.title, n.name_en, n.kuLabel, n.type, n.sub_type, n.summary, n.code, n.question, n.problem].filter(Boolean).join(' ').toLowerCase();
  return hay.includes(q);
}
$('#q').addEventListener('input', e=>{
  const q = e.target.value.trim().toLowerCase();
  st.q = q;
  document.querySelectorAll('.node').forEach(g=>g.classList.remove('hit','faded'));
  if(!q){ applyFilters(); return; }
  if(st.scope !== 'all'){ st.scope = 'all'; document.querySelectorAll('[data-scope]').forEach(x=>x.classList.toggle('on', x.dataset.scope==='all')); applyFilters(); }
  const hits = activeNodes.filter(n=>matches(n,q));
  const ids = new Set(hits.map(n=>n.id));
  activeNodes.forEach(n=>{ n.el.classList.toggle('hit', ids.has(n.id)); n.el.classList.toggle('faded', !ids.has(n.id)); });
  if(hits.length === 1) focusNode(hits[0].id, Math.max(st.k, .9)); else fit();
});

/* ---------- 右栏 ---------- */
function pathOf(n){
  if(n.type === 'ku'){
    const m = n.topics.find(x=>x.primary) || n.topics[0];
    const tp = m ? byId[m.id] : null;
    const th = tp ? byId[tp.primaryTheme] : null;
    const dm = n.cluster ? byId[n.cluster] : null;
    return {dm, th, tp};
  }
  if(n.type === 'topic'){
    const th = byId[n.primaryTheme];
    return {dm: th ? byId[th.cluster] : null, th, tp:n};
  }
  if(n.type === 'theme') return {dm: byId[n.cluster], th:n, tp:null};
  if(n.type === 'dim') return {dm:n, th:null, tp:null};
  return {dm:null, th:null, tp:null};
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
    const label = DATA.predicates[r.p] || r.label;
    return `<button class="rel" data-go="${other.id}"><span class="p">${esc(label)}</span>${esc(other.label)}<span class="dir">${dir}</span>${r.note?`<span class="note">${esc(r.note)}</span>`:''}</button>`;
  }).join('') + '</div>';
}
function focusCta(id){ return `<div class="cta" data-focus="${id}">在图中聚焦</div>`; }
function renderEmpty(){
  const s = DATA.stats;
  panel.innerHTML = `
    <div class="p-empty">
      <h2>选择一个节点</h2>
      <p>这是同一套设计史知识库的<b>力导向视图</b>。节点按维度聚类，连线代表层级、归属和原文支持的正式关系；位置不承载结论，只帮助看清疏密。</p>
      <div class="sum">
        <div><b>${s.ku}</b><span>知识元</span></div>
        <div><b>${s.rel}</b><span>正式关系</span></div>
        <div><b>${s.theme}</b><span>主题 / ${s.topic} 话题</span></div>
        <div><b>${s.primary}<span style="font-size:12px">+${s.aux}</span></b><span>主归属 / 辅助归属</span></div>
      </div>
      <div class="rule"></div>
      <p style="margin-top:0"><b>怎么读这张图</b><br>
      深蓝大点是维度，浅蓝点是主题与话题，彩色小点是知识元（颜色按类型）。绿实线是主归属，绿虚线是辅助归属，灰线是层级或正式关系。放大后显示知识元标签，点任意节点看详情。</p>
      <div class="rule"></div>
      <h3 class="sec" style="margin-top:0">四个维度</h3>
      <div class="dimlist">
        ${DATA.dims.map(d=>`<button data-go="${d.id}"><span class="c">${esc(d.code)}</span>${esc(d.label)}<span class="n">${d.themes.length} 主题 · ${d.ku_count} 卡</span></button>`).join('')}
      </div>
    </div>`;
}
function renderKU(n){
  const p = pathOf(n), fields = (n.fields||[]).filter(f=>f[0] && f[1]).slice(0, 9);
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
    }).join('')}</div>
    ${focusCta(n.id)}`;
}
function renderTopic(n){
  const p = pathOf(n), kids = n.children || DATA.kus.filter(k=>(k.topics.find(x=>x.primary)||k.topics[0]||{}).id===n.id);
  panel.innerHTML = `
    <div class="p-head"><span class="badge type">话题</span><span class="badge">${esc(n.status||'proposed')}</span></div>
    <h2 class="p-title">${esc(n.label)}</h2>
    ${n.name_en?`<div class="p-sub">${esc(n.name_en)}</div>`:''}
    <div class="crumb">${crumb(p)}</div>
    ${n.question?`<h3 class="sec">研究问题</h3><p class="p-body">${esc(n.question)}</p>`:''}
    <h3 class="sec">成员知识元（${kids.length}）</h3>
    <div class="members">${kids.map(k=>`<button data-go="${k.id}"><span class="d" style="background:${TYPE_COLOR[k.kuType]||'#94a3b8'}"></span>${esc(k.label)}<span class="r">${esc(k.kuLabel)}</span></button>`).join('')}</div>
    ${(n.themes||[]).length>1?`<h3 class="sec">主题归属</h3><p class="p-body" style="font-size:12px">该话题同时挂在 ${n.themes.map(m=>esc(byId[m.id]?byId[m.id].code+' '+byId[m.id].label:m.id)).join('、')} 下；主归属为 ${esc(byId[n.primaryTheme]?.code||'')}，其余画作辅助虚线。</p>`:''}
    ${focusCta(n.id)}`;
}
function renderTheme(n){
  const kids = DATA.topics.filter(t=>t.primaryTheme===n.id);
  panel.innerHTML = `
    <div class="p-head"><span class="badge type">主题</span><span class="badge">${esc(n.code||'')}</span><span class="badge">${esc(n.status||'proposed')}</span></div>
    <h2 class="p-title">${esc(n.label)}</h2>
    ${n.name_en?`<div class="p-sub">${esc(n.name_en)}</div>`:''}
    <div class="crumb">${crumb(pathOf(n))}</div>
    ${n.problem?`<h3 class="sec">问题群</h3><p class="p-body">${esc(n.problem)}</p>`:''}
    <h3 class="sec">成员话题（${kids.length}）</h3>
    <div class="members">${kids.map(k=>`<button data-go="${k.id}"><span class="d" style="background:#2f5d93"></span>${esc(k.label)}<span class="r">${DATA.kus.filter(u=>(u.topics.find(x=>x.primary)||u.topics[0]||{}).id===k.id).length} 卡</span></button>`).join('')}</div>
    ${focusCta(n.id)}`;
}
function renderDim(n){
  const kids = DATA.themes.filter(t=>t.dim===n.id);
  panel.innerHTML = `
    <div class="p-head"><span class="badge type">维度</span><span class="badge">${esc(n.code||'')}</span><span class="badge">${esc(n.status||'proposed')}</span></div>
    <h2 class="p-title">${esc(n.label)}</h2>
    ${n.name_en?`<div class="p-sub">${esc(n.name_en)}</div>`:''}
    ${n.problem?`<h3 class="sec">核心问题</h3><p class="p-body">${esc(n.problem)}</p>`:''}
    ${n.axis?`<h3 class="sec">分析轴</h3><p class="p-body">${esc(n.axis)}</p>`:''}
    <h3 class="sec">主题与话题</h3>
    <div class="members">${kids.map(t=>`<button data-go="${t.id}"><span class="d" style="background:#2f5d93"></span>${esc(t.code)} ${esc(t.label)}<span class="r">${DATA.topics.filter(x=>x.primaryTheme===t.id).length} 话题</span></button>`).join('')}</div>
    <p class="p-body" style="font-size:12px;color:#6b7a90;margin-top:14px">本维度合计 ${n.ku_count} 张知识元卡、${kids.length} 个主题、${n.topic_count} 个话题。</p>
    ${focusCta(n.id)}`;
}
function renderRoot(){
  panel.innerHTML = `
    <div class="p-head"><span class="badge type">领域</span></div>
    <h2 class="p-title">${esc(DATA.root.label)}</h2>
    <div class="p-sub">${esc(DATA.root.sub)}</div>
    <p class="p-body">力导向布局里，根节点居中，四个维度向外拉开；同类知识元因共同归属聚在一起，但空间距离只表示关系密度，不表示学术远近。</p>
    ${focusCta('root')}`;
}
function renderPanel(){
  const n = byId[st.sel]; if(!n) return renderEmpty();
  if(n.type === 'ku') renderKU(n);
  else if(n.type === 'topic') renderTopic(n);
  else if(n.type === 'theme') renderTheme(n);
  else if(n.type === 'dim') renderDim(n);
  else renderRoot();
}
function refreshSelection(){
  nodes.forEach(n=>n.el.classList.remove('sel'));
  links.forEach(l=>{ if(l.labelEl) l.labelEl.style.display = 'none'; });
  if(st.sel && byId[st.sel]){
    byId[st.sel].el.classList.add('sel');
    links.forEach(l=>{
      if(l.labelEl && linkVisible(l) && (l.s===st.sel || l.t===st.sel)) l.labelEl.style.display = '';
    });
  }
}
function select(id){
  if(!byId[id]) return;
  st.sel = id; renderPanel(); refreshSelection(); panel.scrollTop = 0;
}
panel.addEventListener('click', e=>{
  const f = e.target.closest('[data-focus]');
  if(f){ focusNode(f.dataset.focus, Math.max(st.k, .9)); return; }
  const a = e.target.closest('[data-go]');
  if(a){
    const n = byId[a.dataset.go]; if(!n) return;
    if(!nodeVisible(n)){ st.scope = 'all'; document.querySelectorAll('[data-scope]').forEach(x=>x.classList.toggle('on', x.dataset.scope==='all')); applyFilters(); }
    focusNode(n.id, Math.max(st.k, .9)); select(n.id);
  }
});
window.addEventListener('keydown', e=>{
  if(e.key === 'Escape'){
    st.sel = null; st.q = ''; $('#q').value = '';
    document.querySelectorAll('.node').forEach(g=>g.classList.remove('hit','faded'));
    applyFilters(); renderEmpty();
  }
});

/* ---------- 启动 ---------- */
const s = DATA.stats;
$('#stats').innerHTML =
  `<b>${s.ku}</b> 个知识元<span class="dot">·</span><b>${s.dim}</b> 个维度<span class="dot">·</span><b>${s.theme}</b> 个主题<span class="dot">·</span><b>${s.topic}</b> 个话题<span class="dot">·</span><b>${s.rel}</b> 条正式关系<span class="dot">·</span><b>${s.primary}</b> 主归属<span class="dot">·</span><b>${s.aux}</b> 辅助归属`;
$('#foot').innerHTML =
  `<span>数据生成 <b>${DATA.generated}</b></span><span>|</span><span>全部 ${s.ku} 张卡 <b>source_backed</b></span><span>|</span><span>另有 <b>${s.draft}</b> 张 model_draft 草稿卡未准入，不计入统计与关系</span><span style="margin-left:auto">力导向 · 04-knowledge/relations.json</span>`;
document.querySelector('.um-h b').textContent = `未准入图谱的知识元（${DATA.drafts.length}）`;
$('#umlist').innerHTML = DATA.drafts.map(d=>`<span class="um-chip"><i style="background:${TYPE_COLOR[d.type]||'#94a3b8'}"></i>${esc(d.label)}</span>`).join('');

refreshActive();
renderEmpty();
for(let i=0;i<90;i++) step();
fit();
loop();
window.addEventListener('resize', fit);
</script>
</body>
</html>
'''


if __name__ == '__main__':
    main()
