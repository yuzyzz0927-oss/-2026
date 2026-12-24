> 2026-12-24 追記：main の `index.html` は、ふつうのゲーム（新しい人の絵入り、1ファイル）にもどした。下の「mainのindex.htmlを開くと」は、コミット e62c849 のときの説明。テスト版そのものは `docs/archive/diner-test-20261224-0837/` から復元できる。

# 2026-12-24 テスト版復元

mainのindex.htmlを開くと、同梱の13個のJSから最後に公開された食堂テスト版（Site version 1、2026-12-24 08:37 JST、source commit 2cecf6c2fd3d786d6ea63b20fcf4bea05ae31c09）をバイト単位で復元して起動します。ゲーム本体に変更は加えていません。

Claude等へ単一HTMLを渡す場合は、リポジトリ直下で `python3 docs/archive/diner-test-20261224-0837/restore.py` を実行し、生成された `docs/archive/diner-test-20261224-0837/index.html` を使用してください。Git blob SHA 97ad50ec4229f98972ff572b51a689f7b523466c と一致します。旧mainのindex.htmlは docs/archive/pre-restore-main-index-20261224.html にも保存済みです。

元HTMLの再構築はローカルでバイト一致検証済み。実ブラウザは実行環境にブラウザ本体がないため未確認です。ユーザー本人の最後のプレイ時刻は未確認です。
