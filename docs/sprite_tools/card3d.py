import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
NOISE="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .3 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")"
CSS=r"""
/* ---- カードの立体化：表・裏・紙の断面（6面ぶんの厚み）・左上からの光・コート/箔 ---- */
.flip{position:relative}
.flip .cshd{position:absolute;left:8%;right:8%;bottom:-10px;height:26px;border-radius:50%;background:radial-gradient(ellipse at 50% 50%,#000a,#0000 70%);filter:blur(4px);opacity:var(--so,.55);transform:scaleX(var(--ss,1));pointer-events:none}
.fin .face.front{position:relative;transform:translateZ(1.6px)}
.fin .face.back{transform:rotateX(180deg) translateZ(1.6px)}
.fin.yb .face.back{transform:rotateY(180deg) translateZ(1.6px)}
.fin .fc2{box-shadow:0 0 0 .5px #0003}
.fin .ply{position:absolute;inset:4px 0 0;border-radius:16px;pointer-events:none;background:#eadfc6;box-shadow:inset 0 0 0 1px #b8a57e}
.fin .ply:nth-of-type(2n){background:#dccfb0}
.fin .lit{position:absolute;inset:4px 0 0;border-radius:16px;pointer-events:none;z-index:8;
  background:linear-gradient(135deg,rgba(255,252,235,var(--lg,.1)) 0%,transparent 42%),
   linear-gradient(112deg,transparent calc(var(--lx,30%) - 14%),rgba(255,255,255,var(--sh,.1)) var(--lx,30%),transparent calc(var(--lx,30%) + 14%)),
   linear-gradient(rgba(20,12,0,var(--ld,.06)),rgba(20,12,0,var(--ld,.06)))}
.face.back .lit{background:linear-gradient(135deg,rgba(255,252,235,var(--lgb,.08)) 0%,transparent 42%),linear-gradient(rgba(0,0,10,var(--ldb,.08)),rgba(0,0,10,var(--ldb,.08)))}
.fin .lit::before{content:'';position:absolute;inset:0;border-radius:inherit;background:"""+NOISE+r""";mix-blend-mode:multiply;opacity:var(--pp,.16)}
.face.front:has(.fc2.t1,.fc2.t2) .lit{--sh:.06;--pp:.24}
.face.front:has(.fc2.t3,.fc2.t4) .lit{--sh:.22;--pp:.14}
.face.front:has(.fc2.t5,.fc2.t6) .lit{--sh:.3;--pp:.1}
.face.front:has(.fc2.t7,.fc2.t8,.fc2.t9,.fc2.t10,.fc2.t11) .lit{--sh:.34;--pp:.08}
.face.front:has(.fc2.t5,.fc2.t6,.fc2.t7,.fc2.t8,.fc2.t9,.fc2.t10,.fc2.t11) .lit::after{content:'';position:absolute;inset:0;border-radius:inherit;mix-blend-mode:color-dodge;opacity:var(--rb,.18);
  background:linear-gradient(118deg,transparent calc(var(--lx,30%) - 30%),#ff7ab8 calc(var(--lx,30%) - 16%),#ffe27a calc(var(--lx,30%) - 6%),#7affc8 var(--lx,30%),#7ab4ff calc(var(--lx,30%) + 8%),#d07aff calc(var(--lx,30%) + 18%),transparent calc(var(--lx,30%) + 30%))}
.face.front:has(.fc2.t7,.fc2.t8,.fc2.t9,.fc2.t10,.fc2.t11) .lit::after{--rb:.36}
.face.back .foil{position:absolute;inset:0;pointer-events:none;z-index:7;border-radius:16px;mix-blend-mode:color-dodge;opacity:.5;background:linear-gradient(112deg,transparent calc(var(--lx,30%) - 16%),#ffd98a calc(var(--lx,30%) - 3%),#fff3c8 var(--lx,30%),transparent calc(var(--lx,30%) + 16%))}
.fin .swp{position:absolute;inset:4px 0 0;border-radius:16px;pointer-events:none;z-index:9;overflow:hidden;opacity:0}
.fin .swp::before{content:'';position:absolute;top:-20%;bottom:-20%;width:40%;left:-60%;background:linear-gradient(100deg,transparent,#fffbe8cc 50%,transparent);transform:skewX(-14deg)}
.fin.shine1 .swp{opacity:1}.fin.shine1 .swp::before{animation:swp1 .75s cubic-bezier(.4,0,.3,1) forwards}
@keyframes swp1{to{left:130%}}
.modal.cdim::before{content:'';position:fixed;inset:0;background:#040a06;opacity:.5;pointer-events:none;z-index:-1;animation:cdim .5s ease-out}
@keyframes cdim{from{opacity:0}}
.fz .pocket.has>.pc{box-shadow:0 1px 0 #d6c8a6,0 1.5px 0 #a8946c,0 2px 2.5px #00000033}
"""
rep("</style>\n<div id=\"pad\"",CSS+"</style>\n<div id=\"pad\"")
rep("""function flipWrap(fi,front,reveal){return`<div class="flip"><div class="fin${reveal?' reveal':''}" id="fin"><div class="face front">${front}</div><div class="face back">${cardBack(fi)}</div></div></div>`}""",
"""function flipWrap(fi,front,reveal){return`<div class="flip"><i class="cshd"></i><div class="fin${reveal?' reveal':''}" id="fin">${[-1.2,-0.6,0,0.6,1.2].map(z=>`<i class="ply" style="transform:translateZ(${z}px)"></i>`).join('')}<div class="face front">${front}<i class="lit"></i><i class="swp"></i></div><div class="face back">${cardBack(fi)}<i class="foil"></i><i class="lit"></i></div></div></div>`}
/* 光：カードの向き（表の法線）から 左上の光で 明るさ・反射の位置を決める */
function cardLight(f){const fl=f.parentNode,L=[-0.5,-0.6,0.62];let last='';
  const tick=()=>{if(!f.isConnected)return;const t=getComputedStyle(f).transform;if(t!==last){last=t;let m;try{m=new DOMMatrix(t==='none'?undefined:t)}catch(e){m=new DOMMatrix()}
      const n=[m.m31,m.m32,m.m33],l=Math.hypot(...n)||1,d=(n[0]*L[0]+n[1]*L[1]+n[2]*L[2])/l,cl=(v,a,b)=>Math.max(a,Math.min(b,v));
      f.style.setProperty('--ld',cl(0.3-d*0.38,0,0.42).toFixed(3));f.style.setProperty('--ldb',cl(0.3+d*0.38,0,0.42).toFixed(3));
      f.style.setProperty('--lg',cl((d-0.45)*0.9,0,0.35).toFixed(3));f.style.setProperty('--lgb',cl((-d-0.45)*0.9,0,0.35).toFixed(3));
      f.style.setProperty('--lx',(35-(n[0]/l)*90-(n[1]/l)*60).toFixed(1)+'%');
      fl.style.setProperty('--ss',(0.55+0.45*Math.abs(n[2]/l)).toFixed(3));}
    requestAnimationFrame(tick)};tick()}""")
