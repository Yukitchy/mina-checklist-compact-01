# 確認チェック欄 5案（公開待ちコックピット 案9 校閲ゲラ型）
- 0/ は現状（比較用）、1〜5/ が案。共通は base.css（本番の地）と ck.js（チェックの仕組み）。各案は tools/mk.py の css/html だけ。
- 作り直し: `python3 tools/mk.py` → `python3 -m http.server 8799` → `node tools/check.js`（押して確かめ・撮影・欄の高さ）→ `python3 tools/board.py`
- 本実装: ck.js の toggle() を本番の api('state',{id,checks}) に差し替える。
