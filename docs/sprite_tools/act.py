import sys,json
p=sys.argv[1];s=open(p,encoding='utf-8').read()
RB=json.load(open('/home/user/t/wfx/ringb.json'))
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---------- 波紋：流れで変形・水色・強弱 ----------
rep("      const z=e.sc*(1+e.g*k),w=d.w/2*z,h=d.h/2*z;",
    "      const z=e.sc*(1+e.g*k),w=d.w/2*z*(e.sx||1),h=d.h/2*z;")
rep("g.drawImage(d.im,fi*d.w,0,d.w,d.h,e.x-camX-w/2,e.y-camY-h*e.ay,w,h)}",
    "g.drawImage(d.im,fi*d.w,0,d.w,d.h,e.x-camX-w/2+(e.dx||0)*k,e.y-camY-h*e.ay+(e.dr||0)*k,w,h)}")
rep("    idle(x,y,dt){ringT-=dt;if(ringT<=0){ringT=1;ring(x,y,{f:Math.random()<0.5?5:7,sc:0.3,g:0.7,d:1.8,a:0.5})}}",
"""    idle(x,y,dt,near){ringT-=dt;if(ringT<=0){ringT=near?0.38:0.72;const b=Math.random()<0.5,fl=WFX.flow(y);
      ring(x,y,{k:b?'ringb':'ring',f:b?0:5,sc:near?0.42:0.4,g:near?0.75:0.55,d:2.1,a:near?0.85:0.7,sx:1.1,dr:3.5,dx:fl*3});
      if(Math.random()<0.5)ring(x,y,{k:'ringb',f:5,sc:0.3,g:0.6,d:1.6,a:0.45,sx:1.08,dr:2.5,dx:fl*2,t:-0.25})}},
    flow(y){const r=Math.floor(y/T);return Math.max(-1,Math.min(1,(rcx(r+1)-rcx(r))/T))}""")
rep("    sink(x,y){ring(x,y,{f:4,sc:0.32,g:1.0,d:1.8});ring(x,y,{f:1,sc:0.3,g:1.2,d:1.9,t:-0.2,a:0.75});",
    "    sink(x,y){ring(x,y,{f:4,sc:0.4,g:1.4,d:1.9,a:1,sx:1.08,dr:3});ring(x,y,{k:'ringb',f:1,sc:0.36,g:1.6,d:2,t:-0.12,a:0.9,dr:3});ring(x,y,{f:0,sc:0.3,g:1.1,d:1.6,t:-0.3,a:0.7});add({k:'spl',x,y:y+1,d:0.4,f0:3,f1:3,sc:0.32,fade:true});")
# 青い波紋素材
rep("function fishPos(){","{const d="+json.dumps(RB)+";d.im=new Image();d.im.src=d.src;WFX.D.ringb=d}\nfunction fishPos(){")
# 待機の波紋：常時 2〜3重、アタリが近いと間隔を短く
rep("if(tt<S.biteAt&&dip===0)WFX.idle(S.cp.x,S.cp.y+1,1/60)}","if(tt<S.biteAt)WFX.idle(S.cp.x,S.cp.y+1,1/60,S.arrT!=null)}")
# 浮き：上下＋左右のかたむき
rep("g.rotate(Math.max(-0.3,Math.min(0.3,fl*0.4))+0.08+Math.sin(S.t*1.3)*0.06)","g.rotate(Math.max(-0.3,Math.min(0.3,fl*0.4))+0.06+Math.sin(S.t*1.3)*0.09+Math.sin(S.t*0.53+1)*0.05)")
# ---------- 水中の魚：尾びれで加速・寄る時に減速 ----------
rep("const nx=f.x+Math.cos(f.a)*sp*dt,ny=f.y+Math.sin(f.a)*sp*dt+3*dt;f.v=Math.abs(sp);",
    "sp*=1+0.22*Math.sin(f.ph);const nx=f.x+Math.cos(f.a)*sp*dt,ny=f.y+Math.sin(f.a)*sp*dt+3*dt;f.v=Math.abs(sp);")
