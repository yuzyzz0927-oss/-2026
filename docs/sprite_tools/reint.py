"""シートだけ さしかえる（コマの ならびは integrate2.py と おなじ）"""
import json,base64,re
info=json.load(open('hero_pix.json'));o=info['order'];H=info['hands']
game=[f'w{i}' for i in range(8)]+[f'down{i}' for i in range(4)]+[f'up{i}' for i in range(4)]+\
 ['matsu','furi','nage','hiku0','hiku1','age','daku','dnF0','hit','hiku2','banzai0','age']+\
 [f'{k}{i}' for k in ('sitB','sitF','sitS','eatS') for i in range(4)]+\
 ['gakkari0','gakkari1','banzai0','banzai1','upF0','upF1','upF2','dnF0','dnF1','dnF2','kamae']
col=[o.index(k) for k in game]
hand='{'+','.join(f'{i}:[{H[k][0]},{H[k][1]}]' for i,k in enumerate(game) if k in H)+'}'
uri='data:image/png;base64,'+base64.b64encode(open('hero_pix.png','rb').read()).decode()
p='/home/claude/-2026/index.html';s=open(p).read()
a=s.index("const HSP=new Image();HSP.src='");b=s.index("';",a)+2
s=s[:a]+"const HSP=new Image();HSP.src='"+uri+"';"+s[b:]
s=re.sub(r"const HAND=\{[^\n]*?\};","const HAND="+hand+";",s,count=1)
s=re.sub(r"const HS=\{[^\n]*?\};","const HS={fw:%d,fh:%d,ax:%d,fy:%d,col:%s};"%(info['FW'],info['FH'],info['AX'],info['FY'],json.dumps(col).replace(' ','')),s,count=1)
open(p,'w').write(s);print('ok')
