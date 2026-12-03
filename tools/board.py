# 見比べボードと OGP 画像を作る。python3 tools/board.py（先に node tools/check.js で shots/ を撮る）
import html,json
from PIL import Image
U='https://yukitchy.github.io/mina-checklist-compact-01/'
H=json.load(open('shots/heights.json'));H={int(k):v for k,v in H.items()}
for n in range(6):
  for t in ('pc','sp'):Image.open(f'shots/{n}-{t}.png').convert('RGB').save(f'shots/{n}-{t}.jpg',quality=82)
# OGP: 現状と5案の欄の切り抜き（2/4）を1枚に
og=Image.new('RGB',(1200,630),'#F3F1EC');cr=[Image.open(f'shots/{n}-box-2.png') for n in range(1,6)]
x,y,col=40,40,0
for i,im in enumerate(cr):
  im=im.resize((540,round(im.height*540/im.width)));og.paste(im,(40+(i%2)*580,y));y+= (im.height+24) if i%2 else 0
og.save('shots/og.jpg',quality=85)
A=[
(1,'横並びチップ','4項目を丸いチップにして2つずつ2段に並べる。済んだチップは薄い緑に塗られ、文字も緑の太字になる。数は見出しの右。','済んだ・まだ が色の面で分かる。4つを一度に見渡せる'),
(2,'進捗バー＋2×2','見出しの下に4つに区切った緑のバーを置き、1つ済むごとに1目盛り埋まる。項目は今の四角いチェックのまま2列に並べ替えた。','今の部品を変えずに縦だけ詰めたい時'),
(3,'ゲラの確認欄に朱入れ','書類の押印欄のような4つの升目。上の段に項目名、下の升を押すと緑のペンで ✓ が書き込まれる（校閲の朱の代わりにコックピットの緑）。','校閲ゲラ型の見た目といちばん地続き'),
(4,'1行に収めるミニマル','見出しの行を無くし、高さ44pxの1本の帯にした。左端に「確認 2/4」、右に4つの升。升は短い名前で、マウスを乗せると正式名が出る。','縦をいちばん取らない。項目名は短くなる'),
(5,'全部済んだら「校閲完了」の判子','項目は小さなチェックで2列。右の点線の丸に「2/4 あと2」が出ていて、4つ揃うとそこに緑の「校閲完了」の判子が押される。','終わった瞬間が分かる。済んだ回を見分けやすい'),
]
E=html.escape;h0=H[0]
cards=''.join(f'''<article><div class="tx"><div class="h"><b>{n}</b><h2>{E(t)}</h2></div><p>{E(d)}</p>
<dl><dt>縦幅</dt><dd><b>{h0}px → {H[n]}px</b>（{round((1-H[n]/h0)*100)}%減）</dd><dt>向き</dt><dd>{E(u)}</dd></dl>
<div class="cr"><figure><img src="shots/{n}-box-2.png" alt="案{n} 2/4の状態" loading="lazy"><figcaption>2/4</figcaption></figure><figure><img src="shots/{n}-box-4.png" alt="案{n} 4/4の状態" loading="lazy"><figcaption>4/4</figcaption></figure></div>
<a class="op" href="{n}/" target="_blank" rel="noopener">案{n}を押して試す →</a></div>
<div class="im"><a class="pc" href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-pc.jpg" alt="案{n} PC表示" loading="lazy"></a><a class="sp" href="{n}/" target="_blank" rel="noopener"><img src="shots/{n}-sp.jpg" alt="案{n} スマホ表示" loading="lazy"></a></div></article>''' for n,t,d,u in A)
open('index.html','w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>確認チェック欄5案 | 見比べボード</title>
<meta property="og:title" content="公開待ちコックピット 確認チェック欄5案"><meta property="og:description" content="縦に間延びしていた確認チェック（4項目＋進み具合）を詰めた5通り。コックピットの右欄に重ねた実物モック。">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}shots/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23111'/%3E%3Cpath d='M3.5 8.5l3 3 6-7' stroke='%233F6E1E' stroke-width='2.4' fill='none'/%3E%3C/svg%3E">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Noto+Sans+JP:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>*{{box-sizing:border-box}}body{{margin:0;background:#F3F1EC;color:#151413;font:15px/1.7 "Noto Sans JP",sans-serif}}
.w{{max-width:1360px;margin:0 auto;padding:0 20px}}
header{{display:grid;grid-template-columns:150px 1fr;gap:26px;align-items:end;padding:30px 0 22px;border-bottom:4px solid #151413}}
header img{{width:150px;display:block}}.tag{{display:inline-block;background:#151413;color:#fff;font:700 12px/1 "Noto Sans JP";padding:6px 9px;letter-spacing:.06em}}
h1{{font:900 clamp(26px,4.4vw,40px)/1.2 "Noto Sans JP";margin:10px 0 12px}}
.say{{background:#fff;border:2px solid #151413;padding:14px 18px;max-width:860px;position:relative;margin:0}}
.say::before{{content:"";position:absolute;left:-12px;bottom:22px;border:10px solid transparent;border-right-color:#151413;border-left:0}}
.brief{{display:grid;grid-template-columns:repeat(4,1fr);border-bottom:1px solid #151413}}.brief div{{padding:14px 16px 14px 0}}.brief b{{display:block;font:700 12px "Noto Sans JP";color:#77716A;letter-spacing:.08em}}
.now{{display:grid;grid-template-columns:380px 1fr;gap:36px;padding:28px 0;border-bottom:1px solid #151413;align-items:center}}.now h2{{font-size:18px}}.now img{{width:300px;border:1px solid #D8D4CC;display:block}}
article{{display:grid;grid-template-columns:380px 1fr;gap:36px;padding:40px 0;border-bottom:1px solid #151413}}
.h{{display:flex;gap:14px;align-items:flex-end;margin-bottom:12px}}.h b{{font:900 72px/.8 Archivo;font-stretch:62%;color:#3F6E1E}}
h2{{font:900 22px/1.3 "Noto Sans JP";margin:0}}.tx>p{{margin:0 0 14px;font-size:14px}}
dl{{display:grid;grid-template-columns:44px 1fr;gap:6px 12px;margin:0 0 16px;font-size:14px;border-top:2px solid #151413;padding-top:12px}}dt{{font-weight:700;color:#3F6E1E}}dd{{margin:0}}
.cr{{display:grid;gap:10px;margin-bottom:16px}}.cr figure{{margin:0;display:grid;grid-template-columns:1fr 34px;gap:8px;align-items:center}}.cr img{{width:100%;display:block;border:1px solid #D8D4CC}}.cr figcaption{{font:700 13px Archivo;color:#77716A}}
.op{{display:block;text-align:center;background:#151413;color:#fff;text-decoration:none;font-weight:700;padding:14px}}.op:hover{{background:#3F6E1E}}
.im{{display:grid;grid-template-columns:1fr 170px;gap:16px;align-items:start}}
.pc,.sp{{display:block;border:2px solid #151413;overflow:hidden}}.pc img,.sp img{{width:100%;display:block}}.sp{{border-radius:18px}}
.notes{{padding:24px 0 60px;font-size:14px}}.notes h3{{font:900 16px "Noto Sans JP";margin:0 0 8px}}.notes ul{{margin:0;padding-left:1.2em}}
@media(max-width:960px){{article,.now{{grid-template-columns:1fr}}header{{display:block}}header img{{width:84px;float:left;margin:0 14px 6px 0}}.say{{clear:both;margin-top:14px}}.say::before{{display:none}}.brief{{grid-template-columns:1fr 1fr}}.im{{grid-template-columns:1fr 110px}}.now img{{width:100%;max-width:400px}}}}
</style></head><body><div class="w">
<header><img src="mina.webp" alt="赤瀬ミナ"><div><span class="tag">デザインコンサル 赤瀬ミナ</span><h1>確認チェック欄 5案</h1>
<p class="say">右欄の確認チェックは4項目を縦に積んでいるので、高さが{h0}pxあります。これを詰める方法を5通り作りました。どれも本番と同じ右欄（検品の下）に置いた実物で、押すと済んだ印が付き、見出しの数と本文上の「確認 n/4」も一緒に変わります。4つ全部押すと左上の旗が「準備完了」に替わるのも本番どおりです。押して試してから番号を教えてください。</p></div></header>
<div class="brief"><div><b>対象</b>公開待ちコックピット（案9 校閲ゲラ型）の確認チェック欄</div><div><b>項目</b>最後まで聴いた／タイトル確定／概要文OK／ポピ位置OK</div><div><b>主な画面</b>PC。スマホ幅でも崩れない</div><div><b>本実装</b>番号が決まったら音羽レン</div></div>
<section class="now"><div><h2>今の欄（比較用）</h2><p style="margin:6px 0 0;font-size:14px">高さ {h0}px。<a href="0/" target="_blank" rel="noopener">現状のモック</a></p></div><img src="shots/0-box-2.png" alt="現状の確認チェック欄"></section>
<main>{cards}</main>
<div class="notes"><h3>5案に共通の決まりごと</h3><ul><li>色は本番と同じ黒と緑だけ。案3の ✓ も朱ではなく緑にしています。</li><li>押した状態は保存されません。再読み込みすると 2/4 に戻ります。</li><li>本実装で替えるのは右欄の確認チェック1か所だけです。押した時の保存（api state）はそのまま使えます。</li></ul></div>
</div></body></html>''')
print('ok',H)
