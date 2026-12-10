import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
a=s.index("function openZk(pg,dir){");b=s.index("function openPc(",a)
NEW=r'''const ZKH=[16,38.5,61.5,84];/* リングと綴じ穴の たての位置（%） */
const zkHoles=()=>`<div class="fmargin">${ZKH.map(y=>`<i style="top:${y}%"></i>`).join('')}</div>`;
function zkLeaf(pg){const{got,all,uq}=rkCount(),NP=Math.ceil(FISH.length/9);
  const ids=[...Array(9).keys()].map(k=>pg*9+k).filter(i=>i<FISH.length);const done9=ids.every(i=>save.c[FISH[i].n]);const zs=[...new Set(ids.map(i=>ZONES[zoneIdx(i)].n))].join('・');
  const head=`<span>No.${String(ids[0]+1).padStart(2,'0')}〜${String(ids[ids.length-1]+1).padStart(2,'0')}</span><span>${zs}</span>`;
  const inner=`<div class="page">${[...Array(9).keys()].map(k=>{const i=pg*9+k;const rr=i<FISH.length&&save.c[FISH[i].n];return`<div class="pocket${rr?' has':''}${rr&&(rr.bt||FISH[i].r)>=5?' rare':''}">${i<FISH.length?pcard(i):''}<i class="vin"></i></div>`}).join('')}</div>${done9?'<div class="pgdone">コンプリート！</div>':''}`;
  const pct=Math.round((known()+got+uq)/(FISH.length+all+FISH.length-1)*100);
  return`<div class="fleaf">${zkHoles()}<div class="fbody"><img class="ftitle" src="${FZ.title}" alt="かわのさかな 魚図鑑">
    <div class="fst">${[['しゅるい',known(),FISH.length,'#3f8fd0'],['カード',got,all,'#5aa83a'],['ユニーク',uq,FISH.length-1,'#a070c0']].map(([n,v,m,c])=>`<div><small>${n}</small><b>${v}<span>/${m}</span></b><i><u style="width:${Math.round(v/m*100)}%;background:${c}"></u></i></div>`).join('')}</div>
    <div class="frow"><span class="fribbon">${head}</span><span class="fctag">コレクション ${pct}%</span></div>
    <div class="binder">${inner}</div>
    <div class="fnav"><button class="fprev" data-zkp="-1" ${pg===0?'disabled':''}><img src="${FZ.bprev}" alt="まえ"></button><span class="fplate">${pg+1} / ${NP} ページ</span><button class="fnext" data-zkp="1" ${pg===NP-1?'disabled':''}><img src="${FZ.bnext}" alt="つぎ"></button></div></div></div>`}
/* シートのうら：カードの うら面（左右は かがみ にならないよう 列を入れかえ、綴じ穴は右がわ） */
function zkLeafBack(pg,gr,W,H){const cells=[];for(let r=0;r<3;r++)for(let c=2;c>=0;c--){const i=pg*9+r*3+c;const has=i<FISH.length&&save.c[FISH[i].n];cells.push(`<div class="pocket bk${has?' has':''}">${has?`<div class="face back sbk">${cardBack(i)}</div>`:''}<i class="vin"></i></div>`)}
  return`<div class="fleaf rev" style="width:${W}px;height:${H}px">${zkHoles()}<div class="binder" style="position:absolute;top:${gr.t}px;left:${W-gr.l-gr.w}px;width:${gr.w}px;height:${gr.h}px"><div class="page">${cells.join('')}</div></div></div>`}
function openZk(pg,dir){const NP=Math.ceil(FISH.length/9);M.id='';pg=Math.max(0,Math.min(NP-1,pg??(S.zkPage||0)));
  if(dir&&$('fsw')&&$('modal').classList.contains('show')&&pg!==S.zkPage){zkFlip(pg,dir);return}
  S.zkPage=pg;const opening=!$('modal').classList.contains('show');
  const ftabs=[...Array(NP).keys()].map(i=>`<button class="ftab${i===pg?' on':''}" data-zkgo="${i}" style="top:${118+i*50}px"><img src="${FZ['tab'+(i%3+1)]}" alt="${i+1}"></button>`).join('');
  const ring=k=>`<svg class="rg" style="top:${k}%" viewBox="0 0 44 26" aria-hidden="true"><defs><linearGradient id="rgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2b8"/><stop offset=".35" stop-color="#e2b850"/><stop offset=".7" stop-color="#9a6e1c"/><stop offset="1" stop-color="#5a3c0c"/></linearGradient></defs>`;
  showCard(`<div class="fz${opening?' opening':''}"><div class="fspine"></div><div class="frbase"></div>
    <div class="frg back">${ZKH.map(k=>ring(k)+'<path d="M3 13 A19 9 0 0 0 41 13" stroke="#2a1a08" stroke-width="4.2" fill="none" opacity=".55"/><path d="M3 13 A19 9 0 0 0 41 13" stroke="url(#rgg)" stroke-width="3" fill="none" filter="brightness(.7)"/></svg>').join('')}</div>
    <div class="fsw" id="fsw"><div class="fstack"></div><div class="fleft"></div>${zkLeaf(pg)}<div class="fshd"></div></div>
    <div class="frg front">${ZKH.map(k=>ring(k)+'<path d="M3 13 A19 9 0 0 1 41 13" stroke="#2a1a08" stroke-width="4.4" fill="none" opacity=".6"/><path d="M3 13 A19 9 0 0 1 41 13" stroke="url(#rgg)" stroke-width="3" fill="none"/><path d="M8 8.5 A17 7 0 0 1 30 5.5" stroke="#fffbe0" stroke-width=".9" fill="none" opacity=".85"/></svg>').join('')}</div>
    ${ftabs}<img class="fcorner a" src="${FZ.corner2}" alt=""><img class="fcorner b" src="${FZ.corner2}" alt=""></div>
    <button class="fclose" data-close>とじる</button>`,'fzcard');
  zkFillLeft(pg-1);
  if(S.zkBack!=null){const el=document.querySelector(`.fz .fleaf .pocket [data-zkc="${S.zkBack}"]`);S.zkBack=null;if(el){el.classList.add('backin')}}
  const bd=$('fsw');let sx=null;bd.addEventListener('pointerdown',e=>{sx=e.clientX});bd.addEventListener('pointerup',e=>{if(sx==null)return;const dx=e.clientX-sx;sx=null;if(Math.abs(dx)>45){S.zkSwipe=true;setTimeout(()=>S.zkSwipe=false,50);const d=dx<0?1:-1,np=S.zkPage+d;if(np>=0&&np<NP)openZk(np,d)}})}
/* めくり終わったシートは 左がわ（綴じ穴より左）に うら向きで かさなる */
function zkGeom(){const lf=document.querySelector('#fsw>.fleaf');if(!lf)return null;const bd=lf.querySelector('.binder');return{W:lf.offsetWidth,H:lf.offsetHeight,gr:{t:bd.offsetTop+bd.parentNode.offsetTop,l:bd.offsetLeft+bd.parentNode.offsetLeft,w:bd.offsetWidth,h:bd.offsetHeight}}}
function zkFillLeft(lp){const el=document.querySelector('#fsw>.fleft'),G=zkGeom();if(!el||!G)return;el.style.cssText=`left:${10-G.W}px;width:${G.W}px;height:${G.H}px`;el.innerHTML=lp>=0?zkLeafBack(lp,G.gr,G.W,G.H)+'<i class="fgut"></i>':''}
/* ページめくり：左の綴じ穴を軸に、シートを たての帯に分けて しならせる */
function zkFlip(np,dir){if(S.zkFl)S.zkFl.finish();
  let fsw=$('fsw');const old=fsw.querySelector('.fleaf'),W=old.offsetWidth,H=old.offsetHeight,bd=old.querySelector('.binder'),gr={t:bd.offsetTop+bd.parentNode.offsetTop,l:bd.offsetLeft+bd.parentNode.offsetLeft,w:bd.offsetWidth,h:bd.offsetHeight};
  const fromPg=S.zkPage,leafPg=dir>0?fromPg:np,front=(dir>0?old.outerHTML:zkLeaf(np)).replace(/ id="[^"]*"/g,''),back=zkLeafBack(leafPg,gr,W,H);
  if(dir>0){openZk(np);fsw=$('fsw');zkFillLeft(fromPg-1)}else zkFillLeft(np-1);
  SFX.sheet&&SFX.sheet();
  const AX=10,N=7,sw=(W-AX)/N,wt=[...Array(N).keys()].map(i=>Math.pow(i/(N-1),1.7)),ws=wt.reduce((a,b)=>a+b,0);
  const root=document.createElement('div');root.className='flf';root.style.cssText=`left:${AX}px;width:${W-AX}px;height:${H}px`;
  let par=root;const st=[];
  for(let i=0;i<N;i++){const d=document.createElement('div');d.className='fs';d.style.cssText=`left:${i?sw:0}px;width:${sw+0.6}px;height:${H}px`;
    d.innerHTML=`<div class="ff"><div class="fc" style="left:${-(AX+i*sw)}px;width:${W}px;height:${H}px">${front}</div><i class="fsh"></i></div><div class="fbk"><div class="fc" style="left:${-(W-AX-(i+1)*sw)}px;width:${W}px;height:${H}px">${back}</div><i class="fsh"></i></div>`;
    par.appendChild(d);st.push({el:d,f:d.firstChild.lastChild,b:d.lastChild.lastChild});par=d}
  fsw.appendChild(root);const shd=fsw.querySelector('.fshd');
  const ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,DUR=760,t0=performance.now();
  const frame=p=>{const q=dir>0?p:1-p,th=-180*ease(Math.max(0,Math.min(1,(q-0.06)/0.94))),c=-62*Math.sin(Math.PI*q)*(q<0.55?1:1-(q-0.55)/0.45*1.7);
    let phi=0,tip=AX;st.forEach((s,i)=>{const a=i?c*wt[i]/ws:th+c*wt[0]/ws;phi+=a;s.el.style.transform=`rotateY(${a}deg)`;const r=phi*Math.PI/180,cs=Math.cos(r);tip+=sw*cs;
      const glare=Math.max(0,Math.sin(-r*1.6))*0.28,dk=(1-cs)*0.22;s.f.style.background=`linear-gradient(90deg,rgba(255,255,255,${glare}),rgba(255,255,255,${glare*0.3}) 60%,rgba(20,10,0,${dk}))`;
      s.b.style.background=`linear-gradient(270deg,rgba(255,255,255,${glare*0.6}),rgba(20,10,0,${(1+cs)*0.22}))`});
    const sa=0.42*Math.sin(Math.PI*q);shd.style.opacity=1;shd.style.background=tip>AX?`linear-gradient(90deg,rgba(30,15,0,0) ${Math.max(0,tip-30)}px,rgba(30,15,0,${sa}) ${tip}px,rgba(30,15,0,${sa*0.4}) ${tip+18}px,rgba(30,15,0,0) ${tip+60}px)`:'none'};
  let raf,done=false;const finish=()=>{if(done)return;done=true;cancelAnimationFrame(raf);S.zkFl=null;if(dir<0)openZk(np);else{zkFillLeft(np-1);root.remove();if(shd)shd.style.opacity=0}};
  S.zkFl={finish};frame(0);
  const step=now=>{const p=Math.min(1,(now-t0)/(DUR*(S.zkSlow||1)));frame(p);if(p<1)raf=requestAnimationFrame(step);else finish()};raf=requestAnimationFrame(step)}
'''
s=s[:a]+NEW+s[b:]
# click handlers: route via openZk with dir (no SFX.pop for flips; sheet sound instead)
rep("if(zp&&!zp.disabled){const d=+zp.dataset.zkp;SFX.pop();openZk((S.zkPage||0)+d,d);return}","if(zp&&!zp.disabled){const d=+zp.dataset.zkp;openZk((S.zkPage||0)+d,d);return}")
rep("if(d){SFX.pop();openZk(np,Math.sign(d))}return}","if(d){openZk(np,Math.sign(d))}return}")
# sound
rep("const SFX={","const SFX={\n  sheet:()=>{for(let i=0;i<5;i++)nz(0.05+Math.random()*0.06,{v:0.035+Math.random()*0.03,f:2600+Math.random()*2600,q:0.6,t0:i*0.11+Math.random()*0.05,type:'highpass',a:0.004});nz(0.5,{v:0.02,f:1800,q:0.5,t0:0.05,a:0.12})},")
css=r'''
/* ---- ずかん：リングファイルの構造（表紙・背・リング台・リング奥/手前・綴じ代・ページ厚み・めくり） ---- */
.modal:has(.fzcard){overflow-y:auto;overflow-x:hidden;align-items:safe center}
.card.fzcard{overflow:visible;max-height:none;margin:auto}
.fz{padding-left:44px}
.fz .fbind{display:none}
.fz .fspine{position:absolute;left:-14px;top:-14px;bottom:-14px;width:44px;background:url(LEATHER) left center/212px 100%;filter:brightness(.62) saturate(1.1);border-right:2px solid #1a0e06;box-shadow:inset -8px 0 10px #0009,inset 5px 0 6px #ffffff14;z-index:0}
.fz .fspine::after{content:'';position:absolute;right:5px;top:8px;bottom:8px;border-right:1.5px dashed #d8b88080}
.fz .frbase{position:absolute;left:8px;top:calc(12px + 9%);bottom:calc(12px + 9%);width:13px;border-radius:4px;z-index:1;background:linear-gradient(90deg,#4a3410,#c89a40 28%,#fff0b0 45%,#b8882a 62%,#5a3e10);box-shadow:2px 0 4px #000a,inset 0 0 0 1px #2a1a0688}
.fz .frbase::before,.fz .frbase::after{content:'';position:absolute;left:3px;width:7px;height:7px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff6c8,#8a6420 70%);box-shadow:0 1px 1px #0008}
.fz .frbase::before{top:4px}.fz .frbase::after{bottom:4px}
.fz .frg{position:absolute;left:0;width:70px;top:12px;bottom:12px;pointer-events:none}
.fz .frg.back{z-index:2}.fz .frg.front{z-index:7;filter:drop-shadow(1px 2px 1.5px #0009)}
.fz .frg .rg{position:absolute;left:12px;width:46px;height:27px;margin-top:-13.5px;overflow:visible}
.fz .fsw{position:relative;z-index:3;perspective:1600px;perspective-origin:10px 50%}
.fz .fstack{position:absolute;inset:0;border-radius:3px;background:#e8d8b0;box-shadow:2px 2px 0 #d2bf94,3px 3px 0 #a89468,5px 5px 0 #d2bf94,6px 6px 0 #8a7650,7px 8px 0 #c8b48a,8px 9px 6px #0007}
.fz .fleaf{position:relative;border:10px solid transparent;border-image:url(PAPER) 22 fill stretch;padding:10px 10px 10px 20px;background-clip:padding-box}
.fz .fleaf::after{content:'';position:absolute;inset:0;background:url(OVPAPER) center/120px;mix-blend-mode:multiply;opacity:.18;pointer-events:none}
.fz .fmargin{position:absolute;left:-6px;top:-6px;bottom:-6px;width:18px;border-right:1px dashed #a8946a99;background:linear-gradient(90deg,#fff8,#fff2 40%,transparent);z-index:2}
.fz .fmargin i{position:absolute;left:3px;width:11px;height:11px;margin-top:-5.5px;border-radius:50%;background:radial-gradient(circle at 50% 42%,#1a0f06 48%,#5a4428 62%,#f4e8c8 72%,#fffaf000 80%);box-shadow:0 1px 0 #fff8}
.fz .fleaf.rev .fmargin{left:auto;right:-6px;border-right:0;border-left:1px dashed #a8946a99;background:linear-gradient(270deg,#fff8,#fff2 40%,transparent)}
.fz .fleaf.rev{border-image:none;background:#efe2bf;padding:0;box-shadow:inset 0 0 30px #a08a5866}
.fz .fleft{position:absolute;top:0;z-index:1;pointer-events:none}.fz .fleft .fgut{position:absolute;inset:0;background:linear-gradient(90deg,rgba(40,20,0,.08) 70%,rgba(40,20,0,.38));pointer-events:none}
.fz .fshd{position:absolute;inset:0;pointer-events:none;opacity:0;z-index:4}
.fz .flf{position:absolute;top:0;transform-style:preserve-3d;pointer-events:none;z-index:5}
.fz .fs{position:absolute;top:0;transform-origin:0 50%;transform-style:preserve-3d}
.fz .ff,.fz .fbk{position:absolute;inset:0;overflow:hidden;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.fz .fbk{transform:rotateY(180deg)}
.fz .fc{position:absolute;top:0}.fz .fc>.fleaf{height:100%;box-sizing:border-box}
.fz .fsh{position:absolute;inset:0;pointer-events:none}
.fz .pocket.bk .sbk{position:absolute;inset:5px 5px 6px;transform:none;border-radius:4px;border-width:1px;backface-visibility:visible;-webkit-backface-visibility:visible;box-shadow:none}
.fz .pocket.has::after{content:'';position:absolute;inset:7% 9%;border-radius:6px;pointer-events:none;z-index:4;background:radial-gradient(ellipse 60% 40% at 30% 22%,#ffffff40,transparent 70%),linear-gradient(100deg,transparent 60%,#ffffff1c 70%,transparent 80%);box-shadow:inset 0 0 0 1px #ffffff30,inset 0 -2px 3px #0000001a}
.fz .pocket.has>.pc{box-shadow:0 1px 1px #0006,0 2px 3px #0003}
.fz .fleaf .pc.sm .st{font-size:7.6px;letter-spacing:-.5px}
'''
import json
IM=json.loads(s[s.index("const FZ=")+9:s.index(";\nconst ZKIMG=")])
for k,v in {'LEATHER':'leather','PAPER':'paper','OVPAPER':'ovPaper'}.items():css=css.replace('url('+k+')','url('+IM[v]+')')
i=s.rindex("</style>",0,s.index("const ZKH="));s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
