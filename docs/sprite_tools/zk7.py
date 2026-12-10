import sys,base64,re
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b,cnt=1):
  global s
  assert s.count(a)==cnt,(s.count(a),a[:80]);s=s.replace(a,b)
cov='data:image/webp;base64,'+base64.b64encode(open('/home/user/t/v5in/cover_tall.webp','rb').read()).decode()
CSS=r"""
/* ---- ずかん 第5次：ポケット内寸基準のカード・透明ビニール・表紙・うらびょうし ---- */
.fz .page{gap:5px;padding:3px;border-radius:6px;background:linear-gradient(180deg,#ffffff14,#ffffff08);box-shadow:inset 0 0 0 1px #ffffff55,inset 0 0 0 2px #8a704814}
.fz .pocket{padding:0;display:block;overflow:clip;border-radius:5px}
.fz .pocket:has(.backin),.fz .pocket.out{overflow:visible}
.fz .pocket::before{display:block!important;content:'';position:absolute;inset:1px;border-radius:5px;z-index:0;pointer-events:none;background:linear-gradient(180deg,#ffffff1a,#ffffff0a);box-shadow:inset 0 0 0 1px #ffffff40,inset 0 1px 3px #6a503010}
.fz .pocket.has::after{display:none!important}
.fz .pocket>.pc,.fz .pocket>.pe{position:absolute;left:4%;top:4%;width:92%;height:92%;flex:none;margin:0;box-sizing:border-box;display:flex;flex-direction:column;z-index:1}
.fz .pocket>.pc>.in{flex:1;min-height:0;display:flex;flex-direction:column;overflow:hidden}
.fz .pocket>.pc .art{flex:1 1 0;min-height:0;height:auto!important;aspect-ratio:auto!important}
.fz .pocket>.pc .art img.fsm{max-height:92%;object-fit:contain}
.fz .pocket>.pc .nm,.fz .pocket>.pc .st,.fz .pocket>.pc .dots{flex:none}
.fz .pocket.has>.pc{border-radius:5px;box-shadow:0 1px 1.5px #0000002e,0 0 0 .5px #00000014}
.fz .pocket .ctex,.fz .pocket.bk .sbk{inset:auto;left:4%;top:4%;width:92%;height:92%}
.fz .pocket .vin{position:absolute;inset:1px;border-radius:5px;opacity:1;z-index:3;pointer-events:none;
  background:linear-gradient(180deg,#ffffffb0 0,#ffffff40 2px,#5a402020 3px,transparent 5px),
   radial-gradient(circle at 7% 5%,#ffffffa0 0,#ffffff30 7%,transparent 15%),radial-gradient(circle at 95% 96%,#ffffff70 0,transparent 12%),
   linear-gradient(90deg,#ffffff38 0,transparent 7%,transparent 93%,#ffffff30 100%),linear-gradient(180deg,transparent 93%,#ffffff2c 100%);
  box-shadow:inset 0 0 0 1px #ffffff5a}
.fz .pocket.has .vin{box-shadow:inset 0 0 0 1px #ffffff66,inset 0 0 0 3px #ffffff12,inset 0 -2px 3px #00000014,inset 2px 0 2px #ffffff18,inset -2px 0 2px #00000010;
  background:linear-gradient(180deg,#ffffffb8 0,#ffffff48 2px,#5a402026 3px,transparent 5px),
   radial-gradient(circle at 7% 5%,#ffffffb0 0,#ffffff38 7%,transparent 16%),radial-gradient(circle at 95% 96%,#ffffff80 0,transparent 13%),
   radial-gradient(ellipse 60% 55% at 50% 50%,transparent 70%,#ffffff14 100%),
   linear-gradient(90deg,#ffffff42 0,transparent 6%,transparent 94%,#ffffff36 100%),linear-gradient(180deg,transparent 94%,#ffffff30 100%)}
.fz .pocket.pocket .vin::before{display:block;content:'';position:absolute;inset:-1px;border-radius:5px;border:1.5px solid #ffffff50;border-top:0;box-shadow:0 0 0 .5px #6a50301c;animation:none;background:none;mix-blend-mode:normal}
.fz .pocket.pocket .vin::after{content:'';position:absolute;inset:0;border-radius:5px;opacity:1;mix-blend-mode:normal;
  background:linear-gradient(var(--ga,118deg),transparent 41%,#ffffff2e 46%,#ffffff12 49%,transparent 54%,transparent 60%,#ffffff18 62%,transparent 65%);background-size:260% 100%;background-position:calc(var(--gx,40%) + var(--gs,0%)) 0}
.fz .pocket:not(.has) .vin::after{opacity:.6}
.fz .fleaf .binder::after{display:none}
.fz .fribbon{font-size:10.5px;gap:4px;padding-right:12px}.fz .fribbon span+span{font-size:9.5px;letter-spacing:-.3px;align-self:center}
.fz .fctag{font-size:10px;letter-spacing:-.3px;padding:4px 10px 5px}
.fz .fendnav{position:absolute;left:24px;right:8px;bottom:10px;display:flex;align-items:center;justify-content:space-between;gap:6px;z-index:6;opacity:0;pointer-events:none;transition:opacity .25s}
.fz .fendnav button{background:none;border:0;padding:0;cursor:pointer;width:56px;height:46px;position:relative}.fz .fendnav button img{width:100%;height:100%;display:block}
.fz .fendnav b{position:absolute;inset:auto 0 -4px;font-size:10px;color:#3a2410;text-shadow:0 1px 0 #fff8;white-space:nowrap}
.fz .fendnav .fplate{font-size:12px}
.fz .fsw.empty>.fendnav{opacity:1;pointer-events:auto}
#mc.zkclosed .fendnav{opacity:0!important;pointer-events:none!important}
.fz .fcov .cvf{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;transform-style:preserve-3d}
.fz .fcov .cvf img{filter:drop-shadow(0 8px 10px #000a)}
.fz .fcov .cvt{position:absolute;left:25%;right:8%;top:26%;display:flex;flex-direction:column;align-items:center;padding:8px 4px 9px;border-radius:12px;background:linear-gradient(#f8ead0,#ecd3a4);border:3px solid #6b3a18;box-shadow:0 0 0 2px #f0c470,0 4px 0 #3a1e0c,inset 0 -3px 0 #d8b47c;color:#5a2e12;font:900 30px/1.1 'M PLUS Rounded 1c',sans-serif;letter-spacing:.06em;transform:rotate(-2deg);text-shadow:0 2px 0 #fff6}
.fz .fcov .cvt small{font-size:12px;font-weight:800;letter-spacing:.3em;color:#3f7f9a;margin-bottom:2px}
.fz .fcov .cvt i{position:absolute;right:-10px;top:-12px;font-style:normal;font-size:12px;font-weight:900;color:#fff;background:#e0784a;border:2px solid #6b3a18;border-radius:10px;padding:1px 6px;transform:rotate(8deg);letter-spacing:0}
"""
rep("</style>\n<div id=\"pad\"",CSS+"</style>\n<div id=\"pad\"")
# pocket gloss variation per card
rep("""return`<div class="pocket${rr?' has':''}${rr&&bt>=7?' rhi':rr&&bt>=4?' rmid':''}">""","""return`<div class="pocket${rr?' has':''}${rr&&bt>=7?' rhi':rr&&bt>=4?' rmid':''}" style="--gx:${18+((i*37)%55)}%;--ga:${110+((i*13)%18)}deg">""")
rep("""cells.push(`<div class="pocket bk${has?' has':''}">""","""cells.push(`<div class="pocket bk${has?' has':''}" style="--gx:${18+((i*29)%55)}%;--ga:${66-((i*13)%18)}deg">""")
# last page next -> back cover (not shut)
rep("""<button class="fnext${pg===NP-1?' shut':''}" data-zkp="1"><img src="${FZ.bnext}" alt="${pg===NP-1?'しまう':'つぎ'}">${pg===NP-1?'<b>しまう</b>':''}</button>""","""<button class="fnext" data-zkp="1"><img src="${FZ.bnext}" alt="つぎ"></button>""")
# end nav in fsw
rep("""<div class="fsw" id="fsw"><div class="fstack"></div><div class="finside"></div>""","""<div class="fsw" id="fsw"><div class="fstack"></div><div class="finside"></div><div class="fendnav"><button data-zkp="-1"><img src="${FZ.bprev}" alt="もどる"></button><span class="fplate">うらびょうし</span><button data-zkp="1"><img src="${FZ.bnext}" alt="しまう"><b>しまう</b></button></div>""")
# openZk: last page -> end, end -> shut
rep("""if(dir>0&&pg>=NP&&$('fsw')){zkShut(true);return}""","""if(dir>0&&pg>=NP&&$('fsw')){if(S.zkPage>=NP)zkShut(false,true);else zkToEnd();return}""")
rep("""const d=dx<0?1:-1,np=S.zkPage+d;if(np>=0&&np<NP)openZk(np,d)}})}""","""const d=dx<0?1:-1,np=S.zkPage+d;if(np>=0&&np<=NP+1)openZk(np,d)}})}
function zkToEnd(){const NP=Math.ceil(FISH.length/9);if(S.zkBusy||S.zkShutting||!$('fsw'))return;zkFlip(NP,1,true);S.zkPage=NP}""")
# SE volumes
rep("""const sr=AC.createBufferSource(),gg=AC.createGain();sr.buffer=d;gg.gain.value=v;sr.connect(gg);gg.connect(AB.zse);sr.start()},""","""const sr=AC.createBufferSource(),gg=AC.createGain(),t=AC.currentTime,g=v*(ZSE_VOL[k]??0.3);sr.buffer=d;
    if(/^page_turn/.test(k)){const lp=AC.createBiquadFilter();lp.type='lowpass';lp.frequency.value=3000;lp.Q.value=0.4;gg.gain.setValueAtTime(g,t);gg.gain.setTargetAtTime(0.0001,t+0.3,0.06);sr.connect(lp);lp.connect(gg);sr.start(t);sr.stop(t+0.55)}
    else{gg.gain.value=g;sr.connect(gg);sr.start()}gg.connect(AB.zse)},""")