# light in zukan big card
rep("function bindFlip(nav,onUp){const f=$('fin');if(!f)return;","function bindFlip(nav,onUp){const f=$('fin');if(!f)return;cardLight(f);")
# bindFree: reveal + light + sounds + inertia cap
rep("""function bindFree(f){if(!f)return;f.parentNode.classList.add('free');let a=0,ax='X',sx=null,sy=null,base=0,mode='',h=[],done=false;""",
"""function bindFree(f){if(!f)return;f.parentNode.classList.add('free');let a=0,ax='Y',sx=null,sy=null,base=0,mode='',h=[],done=false,busy=false;cardLight(f);""")
rep("""  if(f.classList.contains('reveal')){f.classList.add('showback');setTimeout(()=>f.classList.remove('showback'),720)}
  f.addEventListener('animationend',e=>{if(e.target!==f)return;f.classList.remove('reveal');set(a)});
  f.addEventListener('pointerdown',e=>{if(done)return;""",
"""  if(f.classList.contains('reveal')){f.classList.remove('reveal');f.classList.add('yb','showback','drag');busy=true;const D=2100;
    /* 裏で出る → 持ち上がる → 側面を見せて表へ → 光が一度ながれる → 軽くゆれて止まる */
    const an=f.animate([{transform:'translateY(46px) scale(.8) rotateX(0deg) rotateY(180deg)',opacity:0},{transform:'translateY(30px) scale(.84) rotateX(0deg) rotateY(180deg)',opacity:1,offset:.12},
      {transform:'translateY(-8px) scale(1) rotateX(9deg) rotateY(182deg)',offset:.38,easing:'cubic-bezier(.45,0,.3,1)'},{transform:'translateY(-6px) scale(1) rotateX(11deg) rotateY(282deg)',offset:.6},
      {transform:'translateY(-2px) scale(1) rotateX(-2deg) rotateY(366deg)',offset:.78},{transform:'translateY(0) scale(1) rotateX(1deg) rotateY(357.5deg)',offset:.88},{transform:'translateY(0) scale(1) rotateX(0deg) rotateY(360deg)'}],{duration:D,easing:'linear'});
    setTimeout(()=>ZSE.play('card_slide_out',0.5),D*0.15);setTimeout(()=>f.classList.remove('showback'),D*0.58);
    setTimeout(()=>{f.classList.add('shine1');if(sfxOn()){bell(1760,0,0.03,0.9);bell(2637,0.09,0.024,1.1)}},D*0.8);
    an.onfinish=()=>{a=0;set(0);f.classList.remove('drag');busy=false;setTimeout(()=>f.classList.remove('shine1'),900)}}
  f.addEventListener('pointerdown',e=>{if(done||busy)return;""")
