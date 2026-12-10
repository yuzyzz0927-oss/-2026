import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
rep("    else{turn(f,-Math.PI/2+f.off+Math.sin(S.t*0.4+f.ph*0.1)*0.25,dt*1.2);sp=f.s*0.35+Math.sin(S.t*0.7+f.off*9)*1.5;",
"""    else{/* 行き先をときどき決めなおして ばらける（同じ場所に たまらないように） */
      f.tt=(f.tt??0)-dt;if(f.tx==null||f.tt<=0||Math.hypot(f.tx-f.x,f.ty-f.y)<6)fishGoal(f);
      let vx=Math.cos(Math.atan2(f.ty-f.y,f.tx-f.x)),vy=Math.sin(Math.atan2(f.ty-f.y,f.tx-f.x));
      for(const o of FISHES){if(o===f)continue;const dx=f.x-o.x,dy=f.y-o.y,d=Math.hypot(dx,dy),r=(f.len+o.len)*0.45+8;if(d>0.01&&d<r){const k=(1-d/r)*1.6;vx+=dx/d*k;vy+=dy/d*k}}
      turn(f,Math.atan2(vy,vx)+Math.sin(S.t*0.4+f.ph*0.1)*0.2,dt*1.4);sp=f.s*0.35+Math.sin(S.t*0.7+f.off*9)*1.5;""")
rep("{f.x=nx;f.y=ny}else{f.a+=Math.PI*0.7;f.dart=0.25}","{f.x=nx;f.y=ny}else{f.a+=Math.PI*0.7;f.dart=0.25;f.tt=0}")
rep("function spawnFish(){","""function fishGoal(f){let best=null;for(let k=0;k<10;k++){const far=Math.random()<0.4,x=far?S.x+(Math.random()-0.5)*W:f.x+(Math.random()-0.5)*90,y=far?S.y+(Math.random()-0.5)*H:f.y+(Math.random()-0.5)*90;
    if(!isW(tile(Math.floor(x/T),Math.floor(y/T))))continue;let crowd=0;for(const o of FISHES)if(o!==f){const d=Math.hypot((o.tx??o.x)-x,(o.ty??o.y)-y);if(d<30)crowd+=1-d/30}
    if(!best||crowd<best[2])best=[x,y,crowd];if(crowd<0.2)break}
  if(best){f.tx=best[0];f.ty=best[1]}else{f.tx=f.x;f.ty=f.y-20}f.tt=4+Math.random()*6}
function spawnFish(){""")
open(p,'w',encoding='utf-8').write(s)
