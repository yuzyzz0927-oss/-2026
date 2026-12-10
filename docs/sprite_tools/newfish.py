import re,base64,io
from PIL import Image,ImageEnhance
import numpy as np
p='/home/user/-2026/index.html';s=open(p,encoding='utf8').read()
# 1 FISH entries (append at end)
i=s.index('const FISH=[');j=s.index("d:'まぼろしの おおきな さかな。'}",i)+len("d:'まぼろしの おおきな さかな。'}")
add="""
,{n:'マルタ',min:30,max:50,P:30,c:'#8e9a9c',bl:'#f2efe8',b:[2,1.5,1,2],d:'はるに うみから のぼってくる おおきな ウグイの なかま。'}
,{n:'エゾウグイ',min:12,max:25,P:16,c:'#8a7a52',bl:'#efe4c8',b:[2,3,1,0.5],d:'つめたい かわに すむ きんちゃいろの さかな。'}"""
seg=s[i:j]; assert "'マルタ'" not in seg
s=s[:j]+add+s[j:]
# 2 RBASE
s=s.replace("'イトウ':9};","'イトウ':9,'マルタ':4,'エゾウグイ':3};",1)
# 3 ZONES
s=s.replace("[21,3],[18,1.5],[19,0.5],[15,1]],","[21,3],[18,1.5],[19,0.5],[15,1],[24,1.2]],",1)
s=s.replace("[15,3],[16,1.5],[18,1]],","[15,3],[16,1.5],[18,1],[24,0.6]],",1)
s=s.replace("[17,1.5],[20,1],[16,1]],","[17,1.5],[20,1],[16,1],[23,1.2]],",1)
# 4 FTYPE
s=s.replace("/アユ|ウグイ|オイカワ|カワムツ/","/アユ|ウグイ|オイカワ|カワムツ|マルタ/",1)
# 5 BACK_NAMES
s=s.replace("'アマゴ':['天魚','あまご'],'イトウ':['伊富魚','いとう']","'アマゴ':['天魚','あまご'],'イトウ':['伊富魚','いとう'],'エゾウグイ':['蝦夷鯎','えぞうぐい']",1)
# 6 portraits from ウグイ (index 5)
i=s.index('portraitData=[');j=s.index('];',i)
arr=re.findall(r'"(data:image/webp;base64,[^"]+)"',s[i:j]);assert len(arr)==23
u=Image.open(io.BytesIO(base64.b64decode(arr[5].split(',')[1]))).convert('RGBA')
a=np.array(u).astype(float);rgb=a[...,:3];lum=rgb@[.299,.587,.114]
def enc(x):
    b=io.BytesIO();Image.fromarray(np.clip(x,0,255).astype(np.uint8)).save(b,'WEBP',quality=90,lossless=True);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
m=a.copy();sil=np.stack([lum*1.08+18]*3,-1);red=(rgb[...,0]>rgb[...,2]+25)[...,None]
m[...,:3]=np.where(red,rgb*[1.15,.8,.7]+[25,0,0],sil*[0.97,1.0,1.03])
e=a.copy();e[...,:3]=np.stack([lum*1.12+22,lum*.98+8,lum*.62],-1)
s=s[:j]+',"'+enc(m)+'","'+enc(e)+'"'+s[j:]
open(p,'w',encoding='utf8').write(s);print('ok')
