import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
i=s.index("function zkShut(flip,fromEnd){");j=s.index("/* めくり終わったシートは",i)
s=s[:i]+"""function zkShut(flip,fromEnd,hold){if(S.zkShutting||S.zkBusy||!document.querySelector('#mc .fz'))return;if(S.zkFl)S.zkFl.finish();S.zkShutting=true;const NP=Math.ceil(FISH.length/9),mc=$('mc'),M2=$('modal');
  mc.classList.add('zkclosed');if(flip)zkFlip(NP,1,true);
  const c0=fromEnd?120:flip?560:500,ce=c0+600,sl=ce+420,SD=680;let cw=null;
  setTimeout(()=>{const c=zkCover(false);if(!c)return;cw=c.parentNode;c.style.transform='rotateY(-180deg)';
    c.animate([{transform:'rotateY(-180deg)'},{transform:'rotateY(-150deg)',offset:.3},{transform:'rotateY(-6deg)',offset:.92},{transform:'rotateY(0deg)'}],{duration:600,easing:'cubic-bezier(.5,0,.75,.45)',fill:'forwards'})},c0);
  setTimeout(()=>ZSE.play('book_close'),c0+380);
  setTimeout(()=>{const fz=document.querySelector('.fz');fz&&fz.animate([{transform:'none'},{transform:'translateY(3px) scale(.985)',offset:.4},{transform:'translateY(1px) scale(.993)'}],{duration:300,easing:'ease-out',fill:'forwards'})},ce);
  let put=false;const away=()=>{if(put)return;put=true;S.zkHold=null;const h=mc.querySelector('.fzhint');h&&h.remove();ZSE.play('book_put_away');mc.animate([{transform:'translateY(0) rotate(0)'},{transform:'translateY(-6px) rotate(-1deg)',offset:.15},{transform:'translateY(110vh) rotate(-7deg)'}],{duration:SD,easing:'cubic-bezier(.5,0,.8,.5)',fill:'forwards'});
    M2.animate([{backgroundColor:'rgba(10,20,13,.75)'},{backgroundColor:'rgba(10,20,13,0)'}],{duration:SD,easing:'ease-in',fill:'forwards'});
    setTimeout(()=>{if(flip||fromEnd||S.zkPage>=NP)S.zkPage=0;M2.classList.remove('show');[mc,M2].forEach(el=>el.getAnimations().forEach(an=>an.cancel()));mc.classList.remove('zkclosed');S.zkShutting=false;ui()},SD+40)};
  if(!hold){setTimeout(away,sl);return}
  /* 閉じた表紙のまま待つ。表紙を スワイプ（または まわりを タップ）で しまう */
  setTimeout(()=>{if(put)return;S.zkHold=away;if(!cw){away();return}cw.style.pointerEvents='auto';cw.style.touchAction='none';let sx=null,sy=null;
    const hint=document.createElement('p');hint.className='fzhint';hint.textContent='ひょうしを スワイプで しまう';mc.appendChild(hint);
    cw.addEventListener('pointerdown',e=>{sx=e.clientX;sy=e.clientY;cw.setPointerCapture?.(e.pointerId)});
    cw.addEventListener('pointermove',e=>{if(sx==null)return;const dx=e.clientX-sx,dy=e.clientY-sy;cw.style.transform=`translate(${dx*0.15}px,${dy*0.15}px)`});
    const up=e=>{if(sx==null)return;const dx=e.clientX-sx,dy=e.clientY-sy;sx=null;cw.style.transform='';if(Math.hypot(dx,dy)>40)away()};
    cw.addEventListener('pointerup',up);cw.addEventListener('pointercancel',up)},ce+300)}
"""+s[j:]
rep("$('modal').addEventListener('click',e=>{if(document.querySelector('#mc .fz')&&(e.target.closest('[data-close]')||e.target.id==='modal')){e.stopImmediatePropagation();zkShut(false);return}",
    "$('modal').addEventListener('click',e=>{if(document.querySelector('#mc .fz')&&(e.target.closest('[data-close]')||e.target.id==='modal')){e.stopImmediatePropagation();if(S.zkHold)S.zkHold();else zkShut(false);return}")
rep("if(!S.zkFl&&performance.now()>(S.zkSwT||0))zkShut(np>=NP)}","if(!S.zkFl&&performance.now()>(S.zkSwT||0))zkShut(np>=NP,false,true)}")
rep("if(dir>0&&pg>=NP&&$('fsw')){zkShut(true);return}","if(dir>0&&pg>=NP&&$('fsw')){zkShut(true,false,true);return}")
rep("</style>\n<div id=\"pad\"",""".fzhint{position:absolute;left:0;right:0;bottom:-34px;margin:0;text-align:center;font:700 13px 'M PLUS Rounded 1c',sans-serif;color:#fff;text-shadow:0 2px 0 #000,0 0 6px #000;animation:swp 1.4s ease-in-out infinite;pointer-events:none}
#mc.fzcard{position:relative}
</style>
<div id="pad\"""")
open(p,'w',encoding='utf-8').write(s)
