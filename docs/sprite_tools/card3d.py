# カードの 3D（厚み・側面）と 角度に連動する光・箔・ホロ
import base64,sys
p=sys.argv[1];s=open(p,encoding='utf8').read()
def b64(k):return 'data:image/webp;base64,'+base64.b64encode(open(f'/home/user/t/foil/{k}.webp','rb').read()).decode()
M={k:b64(k) for k in ['base','baseA','baseB','gold','goldA','goldB','back','backA','backB']}

# 1) flipWrap
old=s[s.find('function flipWrap('):]
old=old[:old.find('\n')]
new=("function flipWrap(fi,front,reveal){return`<div class=\"flip\"><i class=\"cshd\"></i><div class=\"fin${reveal?' reveal':''}\" id=\"fin\">"
 "<div class=\"face front\">${front}<i class=\"cf pp\"></i><i class=\"cf ho\"></i><i class=\"cf fo\"></i><i class=\"cf fx\"></i><i class=\"cf bA\"></i><i class=\"cf bB\"></i><i class=\"cf gl\"></i><i class=\"cf sh\"></i><i class=\"cf rim\"></i><i class=\"swp\"></i></div>"
 "<div class=\"face back\">${cardBack(fi)}<i class=\"cf pp\"></i><i class=\"cf fo\"></i><i class=\"cf bA\"></i><i class=\"cf bB\"></i><i class=\"cf gl\"></i><i class=\"cf sh\"></i><i class=\"cf rim\"></i></div></div></div>`}")
assert s.count(old)==1;s=s.replace(old,new)

