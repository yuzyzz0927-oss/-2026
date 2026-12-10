import re,base64,io
from PIL import Image
import numpy as np
p='/home/user/-2026/index.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b,n)
rep("{n:'フナ',min:10,max:35,P:20,c:'#7d7656',bl:'#e4dcbc',b:[2,1,3,0.3],d:'つりは フナに はじまり フナに おわる。'}",
    "{n:'ギンブナ',min:10,max:30,P:20,c:'#8a8a78',bl:'#ecebe2',b:[2,1,3,0.3],d:'ぎんいろの フナ。つりは フナに はじまり フナに おわる。'}")
end="d:'つめたい かわに すむ きんちゃいろの さかな。'}"
rep(end,end+",{n:'ゲンゴロウブナ',min:20,max:45,P:26,c:'#9a9278',bl:'#efeadb',b:[0.5,0.5,3,0.3],d:'せが たかい おおきな フナ。みずうみうまれで プランクトンを たべる。'}")
rep("'フナ':1,","'ギンブナ':1,")
rep("'エゾウグイ':3};","'エゾウグイ':3,'ゲンゴロウブナ':3};")
rep('"フナ": {"fn": "ヒブナ"','"ギンブナ": {"fn": "ヒブナ"')
rep("],'フナ':['#46462e'","],'ギンブナ':['#46462e'")
rep("n==='フナ'||","n==='ギンブナ'||n==='ゲンゴロウブナ'||")
rep("'フナ':['鮒','ふな']","'ギンブナ':['銀鮒','ぎんぶな'],'ゲンゴロウブナ':['源五郎鮒','げんごろうぶな']")
rep('"エゾウグイ"','"エゾウグイ"',0)
# zone: かりゅう(2) index 25
rep("[17,1.5],[20,1],[16,1],[23,1.2]],","[17,1.5],[20,1],[16,1],[23,1.2],[25,1.5]],")
# unique for ゲンゴロウブナ = ヘラブナ
rep('const UQV={','const UQV={"ゲンゴロウブナ": {"fn": "ヘラブナ", "k": "shiro", "c": "#b8b4a0", "bl": "#f6f4ec"}, ')
# save migration
rep("save=JSON.parse(localStorage.getItem('nushi-save'))||save;save.c=save.c||{}",
    "save=JSON.parse(localStorage.getItem('nushi-save'))||save;save.c=save.c||{};if(save.c['フナ']&&!save.c['ギンブナ']){save.c['ギンブナ']=save.c['フナ'];delete save.c['フナ']}")
# portrait from フナ(index 8)
i=s.index('portraitData=[');j=s.index('];',i)
arr=re.findall(r'"(data:image/webp;base64,[^"]+)"',s[i:j]);assert len(arr)==25,len(arr)
u=Image.open(io.BytesIO(base64.b64decode(arr[8].split(',')[1]))).convert('RGBA')
w,h=u.size;g=u.resize((w,int(h*1.0)))
a=np.array(g).astype(float);lum=a[...,:3]@[.299,.587,.114]
a[...,:3]=np.stack([lum*1.05+20,lum*1.03+18,lum*.92+12],-1)
b=io.BytesIO();Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(b,'WEBP',lossless=True)
s=s[:j]+',"data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()+'"'+s[j:]
open(p,'w',encoding='utf8').write(s);print('ok')
