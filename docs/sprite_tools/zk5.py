import sys,json
p=sys.argv[1];s=open(p,encoding='utf-8').read();PT=json.load(open('/home/user/t/zk5/parts.json'))
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("const ZKH=[16,38.5,61.5,84];","const FZ2="+json.dumps(PT)+";\nconst ZKH=[16,38.5,61.5,84];")
# 綴じ穴：縁だけ描いて 中は透ける（シートに mask で 本当の穴をあける）
rep("const zkHoles=()=>`<div class=\"fmargin\">${ZKH.map(y=>`<i style=\"top:${y}%\"></i>`).join('')}</div>`;",
"const zkHoles=()=>`<div class=\"fmargin\">${ZKH.map(y=>`<i style=\"top:${y}%\"></i>`).join('')}</div>`;\nconst ZKMASK=r=>ZKH.map(y=>`radial-gradient(circle 4.6px at ${r?'calc(100% - 12.5px)':'12.5px'} ${y}%,transparent 92%,#000 100%)`).join(',');")
# 最終ページでも「つぎ」を押せる（しまう）
rep("<button class=\"fnext\" data-zkp=\"1\" ${pg===NP-1?'disabled':''}><img src=\"${FZ.bnext}\" alt=\"つぎ\"></button>",
    "<button class=\"fnext${pg===NP-1?' shut':''}\" data-zkp=\"1\"><img src=\"${FZ.bnext}\" alt=\"${pg===NP-1?'しまう':'つぎ'}\">${pg===NP-1?'<b>しまう</b>':''}</button>")
# openZk：最後のページの先 → 閉じる
rep("function openZk(pg,dir){const NP=Math.ceil(FISH.length/9);M.id='';pg=Math.max(0,Math.min(NP-1,pg??(S.zkPage||0)));",
    "function openZk(pg,dir){const NP=Math.ceil(FISH.length/9);M.id='';if(dir>0&&pg>=NP&&$('fsw')){zkShut();return}pg=Math.max(0,Math.min(NP-1,pg??(S.zkPage||0)));")