rep("sp=(f.len>30?11:16)*dt;","sp=(f.len>30?11:16)*dt*Math.max(0.28,Math.min(1,l/16))*(1+0.25*Math.sin(f.ph));")
# ---------- ファイト：魚種ごとの動き（見た目だけ。距離・テンション・体力の計算は そのまま） ----------
rep("function fishPos(){const tp=tipPos(),k=Math.max(0.05,S.dist/S.maxD);return[tp[0]+(S.cp.x-tp[0])*k,tp[1]+9+(S.cp.y-tp[1]-9)*k]}",
"""function fishBase(){const tp=tipPos(),k=Math.max(0.05,S.dist/S.maxD);return[tp[0]+(S.cp.x-tp[0])*k,tp[1]+9+(S.cp.y-tp[1]-9)*k]}
/* 口の位置（糸の先）。fm.ox/oy＝左右に逃げるずれ、jump＝ジャンプの高さ */
function fishPos(){const b=fishBase(),m=S.mode==='fight'&&S.fm;if(!m)return b;return[b[0]+m.ox,b[1]+m.oy-(m.jh||0)]}
const FIGHT={minnow:{sw:[0.3,0.55],amp:9,k:30,c:6,jump:0.12,dive:0},trout:{sw:[0.5,1.0],amp:10,k:22,c:5,jump:0.45,dive:0.15},iwana:{sw:[0.7,1.2],amp:7,k:16,c:5,jump:0.08,dive:0.85},
  carp:{sw:[1.1,1.9],amp:8,k:7,c:3.2,jump:0,dive:0.45},cat:{sw:[1,1.8],amp:6,k:8,c:3.5,jump:0,dive:0.8},eel:{sw:[0.5,0.9],amp:7,k:12,c:4,jump:0,dive:0.5,wave:1},other:{sw:[0.6,1.2],amp:7,k:14,c:4.5,jump:0.1,dive:0.3}};
function fightProf(){const f=FISH[S.fish],n=f.n,t=FTYPE(n);return n==='イワナ'?FIGHT.iwana:FIGHT[t]||FIGHT.other}
function fightMove(dt){const pr=fightProf(),f=FISH[S.fish],big=S.size>=55||f.nushi;let m=S.fm;
  if(!m)m=S.fm={ox:0,oy:0,vx:0,vy:0,tx:0,sw:0,h:null,hv:0,dep:0,jt:-1,jh:0,jcd:1.5};
  const tp=tipPos(),ux=S.cp.x-tp[0],uy=S.cp.y-tp[1]-9,ul=Math.hypot(ux,uy)||1,ax=ux/ul,ay=uy/ul,px=-ay,py=ax;
  m.sw-=dt;if(m.sw<=0){const r=pr.sw;m.sw=(r[0]+Math.random()*(r[1]-r[0]))*(S.run?0.7:1.3);m.tx=(Math.random()<0.5?-1:1)*pr.amp*(0.5+Math.random()*0.5)*(S.run?1:0.5)*(big?1.3:1)}
  const tx=px*m.tx,ty=py*m.tx,kk=pr.k*(S.run?1.4:0.8);m.vx+=((tx-m.ox)*kk-m.vx*pr.c)*dt;m.vy+=((ty-m.oy)*kk-m.vy*pr.c)*dt;m.ox+=m.vx*dt;m.oy+=m.vy*dt;
  const dg=S.run?pr.dive:pr.dive*0.3;m.dep+=(dg-m.dep)*Math.min(1,dt*1.5);
  /* むき：にげる方向（遠ざかる向き）＋ 横の速さ → 急旋回で 体が弓なり */
  const hx=ax*(S.run?14:6)+m.vx*0.9,hy=ay*(S.run?14:6)+m.vy*0.9,nh=Math.atan2(hy,hx);if(m.h==null)m.h=nh;
  let d=nh-m.h;while(d>Math.PI)d-=Math.PI*2;while(d<-Math.PI)d+=Math.PI*2;const st=d*Math.min(1,dt*(S.run?9:5));m.h+=st;m.hv+=((st/dt||0)*0.25-m.hv)*Math.min(1,dt*8);
  /* ジャンプ */
  m.jcd-=dt;if(m.jt<0&&S.run&&m.jcd<=0&&m.dep<0.3&&Math.random()<pr.jump*dt*2.2*(big?1.2:1)){m.jt=0;m.jcd=2.6+Math.random()*2;const q=fishPos();WFX.out(q[0],q[1]);SFX.splash()}
  if(m.jt>=0){m.jt+=dt;const D=0.95;m.jh=Math.sin(Math.min(1,m.jt/D)*Math.PI)*(10+fishLen(S.size)*0.35);if(m.jt>=D){m.jt=-1;m.jh=0;const q=fishPos();WFX.hit(q[0],q[1]);SFX.splash()}}}""")
