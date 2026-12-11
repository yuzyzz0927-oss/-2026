# 図鑑 第6次：カードファイル化（文字を消して カードを大きく）・裏表紙の 収集記録・軽量化
import re,sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]);s=s.replace(a,b)

# --- blob URL：大きな data URL を 一度だけ Blob に（HTML文字列を 軽く、画像の 解析も 一回） ---
BU='''const BUC=new Map();function BU(u){if(!u||u.length<1500||u.slice(0,5)!=='data:')return u;let b=BUC.get(u);if(b)return b;const i=u.indexOf(',');if(u.slice(i-7,i)!==';base64')return u;
  try{const bin=atob(u.slice(i+1)),a=new Uint8Array(bin.length);for(let k=0;k<bin.length;k++)a[k]=bin.charCodeAt(k);b=URL.createObjectURL(new Blob([a],{type:u.slice(5,u.indexOf(';'))}))}catch(e){b=u}BUC.set(u,b);return b}
'''
a=s.find('/*CARD_TH*/');assert a>0;s=s[:a]+BU+s[a:]

# --- tcCard：小さい表示（sm）は サムネイル ---
rep("function tcCard(fi,uqv,CT){","function tcCard(fi,uqv,CT,sm){")
rep("const art=CARD_ART.front[(u2?'uq2:':show?'uq:':'')+f.n]||(show?'':CARD_ART.front[f.n])||printedFishArt(fi,bt,u2?UQ2[f.n].k:show?uqOf(fi).k:'',CT&&CT.gold),fx=CARD_ART.fx[TC_TIER[bt]];",
    "const ak0=(u2?'uq2:':show?'uq:':'')+f.n,ak=CARD_ART.front[ak0]?ak0:(!show&&CARD_ART.front[f.n]?f.n:null),art=BU(ak?(sm&&CARD_TH.front[ak]||CARD_ART.front[ak]):printedFishArt(fi,bt,u2?UQ2[f.n].k:show?uqOf(fi).k:'',CT&&CT.gold)),fx=CARD_ART.fx[TC_TIER[bt]],fxu=fx&&BU(sm&&CARD_TH.fx[TC_TIER[bt]]||fx);")
rep('<img class="tcb" src="${gd?TC_IMG.gold:TC_IMG.base}" alt="">','<img class="tcb" src="${BU(sm?CARD_TH[gd?\'gold\':\'base\']:gd?TC_IMG.gold:TC_IMG.base)}" alt="" decoding="async">')
rep('<div class="tcw"><img src="${art}" alt=""></div>','<div class="tcw"><img src="${art}" alt="" decoding="async"></div>')
rep('`<img class="tcfr" src="${fx}" alt="">`','`<img class="tcfr" src="${fxu}" alt="" decoding="async">`')
rep('return`<button class="pc tcx${sm}" data-zkc="${fi}">${tcCard(fi,uqv)}</button>`}','return`<button class="pc tcx${sm}" data-zkc="${fi}">${tcCard(fi,uqv,undefined,!big)}</button>`}')
rep('if(!r&&!big)return`<div class="pe"><span>No.${no}</span><img class="sil" src="${artURL(fi)}" alt=""><i>？</i><em>みはっけん</em></div>`;',
    'if(!r&&!big)return`<div class="pe"><span>No.${no}</span><img class="sil" src="${BU(artURL(fi))}" alt=""><i>？</i><em>みはっけん</em></div>`;')
# --- うら面：一覧は サムネイル ---
rep("function cardBack(fi){\n  const name=FISH[fi].n,label=BACK_NAMES[name];if(CARD_ART.back[name]||CARD_ART.back['*'])return`<img class=\"cimgb\" src=\"${CARD_ART.back[name]||CARD_ART.back['*']}\" alt=\"\">`;",
    "function cardBack(fi,sm){\n  const name=FISH[fi].n,label=BACK_NAMES[name],bk=CARD_ART.back[name]?name:CARD_ART.back['*']?'*':null;if(bk)return`<img class=\"cimgb\" src=\"${BU(sm&&CARD_TH.back[bk]||CARD_ART.back[bk])}\" alt=\"\" decoding=\"async\">`;")
rep('${has?`<div class="face back sbk">${cardBack(i)}</div>`:\'\'}','${has?`<div class="face back sbk">${cardBack(i,true)}</div>`:\'\'}')
rep('<div class="pocket bk${has?\' has\':\'\'}" style="--gx:${18+((i*29)%55)}%;--ga:${66-((i*13)%18)}deg">','<div class="pocket bk${has?\' has\':\'\'}">')