# リングは 画像（手前＝素材の上半分のアーチ、奥＝上下反転して暗く）。位置は綴じ穴から計算
a=s.index("    <div class=\"frg back\">");b=s.index("<div class=\"fsw\" id=\"fsw\">",a)
s=s[:a]+"    <i class=\"fstitch\"></i><i class=\"fwear\"></i><div class=\"frg back\">${ZKH.map(()=>`<img class=\"rg\" src=\"${FZ2.ringF}\" alt=\"\">`).join('')}</div>\n    "+s[b:]
a=s.index("    <div class=\"frg front\">");b=s.index("${ftabs}",a)
s=s[:a]+"    <div class=\"frg front\">${ZKH.map(()=>`<img class=\"rg\" src=\"${FZ2.ringF}\" alt=\"\">`).join('')}</div>\n    "+s[b:]
rep("<div class=\"fsw\" id=\"fsw\"><div class=\"fstack\"></div><div class=\"fleft\"></div>","<div class=\"fsw\" id=\"fsw\"><div class=\"fstack\"></div><div class=\"finside\"></div><div class=\"fleft\"></div>")
rep("showCard(`<div class=\"fz${opening?' opening':''}\">","showCard(`<div class=\"fz\">")
rep("  zkFillLeft(pg-1);\n","  zkFillLeft(pg-1);zkRings();if(opening)zkCover(true);\n  if(window.ResizeObserver){S.zkRO?.disconnect();S.zkRO=new ResizeObserver(()=>{zkRings();if(!S.zkFl)zkFillLeft(S.zkPage-1)});S.zkRO.observe($('fsw'))}\n")
# ジオメトリと リング・表紙の処理
rep("/* めくり終わったシートは","""/* リングの位置を 綴じ穴の座標から決める（画面サイズが変わっても一致） */
function zkOff(el,anc){let x=0,y=0;while(el&&el!==anc){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent;if(el&&el!==anc){x+=el.clientLeft;y+=el.clientTop}}return[x,y]}
function zkRings(){const fz=document.querySelector('.fz'),lf=document.querySelector('#fsw>.fleaf');if(!fz||!lf)return;const be=fz.querySelector('.frbase'),bo=zkOff(be,fz),hs=[...lf.querySelectorAll('.fmargin i')];
  const put=(sel,flip)=>{const C=fz.querySelector(sel);[...C.querySelectorAll('.rg')].forEach((im,i)=>{const o=zkOff(hs[i],fz),hx=o[0]+hs[i].offsetWidth/2-C.offsetLeft,hy=o[1]+hs[i].offsetHeight/2-C.offsetTop,x0=bo[0]+be.offsetWidth*0.35-C.offsetLeft,w=(hx-x0)/0.93,hh=w*37/93;
    im.style.cssText=`left:${x0}px;width:${w}px;height:${hh}px;top:${flip?hy-hh*0.16:hy-hh*0.86}px`})};put('.frg.front',0);put('.frg.back',1)}
addEventListener('resize',()=>{if(document.querySelector('.fz'))zkRings()});
/* 表紙：ひらく（0.8秒）／とじる */
function zkCover(open){const fz=document.querySelector('.fz');if(!fz)return null;const w=document.createElement('div');w.className='fcovw';w.innerHTML=`<div class="fcov"><img class="out" src="${FZ2.cover}" alt="魚図鑑"><img class="in" src="${FZ2.inside}" alt=""></div>`;fz.appendChild(w);
  const c=w.firstChild;if(open){SFX.leather&&SFX.leather();const an=c.animate([{transform:'rotateY(0deg)'},{transform:'rotateY(-25deg)',offset:.25},{transform:'rotateY(-180deg)'}],{duration:800,easing:'cubic-bezier(.4,.1,.3,1)',fill:'forwards'});an.onfinish=()=>w.remove()}
  return c}
function zkShut(){if(S.zkFl)S.zkFl.finish();if(S.zkShutting)return;S.zkShutting=true;const NP=Math.ceil(FISH.length/9),last=S.zkPage;
  zkFlip(NP,1,true);
  setTimeout(()=>{const c=zkCover(false);if(!c)return;c.style.transform='rotateY(-180deg)';SFX.leather&&SFX.leather();
    c.animate([{transform:'rotateY(-180deg)'},{transform:'rotateY(-150deg)',offset:.25},{transform:'rotateY(-8deg)',offset:.9},{transform:'rotateY(0deg)'}],{duration:700,easing:'cubic-bezier(.55,0,.75,.4)',fill:'forwards'});
    setTimeout(()=>{SFX.thud&&SFX.thud()},700)},1200);
  setTimeout(()=>{S.zkShutting=false;S.zkPage=0;$('modal').classList.remove('show');ui()},2400)}
/* めくり終わったシートは""")
# zkFlip：しまう時（下に ページがない → 裏表紙の内側が見える）、軸＝綴じ穴の中心
rep("function zkFlip(np,dir){if(S.zkFl)S.zkFl.finish();","function zkFlip(np,dir,shut){if(S.zkFl)S.zkFl.finish();")
rep("  if(dir>0){openZk(np);fsw=$('fsw');zkFillLeft(fromPg-1)}else zkFillLeft(np-1);",
    "  if(shut){fsw.classList.add('empty');zkFillLeft(fromPg-1)}else if(dir>0){openZk(np);fsw=$('fsw');zkFillLeft(fromPg-1)}else zkFillLeft(np-1);")
rep("  const AX=10,N=7,","  const hz=old.querySelector('.fmargin i'),AX=hz?hz.offsetLeft+hz.parentNode.offsetLeft+hz.offsetWidth/2:12.5,N=7,")
rep("const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,DUR=760,","const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,DUR=shut?700:760,")
rep("if(dir<0)openZk(np);else{zkFillLeft(np-1);root.remove();if(shd)shd.style.opacity=0}};",
    "if(shut){zkFillLeft(fromPg);root.remove();if(shd)shd.style.opacity=0}else if(dir<0)openZk(np);else{zkFillLeft(np-1);root.remove();if(shd)shd.style.opacity=0}};")
