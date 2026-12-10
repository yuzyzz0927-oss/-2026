import io,base64,re,sys
from PIL import Image
k=sys.argv[1]
im=Image.open(f'/home/user/-2026/assets/cards/frame/{k}.png').convert('RGBA').resize((801,1119),Image.LANCZOS)
b=io.BytesIO();im.save(b,'WEBP',quality=88,method=6,exact=True);u='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
p='/home/user/-2026/index.html';s=open(p,encoding='utf8').read()
line=f'CARD_ART.fx["{k}"]="'+u+f'";/* assets/cards/frame/{k}.png */\n'
s,n=re.subn(r'CARD_ART\.fx\["'+k+r'"\]="[^"]*";[^\n]*\n','',s)
i=s.index('const TC_TIER=');s=s[:i]+line+s[i:]
open(p,'w',encoding='utf8').write(s);print(k,len(u)//1024,'KB')