rep("""if(!mode&&Math.hypot(dx,dy)>8){mode=Math.abs(dx)>Math.abs(dy)?'Y':'X';""","""if(!mode&&Math.hypot(dx,dy)>8){mode=Math.abs(dx)>Math.abs(dy)?'Y':'X';ZSE.play('card_slide_out',0.22);""")
rep("""ex=Math.max(-900,Math.min(900,v*1.1*260))""","""ex=Math.max(-360,Math.min(360,v*1.1*200))""")
rep("""f.style.transitionDuration=(0.55+Math.abs(t-a)/720*0.6).toFixed(2)+'s';a=t}
    set(a);SFX.pop()};""","""f.style.transitionDuration=(0.6+Math.abs(t-a)/720*0.6).toFixed(2)+'s';a=t}
    set(a);ZSE.play('card_slide_in',0.25)};""")
rep("""b.onclick=e=>{e.stopPropagation();if(done)return;""","""b.onclick=e=>{e.stopPropagation();if(done||busy)return;""")
# put-away: tilt and slide down
old=s[s.index("function toZukan(f,ang){"):s.index("function showCard(")]
new="""function toZukan(f,ang){const rot=typeof ang==='number'?`rotateX(${ang}deg)`:ang;
  ZSE.play('card_slide_in',0.9);f.classList.remove('drag');f.style.transition='none';$('modal').classList.remove('cdim');
  const an=f.animate([{transform:rot},{transform:`translateY(-12px) rotateZ(-3deg) rotateX(-6deg) ${rot}`,offset:.22,easing:'cubic-bezier(.5,0,.85,.5)'},{transform:`translateY(115vh) rotateZ(-9deg) rotateX(16deg) ${rot}`}],{duration:720,fill:'forwards'});
  setTimeout(()=>{const fl=f.parentNode.querySelector('.cshd');fl&&fl.animate([{opacity:.55},{opacity:0}],{duration:300,fill:'forwards'})},80);
  an.onfinish=()=>{$('modal').classList.remove('show','bare');ui();const zb=$('zkBtn');zb.classList.remove('bump');void zb.offsetWidth;zb.classList.add('bump')};
}
"""
s=s.replace(old,new)
rep("function showCard(h,cls=''){","function showCard(h,cls=''){$('modal').classList.remove('cdim');")
rep("""'bare rc'+rr);bindFree($('fin'));""","""'bare rc'+rr);$('modal').classList.add('cdim');bindFree($('fin'));""")
open(p,'w',encoding='utf-8').write(s)