rep("el.style.cssText=`left:${10-G.W}px;","const hz=document.querySelector('#fsw>.fleaf .fmargin i'),AX=hz?hz.offsetLeft+hz.parentNode.offsetLeft+hz.offsetWidth/2:12.5;el.style.cssText=`left:${2*AX-G.W}px;")
# 効果音
rep("const SFX={\n","const SFX={\n  leather:()=>{nz(0.55,{v:0.05,f:650,q:0.7,a:0.12});nz(0.35,{v:0.03,f:1500,q:0.6,t0:0.15,a:0.08})},\n  thud:()=>{nz(0.28,{v:0.32,f:130,q:0.8,type:'lowpass',a:0.004});nz(0.07,{v:0.07,f:900,q:1,a:0.003})},\n")
css=r'''
/* ---- ずかん 第3次：穴・リング画像・表紙・質感 ---- */
.fz .fleaf{-webkit-mask-image:MASKL;mask-image:MASKL;-webkit-mask-composite:source-in;mask-composite:intersect}
.fz .fleaf.rev{-webkit-mask-image:MASKR;mask-image:MASKR;background:url(PAPER2) center/100% 100%}
.fz .fmargin{top:-10px;bottom:-10px;left:-10px;width:24px}
.fz .fleaf.rev .fmargin{right:-10px}
.fz .fmargin i{left:7px;background:radial-gradient(circle,transparent 4.3px,#6a5536 4.7px,#cdbb92 5.2px,#fff7e4 5.6px,transparent 6.2px);box-shadow:none}
.fz .fleaf.rev .fmargin i{left:auto;right:7px}
.fz .fleaf::before{content:'';position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 70% 50% at 30% 20%,#fff5,transparent 70%),radial-gradient(ellipse 60% 40% at 85% 88%,#9a743a1f,transparent 70%),radial-gradient(ellipse 30% 25% at 70% 40%,#b08a5014,transparent 70%)}
.fz .frg .rg{position:absolute;margin:0;pointer-events:none}
.fz .frg.back .rg{transform:scaleY(-1);filter:brightness(.55) saturate(.8)}
.fz .frg.front{filter:drop-shadow(1px 3px 2px #000a)}
.fz .frbase{background:url(BAR) center top/100% auto repeat-y;width:12px;box-shadow:2px 0 4px #000a,inset 0 0 0 1px #2a1a0666}
.fz .fstitch{position:absolute;inset:-7px;border:1.6px dashed #e0c48a8c;border-radius:5px;pointer-events:none;z-index:0;filter:drop-shadow(0 1px 0 #0008)}
.fz .fwear{position:absolute;inset:-14px;pointer-events:none;z-index:0;border-radius:6px;background:radial-gradient(circle at 0 0,#f0c99044,transparent 34px),radial-gradient(circle at 100% 100%,#f0c99033,transparent 40px),radial-gradient(circle at 0 100%,#f0c99033,transparent 34px),radial-gradient(ellipse 120% 60% at 50% 50%,transparent 70%,#00000040)}
.fz .fspine{background:linear-gradient(90deg,#0008,transparent 18%,#ffffff12 40%,transparent 55%,#0006 80%,#000a),url(LEATHER) left center/212px 100%}
.fz .fplate{white-space:nowrap;font-size:13px;padding:11px 4px;letter-spacing:0}
.fz .fnext.shut{position:relative}.fz .fnext.shut img{filter:hue-rotate(-20deg) saturate(.8) brightness(.95)}
.fz .fnext.shut b{position:absolute;inset:auto 0 -2px;font-size:10px;color:#3a2410;text-shadow:0 1px 0 #fff8;white-space:nowrap}
.fz .finside{position:absolute;inset:-4px;background:url(INSIDE) center/100% 100%;opacity:0;pointer-events:none;z-index:0;border-radius:4px}
.fz .fsw.empty>.fleaf,.fz .fsw.empty>.fstack{visibility:hidden}.fz .fsw.empty>.finside{opacity:1}
.fz .fleft:not(:empty){box-shadow:-2px 2px 0 #d2bf94,-4px 4px 0 #a89468,-6px 6px 6px #0006}
.fz .fcovw{position:absolute;inset:-16px -14px -16px -16px;perspective:1500px;perspective-origin:0 50%;z-index:20;pointer-events:none}
.fz .fcov{position:absolute;inset:0;transform-origin:0 50%;transform-style:preserve-3d}
.fz .fcov img{position:absolute;inset:0;width:100%;height:100%;backface-visibility:hidden;-webkit-backface-visibility:hidden;filter:drop-shadow(0 8px 10px #000a)}
.fz .fcov img.in{transform:rotateY(180deg) scaleX(-1) rotateY(0);transform:rotateY(180deg)}
'''
IM=json.loads(s[s.index("const FZ=")+9:s.index(";\nconst ZKIMG=")])
ML=",".join(f"radial-gradient(circle 4.6px at 12.5px {y}%,transparent 92%,#000 100%)" for y in (16,38.5,61.5,84))
MR=",".join(f"radial-gradient(circle 4.6px at calc(100% - 12.5px) {y}%,transparent 92%,#000 100%)" for y in (16,38.5,61.5,84))
for k,v in {'MASKL':ML,'MASKR':MR}.items():css=css.replace(k,v)
for k,v in {'url(BAR)':'url('+PT['bar']+')','url(PAPER2)':'url('+PT['paper']+')','url(INSIDE)':'url('+PT['inside']+')','url(LEATHER)':'url('+IM['leather']+')'}.items():css=css.replace(k,v)
i=s.rindex("</style>",0,s.index("const ZKH="));s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
