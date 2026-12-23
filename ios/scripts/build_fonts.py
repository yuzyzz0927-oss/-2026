#!/usr/bin/env python3
"""アプリに入れるフォントを作る（Google Fonts から取って、日本語の よく使う文字だけに しぼる）。

ゲームで使うフォントを変えたときだけ動かす。
  pip install fonttools brotli
  python3 ios/scripts/build_fonts.py
入る文字：ASCII・かな・記号・JIS第1水準の漢字と、いま index.html に出てくる文字ぜんぶ。
"""
import io
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

IOS = Path(__file__).resolve().parents[1]
OUT = IOS / "Web/fonts"
html = (IOS.parent / "index.html").read_text(encoding="utf8")

css_url = re.search(r'href="(https://fonts\.googleapis\.com/css2[^"]+)"', html)[1].replace("&amp;", "&")
req = urllib.request.Request(css_url, headers={"User-Agent": "Wget/1"})  # 1ファイルの ttf をもらうため
css = urllib.request.urlopen(req).read().decode()

chars = {chr(c) for c in range(0x20, 0x7F)} | {c for c in html if ord(c) >= 0x80}
for row in range(1, 48):
    for cell in range(1, 95):
        try:
            chars.add(bytes([0xA0 + row, 0xA0 + cell]).decode("euc_jp"))
        except UnicodeDecodeError:
            pass
text = "".join(sorted(chars))


def build(m):
    family, weight, url = m
    font = TTFont(io.BytesIO(urllib.request.urlopen(url).read()))
    opt = subset.Options(flavor="woff2", layout_features=["*"], notdef_outline=True)
    opt.name_IDs = ["*"]
    s = subset.Subsetter(opt)
    s.populate(text=text)
    s.subset(font)
    font.flavor = "woff2"
    name = f"{family.replace(' ', '')}-{weight}.woff2"
    font.save(OUT / name)
    return (f"@font-face{{font-family:'{family}';font-weight:{weight};font-display:block;"
            f"src:url({name}) format('woff2')}}")


faces = re.findall(r"font-family: '([^']+)';.*?font-weight: (\d+);.*?url\(([^)]+)\)", css, re.S)
for old in OUT.glob("*.woff2"):
    old.unlink()
with ThreadPoolExecutor(3) as ex:
    rules = list(ex.map(build, faces))
(OUT / "fonts.css").write_text("\n".join(rules) + "\n", encoding="utf8")
for f in sorted(OUT.glob("*.woff2")):
    print(f.name, f.stat().st_size // 1024, "KB")