# --- ページ：文字を ぜんぶ消して カードだけ ---
i=s.find("function zkLeaf(pg){");j=s.find("/* シートのうら：")
s=s[:i]+'''function zkLeaf(pg){
  const inner=`<div class="page">${[...Array(9).keys()].map(k=>{const i=pg*9+k<FISH.length?ZKORD[pg*9+k]:FISH.length;const rr=i<FISH.length&&save.c[FISH[i].n];return`<div class="pocket${rr?' has':''}">${i<FISH.length?pcard(i):''}<i class="vin"></i></div>`}).join('')}</div>`;
  return`<div class="fleaf">${zkHoles()}<div class="fbody"><div class="binder">${inner}</div></div></div>`}
/* 裏表紙の 内がわ：紙に 手書きの 収集記録（ひらくたびに 今の数で 書きなおす） */
function zkRecord(){const{got,all,uq}=rkCount(),um=FISH.length-1+UQ2N,pct=Math.round((known()+got+uq)/(FISH.length+all+um)*100),T={};
  FISH.forEach(f=>{const r=save.c[f.n];rkRange(f).forEach(t=>{const k=TC_TIER[t];T[k]=T[k]||[0,0];T[k][1]++;if(r&&r.rk&&r.rk.includes(t))T[k][0]++})});
  const rows=['N','R','SR','SSR','UR','LR','GOD'].filter(k=>T[k]).map(k=>`<li><b>${k}</b><span>${T[k][0]} / ${T[k][1]}</span></li>`).join('');
  return`<div class="frec"><i class="tp a"></i><i class="tp b"></i><h3>しゅうしゅう きろく</h3>
    <ul><li><b>さかなの しゅるい</b><span>${FISH.length}</span></li><li><b>つった しゅるい</b><span>${known()} / ${FISH.length}</span></li>
    <li><b>カード</b><span>${got} / ${all}</span></li><li><b>ユニーク</b><span>${uq} / ${um}</span></li></ul>
    <p class="fpct">コンプリート <em>${pct}%</em></p><h4>レアリティべつ</h4><ul class="frar">${rows}</ul></div>`}
'''+s[j:]
rep('<div class="finside"></div>','<div class="finside">${zkRecord()}</div>')
# 表紙：タイトル文字を とる
rep('<div class="out cvf"><img src="${ZKCOV5}" alt=""><b class="cvt"><small>かわのさかな</small>魚図鑑<i>なつやすみ</i></b></div>','<div class="out cvf"><img src="${BU(ZKCOV5)}" alt=""></div>')
rep('<div class="fcov"><div class="cvf"><img src="${ZKBACK5}" alt="うらびょうし"></div></div>','<div class="fcov"><div class="cvf"><img src="${BU(ZKBACK5)}" alt="うらびょうし"></div></div>')
# めくりの 帯：7 → 5
rep("const hz=old.querySelector('.fmargin i'),AX=hz?hz.offsetLeft+hz.parentNode.offsetLeft+hz.offsetWidth/2:12.5,N=7,","const hz=old.querySelector('.fmargin i'),AX=hz?hz.offsetLeft+hz.parentNode.offsetLeft+hz.offsetWidth/2:12.5,N=5,")
# とじたら 中身を すてて 監視も とめる
rep("setTimeout(()=>{if(flip||fromEnd||S.zkPage>=NP)S.zkPage=0;M2.classList.remove('show');","setTimeout(()=>{if(flip||fromEnd||S.zkPage>=NP)S.zkPage=0;M2.classList.remove('show');S.zkRO?.disconnect();S.zkRO=null;if(mc.querySelector('.fz'))mc.innerHTML='';")
rep("setTimeout(()=>{if(!front||S.zkPage>=NP)S.zkPage=0;M2.classList.remove('show');","setTimeout(()=>{if(!front||S.zkPage>=NP)S.zkPage=0;M2.classList.remove('show');S.zkRO?.disconnect();S.zkRO=null;if(mc.querySelector('.fz'))mc.innerHTML='';")
# カードの 光の ループ：とじたら とめる
rep("const tick=()=>{if(!f.isConnected)return;const t=getComputedStyle(f).transform;","const tick=()=>{if(!f.isConnected||!$('modal').classList.contains('show'))return;const t=getComputedStyle(f).transform;")
# 手書き フォント
rep("family=DotGothic16&","family=DotGothic16&family=Yomogi&")

