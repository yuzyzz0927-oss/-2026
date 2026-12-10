import io,base64,re
from PIL import Image,ImageDraw
im=Image.open('/home/user/-2026/assets/cards/back/back.png').convert('RGB').resize((801,1119),Image.LANCZOS)
W,H=im.size;a=Image.new('L',(W*4,H*4),0);ImageDraw.Draw(a).rounded_rectangle((0,0,W*4-1,H*4-1),30*4,fill=255);im.putalpha(a.resize((W,H),Image.LANCZOS))
b=io.BytesIO();im.save(b,'WEBP',quality=82,method=6);u='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
p='/home/user/-2026/index.html';s=open(p,encoding='utf8').read()
s,n=re.subn(r'CARD_ART\.back\[\'\*\'\]="[^"]*";',lambda m:'CARD_ART.back[\'*\']="'+u+'";/* assets/cards/back/back.png */',s);assert n==1
open(p,'w',encoding='utf8').write(s);print(len(u)//1024,'KB')
