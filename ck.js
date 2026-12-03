/* 5案共通の「コックピット本文＋チェックの仕組み」。各案は window.CK.html だけ持つ。
   約束: 項目は [data-ck=0..3]（ONで .on と aria-pressed=true）、件数は [data-v=n]、欄の外枠 #ck は全部済むと .all、進み具合は CSS変数 --p（0〜1）。
   本実装では S.c を d.checks に、toggle() の中身を api('state',{id,checks}) に差し替えるだけ */
(()=>{const D=EP,N=['最後まで聴いた','タイトル確定','概要文OK','ポピ位置OK'],S={c:[1,1,0,0]};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const fmt=t=>Math.floor(t/60)+':'+String(t%60).padStart(2,'0');
const q=new URLSearchParams(location.search).get('c');if(q)S.c=[...q].map(Number);
document.title=`確認チェック案${PAGE.no} ${PAGE.name}`;
document.body.insertAdjacentHTML('afterbegin',`<header class="nav"><div class="logo">公開待ち</div><nav class="shows"><span class="tab on">素人AIラジオ 1</span><span class="tab">みんらじ 2</span><span class="tab">メンタルよわよわ 1</span><span class="tab">アキバなう 0</span></nav></header>
<div class="wrap"><main><span class="flag" id="flag">校閲中・要確認</span><h1 class="hl"><span>${D.title}</span></h1>
<div class="meta"><span><b>${D.show}</b> ${D.no}</span><span>公開予定 <b>${D.date}</b></span><span>長さ <b>${fmt(D.dur)}</b></span><span>確認 <b><span data-v="n"></span>/4</b></span></div>
<div class="assign"><div class="k">タイトル案</div><div><div class="tt on"><span class="tt-k">登録中</span><span>${D.title}</span></div><div class="tt"><span class="tt-k">別案1</span><span>家計簿AI、3日目で合計が合わなくなった</span></div></div></div>
<div class="sec"><h3>書き起こし</h3><small>⚑ ポピ ${D.popi.length}か所</small></div>
${D.ch.slice(0,3).map(c=>`<section class="chap"><div class="chap-t">${fmt(c.t)}</div><div><h4>${c.title}</h4>${c.p.map(p=>`<div class="para"><p>${p[1]}</p></div>`).join('')}</div></section>`).join('')}</main>
<aside class="side"><details class="box qbox"><summary class="k">検品<span>合格 · 12-03 06:12</span></summary><div class="qc"><span>ラウドネス</span><b>-16.2 LUFS</b></div><div class="qc"><span>True Peak</span><b>-1.4 dBTP</b></div><div class="qc"><span>無音率</span><b>0.2%</b></div></details>
<div class="ckx" id="ck">${CK.html(N)}</div>
<div class="box"><div class="k">この案の試し方<span>案${PAGE.no}</span></div><dl class="how">${PAGE.how.map(([k,v])=>`<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl></div></aside></div>`);
function draw(){const n=S.c.filter(Boolean).length,ck=$('#ck');
 $$('[data-ck]').forEach(e=>{const on=!!S.c[+e.dataset.ck];e.classList.toggle('on',on);e.setAttribute('aria-pressed',on)});
 $$('[data-v=n]').forEach(e=>e.textContent=n);ck.classList.toggle('all',n===4);ck.style.setProperty('--p',n/4);
 const f=$('#flag');f.textContent=n===4?'準備完了':'校閲中・要確認';f.classList.toggle('ok',n===4);CK.update&&CK.update(n)}
const toggle=i=>{S.c[i]=S.c[i]?0:1;$('#ck').classList.add('live');draw()};
document.addEventListener('click',e=>{const b=e.target.closest('[data-ck]');if(b)toggle(+b.dataset.ck)});
window.CKS={S,toggle};draw()})();
