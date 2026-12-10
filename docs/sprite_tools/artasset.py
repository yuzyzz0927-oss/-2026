import io,base64,re,sys
from PIL import Image
src,box,no,name=sys.argv[1],tuple(map(int,sys.argv[2].split(','))),sys.argv[3],sys.argv[4]
im=Image.open(src).convert('RGB').crop(box);im.save(f'/home/user/-2026/assets/cards/art/{no}.png')
b=io.BytesIO();im.resize((880,int(880*im.height/im.width)),Image.LANCZOS).save(b,'WEBP',quality=84,method=6)
u='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
p='/home/user/-2026/index.html';s=open(p,encoding='utf8').read()
key=name
s,n=re.subn(r'CARD_ART\.front\["'+re.escape(key)+r'"\]="[^"]*";[^\n]*\n','',s)
line=f'CARD_ART.front["{key}"]="{u}";/* assets/cards/art/{no}.png */\n'
i=s.index('const TC_TIER=');s=s[:i]+line+s[i:]
open(p,'w',encoding='utf8').write(s);print(im.size,len(u)//1024,'KB')
