# ユーザー確認済み・厨房テスト版 第7版

12月24日15時ごろ、譲さんが「これだね」と確認した元版をmainに復元。ゲームの中身・絵・動作・数値を一切変更していない。

- 公開済みテスト版: https://tsuri-diner-test-48.rarehelix130.chatgpt.site
- 最終公開: 2026-12-24 07:52 JST, Site version 7, source commit 85078f9a8f2b6594d25814c517e62cfe92d91666
- 元HTML Git blob SHA: 87832612be74a594d7a70f060a3caf7da56881c5、15718418 bytes、SHA-256: a9ce3f2fd742358a949a00e87d285698686f5e0146e16bd1e8a1502262b21c85

リポジトリ全体を取得しindex.htmlを開くと同梱14ファイルから原本を復元する。単一HTMLが必要なClaude等は、リポジトリ直下で `python3 restore_kitchen_v7.py` を実行して `kitchen-test-v7.html` を使用。復元バイトは原本と一致することを検証済み。

直前のmain（7198a05ee625d2f4e6672acb7ba3d739eba418a9、PR22）のindex.htmlは docs/archive/pre-kitchen-v7-main-index-20261224.html へも保管。Git履歴にすべて残る。公開済みSiteは変更していない。
