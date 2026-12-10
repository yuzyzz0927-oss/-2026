import sys,json
p=sys.argv[1];s=open(p,encoding='utf-8').read();J=json.load(open('/home/user/t/wfx/wfx.json'))
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
JS='''
/* ---- 水エフェクト（ゆずの素材シート docs/fishing_fx_sheet.png から切り出し。1ドット=2px のスプライト） ---- */
const WFX=(()=>{const D=__WFXDATA__;for(const k in D){const im=new Image();im.src=D[k].src;D[k].im=im}
  const L=[];let ringT=0;
  // k:素材 f0..f1:コマ x,y:ワールド座標 d:秒 sc:大きさ a:不透明度 g:ふくらみ（波紋用） lay:'rip'|'spl'
  const add=o=>{if(L.length>60)L.shift();L.push(Object.assign({t:0,f0:0,f1:(D[o.k]?.n||1)-1,sc:1,a:1,g:0,lay:'spl',ay:0.8},o))};
  const ring=(x,y,o={})=>add(Object.assign({k:'ring',x,y,d:1.2,f0:o.f??0,f1:o.f??0,sc:o.sc??0.5,g:o.g??1.2,a:o.a??0.9,lay:'rip',ay:0.5},o));
  const cls=()=>{const f=FISH[S.fish];return f&&f.nushi?3:S.size>=70?3:S.size>=40?2:S.size>=20?1:0};
  return{D,cls,ring,add,
    land(x,y){add({k:'land',x,y:y+1,d:0.4,f0:0,f1:2,sc:0.55});ring(x,y,{f:0,sc:0.42,g:1.0,d:1.2});ring(x,y,{f:5,sc:0.35,g:0.9,d:1.2,t:-0.18,a:0.75})},
    nib(x,y){ring(x,y,{f:5,sc:0.3,g:0.5,d:0.8,a:0.85})},
    idle(x,y,dt){ringT-=dt;if(ringT<=0){ringT=1;ring(x,y,{f:Math.random()<0.5?5:7,sc:0.3,g:0.7,d:1.8,a:0.5})}},
    sink(x,y){ring(x,y,{f:4,sc:0.32,g:1.0,d:1.8});ring(x,y,{f:1,sc:0.3,g:1.2,d:1.9,t:-0.2,a:0.75});add({k:'bub',x,y:y+1,d:0.9,sc:0.55,lay:'spl',ay:0.9,a:0.8})},
    hit(x,y){const c=cls();
      add({k:c>=3?'big':'hit',x,y:y+1,d:0.5,f0:c>=3?3:0,f1:c>=3?3:4,sc:[0.4,0.55,0.75,0.8][c],fade:c>=3});
      ring(x,y,{f:4,sc:0.38+c*0.08,g:1+c*0.35,d:1.6});if(c>=1)ring(x,y,{f:1,sc:0.35,g:1.1+c*0.3,d:1.8,t:-0.15,a:0.7});if(c>=3)ring(x,y,{f:3,sc:0.45,g:2,d:2,t:-0.3,a:0.6})},
    fight(x,y,run,dt){const c=cls();ringT-=dt;
      if(ringT<=0){ringT=(run?0.35:0.8)*(1+Math.random()*0.6)-c*0.05;ring(x,y,{f:run?4:5,sc:0.28+c*0.06,g:0.6+c*0.3,d:1.4,a:run?0.8:0.55})}
      const pr=run?[0.6,1.6,3.2,4.5][c]:[0,0.25,0.7,1.4][c];
      if(Math.random()<pr*dt){const big=c>=2&&run&&Math.random()<0.35;
        add(big?{k:'big',x:x+(Math.random()-0.5)*4,y:y+1,d:0.55,f0:1+Math.floor(Math.random()*(c>=3?3:2)),f1:0,sc:0.45+c*0.08,fade:true}
          :{k:'thrash',x:x+(Math.random()-0.5)*3,y:y+1,d:0.4+Math.random()*0.3,f0:Math.floor(Math.random()*4),f1:8+Math.floor(Math.random()*4),sc:0.45+c*0.12});
        if(c>=2)ring(x,y,{f:6,sc:0.4,g:0.8+c*0.3,d:1.5,a:0.5})}},
    out(x,y){const c=cls();add({k:c>=2?'big':'spl',x,y:y+1,d:0.5,f0:c>=2?c:Math.floor(Math.random()*3),f1:c>=2?c:0,sc:[0.45,0.55,0.55,0.75][c],fade:true});
      ring(x,y,{f:4,sc:0.4,g:1.2+c*0.4,d:2});ring(x,y,{f:3,sc:0.38,g:1.4+c*0.4,d:2,t:-0.25,a:0.6});ring(x,y,{f:7,sc:0.3,g:0.9,d:1.8,t:-0.5,a:0.5})},
    drip(x,y){if(L.length<50)ring(x,y,{f:8,sc:0.22,g:0.3,d:0.7,a:0.6})},
    tick(dt){for(let i=L.length-1;i>=0;i--){const e=L[i];e.t+=dt;if(e.t>=e.d)L.splice(i,1)}},
    draw(lay,camX,camY){for(const e of L){if(e.lay!==lay||e.t<0)continue;const d=D[e.k];if(!d.im.complete||!d.im.naturalWidth)continue;
      const k=e.t/e.d,n=Math.abs(e.f1-e.f0)+1,fi=e.f0+Math.sign(e.f1-e.f0)*Math.min(n-1,Math.floor(k*n));
      const z=e.sc*(1+e.g*k),w=d.w/2*z,h=d.h/2*z;
      g.globalAlpha=e.a*(e.lay==='rip'||e.fade?(1-k)*(1-k*0.3):k>0.75?(1-k)/0.25:1);
      g.drawImage(d.im,fi*d.w,0,d.w,d.h,e.x-camX-w/2,e.y-camY-h*e.ay,w,h)}
      g.globalAlpha=1}}})();
'''.replace('__WFXDATA__',json.dumps({k:{kk:vv for kk,vv in v.items()} for k,v in J.items()}))
rep("function fishPos(){",JS+"function fishPos(){")
# tick + drips
rep("  S.splash=S.splash.filter(p=>(p.l-=dt)>0);\n}","  S.splash=S.splash.filter(p=>(p.l-=dt)>0);WFX.tick(dt);\n}")
rep("S.drops=S.drops.filter(d=>{d.vz-=330*dt;d.z+=d.vz*dt;d.x+=d.vx*dt;d.y+=d.vy*dt;return d.z>0});",
"S.drops=S.drops.filter(d=>{d.vz-=330*dt;d.z+=d.vz*dt;d.x+=d.vx*dt;d.y+=d.vy*dt;if(d.z>0)return true;if(!d.room&&Math.random()<0.35&&isW(tile(Math.floor(d.x/T),Math.floor(d.y/T))))WFX.drip(d.x,d.y);return false});")
# landing
rep("function startWait(){if(S.mode==='fly')SFX.plop();","function startWait(){if(S.mode==='fly'){SFX.plop();WFX.land(S.cp.x,S.cp.y)}")
# hit: fewer drops by size, sprite splash instead of ring dots
rep("  for(let i=0;i<34;i++){const a=Math.random()*Math.PI*2,v=20+Math.random()*70;S.drops.push({x:S.cp.x,y:S.cp.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v*0.6,z:1,vz:80+Math.random()*130})}\n  S.splash.push({x:S.cp.x,y:S.cp.y,l:0.5,s:0},{x:S.cp.x,y:S.cp.y,l:0.5,s:2});",
"  {const c=WFX.cls(),nd=[6,12,20,28][c];for(let i=0;i<nd;i++){const a=Math.random()*Math.PI*2,v=15+Math.random()*(30+c*18);S.drops.push({x:S.cp.x,y:S.cp.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v*0.6,z:1,vz:50+Math.random()*(50+c*30)})}}\n  WFX.hit(S.cp.x,S.cp.y);")
# pull out
rep("  S.zapan={x:p[0],y:p[1],t:0,big:Math.min(1.6,0.7+fishLen(S.size)/40)};const nb=Math.round(30*S.zapan.big);",
"  S.zapan={x:p[0],y:p[1],t:0,big:Math.min(1.6,0.7+fishLen(S.size)/40)};WFX.out(p[0],p[1]);const nb=Math.round(16*S.zapan.big);")
# run splash -> sprite thrash (WFX.fight handles); keep sound
rep("if(S.run&&Math.random()<dt*10){const p=fishPos();S.splash.push({x:p[0],y:p[1],l:0.5,s:Math.random()*6});if(S.t-(S.lastSpl||0)>0.45){S.lastSpl=S.t;SFX.splash()}}",
"{const p=fishPos();WFX.fight(p[0],p[1],S.run,dt);if(S.run&&Math.random()<dt*10&&S.t-(S.lastSpl||0)>0.45){S.lastSpl=S.t;SFX.splash()}}")
# remove old zapan ellipse / white column drawing
a=s.index("  if(S.zapan){const z=S.zapan;z.t+=1/60;");b=s.index("  S.splash.forEach(p=>",a)
s=s[:a]+"  if(S.zapan){S.zapan.t+=1/60;if(S.zapan.t>1.1)S.zapan=null}\n"+s[b:]
# fight: old white ellipse ring at fish -> removed (sprites instead)
rep("    const a=(S.t*2)%1;g.strokeStyle=`rgba(255,255,255,${0.6*(1-a)})`;g.beginPath();g.ellipse(p[0]-camX,p[1]-camY,4+a*10,2+a*5,0,0,7);g.stroke()}","  }")
# ripple layer after fish (before player): reflection + rings
rep("  const tip=drawPlayer(S.x-camX,S.y-camY,camX,camY);",
"""  if((m==='wait'||(m==='msg'&&S.after==='wait'))&&!(S.wt>=S.biteAt+0.3)){const X=S.cp.x-camX,Y=S.cp.y-camY+1,wv=Math.sin(S.t*5)*0.5;g.globalAlpha=0.22;g.fillStyle='#e8402a';g.fillRect(X-1+wv,Y+0.5,3,1.5);g.fillStyle='#ffffff';g.fillRect(X-1-wv,Y+2,3,0.5);g.globalAlpha=1}
  WFX.draw('rip',camX,camY);
  const tip=drawPlayer(S.x-camX,S.y-camY,camX,camY);""")
