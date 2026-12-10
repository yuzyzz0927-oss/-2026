import sys,json
p=sys.argv[1];s=open(p,encoding='utf-8').read();IM=json.load(open('/home/user/t/zk3/imgs.json'))
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
a=s.index("  const rings=[...Array(5)]");b=s.index("'tomecard');\n",a)+len("'tomecard');\n")
new='''  const ftabs=[...Array(NP).keys()].map(i=>`<button class="ftab${i===pg?' on':''}" data-zkgo="${i}" style="top:${118+i*50}px"><img src="${FZ['tab'+(i%3+1)]}" alt="${i+1}"></button>`).join('');
  showCard(`<div class="fz${opening?' opening':''}"><div class="fbind"></div>
    <div class="fpage"><img class="ftitle" src="${FZ.title}" alt="かわのさかな 魚図鑑">
    <div class="fst">${[['しゅるい',known(),FISH.length,'#3f8fd0'],['カード',got,all,'#5aa83a'],['ユニーク',uq,FISH.length-1,'#a070c0']].map(([n,v,m,c])=>`<div><small>${n}</small><b>${v}<span>/${m}</span></b><i><u style="width:${Math.round(v/m*100)}%;background:${c}"></u></i></div>`).join('')}</div>
    <div class="frow"><span class="fribbon">${head}</span><span class="fctag">コレクション ${pct}%</span></div>
    <div class="binder" id="binder">${inner}</div>
    <div class="fnav"><button class="fprev" data-zkp="-1" ${pg===0?'disabled':''}><img src="${FZ.bprev}" alt="まえ"></button><span class="fplate">${pg+1} / ${NP} ページ</span><button class="fnext" data-zkp="1" ${pg===NP-1?'disabled':''}><img src="${FZ.bnext}" alt="つぎ"></button></div></div>
    ${ftabs}<img class="fcorner a" src="${FZ.corner2}" alt=""><img class="fcorner b" src="${FZ.corner2}" alt=""></div>
    <button class="fclose" data-close>とじる</button>`,'fzcard');
  if(S.zkBack!=null){const el=document.querySelector(`.fz .pocket [data-zkc="${S.zkBack}"]`);S.zkBack=null;if(el){el.classList.add('backin')}}
'''
s=s[:a]+new+s[b:]
rep("const ZKIMG=","const FZ="+json.dumps(IM)+";\nconst ZKIMG=")
# pocket: add vinyl overlay + rare class
rep("""return`<div class="pocket${i<FISH.length&&save.c[FISH[i].n]?' has':''}">${i<FISH.length?pcard(i):''}</div>`""",
"""const rr=i<FISH.length&&save.c[FISH[i].n];return`<div class="pocket${rr?' has':''}${rr&&(rr.bt||FISH[i].r)>=5?' rare':''}">${i<FISH.length?pcard(i):''}<i class="vin"></i></div>`""")
# pull-out animation: remember rect, animate in openPc
rep("""  if(bk){openZk(S.zkPage);return}if(c&&!c.classList.contains('big')){openPc(+c.dataset.zkc,false);SFX.pop()}});""",
"""  if(bk){const f=document.querySelector('.zpc [data-pcfi]');S.zkBack=f?+f.dataset.pcfi:null;$('modal').classList.remove('show');openZk(S.zkPage);return}
  if(c&&!c.classList.contains('big')){const r0=c.getBoundingClientRect();openPc(+c.dataset.zkc,false);SFX.pop();
    const sl=document.querySelector('.zpc .slide');if(sl&&r0.width){const r1=sl.getBoundingClientRect(),k=r0.width/r1.width;
      sl.style.transition='none';sl.style.transform=`translate(${r0.left+r0.width/2-(r1.left+r1.width/2)}px,${r0.top+r0.height/2-(r1.top+r1.height/2)}px) scale(${k})`;sl.style.opacity='.6';
      requestAnimationFrame(()=>requestAnimationFrame(()=>{sl.style.transition='transform .45s cubic-bezier(.2,.9,.3,1.05),opacity .3s';sl.style.transform='';sl.style.opacity=''}))}}});""")
