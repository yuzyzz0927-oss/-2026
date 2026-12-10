import json,base64,re
info=json.load(open('hero_pix.json'));o=info['order'];H=info['hands']
game=[f'w{i}' for i in range(8)]+[f'down{i}' for i in range(4)]+[f'up{i}' for i in range(4)]+\
 ['matsu','kamae','nage','hiku','hiku2','age','age','matsu','hit','hiku','age','age']+[f'{k}{i}' for k in ('sitB','sitF','sitS','eatS') for i in range(4)]
col=[o.index(k) for k in game]
hand='{'+','.join(f'{i}:[{H[k][0]},{H[k][1]}]' for i,k in enumerate(game) if k in H)+'}'
uri='data:image/png;base64,'+base64.b64encode(open('hero_pix.png','rb').read()).decode()
p='/home/claude/-2026/index.html';s=open(p).read()
a=s.index("const HSP=new Image();HSP.src='");b=s.index("';",a)+2
s=s[:a]+"const HSP=new Image();HSP.src='"+uri+"';"+s[b:]
s=re.sub(r"const HAND=\{[^\n]*?\};","const HAND="+hand+";",s,count=1)
s=re.sub(r"const HS=\{[^\n]*?\};","const HS={fw:%d,fh:%d,ax:%d,fy:%d,col:%s};"%(info['FW'],info['FH'],info['AX'],info['FY'],json.dumps(col).replace(' ','')),s,count=1)
a=s.index("function drawSprite(right,fr,x,y){");b=s.index("function drawRod(")
s=s[:a]+'''const noFlip=fr=>(fr>=8&&fr<16)||(fr>=28&&fr<36);
/* 1ドット = 1マス。補間なし・整数の 位置に かく。足のうらが y+8 */
function drawSprite(right,fr,x,y){if(!HSP.complete||!HSP.naturalWidth)return;const X=Math.round(x),Y=Math.round(y)+8-HS.fy,c=(HS.col[fr]??fr)*HS.fw;
  g.save();g.imageSmoothingEnabled=false;
  if(right||noFlip(fr))g.drawImage(HSP,c,0,HS.fw,HS.fh,X-HS.ax,Y,HS.fw,HS.fh);
  else{g.translate(X,0);g.scale(-1,1);g.drawImage(HSP,c,0,HS.fw,HS.fh,-HS.ax-1,Y,HS.fw,HS.fh)}
  g.restore()}
function handAt(right,fr,x,y){const h=HAND[fr]||[HS.ax+6,HS.fy-12],X=Math.round(x),Y=Math.round(y)+8-HS.fy;return[right?X-HS.ax+h[0]:X+HS.ax+1-h[0],Y+h[1]]}
'''+s[b:]
s=s.replace("/* ---- hero sprite sheet (boy): unique frames, facing right. HS.col maps game frame -> sheet column ---- */","/* ---- hero sprite sheet (boy, true pixels 48x40 per frame, facing right). HS.col maps game frame -> sheet column ---- */")
open(p,'w').write(s);print(len(uri),len(s))