# fight line-entry ellipses -> removed (WFX.fight rings)
rep("      const wl=Math.round(4+k*6);for(let i=0;i<2;i++){const a2=((S.t*2.5)+i/2)%1;g.strokeStyle=`rgba(255,255,255,${0.6*(1-a2)})`;g.lineWidth=0.7;g.beginPath();g.ellipse(fx,fy+1,2+a2*wl,1+a2*wl*0.45,0,0,7);g.stroke()}}","}")
# float
rep("""      const X=Math.round(fx),Y=Math.round(fy+(m==='wait'?Math.sin(S.t*2.4)*0.6:0));
      if(m!=='fly'){for(let i=0;i<2;i++){const a=((S.t*0.6)+i/2)%1;g.strokeStyle=`rgba(255,255,255,${0.55*(1-a)})`;g.lineWidth=0.8;g.beginPath();g.ellipse(X,Y+1,3+a*9,1.5+a*4,0,0,7);g.stroke()}}
      if(sink<4){const s=sink;px(X,Y-5+s,1,2,'#1a120a');px(X-1,Y-3+s,3,2,'#e8402a');px(X-1,Y-1+s,3,1,'#ffffff');if(!s)px(X-1,Y,3,1,'rgba(0,0,0,.25)')}
      else{const k=S.wt-S.biteAt;g.strokeStyle='#ffffff';g.lineWidth=1;g.beginPath();g.ellipse(X,Y,5+k*24,2.5+k*11,0,0,7);g.stroke();px(X-1,Y-1,3,2,'#ffffff')}""",
"""      const inW=m!=='fly',tt=S.wt;let dip=0;
      if(m==='wait'){for(const n of S.nib)if(tt>=n&&tt<n+0.3)dip=Math.sin((tt-n)/0.3*Math.PI)*1.6;if(tt>=S.biteAt)dip=Math.min(1,(tt-S.biteAt)/0.22)*7}
      const X=fx,Y=Math.round(fy)+(m==='wait'?Math.sin(S.t*Math.PI)*0.45:0),r0=Math.floor(S.cp.y/T),fl=(rcx(r0+1)-rcx(r0))/T;
      if(dip<6.5){g.save();g.translate(X,Y+1);if(inW){g.rotate(Math.max(-0.3,Math.min(0.3,fl*0.4))+0.08+Math.sin(S.t*1.3)*0.06);g.beginPath();g.rect(-6,-12,12,12);g.clip()}
        g.translate(0,dip);g.fillStyle='#1a120a';g.fillRect(0,-6,0.8,2.2);g.fillStyle='#e8402a';g.fillRect(-1.5,-4,3,2.2);g.fillStyle='#ffffff';g.fillRect(-1.5,-1.8,3,1);g.fillStyle='rgba(20,60,60,.55)';g.fillRect(-1.5,-0.8,3,0.8);g.restore();
        if(inW){g.fillStyle=`rgba(235,252,255,${0.55*(1-dip/7)})`;g.fillRect(X-2,Y+0.5,4,0.6)}}
      if(m==='wait'){const nk=S.nib.findIndex(n=>tt>=n&&tt<n+0.3);if(nk>=0&&S._nibFx!==S.nib[nk]){S._nibFx=S.nib[nk];WFX.nib(S.cp.x,S.cp.y+1)}
        if(tt>=S.biteAt&&S._sinkFx!==S.biteAt){S._sinkFx=S.biteAt;WFX.sink(S.cp.x,S.cp.y+1)}if(tt<S.biteAt&&dip===0)WFX.idle(S.cp.x,S.cp.y+1,1/60)}""")
# splash layer after drops
rep("  S.drops.forEach(d=>{if(d.room)return;px(d.x-camX,d.y-d.z-camY,2,2,'#e8fbff');px(d.x-camX,d.y-camY,1,1,'rgba(255,255,255,.35)')});",
"  WFX.draw('spl',camX,camY);\n  S.drops.forEach(d=>{if(d.room)return;g.fillStyle='#e8fbff';g.fillRect(d.x-camX,d.y-d.z-camY,1,1);g.fillStyle='rgba(255,255,255,.3)';g.fillRect(d.x-camX,d.y-camY,0.5,0.5)});")
open(p,'w',encoding='utf-8').write(s)