rep("""+`<div class="slide ${dir>0?'sr':dir<0?'sl':''}">`""","""+`<div class="slide ${dir>0?'sr':dir<0?'sl':''}" data-pcfi="${fi}">`""")
css='''
/* ---- ずかん：カード収納ファイル（素材画像 docs/zukan_parts_sheet.png から切り出し） ---- */
.modal:has(.fzcard){padding:6px}
.card.fzcard{background:none;border:0;outline:0;box-shadow:none;padding:0;max-width:470px;max-height:97vh;overflow:auto;overflow-x:hidden;color:#3a2a18;font-family:'Zen Old Mincho',serif}
.fz{position:relative;padding:12px 26px 12px 40px;border:22px solid transparent;border-image:url(LEATHER) 26 fill stretch;border-width:14px;filter:drop-shadow(0 10px 18px #000a)}
.fz.opening{animation:tomeOpen .6s cubic-bezier(.2,.8,.3,1)}
.fz .fbind{position:absolute;left:-2px;top:6px;bottom:6px;width:46px;background:url(RINGS) center top/46px auto repeat-y;z-index:5;filter:drop-shadow(2px 0 2px #0008);border-radius:4px}
.fz .fpage{position:relative;padding:10px 10px 10px 12px;border:16px solid transparent;border-width:10px;border-image:url(PAPER) 22 fill stretch;box-shadow:3px 3px 0 #c8b48a,5px 5px 0 #a89468,0 4px 8px #0006}
.fz .fpage::after{content:'';position:absolute;inset:0;background:url(OVPAPER) center/120px;mix-blend-mode:multiply;opacity:.18;pointer-events:none}
.fz .ftitle{display:block;width:100%;height:auto;margin:-4px 0 4px}
.fz .fst{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:url(STATS) center/100% 100%;padding:4px 4px 7px}
.fz .fst div{text-align:center;padding:2px 4px}.fz .fst small{display:block;font-size:11px;font-weight:700}.fz .fst b{display:block;font-size:19px;line-height:1.1;font-weight:700}.fz .fst b span{font-size:12px}
.fz .fst i{display:block;height:4px;margin:2px 6px 0;border-radius:2px;background:#0002;overflow:hidden}.fz .fst u{display:block;height:100%}
.fz .frow{display:flex;align-items:center;gap:6px;margin:6px 0 4px}
.fz .fribbon{flex:1;min-width:0;display:flex;gap:6px;white-space:nowrap;overflow:hidden;font-size:11px;font-weight:700;color:#f6e8c8;padding:4px 16px 5px 12px;background:url(RIBB) center/100% 100%}
.fz .fribbon span:first-child{flex:none}.fz .fribbon span+span{overflow:hidden;text-overflow:ellipsis}
.fz .fctag{flex:none;font-size:11px;font-weight:700;padding:4px 12px 5px;background:url(RIBC) center/100% 100%}
.fz .binder{background:none!important;border:0;box-shadow:none;padding:2px 0;margin:0;border-radius:0;perspective:900px}
.fz .binder::before{display:none}
.fz .page{gap:6px;transform-origin:left center}
.fz .pocket{position:relative;background:none!important;border:0!important;padding:5px 5px 6px;min-height:0;aspect-ratio:.74;display:flex}
.fz .pocket::before,.fz .pocket::after{display:none}
.fz .pocket>.pc,.fz .pocket>.pe{flex:1;min-height:0;height:100%}
.fz .pocket .vin{position:absolute;inset:0;background:url(POCKET) center/100% 100%;pointer-events:none;z-index:3;opacity:.78}
.fz .pocket .vin::after{content:'';position:absolute;inset:6%;background:url(SCUFF) center/cover;mix-blend-mode:screen;opacity:.18}
.fz .pocket.rare .vin::before{content:'';position:absolute;inset:4%;border-radius:4px;background:linear-gradient(115deg,transparent 35%,#fff8 48%,#ffe8a855 52%,transparent 62%);background-size:300% 100%;animation:fzShine 4.5s ease-in-out infinite;mix-blend-mode:screen}
@keyframes fzShine{0%,60%{background-position:130% 0}100%{background-position:-130% 0}}
.fz .pe{border:0;background:#0000;color:#6a5434;box-shadow:none;min-height:0;gap:0}
.fz .pe span{font-size:10px;font-weight:700}.fz .pe .sil{width:66%;filter:brightness(0) opacity(.16) sepia(1)}.fz .pe i{font-style:normal;font-size:14px;color:#8a7050}.fz .pe em{font-style:normal;font-size:8px}
.fz .pc{border-radius:4px;box-shadow:0 1px 2px #0005}
.fz .pc.sm .art{height:auto;aspect-ratio:1.25}
.fz .pc.sm .st{font-size:8.5px;letter-spacing:-.4px;gap:3px;font-family:system-ui,sans-serif;font-weight:700}.fz .pc.sm .st span{min-width:0;overflow:hidden}
.fz .pc.backin{animation:fzBack .45s cubic-bezier(.3,1.3,.5,1)}
@keyframes fzBack{from{transform:translateY(-26px) scale(1.25);opacity:.3}to{transform:none;opacity:1}}
.fz .pgdone{top:auto;bottom:40px;left:auto;right:4px;transform:rotate(-8deg);font-size:13px;padding:1px 8px;border:2px solid #a8302a;border-radius:4px;background:#f8e8d0dd;color:#a8302a;box-shadow:none;animation:none;font-weight:900;z-index:6}
.fz .page.fn,.fz .page.fp{animation:fzFlip .6s cubic-bezier(.25,.8,.3,1)}.fz .page.fp{animation-direction:reverse}
@keyframes fzFlip{0%{transform:rotateY(-95deg) skewY(6deg);filter:brightness(1.4)}45%{transform:rotateY(-35deg) skewY(-3deg);filter:brightness(1.15)}75%{transform:rotateY(-6deg) skewY(1deg)}100%{transform:none;filter:none}}
.fz .binder::after{content:'';position:absolute;inset:0;pointer-events:none}
.fz .fnav{display:flex;align-items:center;justify-content:space-between;gap:6px;margin-top:6px}
.fz .fnav button{background:none;border:0;padding:0;cursor:pointer;width:56px;height:46px}.fz .fnav button img{width:100%;height:100%;display:block}
.fz .fnav button:disabled{opacity:.45}
.fz .fplate{flex:1;text-align:center;font-weight:700;font-size:14px;color:#f6e8c8;padding:11px 8px;background:url(PILL) center/100% 100%}
.fz .ftab{position:absolute;right:-4px;width:34px;height:48px;padding:0;border:0;background:none;cursor:pointer;z-index:4;transition:right .2s}
.fz .ftab img{width:100%;height:100%;display:block;filter:drop-shadow(2px 2px 2px #0006)}.fz .ftab.on{right:-10px}
.fz .fcorner{position:absolute;right:-6px;width:46px;height:auto;z-index:6;pointer-events:none;filter:drop-shadow(1px 2px 2px #0007)}
.fz .fcorner.a{top:-6px}.fz .fcorner.b{bottom:-6px;transform:scaleY(-1)}
.card.fzcard .fclose{display:block;width:72%;margin:12px auto 0;height:52px;border:0;font:700 20px 'Zen Old Mincho',serif;color:#f6e8c8;background:url(PILL) center/100% 100%;cursor:pointer;text-shadow:0 1px 0 #0008}
'''
for k,v in {'LEATHER':'leather','RINGS':'rings','PAPER':'paper','OVPAPER':'ovPaper','STATS':'stats','RIBB':'ribbonB','RIBC':'ribbonC','POCKET':'pocket','SCUFF':'ovScuff','PILL':'bpill'}.items():
    css=css.replace('url('+k+')','url('+IM[v]+')')
i=s.rindex("</style>",0,s.index("function openZk"));s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s)