rep("    {const p=fishPos();WFX.fight(p[0],p[1],S.run,dt);",
    "    fightMove(dt);{const p=fishPos(),mm=S.fm;if(mm.dep<0.35&&mm.jt<0)WFX.fight(p[0],p[1],S.run,dt);else if(mm.jt<0)WFX.fight(p[0],p[1],false,dt*0.3);")
rep("function hitFx(){","function hitFx(){S.fm=null;")
# ファイト中の魚の描画：口を糸の先に、体は向きの反対へ。潜ると うすく。ジャンプ中は横向きの魚
a=s.index("    topFish(p[0]-camX-Math.sin(ang)*wig,p[1]-camY+Math.cos(ang)*wig,")
b=s.index("\n",a)
s=s[:a]+"""    {const m=S.fm||{h:ang,hv:0,dep:0,jt:-1,jh:0},L=fishLen(S.size),pr=S.fm?fightProf():FIGHT.other,h=m.h??ang,cx=p[0]-camX-Math.cos(h)*L*0.5,cy=p[1]-camY-Math.sin(h)*L*0.5,bend=Math.max(-1.6,Math.min(1.6,-m.hv*0.5))+Math.sin(S.t*(S.run?7:2))*(S.run?0.4:0.15);
      const sd=SD[Math.max(0,Math.min(ROWS-1,Math.floor(p[1]/T)))][Math.max(0,Math.min(COLS-1,Math.floor(p[0]/T)))],dk=Math.max(0,Math.min(1,(sd-1.2)/2.5));
      if(m.jt>=0){const k=m.jt/0.95,F2=looksF(S.fish,S.gold,S.uq),L2=Math.max(10,L*0.9);g.save();g.fillStyle='rgba(0,20,20,.25)';g.beginPath();g.ellipse(p[0]-camX,p[1]+m.jh-camY+2,L2*0.4,L2*0.12,0,0,7);g.fill();
        g.translate(p[0]-camX,p[1]-camY+L2*0.15);g.rotate((Math.cos(h)>=0?1:-1)*(-0.9+k*1.8)+Math.sin(S.t*24)*0.25);g.scale(Math.cos(h)>=0?1:-1,1);drawFish(g,-L2*0.45,0,L2,F2,1,false);g.restore()}
      else{g.save();g.globalAlpha=1-0.55*m.dep;topFish(cx,cy,h,L*(1-0.12*m.dep),f,S.t*(S.run?24:10)*(pr.wave?1.3:1),bend*(pr.wave?1.6:1),S.run?42:14,m.dep<0.3,dk);g.restore()}}"""+s[b:]
# ---------- 釣り上げ：約3.5秒の余韻（タップでスキップ） ----------
rep("""  S.zapan={x:p[0],y:p[1],t:0,big:Math.min(1.6,0.7+fishLen(S.size)/40)};WFX.out(p[0],p[1]);const nb=Math.round(16*S.zapan.big);
  for(let i=0;i<nb;i++){const a=Math.random()*Math.PI*2,sp=30+Math.random()*90*S.zapan.big;S.drops.push({x:p[0],y:p[1],vx:Math.cos(a)*sp,vy:Math.sin(a)*sp*0.5,z:2,vz:90+Math.random()*150*S.zapan.big})}
  S.shake=Math.max(S.shake,5);SFX.zapan&&SFX.zapan();""","""  S.zapan=null;S.outDone=false;S.fm=null;""")
