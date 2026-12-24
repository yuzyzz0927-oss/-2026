# 外観グラフィックの引き継ぎ（2026-12-24）

## 車：第1弾・mainで描画に反映済み
- 素材: `assets/diner/outdoor/cars.png`（1086×1448 RGBA、4車種×横向き・後ろ姿）
- 描画の差し替え: `assets/diner/outdoor/car-render-patch.js`。drawCarの表示だけを変更。従来の描画も画像未読込時のフォールバックとして保持。
- 現在のmainのindex.htmlは厨房テスト第7版を起動する際にこのパッチを適用する。車両移動、駐車、衝突判定、客の動線、座席、営業時間、UI仕様は変更していない。
- ClaudeのPR23はmain未反映でindex.htmlを一本化するため、この変更を落とさないこと。PR23の単一HTMLに対して `require('./assets/diner/outdoor/car-render-patch.js')(html, 'data:image/png;base64,' + fs.readFileSync('assets/diner/outdoor/cars.png').toString('base64'))` でゲーム本体に車絵の描画だけを追加できる。drawCarの署名・終端が変わった場合は描画部分だけ手動統合し、仕組みは触らない。
- 現在のmainを単一HTMLとして確認する場合は `node build_current_car_version.cjs`（Python3も必要）。生成物 `kitchen-test-v7-car-art.html` を開く。外部画像不要。
- 旧車画像・輪郭まわりのごく細かい縁は実機で要確認。ローカルで全JS構文、15描画ケース、車描画の外の原文一致を検証した。ブラウザ実機確認は未実施。
- 次の素材候補：食堂外観・駐車場・道路。後ろの小屋は変更しない。木の当たり判定や通路はClaude側の担当。

## 追加確認
- 実Canvasで車3台の到着・駐車・出庫を503フレーム、1374回の画像描画で確認。全車の状態・位置・当たり判定は旧版と一致。駐車時に画像の実ピクセルも確認。譲さんから今回の車変更は車単体テストでOKと確認済み。ゲーム全体のブラウザ実機テストは未実施。

## 川・橋・地面：仁淀川を参考にした描画更新
- `assets/diner/outdoor/river-render-patch.js` を車パッチの後に適用。mainのindex.htmlと単一HTMLビルドの両方に組み込み。
- 49～51行の木橋、79～81行の欄干なしコンクリート沈下橋、街の欄干付き道路橋を描き分け。青緑の水、白灰色の礫、草の配色を変更。
- 仁淀川水系河川整備計画 https://www.skr.mlit.go.jp/kochi/niyodoseibikeikaku/plan/keikaku.pdf と名越屋沈下橋 https://niyodoblue.jp/agent/spot/detail.php?id=155 を参考にしたオリジナル描画。
- 実Canvasで全マップ描画・画像目視確認。3,712マスのMAP・SD・walk・wetは変更前と完全一致。車描画パッチも保持。実際のブラウザによる全体プレイは未実施。
- Claudeは単一HTMLに `require('./assets/diner/outdoor/river-render-patch.js')(html)` を適用。描画以外の機構・後ろの小屋・木の数・配置は未変更。アンカーが変わっていたら描画だけ手動統合。
