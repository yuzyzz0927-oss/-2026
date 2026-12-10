import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index('function bigCard(fi,uqv,CT){');j=s.index('\nfunction',i+10)
s=s[:i]+r"""/* カードは デザイン重視：つった大きさ・ひき数・日付・ランクなどの 数値は カードに のせない（データは save にそのまま残る）
   魚ごとの カード画像を ここに はる：CARD_ART.front['ヤマメ']='data:image/...'（うらは CARD_ART.back） */
const CARD_ART={front:{},back:{}};
function bigCard(fi,uqv,CT){const f=FISH[fi],r=save.c[f.n]||{},no=String(fi+1).padStart(2,'0'),show=CT?CT.uq:uqv&&r.uq,img=CARD_ART.front[(show?'uq:':'')+f.n]||CARD_ART.front[f.n];
  if(img)return`<div class="fc2 cimg"><img class="cimgf" src="${img}" alt="${f.n}"></div>`;
  const nm=show?uqName(fi):f.n;
  return`<div class="fc2 plain"><div class="in">
   <div class="pttl"><b style="font-size:${Math.min(26,Math.floor(150/[...nm].length))}px">${nm}</b></div>
   <div class="artframe"><div class="art"><img class="printart" src="${printedFishArt(fi,3,show?uqOf(fi).k:'',false)}" alt=""></div></div>
   <div class="pno">No.${no}　${FAM[FTYPE(f.n)]}</div>
   <div class="pds">${f.d}</div>
  </div></div>`}"""+s[j:]
i=s.index("  const bt=r.bt||f.r,rk=r.rk||[],holo=bt>=5,gold=bt>=9,show=uqv&&r.uq;\n  const dots=")
j=s.index("<div class=\"dots\">${dots}</div></div></button>`}",i)+len("<div class=\"dots\">${dots}</div></div></button>`}")
s=s[:i]+r"""  const show=uqv&&r.uq,img=CARD_ART.front[(show?'uq:':'')+f.n]||CARD_ART.front[f.n],nm=show?uqName(fi):f.n;
  if(img)return`<button class="pc cimg${sm}" data-zkc="${fi}"><img class="cimgf" src="${img}" alt="${f.n}"></button>`;
  return`<button class="pc plain${sm}" data-zkc="${fi}"><div class="in">
    <div class="nm"><span style="${big?'':`font-size:${Math.min(11,Math.floor(62/[...nm].length))}px`}">${nm}</span></div>
    <div class="art"><img class="printart" src="${printedFishArt(fi,3,show?uqOf(fi).k:'',false)}" alt=""></div>
    <div class="pno">No.${no}</div></div></button>`}"""+s[j:]
# card back image slot
rep("function cardBack(fi){\n  const name=FISH[fi].n,label=BACK_NAMES[name];","function cardBack(fi){\n  const name=FISH[fi].n,label=BACK_NAMES[name];if(CARD_ART.back[name]||CARD_ART.back['*'])return`<img class=\"cimgb\" src=\"${CARD_ART.back[name]||CARD_ART.back['*']}\" alt=\"\">`;")
CSS=r"""
/* ---- カード：デザイン画像の 差しこみ口（数値は のせない） ---- */
.fc2.plain,.fc2.cimg{aspect-ratio:63/88;display:flex;flex-direction:column}
.fc2.plain{--rc:#c8b98e;padding:8px;background:linear-gradient(135deg,#b9a06c,#f3e3bd 30%,#d8c08c 70%,#f1e1bb);border:1px solid #8c7142;border-radius:15px}
.fc2.plain .in{flex:1;display:flex;flex-direction:column;gap:8px;padding:12px;border-radius:9px;background:radial-gradient(ellipse at 20% 10%,#fff9e9,#f2e5ca 70%,#e8d6b2);border:3px double #a58a54}
.fc2.plain .pttl{text-align:center;padding:4px 0 8px;border-bottom:1px solid #b49c6a}
.fc2.plain .pttl b{font-family:'Zen Old Mincho','Yu Mincho',serif;font-weight:900;color:#45321c;letter-spacing:.06em}
.fc2.plain .artframe{flex:1;display:flex;margin:0}.fc2.plain .artframe>.art{flex:1;aspect-ratio:auto;min-height:160px}
.fc2.plain .pno{text-align:center;font:700 12px 'Zen Old Mincho',serif;color:#6a5434;letter-spacing:.08em}
.fc2.plain .pds{text-align:center;font:500 13px/1.6 'Zen Old Mincho',serif;color:#5c4931;padding:0 4px 4px}
.fc2.cimg{padding:0;background:none;border:0;border-radius:15px;overflow:hidden}
.fc2.cimg .cimgf,.pc.cimg .cimgf{display:block;width:100%;height:100%;object-fit:cover;border-radius:inherit}
.face.back .cimgb{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pc.cimg{padding:0;border:0;background:none;overflow:hidden}
.pc.plain .pno{font:700 8px 'Zen Old Mincho',serif;color:#6a5434;text-align:center;margin-top:2px}
.fz .pocket>.pc.plain .art{flex:1 1 0}
"""
rep("</style>\n<div id=\"pad\"",CSS+"</style>\n<div id=\"pad\"")
open(p,'w',encoding='utf-8').write(s)
