# 現状(0)と5案のページを書き出す。python3 tools/mk.py
import os
U='https://yukitchy.github.io/mina-checklist-compact-01/'
TICK='.tk{width:4px;height:8px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}'
A={}
A[0]=dict(name='現状（比較用）',how=[['押す','行のどこでも。もう一度押すと外れる'],['見る','本番と同じ部品をそのまま写した']],
css='''.ck{display:flex;align-items:center;gap:10px;padding:5px 0;font-size:14px;width:100%}
.ck-box{width:18px;height:18px;border:2px solid var(--ink);display:grid;place-items:center;flex:none}.ck.on .ck-box{background:var(--g);border-color:var(--g)}
.ck.on .ck-box::after{content:"";width:4px;height:8px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px)}''',
html='''`<div class="box"><div class="k">確認チェック<span><span data-v="n"></span>/4</span></div>${N.map((t,i)=>`<button class="ck" data-ck="${i}"><span class="ck-box"></span><span>${t}</span></button>`).join('')}</div>`''')

A[1]=dict(name='横並びチップ',how=[['押す','チップを押すと緑に塗られる。もう一度で戻る'],['数','見出し右の 2/4']],
css='''.c1 .k b{color:var(--ink);font-weight:800}
.c1 .row{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.chip{display:flex;align-items:center;gap:7px;height:32px;padding:0 12px;border:1px solid var(--sm);border-radius:99px;font-size:13px;font-weight:500;color:var(--gr);white-space:nowrap;transition:background .15s,color .15s,border-color .15s}
.chip i{flex:none;width:14px;height:14px;border:1.5px solid #B9B4AA;border-radius:50%;display:grid;place-items:center}
.chip:hover{border-color:var(--ink);color:var(--ink)}
.chip.on{background:var(--gl);border-color:var(--g);color:var(--g);font-weight:700}.chip.on i{border-color:var(--g);background:var(--g)}.chip.on i::after{content:"";width:3px;height:6px;border:solid #fff;border-width:0 1.5px 1.5px 0;transform:rotate(45deg) translate(-.5px,-1px)}''',
html='''`<div class="box c1"><div class="k">確認チェック<span><b data-v="n"></b> / 4</span></div><div class="row">${N.map((t,i)=>`<button class="chip" data-ck="${i}"><i></i>${t}</button>`).join('')}</div></div>`''')

A[2]=dict(name='進捗バー＋2×2',how=[['押す','四角の行を押す。上のバーが1目盛りずつ埋まる'],['数','右上の大きい数字']],
css='''.c2 .k{align-items:baseline;margin-bottom:6px}.c2 .k span{font:800 20px/1 "Inter Tight";color:var(--ink)}.c2 .k span small{font-size:13px;color:var(--gr);font-weight:600}
.c2 .bar{display:grid;grid-template-columns:repeat(4,1fr);gap:3px;margin-bottom:8px}.c2 .bar i{height:4px;background:var(--sm);transition:background .2s}
.c2 .grid{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
.c2 .ck{display:flex;align-items:center;gap:8px;height:30px;font-size:13px;white-space:nowrap}
.c2 .ck i{flex:none;width:16px;height:16px;border:2px solid var(--ink);display:grid;place-items:center}
.c2 .ck.on i{background:var(--g);border-color:var(--g)}.c2 .ck.on i::after{content:"";width:3px;height:7px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-.5px,-1px)}
.c2 .ck.on{color:var(--gr)}''',
html='''`<div class="box c2"><div class="k">確認チェック<span><span data-v="n"></span><small> / 4</small></span></div><div class="bar">${N.map((t,i)=>`<i data-seg="${i}"></i>`).join('')}</div><div class="grid">${N.map((t,i)=>`<button class="ck" data-ck="${i}"><i></i>${t}</button>`).join('')}</div></div>`''',
upd="n=>document.querySelectorAll('.c2 .bar i').forEach((e,k)=>e.style.background=k<n?'var(--g)':'')")

A[3]=dict(name='ゲラの確認欄に朱入れ',how=[['押す','升目を押すと緑のペンで ✓ が書き込まれる'],['数','見出し右の 2/4'],['色','朱の代わりにコックピットの緑']],
css='''.c3 .k b{color:var(--ink);font-weight:800}
.c3 .tb{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--ink)}
.c3 .cell{display:grid;grid-template-rows:auto 34px;border-left:1px solid var(--ink)}.c3 .cell:first-child{border-left:0}
.c3 .cell b{display:block;font-size:12px;font-weight:700;line-height:1.35;padding:5px 2px;text-align:center;border-bottom:1px solid var(--ink);color:var(--ink);letter-spacing:-.02em;word-break:keep-all}
.c3 .cell span{display:grid;place-items:center}.c3 .cell:hover span{background:var(--bg)}
.c3 svg{width:26px;height:26px;overflow:visible}.c3 path{fill:none;stroke:var(--g);stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:46;stroke-dashoffset:46}
.c3 .on path{stroke-dashoffset:0}.c3.live .on path{transition:stroke-dashoffset .32s cubic-bezier(.6,0,.3,1)}''',
html='''`<div class="box c3"><div class="k">確認チェック<span><b data-v="n"></b> / 4</span></div><div class="tb">${N.map((t,i)=>`<button class="cell" data-ck="${i}" aria-label="${t}"><b>${t.replace('まで','まで<wbr>')}</b><span><svg viewBox="0 0 30 30"><path d="M5 16.5c2.6 1.4 4.6 3.6 6.4 7.2C14.6 15 19.4 8.6 26 4.5"/></svg></span></button>`).join('')}</div></div>`''')

