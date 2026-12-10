import json,base64,re
info=json.load(open('hero_pix.json'));o=info['order'];H=info['hands']
game=[f'w{i}' for i in range(8)]+[f'down{i}' for i in range(4)]+[f'up{i}' for i in range(4)]+\
 ['matsu','furi','nage','hiku0','hiku1','age','daku','dnF0','hit','hiku2','banzai0','age']+\
 [f'{k}{i}' for k in ('sitB','sitF','sitS','eatS') for i in range(4)]+\
 ['gakkari0','gakkari1','banzai0','banzai1','upF0','upF1','upF2','dnF0','dnF1','dnF2','kamae']
assert len(game)==55
col=[o.index(k) for k in game]
hand='{'+','.join(f'{i}:[{H[k][0]},{H[k][1]}]' for i,k in enumerate(game) if k in H)+'}'
uri='data:image/png;base64,'+base64.b64encode(open('hero_pix.png','rb').read()).decode()
p='/home/claude/-2026/index.html';s=open(p).read()
def rep(a,b,cnt=1):
  global s
  assert s.count(a)==cnt,(s.count(a),a[:70]);s=s.replace(a,b)
a=s.index("const HSP=new Image();HSP.src='");b=s.index("';",a)+2
s=s[:a]+"const HSP=new Image();HSP.src='"+uri+"';"+s[b:]
s=re.sub(r"const HAND=\{[^\n]*?\};","const HAND="+hand+";",s,count=1)
s=re.sub(r"const HS=\{[^\n]*?\};","const HS={fw:%d,fh:%d,ax:%d,fy:%d,col:%s};"%(info['FW'],info['FH'],info['AX'],info['FY'],json.dumps(col).replace(' ','')),s,count=1)
rep("show:27,sitB:28,sitF:32,sitS:36,eatS:40};","show:27,sitB:28,sitF:32,sitS:36,eatS:40,sad:44,joy:46,upF:48,dnF:51,kamae:54};\nconst ARTROD=fr=>fr>=48&&fr<54,NOROD=fr=>fr>=44&&fr<48;")
rep("const noFlip=fr=>(fr>=8&&fr<16)||(fr>=28&&fr<36);","const noFlip=fr=>(fr>=8&&fr<16)||(fr>=28&&fr<36)||(fr>=48&&fr<54);")
# poses
L=s.index("  if(mm==='fly')pf=");E=s.index("\n",s.index("  else if(mm==='land')pf=",L))
s=s[:L]+"""  const vf=Math.abs(S.fy)>Math.abs(S.fx)+0.1,vb=S.fy>0?HF.dnF:HF.upF,cyc=n=>Math.floor(S.t*(S.run?14:7))%n;
  if(mm==='fly')pf=vf?vb:(S.ft<0.06?HF.kamae:S.ft<0.16?HF.cast0:HF.cast1);
  else if(mm==='wait'||(mm==='msg'&&S.after==='wait'))pf=vf?vb:HF.hold;
  else if(mm==='fight'&&S.hitT!=null&&S.hitT<0.5)pf=vf?vb+2:(S.hitT<0.16?HF.yank:HF.pulled);
  else if(mm==='fight')pf=vf?vb+(S.hold||S.run?1+cyc(2):0):(S.hold||S.run?(cyc(2)?HF.fight1:HF.fight0):HF.hold);
  else if(mm==='land')pf=S.landT>=0.45?(holdBig()?HF.hug:HF.show):HF.yank;
  if(S.sadT!=null&&S.t-S.sadT<1.4&&(mm==='msg'||mm==='idle'))pf=HF.sad+(Math.floor((S.t-S.sadT)/0.45)%2);
  if(S.joyT!=null&&S.t-S.joyT<1.5&&mm==='idle')pf=HF.joy+(Math.floor((S.t-S.joyT)/0.18)%2);"""+s[E:]
rep("const[hx,hy]=handAt(right,pf,x+shk,y);const[tx,ty]=rodTip(hx,hy);","const[hx,hy]=handAt(right,pf,x+shk,y);const[tx,ty]=ARTROD(pf)||NOROD(pf)?[hx,hy]:rodTip(hx,hy);")
rep("const held=()=>{let cx2=","const held=()=>{if(ARTROD(pf)||NOROD(pf))return;let cx2=")
# joy after a new or rare catch
rep("  setMode('idle');\n  const unl=before<UNLOCK","  setMode('idle');if(isNew||rr>=4)S.joyT=S.t;\n  const unl=before<UNLOCK")
# hug: big fish held across the chest, then the boy drawn again over it
old="    else{const[hx2,hy2]=showHand(),Lh=Math.max(22,L*1.4)"
rep(old,"""    else if(holdBig()){const R=S.faceR!==false,[hx2,hy2]=handAt(R,22,S.x,S.y+hopY()),Lh=Math.min(30,Math.max(20,L*1.1)),lt=S.landT-0.45,w=Math.sin(S.t*(lt<1.1?19:7))*0.06;
      g.save();g.translate(Math.round(hx2-camX),Math.round(hy2-camY));g.rotate(w);drawFish(g,-Lh/2,0,Lh,f,R?1:-1,false);g.restore();
      drawSprite(R,22,S.x-camX,S.y-camY+hopY())}
"""+old)
open(p,'w').write(s);print('ok',len(uri))
