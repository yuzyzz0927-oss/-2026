import json,numpy as np
from PIL import Image,ImageDraw
S=Image.open('/home/user/t/wfx/s1.png').convert('RGB');A=np.asarray(S).astype(float)/255
B={}
def row(name,xs,y0,y1,w):
    B[name]=[(int(x-w/2),y0,int(x+w/2),y1) for x in xs]
row('land',[70,168,267,366,465,563,661,758],92,172,96)
row('hit',[62,142,222,300,378,456,533,611,689,767],478,552,78)
row('thrash',[55,120,186,251,317,382,447,512,578,643,707,772],610,668,64)
B['ring']=[(int(x-58),int(y-34),int(x+58),int(y+34)) for y in (130,200,266) for x in (885,1005,1120)]
B['spl']=[(int(x-54),y0,int(x+54),y1) for (y0,y1) in ((95,178),(188,290)) for x in (1255,1365,1470)]
row('bub',[1218,1262,1323,1400,1482],505,650,70)
row('big',[85,210,342,500],720,860,150)
if __name__=='__main__':
    d=ImageDraw.Draw(S)
    for k,v in B.items():
        for b in v:d.rectangle(b,outline=(255,0,255))
    S.save('/home/user/t/wfx/boxes.png');json.dump(B,open('/home/user/t/wfx/boxes.json','w'))

B['big']=[(18,735,142,828),(148,735,276,828),(280,735,412,828),(420,722,586,828)]
B['hit']=B['hit'][5:]
B['land']=B['land'][1:]
import base64,io
from scipy import ndimage
K=2  # 1ゲームドット = 2px で保存
SC={'land':0.19,'hit':0.21,'thrash':0.2,'ring':0.22,'spl':0.17,'bub':0.12,'big':0.2}
TINT=np.array([0.91,0.99,1.0])
GAIN={'ring':2.4,'land':1.6,'bub':1.6}
def cut(b,sc,gain=1.3,tint=None):
    T2=TINT if tint is None else tint
    c=A[b[1]:b[3],b[0]:b[2]]
    bg=np.percentile(c.reshape(-1,3),8,axis=0)
    bgf=ndimage.minimum_filter(c,size=(25,25,1));bgf=ndimage.uniform_filter(bgf,size=(25,25,1));bg=np.minimum(bgf,bg+0.06)
    d=np.clip((c-bg)/np.maximum(1e-3,1-bg),0,1)
    a=np.clip((d.max(axis=2)-0.06)/0.94,0,1)**0.9
    col=np.clip((c-bg*(1-a[...,None]))/np.maximum(a[...,None],1e-3),0,1)
    col=col*0.45+T2*0.55
    h,w=a.shape;yy,xx=np.mgrid[0:h,0:w];ex=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy]).astype(float);a=a*np.clip(ex/6,0,1)
    im=Image.fromarray(np.dstack([col*255,a[...,None]*255]).astype(np.uint8),'RGBA')
    W=max(2,round(w*sc*K));H=max(2,round(h*sc*K))
    pm=Image.fromarray((np.dstack([col*a[...,None],a])*255).astype(np.uint8),'RGBA').resize((W,H),Image.BOX)
    p=np.asarray(pm).astype(float)/255;al=p[...,3];rgb=p[...,:3]/np.maximum(al[...,None],1e-3)
    al=np.clip(al*gain,0,1);al=np.round(al*6)/6;al[al<0.17]=0
    return np.dstack([np.clip(rgb,0,1)*255,al*255]).astype(np.uint8)
OUT={}
for k,bs in B.items():
    fr=[cut(b,SC[k],GAIN.get(k,1.3)) for b in bs];H=max(f.shape[0] for f in fr);W=max(f.shape[1] for f in fr)
    st=np.zeros((H,W*len(fr),4),np.uint8)
    for i,f in enumerate(fr):st[:f.shape[0],i*W:i*W+f.shape[1]]=f
    im=Image.fromarray(st,'RGBA');im.save(f'/home/user/t/wfx/{k}.png')
    bio=io.BytesIO();im.save(bio,'PNG',optimize=True)
    OUT[k]={'n':len(fr),'w':W,'h':H,'src':'data:image/png;base64,'+base64.b64encode(bio.getvalue()).decode()}
fr=[cut(b,SC['ring'],2.4,np.array([0.55,0.88,1.0])) for b in B['ring']];H=max(f.shape[0] for f in fr);W=max(f.shape[1] for f in fr)
st=np.zeros((H,W*len(fr),4),np.uint8)
for i,f in enumerate(fr):st[:f.shape[0],i*W:i*W+f.shape[1]]=f
im=Image.fromarray(st,'RGBA');im.save('/home/user/t/wfx/ringb.png');bio=io.BytesIO();im.save(bio,'PNG',optimize=True)
json.dump({'n':len(fr),'w':W,'h':H,'src':'data:image/png;base64,'+base64.b64encode(bio.getvalue()).decode()},open('/home/user/t/wfx/ringb.json','w'))
json.dump(OUT,open('/home/user/t/wfx/wfx.json','w'))
print({k:(v['n'],v['w'],v['h'],len(v['src'])//1024) for k,v in OUT.items()})
