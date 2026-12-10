import json,base64,re
from PIL import Image
info=json.load(open('boy_info.json'));order=info['order'];H=info['hands'];uniq=[];col=[]
for k in order:
  if k not in uniq:uniq.append(k)
  col.append(uniq.index(k))
sheet=Image.open('boy_sheet.png');FW=256;FH=224
u=Image.new('RGBA',(FW*len(uniq),FH))
for i,k in enumerate(uniq):j=order.index(k);u.paste(sheet.crop((j*FW,0,(j+1)*FW,FH)),(i*FW,0))
u.save('boy_uniq.png');u.save('boy_uniq.webp','WEBP',quality=95,alpha_quality=100,method=6)
uri='data:image/webp;base64,'+base64.b64encode(open('boy_uniq.webp','rb').read()).decode()
hand_js='{'+','.join(f'{i}:[{H[k][0]},{H[k][1]}]' for i,k in enumerate(order) if k in H)+'}'
p='/home/claude/-2026/index.html';s=open(p).read()
a=s.index("const HSP=new Image();HSP.src='");b=s.index("';",a)+2
s=s[:a]+"const HSP=new Image();HSP.src='"+uri+"';"+s[b:]
s=re.sub(r"const HAND=\{[^\n]*?\};","const HAND="+hand_js+";",s,count=1)
s=re.sub(r"const HS=\{fw:\d+,fh:\d+,ax:[\d.]+,fy:[\d.]+,k:28/44,uw:\d+,uh:\d+,col:\[[\d,]*\]\};",
  "const HS={fw:%d,fh:%d,ax:28,fy:51,k:28/44,uw:64,uh:56,col:%s};"%(FW,FH,json.dumps(col).replace(' ','')),s,count=1)
open(p,'w').write(s);print(len(uri),hand_js)
