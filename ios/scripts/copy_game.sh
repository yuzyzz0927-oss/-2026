#!/bin/bash
# リポジトリの index.html（ゲーム本体）を、アプリ用に少しだけ直して入れる。Xcode がビルドのたびに動かす。
#   つかいかた: copy_game.sh 出力フォルダ
set -euo pipefail
export LC_ALL=C
here="$(cd "$(dirname "$0")/.." && pwd)"
out="$1"
rm -rf "$out"
mkdir -p "$out"
cp -R "$here/Web/." "$out/"

# 文字のフォントは Google から読まず、アプリの中のものを使う（電波がなくても同じ見た目・通信なし）
sed -E \
  -e 's#<link rel="preconnect" href="https://fonts\.[^>]*>##g' \
  -e 's#<link href="https://fonts\.googleapis\.com/css2[^>]*>#<link href="fonts/fonts.css" rel="stylesheet"><link href="app.css" rel="stylesheet"><script src="app.js" defer></script>#' \
  "$here/../index.html" > "$out/index.html"

grep -q 'href="fonts/fonts.css"' "$out/index.html" || { echo "error: index.html のフォントの行が見つからない。copy_game.sh を直してね"; exit 1; }
# 外へ読みにいくものが残っていたら止める（svg の名前空間 www.w3.org は通信ではない）
if grep -oE 'https?://[A-Za-z0-9./_-]+' "$out/index.html" | grep -vE '^http://www\.w3\.org/' ; then
  echo "error: index.html に外のアドレスが残っている（上の行）"; exit 1
fi
# App Store に送る版（Xcode の Archive）に、テスト用の設定を残さない。
# TestFlight で わざと試すときだけ ALLOW_TEST_BIKU=1 をつける。
if grep -qE 'TEST_BIKU *= *true' "$out/index.html"; then
  if [ "${ACTION:-}" = install ] && [ "${ALLOW_TEST_BIKU:-}" != 1 ]; then
    echo "error: テスト用の TEST_BIKU が true のまま。index.html で false に戻してから Archive してね"; exit 1
  fi
  echo "warning: テスト用の TEST_BIKU が true（ビクに6匹で始まる）"
fi