rep("S.landT=0;S.burst=false;S.landD=1.9+0.3*S.rar.r;","S.landT=0;S.burst=false;{const rc=save.c[FISH[S.fish].n];S.landD=3.5+((S.size>=55||FISH[S.fish].nushi||!rc||S.size>rc.max)?1:0)}")
rep("function landPos(){const k=Math.min(1,S.landT/0.45),","function landOut(){const p=[S.land.x0,S.land.y0];S.outDone=true;S.zapan={x:p[0],y:p[1],t:0,big:Math.min(1.6,0.7+fishLen(S.size)/40)};WFX.out(p[0],p[1]);const nb=Math.round(16*S.zapan.big);\n  for(let i=0;i<nb;i++){const a=Math.random()*Math.PI*2,sp=30+Math.random()*90*S.zapan.big;S.drops.push({x:p[0],y:p[1],vx:Math.cos(a)*sp,vy:Math.sin(a)*sp*0.5,z:2,vz:90+Math.random()*150*S.zapan.big})}SFX.zapan&&SFX.zapan()}\nfunction landSkip(){if(S.mode!=='land'||S.landT<0.25)return;if(S.landT<3.0){if(!S.outDone)landOut();S.landT=3.0;if(!S.burst)burst()}else caught()}\nfunction landPos(){const k=Math.max(0,Math.min(1,(S.landT-0.3)/0.7)),")
rep("e=1-(1-k)*(1-k),hh=showHand(),x1=hh[0],y1=hh[1]+Math.max(22,holdLen()*1.4)/2;","e=1-(1-k)*(1-k),hh=showHand(),x1=hh[0],y1=hh[1]+Math.max(22,holdLen()*1.4)*HS.z/2;")
rep("function hopY(){const t=S.landT-0.45;return t>0&&t<0.32?-Math.sin(t/0.32*Math.PI)*5:0}","function hopY(){const t=S.landT-2.0;return t>0&&t<0.64?-Math.abs(Math.sin(t/0.32*Math.PI))*3:0}")
rep("else if(m==='land'){S.landT+=dt;if(!S.burst&&S.landT>=0.45)burst();if(S.landT>=S.landD)caught()}",
    "else if(m==='land'){S.landT+=dt;if(!S.outDone&&S.landT>=0.3)landOut();if(!S.burst&&S.landT>=3.0)burst();if(S.landT>=S.landD)caught()}")
rep("if(S.mode==='land'){S.joy.used=true;if(S.landT>0.9)caught();}","if(S.mode==='land'){S.joy.used=true;landSkip()}")
rep("else if(S.mode==='land'&&S.landT>0.9)caught();","else if(S.mode==='land')landSkip();")
rep("const holding=S.mode==='land'&&S.landT>=0.45,","const holding=S.mode==='land'&&S.landT>=1.0,")
rep("else if(mm==='land')pf=S.landT>=0.45?(holdBig()?HF.hug:HF.show):HF.yank;","else if(mm==='land')pf=S.landT>=1.0?(holdBig()?HF.hug:HF.show):S.landT<0.12?HF.pulled:HF.yank;")
rep("if(S.mode==='land'&&S.landT>=0.45&&S.landT<1.6){const k=S.landT-0.45;","if(S.mode==='land'&&S.landT>=2.0&&S.landT<3.2){const k=S.landT-2.0;")
rep("    if(k<1){g.save();g.translate(lx-camX,ly-camY);g.rotate(k*Math.PI*2.2);drawFish(g,0,0,L,f,1,false);g.restore()}",
"""    if(S.landT<1.0){const Lz=Math.max(22,L*1.4)*HS.z*(1.15-0.15*k);g.save();if(S.landT<0.3)g.globalAlpha=0.55;g.translate(lx-camX,ly-camY);g.rotate(-Math.PI/2+Math.sin(S.t*24)*(0.7-0.3*k)+(1-k)*0.6);g.transform(1,0,Math.sin(S.t*31)*0.25,1,0,0);drawFish(g,-Lz*0.45,0,Lz,f,1,false);g.restore();
      const tip=S.tipXY;if(tip){g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=0.6;g.beginPath();g.moveTo(tip[0],tip[1]);g.lineTo(lx-camX,ly-camY);g.stroke()}}""")
rep("Lh=Math.min(26,Math.max(18,L))*HS.z,lt=S.landT-0.45,","Lh=Math.min(26,Math.max(18,L))*HS.z,lt=S.landT-1.0,")
rep("Lh=Math.max(22,L*1.4)*HS.z,lt=S.landT-0.45,","Lh=Math.max(22,L*1.4)*HS.z,lt=S.landT-1.0,")
rep("if(lt<1.1&&Math.random()<0.5){S.drops.push(","if(lt<1.0&&Math.random()<0.35){S.drops.push(")
rep("if(S.mode==='land'&&S.landT>=0.45){const t=S.landT-0.45,","if(S.mode==='land'&&S.landT>=3.0){const t=S.landT-3.0,")
rep("if(S.mode==='land'&&S.burst){const R=S.rar,tt=R.t,t=S.landT-0.45,","if(S.mode==='land'&&S.burst){const R=S.rar,tt=R.t,t=S.landT-3.0,")
# 竿先の位置を覚えておく（釣り上げ中の糸）
rep("  const tip=drawPlayer(S.x-camX,S.y-camY,camX,camY);","  const tip=drawPlayer(S.x-camX,S.y-camY,camX,camY);S.tipXY=tip;")
open(p,'w',encoding='utf-8').write(s)