# 2) cardLight
i=s.find('function cardLight(f)');j=s.find('function bindFlip(')
assert i>0 and j>i
light=r'''function cardLight(f){fxFoil();const fl=f.parentNode,S3=Math.SQRT1_2,nz=v=>{const l=Math.hypot(...v)||1;return v.map(x=>x/l)};
  const L=nz([-0.42,-0.62,0.66]),H=nz([L[0],L[1],L[2]+1]),cl=(v,a,b)=>Math.max(a,Math.min(b,v));let last='',sides=[];
  const fr=f.querySelector('.face.front'),bk=f.querySelector('.face.back');
  /* 側面：角の丸みに合わせて 細い帯を ならべる（厚みは カード幅の 0.55%） */
  const edge=()=>{const W=f.offsetWidth,Hh=f.offsetHeight;if(!W||!Hh)return;sides.forEach(e=>e.el.remove());sides=[];
    const th=Math.max(1.2,W*0.0055),r=W*0.0358;f.style.setProperty('--th',th.toFixed(2)+'px');
    const add=(x0,y0,x1,y1,nx,ny)=>{const len=Math.hypot(x1-x0,y1-y0)+0.6,el=document.createElement('i');el.className='sd';
      el.style.cssText=`width:${len.toFixed(2)}px;left:${((x0+x1)/2-len/2).toFixed(2)}px;top:${((y0+y1)/2-th/2).toFixed(2)}px;transform:rotateZ(${(Math.atan2(y1-y0,x1-x0)*180/Math.PI).toFixed(2)}deg) rotateX(90deg)`;
      f.insertBefore(el,fr);sides.push({el,nx,ny})};
    add(r,0,W-r,0,0,-1);add(W,r,W,Hh-r,1,0);add(W-r,Hh,r,Hh,0,1);add(0,Hh-r,0,r,-1,0);
    [[r,r,180],[W-r,r,270],[W-r,Hh-r,0],[r,Hh-r,90]].forEach(([cx,cy,a0])=>{const N=6;for(let k=0;k<N;k++){const a=(a0+90*k/N)*Math.PI/180,b=(a0+90*(k+1)/N)*Math.PI/180,m=(a+b)/2;
      add(cx+r*Math.cos(a),cy+r*Math.sin(a),cx+r*Math.cos(b),cy+r*Math.sin(b),Math.cos(m),Math.sin(m))}});last=''};
  edge();if(window.ResizeObserver){const ro=new ResizeObserver(()=>{if(!f.isConnected){ro.disconnect();return}edge()});ro.observe(f)}
  const put=(el,v)=>{for(const k in v)el.style.setProperty(k,v[k])};
  /* 面ごとの 光：ハイライトの位置・強さ、箔の明暗、凹凸の向き、縁の反射 */
  const face=(el,lc,hc)=>{const hz=Math.max(hc[2],0.05),gi=Math.pow(cl((hc[2]-0.8)/0.2,0,1),1.6),d=lc[2],k=(-lc[0]-lc[1])*S3,ka=Math.abs(k)*0.75,
      lt=a=>`rgba(255,250,228,${a.toFixed(3)})`,dk=a=>`rgba(46,28,6,${a.toFixed(3)})`;
    put(el,{'--gx':cl(50+hc[0]/hz*110,-80,180).toFixed(1)+'%','--gy':cl(50+hc[1]/hz*110,-80,180).toFixed(1)+'%','--gi':gi.toFixed(3),
      '--fd':(0.1+0.32*(1-gi)).toFixed(3),'--sd':cl((0.6-d)*0.4,0,0.26).toFixed(3),
      '--cA':k>0?lt(ka):dk(ka*0.8),'--cB':k>0?dk(ka*0.8):lt(ka),
      '--ra':(Math.atan2(lc[0],-lc[1])*180/Math.PI).toFixed(1)+'deg','--rk':cl(0.28+0.9*(1-Math.abs(hc[2]))+gi*0.3,0,1).toFixed(3)})};
  const tick=()=>{if(!f.isConnected)return;const t=getComputedStyle(f).transform;
    if(t!==last){last=t;let m;try{m=new DOMMatrix(t==='none'?undefined:t)}catch(e){m=new DOMMatrix()}
      const s1=Math.hypot(m.m11,m.m12,m.m13)||1,s2=Math.hypot(m.m21,m.m22,m.m23)||1,s3=Math.hypot(m.m31,m.m32,m.m33)||1;
      const loc=v=>[(m.m11*v[0]+m.m12*v[1]+m.m13*v[2])/s1,(m.m21*v[0]+m.m22*v[1]+m.m23*v[2])/s2,(m.m31*v[0]+m.m32*v[1]+m.m33*v[2])/s3];
      const Lc=loc(L),Hc=loc(H),yb=f.classList.contains('yb'),B=v=>yb?[-v[0],v[1],-v[2]]:[v[0],-v[1],-v[2]];
      if(fr)face(fr,Lc,Hc);if(bk)face(bk,B(Lc),B(Hc));
      /* 側面：光の向きで 明るさ、反射の角度で 細い光 */
      for(const sd of sides){const dd=sd.nx*Lc[0]+sd.ny*Lc[1],hh=sd.nx*Hc[0]+sd.ny*Hc[1],v=cl(0.5+0.5*Math.max(0,dd)+0.5*Math.pow(Math.max(0,hh),8),0.35,1.15);
        sd.el.style.backgroundColor=`rgb(${Math.round(cl(226*v,0,255))},${Math.round(cl(214*v,0,255))},${Math.round(cl(188*v,0,255))})`}
      fl.style.setProperty('--ss',(0.55+0.45*Math.abs(m.m33/s3)).toFixed(3))}
    requestAnimationFrame(tick)};tick()}
'''
s=s[:i]+light+s[j:]

