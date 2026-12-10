import sys,base64
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
bk='data:image/webp;base64,'+base64.b64encode(open('/home/user/t/v5in/back_tall.webp','rb').read()).decode()
rep("const ZKCOV5='","const ZKBACK5='"+bk+"';\nconst ZKCOV5='")
rep("const d=dx<0?1:-1,np=S.zkPage+d;if(np<0||np>=NP){if(!S.zkFl&&performance.now()>(S.zkSwT||0))zkShut(np>=NP,false,true)}else{S.zkSwT=performance.now()+700;openZk(np,d)}}",
    "const d=dx<0?1:-1,np=S.zkPage+d,ok=!S.zkFl&&performance.now()>(S.zkSwT||0);if(np<0){if(ok)zkClose('front')}else if(np>NP){if(ok)zkClose('back')}else if(np===NP){S.zkSwT=performance.now()+800;zkToEnd()}else{S.zkSwT=performance.now()+700;openZk(np,d)}}")
rep("if(dir>0&&pg>=NP&&$('fsw')){zkShut(true,false,true);return}","if(dir>0&&pg>=NP&&$('fsw')){if(S.zkPage>=NP)zkClose('back');else zkToEnd();return}")
rep("/* めくり終わったシートは","""/* 本のように とじる：1ページ目の まえ→表紙が とじる／うら表紙の内がわ→うら表紙が とじる。
   とじた本は そのまま待つ。逆向きに スワイプで ひらき直し、それ以外の スワイプ（まわりタップ）で しまう */
function zkClose(kind){const fz=document.querySelector('#mc .fz');if(S.zkShutting||S.zkBusy||!fz)return;if(S.zkFl)S.zkFl.finish();S.zkShutting=true;
  const NP=Math.ceil(FISH.length/9),mc=$('mc'),M2=$('modal'),D=600,front=kind==='front';mc.classList.add('zkclosed');
  let w,c,shut,open;
  if(front){c=zkCover(false);w=c.parentNode;shut=[{transform:'rotateY(-180deg)'},{transform:'rotateY(-150deg)',offset:.3},{transform:'rotateY(-6deg)',offset:.92},{transform:'rotateY(0deg)'}]}
  else{w=document.createElement('div');w.className='fcovw fbkw';w.innerHTML=`<div class="fcov"><div class="cvf"><img src="${ZKBACK5}" alt="うらびょうし"></div></div>`;fz.appendChild(w);c=w.firstChild;
    shut=[{transform:'rotateY(180deg)'},{transform:'rotateY(150deg)',offset:.3},{transform:'rotateY(6deg)',offset:.92},{transform:'rotateY(0deg)'}]}
  open=[...shut].reverse().map((k,i,a)=>({transform:k.transform,offset:k.offset!=null?1-k.offset:undefined}));
  c.style.transform=shut[0].transform;c.animate(shut,{duration:D,easing:'cubic-bezier(.5,0,.75,.45)',fill:'forwards'});
  setTimeout(()=>ZSE.play('book_close'),380);
  setTimeout(()=>{fz.animate([{transform:'none'},{transform:'translateY(3px) scale(.985)',offset:.4},{transform:'translateY(1px) scale(.993)'}],{duration:300,easing:'ease-out',fill:'forwards'})},D);
  let done=false;const hint=document.createElement('p');hint.className='fzhint';hint.textContent=front?'ひだりへ スワイプで ひらく／ほかは しまう':'みぎへ スワイプで もどる／ほかは しまう';
  const fin=()=>{done=true;S.zkHold=null;hint.remove()};
  const away=()=>{if(done)return;fin();ZSE.play('book_put_away');const SD=680;
    mc.animate([{transform:'translateY(0) rotate(0)'},{transform:'translateY(-6px) rotate(-1deg)',offset:.15},{transform:'translateY(110vh) rotate(-7deg)'}],{duration:SD,easing:'cubic-bezier(.5,0,.8,.5)',fill:'forwards'});
    M2.animate([{backgroundColor:'rgba(10,20,13,.75)'},{backgroundColor:'rgba(10,20,13,0)'}],{duration:SD,easing:'ease-in',fill:'forwards'});
    setTimeout(()=>{if(!front||S.zkPage>=NP)S.zkPage=0;M2.classList.remove('show');[mc,M2].forEach(el=>el.getAnimations().forEach(an=>an.cancel()));mc.classList.remove('zkclosed');S.zkShutting=false;ui()},SD+40)};
  const reopen=()=>{if(done)return;fin();ZSE.play('book_open');fz.getAnimations().forEach(an=>an.cancel());w.style.pointerEvents='none';
    const an=c.animate(open,{duration:560,easing:'cubic-bezier(.45,.05,.35,1)',fill:'forwards'});
    an.onfinish=()=>{w.remove();mc.classList.remove('zkclosed');S.zkShutting=false;if(front){const lf=document.querySelector('#fsw>.fleaf');lf&&lf.animate([{transform:'rotateY(-4deg)'},{transform:'rotateY(1.5deg)',offset:.5},{transform:'rotateY(0)'}],{duration:320,easing:'ease-out'})}}};
  setTimeout(()=>{if(done)return;S.zkHold=away;mc.appendChild(hint);w.style.pointerEvents='auto';w.style.touchAction='none';let sx=null,sy=null;
    w.addEventListener('pointerdown',e=>{sx=e.clientX;sy=e.clientY;w.setPointerCapture?.(e.pointerId)});
    w.addEventListener('pointermove',e=>{if(sx==null)return;c.style.translate=`${(e.clientX-sx)*0.12}px ${(e.clientY-sy)*0.12}px`});
    const up=e=>{if(sx==null)return;const dx=e.clientX-sx,dy=e.clientY-sy;sx=null;c.style.translate='';if(Math.hypot(dx,dy)<40)return;
      if(Math.abs(dx)>Math.abs(dy)&&(front?dx<0:dx>0))reopen();else away()};
    w.addEventListener('pointerup',up);w.addEventListener('pointercancel',up)},D+250)}
/* めくり終わったシートは""")
rep("</style>\n<div id=\"pad\"",""".fz .fbkw{perspective-origin:100% 50%}.fz .fbkw .fcov{transform-origin:100% 50%}
</style>
<div id="pad\"""")
open(p,'w',encoding='utf-8').write(s)
