# 「ボクが釣ったらママが売る。」の iPhone アプリ版

プロジェクトのファイル名とバンドル ID は、もとの名前（つりものがたり）のまま。遊ぶ人には見えない。

ゲーム本体はリポジトリの `index.html`。ここにあるのは、それを iPhone アプリに入れる「入れもの」。
Xcode でビルドするたびに `scripts/copy_game.sh` が今の `index.html` をアプリに入れる。だからゲームを直すときは、いままでどおり `index.html` だけ直せばいい。

## 中身

| 場所 | 役目 |
|---|---|
| `Tsurimonogatari.xcodeproj` | Xcode で開くファイル（Xcode 26 以上） |
| `App/` | 画面いっぱいにゲームを出す Swift のコード、アイコン、プライバシーの申告 |
| `Web/` | アプリ版だけの追加（フォント、「このアプリについて」） |
| `scripts/copy_game.sh` | `index.html` をアプリに入れる。外のサイトを読む行が残っていたらビルドを止める |
| `scripts/build_fonts.py` | フォントを作りなおす（ゲームのフォントを変えたときだけ） |
| `scripts/store_shots.js` | お店ページ用のスクショを今のゲームから作りなおす |
| `store/` | お店ページにのせるスクショ5枚 |
| `STORE.md` | お店ページの文章と、App Store Connect での答え |
| `PRIVACY.md` | プライバシーとお問い合わせのページ（App Store に URL を書くのに必要） |

- セーブは `localStorage` の `nushi-save`。2つめと3つめの記録は `nushi-save-2`・`nushi-save-3`。アプリは同じものを `Application Support/save.json` にもひかえる。ブラウザ側が空か、ひかえより古いとき（記録の `at` で くらべる）は、ひかえから戻す。
- **一度でも App Store に送ったら変えないもの**：バンドル ID（`io.github.yuzyzz0927-oss.tsurimonogatari`）と、セーブの名前 `nushi-save`。

## はじめての申請（Mac でやること）

1. [Apple Developer Program](https://developer.apple.com/jp/programs/enroll/) に登録する。
2. Mac に Xcode を入れて、Xcode → Settings → Accounts で同じ Apple Account を足す。
3. このリポジトリを Mac に持ってきて、`ios/Tsurimonogatari.xcodeproj` を開く。
4. 左上の Tsurimonogatari → Signing & Capabilities → Team に自分の名前を選ぶ。
5. iPhone をつないで ▶ を押し、自分の iPhone で遊んでみる。
6. [App Store Connect](https://appstoreconnect.apple.com/) で「新規アプリ」を作り、`STORE.md` の文章とスクショを入れる。
7. Xcode で Product → Archive → Distribute App → App Store Connect。
8. App Store Connect でそのビルドを選んで「審査へ提出」。

## アップデートのとき

1. GitHub の main を Mac に持ってくる（`git pull`）。
2. Signing & Capabilities のとなりの General で Version を上げる（1.0 → 1.1）。Build も前より大きい数にする。
3. 上の 7 と 8 をもう一度。