# 3) CSS
css=r'''
/* ==== カードの 3D：表・裏・側面を 1まいの うすい カードに（2026/12 指示書） ==== */
.fin{--th:2px;--cr:3.58%/2.565%}
.fin>.face{border-radius:var(--cr);overflow:hidden;box-shadow:none}
.fin>.face.front{position:relative;transform:translateZ(calc(var(--th)/2))}
.fin>.face.back{position:absolute;inset:0!important;border:0!important;transform:rotateX(180deg) translateZ(calc(var(--th)/2))}
.fin.yb>.face.back{transform:rotateY(180deg) translateZ(calc(var(--th)/2))}
.fin .face .fc2.tc{border-radius:0;box-shadow:none;margin:0!important}
.fin .sd{position:absolute;height:var(--th);pointer-events:none;background:#e2d6bc}
.fin .tc .tcsh{display:none}
.fin .tc.t11 .tcfx{animation:none;background-position:var(--gx,50%) 50%}
.fin .cf{position:absolute;inset:0;pointer-events:none;border-radius:inherit;--m:none}
.fin .cf.fo,.fin .cf.fx,.fin .cf.bA,.fin .cf.bB{-webkit-mask-size:100% 100%;mask-size:100% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}
/* 紙：ごく細かい 紙目 */
.fin .cf.pp{opacity:var(--pk,.12);mix-blend-mode:multiply;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='1.1' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .42 0 0 0 0 .37 0 0 0 0 .28 0 0 0 .5 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E") 0 0/160px 160px}
/* コート：光源の 映りこみ（角度で 位置と 強さが かわる） */
.fin .cf.gl{opacity:calc(var(--gi,0)*var(--gk,.15));mix-blend-mode:screen;background:radial-gradient(circle at var(--gx,20%) var(--gy,10%),#fffdf6 0,#fffaeacc 5%,#fff6dc66 14%,#fff4d824 30%,#0000 52%)}
/* うら がわに むくと すこし くらく */
.fin .cf.sh{background:#0b0a12;opacity:var(--sd,0)}
/* 縁：光の がわが 細く ひかる */
.fin .cf.rim{padding:1.1px;opacity:var(--rk,.3);background:linear-gradient(var(--ra,330deg),#0000 35%,#fff7dc 92%);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}
/* 箔：光が あたると あかるく、はずれると おちついた 金に */
.fin .cf.fo,.fin .cf.fx{mix-blend-mode:overlay;opacity:var(--fk,.5);
  background:radial-gradient(ellipse 70% 48% at var(--gx,20%) var(--gy,10%),#fffef6 0,#ffeebbe6 18%,#ffd98a66 38%,#0000 62%),linear-gradient(115deg,#0000 0,#fff4cc33 calc(var(--gx,20%) - 4%),#0000 calc(var(--gx,20%) + 14%)),linear-gradient(rgba(34,20,0,calc(var(--fd,.3)*var(--fdk,1))),rgba(34,20,0,calc(var(--fd,.3)*var(--fdk,1))))}
.fin .cf.bA{background:var(--cA,#0000);opacity:var(--bk,.6)}.fin .cf.bB{background:var(--cB,#0000);opacity:var(--bk,.6)}
.fin .face.front .cf.fo{-webkit-mask-image:url(@@base);mask-image:url(@@base)}
.fin .face.front .cf.bA{-webkit-mask-image:url(@@baseA);mask-image:url(@@baseA)}
.fin .face.front .cf.bB{-webkit-mask-image:url(@@baseB);mask-image:url(@@baseB)}
.fin .face.front:has(.tc.gd) .cf.fo{-webkit-mask-image:url(@@gold);mask-image:url(@@gold)}
.fin .face.front:has(.tc.gd) .cf.bA{-webkit-mask-image:url(@@goldA);mask-image:url(@@goldA)}
.fin .face.front:has(.tc.gd) .cf.bB{-webkit-mask-image:url(@@goldB);mask-image:url(@@goldB)}
.fin .face.front .cf.fx{display:none}
.fin .face.back .cf.fo{-webkit-mask-image:url(@@back);mask-image:url(@@back);--fk:.95}
.fin .face.back .cf.bA{-webkit-mask-image:url(@@backA);mask-image:url(@@backA)}
.fin .face.back .cf.bB{-webkit-mask-image:url(@@backB);mask-image:url(@@backB)}
.fin .face.back{--gk:.22;--pk:.16;--bk:.7}
/* ホロ：イラストの まどに 虹（SSR から） */
.fin .cf.ho{display:none;left:8.05%;top:14.5%;width:85.65%;height:41.8%;inset:auto;border-radius:0;mix-blend-mode:color-dodge;opacity:calc(var(--hk,0)*(0.07 + var(--gi,0)*0.5));
  background:repeating-linear-gradient(118deg,#ff7aa8 0,#ffd27a 4%,#8affc4 8%,#7ab8ff 12%,#c68aff 16%,#ff7aa8 20%) var(--gx,30%) var(--gy,30%)/260% 260%,repeating-linear-gradient(28deg,#fff2 0 1px,#0000 1px 5px)}
/* レアリティごとの 質感 */
.fin .face.front{--gk:.2;--fk:.4;--pk:.2;--bk:.4;--hk:0}
.fin .face.front:has(.tc.t3,.tc.t4){--gk:.34;--fk:.58;--pk:.15;--bk:.5}
.fin .face.front:has(.tc.t5,.tc.t6){--gk:.44;--fk:.8;--pk:.11;--bk:.65}
.fin .face.front:has(.tc.t7,.tc.t8){--gk:.46;--fk:.85;--pk:.09;--bk:.7;--hk:.55}
.fin .face.front:has(.tc.t9){--gk:.48;--fk:.92;--pk:.08;--bk:.75;--hk:.65}
.fin .face.front:has(.tc.t10){--gk:.48;--fk:1;--pk:.08;--bk:.9;--hk:.45;--fdk:1.5}
.fin .face.front:has(.tc.t11){--gk:.5;--fk:1;--pk:.07;--bk:.85;--hk:.95;--fdk:1.2}
.fin .face.front:has(.tc.t7,.tc.t8,.tc.t9,.tc.t10,.tc.t11) .cf.ho{display:block}
/* UR：多色の 反射 ／ GOD：虹の 箔 */
.fin .face.front:has(.tc.t9) .cf.fo,.fin .face.front:has(.tc.t9) .cf.fx{background:radial-gradient(ellipse 70% 48% at var(--gx,20%) var(--gy,10%),#fffef6 0,#ffe6f2d0 16%,#bff3ffa0 30%,#e2c8ff55 44%,#0000 62%),linear-gradient(rgba(34,20,0,var(--fd,.3)),rgba(34,20,0,var(--fd,.3)))}
.fin .face.front:has(.tc.t11) .cf.fo,.fin .face.front:has(.tc.t11) .cf.fx{background:radial-gradient(ellipse 75% 52% at var(--gx,20%) var(--gy,10%),#fffef8 0,#fff6f8c0 12%,#0000 50%),repeating-linear-gradient(118deg,#ff8aa8 0,#ffe08a 5%,#9affc8 10%,#8ac4ff 15%,#d49aff 20%,#ff8aa8 25%) var(--gx,30%) var(--gy,30%)/240% 240%,linear-gradient(rgba(34,20,0,var(--fd,.3)),rgba(34,20,0,var(--fd,.3)))}
'''
for k,v in M.items():css=css.replace('url(@@'+k+')','url("'+v+'")')
# fx frames: foil masked by the frame image itself
fxjs=r'''
/* ランクの わく（金の かざり）にも 箔：わくの 画像そのものを マスクに */
let FXFOIL=0;const fxFoil=()=>{if(FXFOIL)return;FXFOIL=1;const st=document.createElement('style');let h='';TC_TIER.forEach((k,t)=>{const u=CARD_ART.fx[k];if(u&&t)h+=`.fin .face.front:has(.tc.t${t}.hasfx) .cf.fx{display:block;-webkit-mask-image:url("${u}");mask-image:url("${u}")}`});st.textContent=h;document.head.appendChild(st)};
'''
anchor='</style>\n</head>'
assert s.count(anchor)==1;s=s.replace(anchor,css+anchor)
a2='function flipWrap('
s=s.replace(a2,fxjs.strip()+'\n'+a2,1)
open(p,'w',encoding='utf8').write(s)
print('ok')