rep("const ZSE={buf:{}","/* 第5次：音量（いままでを 1 として） */\nconst ZSE_VOL={page_turn_1:.28,page_turn_2:.28,page_turn_3:.28,ring_tick:.12,book_open:.3,book_close:.35,book_put_away:.2,book_take_out:.3,card_slide_out:.25,card_slide_in:.22};\nconst ZSE={buf:{}")
rep("""function zkSettle(left){ZSE.play('ring_tick',0.35);""","""function zkSettle(left){ZSE.play('ring_tick',0.35);setTimeout(()=>ZSE.play('card_slide_in',0.28),30);""")
# reflections follow page angle
rep("""s.el.style.transform=`rotateY(${a}deg)`;""","""s.el.style.transform=`rotateY(${a}deg)`;s.el.style.setProperty('--gs',(a*0.9).toFixed(1)+'%');""")
# cover face
rep("""w.innerHTML=`<div class="fcov"><img class="out" src="${FZ2.cover}" alt="魚図鑑">""","""w.innerHTML=`<div class="fcov"><div class="out cvf"><img src="${ZKCOV5}" alt=""><b class="cvt"><small>かわのさかな</small>魚図鑑<i>なつやすみ</i></b></div>""")
rep("const ZKH=[16,38.5,61.5,84];","const ZKCOV5='"+cov+"';\nconst ZKH=[16,38.5,61.5,84];")
# open: tilted rise from below (matches put-away)
rep("""mc.animate([{transform:'translateY(105vh)'},{transform:'translateY(105vh)',offset:.2,easing:'cubic-bezier(.22,.55,.3,1)'},{transform:'translateY(-3px)',offset:.9},{transform:'translateY(0)'}],{duration:520});""","""mc.animate([{transform:'translateY(110vh) rotate(-7deg)'},{transform:'translateY(110vh) rotate(-7deg)',offset:.2,easing:'cubic-bezier(.22,.55,.3,1)'},{transform:'translateY(-3px) rotate(.4deg)',offset:.9},{transform:'translateY(0) rotate(0)'}],{duration:560});""")
# shut timeline
old=s[s.index("function zkShut(flip){"):s.index("/* めくり終わったシートは")]
new="""function zkShut(flip,fromEnd){if(S.zkShutting||S.zkBusy||!document.querySelector('#mc .fz'))return;if(S.zkFl)S.zkFl.finish();S.zkShutting=true;const NP=Math.ceil(FISH.length/9),mc=$('mc'),M2=$('modal');
  mc.classList.add('zkclosed');if(flip)zkFlip(NP,1,true);
  const c0=fromEnd?120:flip?560:500,ce=c0+600,sl=ce+420,SD=680;
  setTimeout(()=>{const c=zkCover(false);if(!c)return;c.style.transform='rotateY(-180deg)';
    c.animate([{transform:'rotateY(-180deg)'},{transform:'rotateY(-150deg)',offset:.3},{transform:'rotateY(-6deg)',offset:.92},{transform:'rotateY(0deg)'}],{duration:600,easing:'cubic-bezier(.5,0,.75,.45)',fill:'forwards'})},c0);
  setTimeout(()=>ZSE.play('book_close'),c0+380);
  setTimeout(()=>{const fz=document.querySelector('.fz');fz&&fz.animate([{transform:'none'},{transform:'translateY(3px) scale(.985)',offset:.4},{transform:'translateY(1px) scale(.993)'}],{duration:300,easing:'ease-out',fill:'forwards'})},ce);
  setTimeout(()=>{ZSE.play('book_put_away');mc.animate([{transform:'translateY(0) rotate(0)'},{transform:'translateY(-6px) rotate(-1deg)',offset:.15},{transform:'translateY(110vh) rotate(-7deg)'}],{duration:SD,easing:'cubic-bezier(.5,0,.8,.5)',fill:'forwards'});
    M2.animate([{backgroundColor:'rgba(10,20,13,.75)'},{backgroundColor:'rgba(10,20,13,0)'}],{duration:SD,easing:'ease-in',fill:'forwards'})},sl);
  setTimeout(()=>{if(flip||fromEnd||S.zkPage>=NP)S.zkPage=0;M2.classList.remove('show');[mc,M2].forEach(el=>el.getAnimations().forEach(an=>an.cancel()));mc.classList.remove('zkclosed');S.zkShutting=false;ui()},sl+SD+40)}
"""
s=s.replace(old,new)
open(p,'w',encoding='utf-8').write(s)