A[4]=dict(name='1行に収めるミニマル',how=[['押す','4つの升を押す。済んだ升は緑'],['数','左端の 2/4'],['名前','升は短い名前。マウスを乗せると正式名']],
css='''.c4{display:grid;grid-template-columns:auto repeat(4,1fr);background:#fff;border:1px solid var(--sm);height:44px}
.c4 .n{display:flex;align-items:center;gap:6px;padding:0 12px;font:700 13px "Inter Tight","Noto Sans JP";color:var(--ink);white-space:nowrap;border-right:1px solid var(--sm)}.c4 .n b{font:800 15px "Inter Tight"}
.c4 button{display:flex;align-items:center;justify-content:center;gap:4px;font-size:13px;font-weight:500;color:var(--gr);border-left:1px solid var(--sm);white-space:nowrap;transition:background .15s}
.c4 .n+button{border-left:0}.c4 button:hover{background:var(--bg);color:var(--ink)}
.c4 button.on{background:var(--g);color:#fff;font-weight:700;border-left-color:#ffffff59}.c4 .n+button.on{border-left:0}.c4 button.on::before{content:"";width:3px;height:7px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg) translate(-1px,-1px);margin-right:3px}
@media(max-width:760px){.c4 .n>span{display:none}}''',
html='''`<div class="c4"><div class="n"><span>確認</span><b><span data-v="n"></span>/4</b></div>${['聴いた','タイトル','概要文','ポピ'].map((t,i)=>`<button data-ck="${i}" title="${N[i]}" aria-label="${N[i]}">${t}</button>`).join('')}</div>`''')

A[5]=dict(name='全部済んだら「校閲完了」の判子',how=[['押す','左の4行を押す'],['判子','4つ揃うと右の枠に「校閲完了」が押される'],['数','判子が出るまでは枠の中に 2/4']],
css='''.c5{display:grid;grid-template-columns:1fr 64px;gap:0 14px;align-items:center}.c5 .k{margin-bottom:2px}.c5 .hn{grid-column:2;grid-row:1/3}
.c5 .ls{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
.c5 .ck{display:flex;align-items:center;gap:7px;height:28px;font-size:13px;white-space:nowrap}
.c5 .ck i{flex:none;width:14px;height:14px;border:1.5px solid var(--ink);display:grid;place-items:center}
.c5 .ck.on i{background:var(--ink)}.c5 .ck.on i::after{content:"";width:3px;height:6px;border:solid #fff;border-width:0 1.5px 1.5px 0;transform:rotate(45deg) translate(-.5px,-1px)}
.c5 .ck.on{color:var(--gr)}
.c5 .hn{position:relative;width:64px;height:64px;display:grid;place-items:center;border:1.5px dashed #C9C4BA;border-radius:50%;font:800 16px/1 "Inter Tight";color:var(--gr)}
.c5 .hn small{display:block;font:500 12px/1.4 "Noto Sans JP";text-align:center}
.c5 .st{position:absolute;inset:-1.5px;border-radius:50%;border:3px solid var(--g);display:grid;place-items:center;background:#fff;opacity:0;transform:scale(1.35)}
.c5 .st b{font:900 13px/1.15 "Noto Sans JP";color:var(--g);text-align:center;letter-spacing:.06em;border-top:1.5px solid var(--g);border-bottom:1.5px solid var(--g);padding:2px 0;width:48px}
.all .c5 .st{opacity:1;transform:none}.live .c5 .st{transition:opacity .12s,transform .22s cubic-bezier(.3,1.6,.5,1)}
.all .c5 .hn{border-color:transparent}''',
html='''`<div class="box c5"><div class="k">確認チェック</div><div class="ls">${N.map((t,i)=>`<button class="ck" data-ck="${i}"><i></i>${t}</button>`).join('')}</div><div class="hn" aria-live="polite"><div><span data-v="n"></span>/4<small>あと<span data-v="r"></span></small></div><div class="st"><b>校閲<br>完了</b></div></div></div>`''',
upd="n=>document.querySelectorAll('[data-v=r]').forEach(e=>e.textContent=4-n)")

for n,a in A.items():
  d=str(n);os.makedirs(d,exist_ok=True)
  how=repr(a['how']).replace("'",'"')
  open(f'{d}/index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>確認チェック案{n} {a['name']}</title>
<meta property="og:title" content="公開待ちコックピット 確認チェック案{n}「{a['name']}」"><meta property="og:description" content="校閲ゲラ型コックピットの右欄に重ねた確認チェック欄。押して試せる実物モック。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}{n}/"><meta property="og:image" content="{U}shots/{n}-pc.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23111'/%3E%3Cpath d='M3.5 8.5l3 3 6-7' stroke='%233F6E1E' stroke-width='2.4' fill='none'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800&family=Noto+Sans+JP:wght@400;500;700;800;900&display=swap" rel="stylesheet"><link rel="stylesheet" href="../base.css">
<style>{a['css']}</style></head><body>
<script>window.PAGE={{no:{n},name:'{a['name']}',how:{how}}};window.CK={{html:N=>{a['html']},update:{a.get('upd','0')}}};</script>
<script src="../data.js"></script><script src="../ck.js"></script></body></html>''')
print('ok')
