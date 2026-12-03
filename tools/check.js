// 現状＋5案を実ブラウザで押して確かめ、PC/スマホと欄の切り抜きを撮る。使い方: node tools/check.js（:8799 で配信中に）
const {chromium}=require(process.env.HOME+'/.dev-browser/node_modules/playwright-core');
const U=process.env.U||'http://localhost:8799/';
(async()=>{const b=await chromium.launch({channel:'chrome'});let bad=0;const H={};
const ok=(c,m)=>{console.log((c?'✅':'❌')+' '+m);if(!c)bad++};
for(const n of [0,1,2,3,4,5]){
 for(const [w,h,tag] of [[1440,900,'pc'],[390,844,'sp']]){
  const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(U+n+'/');await p.waitForTimeout(700);
  const st=()=>p.evaluate(()=>({c:CKS.S.c.join(''),n:document.querySelector('#ck [data-v=n]').textContent,meta:document.querySelector('.meta [data-v=n]').textContent,flag:document.querySelector('#flag').textContent}));
  let s=await st();ok(s.c==='1100'&&s.n==='2'&&s.meta==='2',`案${n}${tag} 初期 2/4`);
  await p.screenshot({path:`shots/${n}-${tag}.png`});
  const box=p.locator('#ck');const bh=(await box.boundingBox()).height;if(tag==='pc')H[n]=Math.round(bh);
  if(tag==='pc')await box.screenshot({path:`shots/${n}-box-2.png`});
  await p.locator('#ck [data-ck="2"]').click();await p.locator('#ck [data-ck="3"]').click();await p.mouse.move(2,2);await p.waitForTimeout(500);
  s=await st();ok(s.c==='1111'&&s.n==='4'&&s.flag==='準備完了',`案${n}${tag} 2つ押して 4/4・準備完了`);
  if(tag==='pc')await box.screenshot({path:`shots/${n}-box-4.png`});
  await p.locator('#ck [data-ck="0"]').click();s=await st();ok(s.c==='0111'&&s.n==='3'&&s.flag!=='準備完了',`案${n}${tag} 外すと 3/4`);
  const g=await p.evaluate(()=>({ov:document.documentElement.scrollWidth>innerWidth,
   clip:[...document.querySelectorAll('#ck [data-ck]')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.textContent.trim()),
   small:[...document.querySelectorAll('#ck *')].filter(e=>e.offsetParent&&[...e.childNodes].some(c=>c.nodeType===3&&c.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12).map(e=>e.textContent.trim()),
   tap:Math.min(...[...document.querySelectorAll('#ck [data-ck]')].map(e=>e.getBoundingClientRect().height))}));
  ok(!g.ov,`案${n}${tag} 横はみ出しなし`);ok(!g.clip.length,`案${n}${tag} 項目の文字が切れない ${g.clip.join(',')}`);
  ok(!g.small.length,`案${n}${tag} 12px未満の文字なし ${g.small.join(',')}`);ok(g.tap>=28,`案${n}${tag} 押せる高さ最小${g.tap.toFixed(0)}px`);
  ok(!errs.length,`案${n}${tag} JSエラーなし ${errs.join('|')}`);
  console.log(`   欄の高さ ${bh.toFixed(0)}px`);await p.close()}}
require('fs').writeFileSync('shots/heights.json',JSON.stringify(H));console.log(H);
await b.close();process.exit(bad?1:0)})();
