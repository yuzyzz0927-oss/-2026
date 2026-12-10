import sys,json,base64,glob,os
p=sys.argv[1];s=open(p,encoding='utf-8').read()
SE={os.path.basename(f)[:-4]:'data:audio/mpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob('/tmp/se_mp3/*.mp3'))}
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
# ---------- 図鑑SE（ゆずの binder_se.zip を mp3 にして同梱） ----------
rep("function zkOff(el,anc){","""const ZSE_SRC="""+json.dumps(SE)+""";
const ZSE={buf:{},last:{},pt:-1,ld:0,
  load(){if(!AC||this.ld)return;this.ld=1;for(const k in ZSE_SRC){try{const bin=atob(ZSE_SRC[k].split(',')[1]),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i);AC.decodeAudioData(u.buffer,d=>{this.buf[k]=d},()=>{})}catch(e){}}},
  play(k,v=1){if(!sfxOn())return;this.load();const now=performance.now();if(now-(this.last[k]||0)<150)return;this.last[k]=now;const d=this.buf[k];if(!d)return;
    if(!AB.zse){AB.zse=AC.createGain();AB.zse.gain.value=1.6;AB.zse.connect(AB.comp)}
    const sr=AC.createBufferSource(),gg=AC.createGain();sr.buffer=d;gg.gain.value=v;sr.connect(gg);gg.connect(AB.zse);sr.start()},
  turn(){let i;do{i=Math.floor(Math.random()*3)}while(i===this.pt);this.pt=i;this.play('page_turn_'+(i+1))}};
/* 図鑑を開いている間は 川の音・音楽を 4割に */
function zkDuck(on){if(!AC||!AB||!AB.amb)return;const t=AC.currentTime;AB.amb.gain.setTargetAtTime(on?0.2:0.5,t,on?0.2:0.5);if(save.vol===2)AB.mus.gain.setTargetAtTime(on?0.25:0.6,t,on?0.2:0.5)}
new MutationObserver(()=>{zkDuck($('modal').classList.contains('show')&&!!document.querySelector('#mc .fz,#mc .zpc'))}).observe($('modal'),{attributes:true,attributeFilter:['class']});
function zkOff(el,anc){""")
rep("function unlockSound(){if(save.vol&&(!AC||AC.state!=='running'))au()}","function unlockSound(){if(save.vol&&(!AC||AC.state!=='running'))au();if(AC&&typeof ZSE!=='undefined')ZSE.load()}")
# ---------- 開く：暗転 → 下から → 中央で止まる → 表紙が開く → ページが揺れて静止 ----------
rep("  S.zkPage=pg;const opening=!$('modal').classList.contains('show');","  S.zkPage=pg;const opening=!$('modal').classList.contains('show')&&!S.zkNoOpen;S.zkNoOpen=false;")
rep("  zkFillLeft(pg-1);zkRings();if(opening)zkCover(true);","  zkFillLeft(pg-1);zkRings();zkThick();if(opening)zkOpenSeq();")
rep("function zkCover(open){","""function zkThick(){const NP=Math.ceil(FISH.length/9),pg=S.zkPage,st=document.querySelector('#fsw>.fstack'),fl=document.querySelector('#fsw>.fleft');
  const sh=(n,sx)=>{const a=[];for(let i=1;i<=n;i++)a.push(`${sx*i*1.6}px ${i*1.6}px 0 ${i%2?'#d2bf94':'#9a8658'}`);a.push(`${sx*(n*1.6+2)}px ${n*1.6+3}px 6px #0007`);return a.join(',')};
  if(st)st.style.boxShadow=sh(2+(NP-1-pg)*2,1);if(fl&&fl.firstChild)fl.style.boxShadow=sh(1+pg*2,-1)}
function zkOpenSeq(){const mc=$('mc'),M2=$('modal');S.zkBusy=true;mc.classList.add('zkclosed');
  M2.animate([{backgroundColor:'rgba(10,20,13,0)'},{backgroundColor:'rgba(10,20,13,.75)'}],{duration:500,easing:'ease-out'});
  mc.animate([{transform:'translateY(105vh)'},{transform:'translateY(105vh)',offset:.2,easing:'cubic-bezier(.22,.55,.3,1)'},{transform:'translateY(-3px)',offset:.9},{transform:'translateY(0)'}],{duration:520});
  setTimeout(()=>ZSE.play('book_take_out'),100);setTimeout(()=>ZSE.play('book_open'),620);
  zkCover(true);
  setTimeout(()=>mc.classList.remove('zkclosed'),1150);
  setTimeout(()=>{const lf=document.querySelector('#fsw>.fleaf');if(lf)lf.animate([{transform:'rotateY(-4deg)'},{transform:'rotateY(1.5deg)',offset:.5},{transform:'rotateY(0)'}],{duration:320,easing:'ease-out'})},1250);
  setTimeout(()=>{S.zkBusy=false},1500)}
function zkCover(open){""")
rep("const c=w.firstChild;if(open){SFX.leather&&SFX.leather();const an=c.animate([{transform:'rotateY(0deg)'},{transform:'rotateY(-25deg)',offset:.25},{transform:'rotateY(-180deg)'}],{duration:800,easing:'cubic-bezier(.4,.1,.3,1)',fill:'forwards'});an.onfinish=()=>w.remove()}",
    "const c=w.firstChild;if(open){const an=c.animate([{transform:'rotateY(0deg)'},{transform:'rotateY(-22deg)',offset:.25},{transform:'rotateY(-180deg)'}],{duration:600,delay:700,easing:'cubic-bezier(.45,.05,.35,1)',fill:'both'});an.onfinish=()=>w.remove()}")
# ---------- しまう：最終ページ／とじる 共通（2.6秒） ----------
a=s.index("function zkShut(){");b=s.index("\n",s.index("setTimeout(()=>{S.zkShutting=false;S.zkPage=0;$('modal').classList.remove('show');ui()},2400)}",a))+1
s=s[:a]+"""function zkShut(flip){if(S.zkShutting||S.zkBusy||!document.querySelector('#mc .fz'))return;if(S.zkFl)S.zkFl.finish();S.zkShutting=true;const NP=Math.ceil(FISH.length/9),mc=$('mc'),M2=$('modal');
  mc.classList.add('zkclosed');if(flip)zkFlip(NP,1,true);
  const c0=flip?560:500;
  setTimeout(()=>{const c=zkCover(false);if(!c)return;c.style.transform='rotateY(-180deg)';
    c.animate([{transform:'rotateY(-180deg)'},{transform:'rotateY(-150deg)',offset:.3},{transform:'rotateY(-6deg)',offset:.92},{transform:'rotateY(0deg)'}],{duration:600,easing:'cubic-bezier(.5,0,.75,.45)',fill:'forwards'})},c0);
  setTimeout(()=>ZSE.play('book_close'),c0+150);
  setTimeout(()=>{const fz=document.querySelector('.fz');fz&&fz.animate([{transform:'none'},{transform:'translateY(3px) scale(.985)',offset:.4},{transform:'translateY(1px) scale(.993)'}],{duration:300,easing:'ease-out',fill:'forwards'})},1200);
  setTimeout(()=>{ZSE.play('book_put_away');mc.animate([{transform:'translateY(0)'},{transform:'translateY(-6px)',offset:.15},{transform:'translateY(105vh)'}],{duration:600,easing:'cubic-bezier(.5,0,.8,.5)',fill:'forwards'});
    M2.animate([{backgroundColor:'rgba(10,20,13,.75)'},{backgroundColor:'rgba(10,20,13,0)'}],{duration:700,easing:'ease-in',fill:'forwards'})},1800);
  setTimeout(()=>{if(flip)S.zkPage=0;M2.classList.remove('show');[mc,M2].forEach(el=>el.getAnimations().forEach(an=>an.cancel()));mc.classList.remove('zkclosed');S.zkShutting=false;ui()},2600)}
"""+s[b:]
rep("if(dir>0&&pg>=NP&&$('fsw')){zkShut();return}","if(S.zkBusy||S.zkShutting)return;if(dir>0&&pg>=NP&&$('fsw')){zkShut(true);return}")
# とじる・背景タップも しまう演出に
rep("$('modal').addEventListener('click',e=>{const b=e.target.closest('[data-b]');",
    "$('modal').addEventListener('click',e=>{if(document.querySelector('#mc .fz')&&(e.target.closest('[data-close]')||e.target.id==='modal')){e.stopImmediatePropagation();zkShut(false);return}const b=e.target.closest('[data-b]');")
# ---------- めくり：SE ランダム（連続で同じにしない）、カードは硬め、収まる時に反動とリングの音 ----------
rep("  SFX.sheet&&SFX.sheet();","  ZSE.turn();")
rep("c=-62*Math.sin(Math.PI*q)*(q<0.55?1:1-(q-0.55)/0.45*1.7);","c=-44*Math.sin(Math.PI*q)*(q<0.55?1:1-(q-0.55)/0.45*1.7);")
rep("if(shut){zkFillLeft(fromPg);root.remove();if(shd)shd.style.opacity=0}else if(dir<0)openZk(np);else{zkFillLeft(np-1);root.remove();if(shd)shd.style.opacity=0}};",
    "if(shut){zkFillLeft(fromPg);root.remove();if(shd)shd.style.opacity=0}else if(dir<0){openZk(np);zkSettle(0)}else{zkFillLeft(np-1);zkThick();root.remove();if(shd)shd.style.opacity=0;zkSettle(1)}};")
rep("function zkFlip(np,dir,shut){","function zkSettle(left){ZSE.play('ring_tick',0.35);const el=document.querySelector(left?'#fsw>.fleft':'#fsw>.fleaf');if(el)el.animate(left?[{transform:'translateX(-2px)'},{transform:'translateX(1px)'},{transform:'none'}]:[{transform:'rotateY(-3deg)'},{transform:'rotateY(1deg)'},{transform:'none'}],{duration:280,easing:'ease-out'})}\nfunction zkFlip(np,dir,shut){")
# ---------- ポケット：カード層（紙・箔・ホロ）とビニール層を分ける ----------
rep("return`<div class=\"pocket${rr?' has':''}${rr&&(rr.bt||FISH[i].r)>=5?' rare':''}\">${i<FISH.length?pcard(i):''}<i class=\"vin\"></i></div>`",
    "const bt=rr?(rr.bt||FISH[i].r):0;return`<div class=\"pocket${rr?' has':''}${rr&&bt>=7?' rhi':rr&&bt>=4?' rmid':''}\">${i<FISH.length?pcard(i):''}${rr?'<i class=\"ctex\"></i>':''}<i class=\"vin\"></i></div>`")
# ---------- カードの出し入れ：ポケットの口から上へ すべらせてから 中央へ ----------
rep("  if(c&&!c.classList.contains('big')){const r0=c.getBoundingClientRect();openPc(+c.dataset.zkc,false);SFX.pop();",
    "  if(c&&!c.classList.contains('big')&&document.querySelector('#mc .fz')&&(S.zkBusy||S.zkShutting||S.zkFl))return;\n  if(c&&!c.classList.contains('big')&&c.closest('.pocket')&&!S.zkSliding){S.zkSliding=true;ZSE.play('card_slide_out');c.closest('.pocket').classList.add('out');c.animate([{transform:'none'},{transform:'translateY(-38%)'}],{duration:190,easing:'ease-out',fill:'forwards'});setTimeout(()=>{S.zkSliding=false;zkPull(c)},180);return}\n  if(c&&!c.classList.contains('big'))zkPull(c)});\nfunction zkPull(c){{const r0=c.getBoundingClientRect();openPc(+c.dataset.zkc,false);")
rep("      requestAnimationFrame(()=>requestAnimationFrame(()=>{sl.style.transition='transform .45s cubic-bezier(.2,.9,.3,1.05),opacity .3s';sl.style.transform='';sl.style.opacity=''}))}}});",
    "      requestAnimationFrame(()=>requestAnimationFrame(()=>{sl.style.transition='transform .45s cubic-bezier(.2,.9,.3,1.05),opacity .3s';sl.style.transform='';sl.style.opacity=''}))}}}")
rep("if(bk){const f=document.querySelector('.zpc [data-pcfi]');S.zkBack=f?+f.dataset.pcfi:null;$('modal').classList.remove('show');openZk(S.zkPage);return}",
    "if(bk){const f=document.querySelector('.zpc [data-pcfi]');S.zkBack=f?+f.dataset.pcfi:null;S.zkNoOpen=true;openZk(S.zkPage);return}")
rep("if(S.zkBack!=null){const el=document.querySelector(`.fz .fleaf .pocket [data-zkc=\"${S.zkBack}\"]`);S.zkBack=null;if(el){el.classList.add('backin')}}",
    "if(S.zkBack!=null){const el=document.querySelector(`#fsw>.fleaf .pocket [data-zkc=\"${S.zkBack}\"]`);S.zkBack=null;if(el){el.classList.add('backin');setTimeout(()=>ZSE.play('card_slide_in'),40)}}")
rep("@keyframes fzBack{from{transform:translateY(-26px) scale(1.25);opacity:.3}to{transform:none;opacity:1}}",
    "@keyframes fzBack{0%{transform:translateY(-70%) scale(1.15);opacity:.4}45%{transform:translateY(-38%);opacity:1}100%{transform:none}}")
IM=json.loads(s[s.index("const FZ=")+9:s.index(";\nconst ZKIMG=")])
css=r'''
/* ---- ずかん 第4次：開閉・カード層・ビニール層 ---- */
#mc.zkclosed .ftab,#mc.zkclosed .fclose{opacity:0;pointer-events:none}
#mc.fzcard .ftab,#mc.fzcard .fclose{transition:opacity .3s}
.fz .pocket.rare .vin::before{display:none}
.fz .pocket .ctex{position:absolute;inset:5px 5px 6px;border-radius:4px;pointer-events:none;z-index:2;overflow:hidden;box-shadow:inset 0 0 0 1px #00000018,inset 0 -1px 0 #0000002a,inset 0 1px 0 #ffffff40}
.fz .pocket .ctex::before{content:'';position:absolute;inset:0;background:url(OVPAPER) center/70px;mix-blend-mode:multiply;opacity:.13}
.fz .pocket.rmid .ctex::after{content:'';position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,#fff7d055 44%,#ffffff70 48%,transparent 58%);background-size:260% 100%;mix-blend-mode:screen;animation:fzGloss 7s ease-in-out infinite}
.fz .pocket.rhi .ctex::after{content:'';position:absolute;inset:0;background:linear-gradient(115deg,#ff7a7a00 10%,#ffcf6a55 25%,#8affc455 38%,#7ab8ff66 52%,#d38aff55 66%,#ff7a7a00 80%);background-size:300% 300%;mix-blend-mode:color-dodge;opacity:.55;animation:fzHolo 6s ease-in-out infinite alternate}
@keyframes fzGloss{0%,55%{background-position:120% 0}100%{background-position:-60% 0}}
@keyframes fzHolo{0%{background-position:0% 30%}100%{background-position:100% 70%}}
.fz .pocket.has>.pc{border-radius:5px;box-shadow:0 1px 0 #e8e0cc,0 2px 0 #a89a7a,0 3px 4px #0004}
.fz .pocket.out .vin{opacity:.85}
.fz .fleaf .binder{position:relative}
.fz .fleaf .binder::after{content:'';position:absolute;inset:0;pointer-events:none;z-index:5;background:linear-gradient(118deg,transparent 28%,#ffffff12 40%,#ffffff22 46%,transparent 58%)}
'''.replace('url(OVPAPER)','url('+IM['ovPaper']+')')
i=s.rindex("</style>",0,s.index("const ZKH="));s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