css=r'''
/* ==== 図鑑 第6次：カードファイル（文字なし・カード大きく）・軽量化 ==== */
#mc .fz{filter:none!important;box-shadow:0 12px 26px #000a,0 3px 6px #0006;padding:6px 4px 6px 40px;border-width:10px}
#mc .fz .frg.front{filter:none!important}
#mc .fz .fleaf{padding:3px 3px 3px 15px;border-width:7px}
#mc .fz .fleaf::after{display:none}
#mc .fz .fbody{position:relative}
#mc .fz .binder{padding:0!important;margin:0!important}
#mc .fz .page{gap:3px;padding:2px;box-shadow:none;background:none}
#mc .fz .pocket{aspect-ratio:auto!important;padding:2.5px!important;overflow:visible!important;border-radius:4px;min-height:0}
#mc .fz .pocket::before{inset:0;border-radius:4px;background:#ffffff12;box-shadow:inset 0 0 0 1px #ffffff55,0 0 0 .5px #6a50302a}
#mc .fz .pocket>.pc,#mc .fz .pocket>.pe{position:relative!important;left:auto!important;top:auto!important;width:100%!important;height:auto!important;aspect-ratio:801/1119;display:block!important;z-index:1}
#mc .fz .pocket>.pe{display:flex!important;flex-direction:column;align-items:center;justify-content:center;border-radius:3.6%/2.6%;background:#00000008;box-shadow:inset 0 0 0 1px #8a704822}
#mc .fz .pc.tcx,#mc .fz .pc.tcx .fc2.tc{border-radius:3.6%/2.6%}
#mc .fz .pocket.has>.pc{box-shadow:0 1px 1.5px #0003!important}
#mc .fz .pocket .ctex{display:none!important}
#mc .fz .pocket .vin,#mc .fz .pocket.has .vin{inset:0;border-radius:4px;box-shadow:inset 0 0 0 1px #ffffff70,0 0 0 .5px #6a503024!important;
  background:linear-gradient(180deg,#ffffffa8 0,#ffffff30 1.5px,#5a40201c 2.5px,transparent 4px),linear-gradient(118deg,transparent 38%,#ffffff22 46%,#ffffff0c 50%,transparent 56%)!important}
#mc .fz .pocket.pocket .vin::before,#mc .fz .pocket.pocket .vin::after{display:none!important}
#mc .fz .pocket .tc .tcfx,#mc .fz .pocket .tc .tcsh,#mc .fz .pc{animation:none!important}
#mc .fz .pocket .tc .tcsh{display:none}
#mc .fz .pc.backin{animation:fzBack .45s cubic-bezier(.3,1.3,.5,1)!important}
#mc .fz .pocket.bk .sbk{inset:2.5px!important;width:auto!important;height:auto!important;left:2.5px!important;top:2.5px!important;border-radius:3.6%/2.6%;overflow:hidden}
/* 裏表紙の 内がわ：はりつけた 紙に 手書き */
#mc .fz .finside{display:flex;align-items:center;justify-content:center}
#mc .fz .frec{position:relative;width:84%;box-sizing:border-box;padding:12px 12px 10px;transform:rotate(-1.2deg);color:#2c3768;font-family:'Yomogi','Klee One','M PLUS Rounded 1c',cursive;
  background:#f6eed8 repeating-linear-gradient(180deg,transparent 0 19px,#7a90b830 19px 20px);box-shadow:0 2px 3px #0005,0 0 0 1px #c8b48a66}
#mc .fz .frec .tp{position:absolute;top:-8px;width:54px;height:18px;background:#f4e6b8b8;box-shadow:0 1px 1px #0002}
#mc .fz .frec .tp.a{left:-12px;transform:rotate(-32deg)}.fz .frec .tp.b{right:-12px;transform:rotate(30deg)}
#mc .fz .frec h3{margin:0 0 6px;font-size:16px;white-space:nowrap;font-weight:400;text-align:center;letter-spacing:.08em;text-decoration:underline wavy #d0605a88 1px;text-underline-offset:5px}
#mc .fz .frec h4{margin:6px 0 2px;font-size:13px;font-weight:400}
#mc .fz .frec ul{list-style:none;margin:0;padding:0}
#mc .fz .frec li{display:flex;justify-content:space-between;font-size:13px;line-height:20px;white-space:nowrap}
#mc .fz .frec li b{font-weight:400}
#mc .fz .frec .frar{display:grid;grid-template-columns:1fr 1fr;column-gap:14px}
#mc .fz .frec .frar li{font-size:12.5px}
#mc .fz .frec .fpct{margin:6px 0 0;text-align:center;font-size:14px;line-height:24px}
#mc .fz .frec .fpct em{font-style:normal;font-size:20px;color:#b8443c;padding:0 4px;border:1.5px solid #b8443c99;border-radius:50%}
'''
rep('</style>\n</head>',css+'</style>\n</head>')
open(p,'w',encoding='utf8').write(s);print('ok')
