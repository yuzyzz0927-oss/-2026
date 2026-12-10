"""少年の 絵を ほんとうの ドット（1ドット = ゲームの 1マス）に する。
src.png（横あるき・つりポーズ）と s3.png（上下あるき・すわる）から 切り出し、
高さ 32ドットに ちぢめて、ぜんぶの コマで おなじ パレットと ふちどりを つかう。"""
from PIL import Image;import numpy as np;from scipy import ndimage as nd;import json
import build_boy as B
FW,FH,AX,FY=48,40,21,38        # 1コマ 48x40ドット。こしの x=21、足のうら y=38
HEIGHT=32                       # あるいている ときの 高さ（ドット）
NCOL=30
# ---- 1) 切り出し（高解像度のまま） ----
def grid_cell(src,r,c,inset=7):
  CX=[0,222,445,667,887,1112,1333,1554,1774];RY=[0,219,441,659,886]
  a=src[RY[r]+inset:RY[r+1]-inset,CX[c]+inset:CX[c+1]-inset].copy();m=a[...,3]>60
  lab,n=nd.label(m);sz=nd.sum(m,lab,range(1,n+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>40])
  a[~nd.binary_dilation(keep,iterations=1)]=0;a[a[...,3]<=60]=0
  ys,xs=np.where(a[...,3]>0);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
def blue(a):
  r,g,b=[a[...,i].astype(int) for i in range(3)];return (a[...,3]>0)&(b>r+35)&(b>g+12)&(b>70)
items={}   # name -> (rgba, hipx, foot, scale, grip)
s1={k:B.clean(k) for k in B.F}
h1=np.median([s1[f'w{i}'][2]-s1[f'w{i}'][3] for i in range(8)]);f1=HEIGHT/h1
for k,(a,hx,ft,tp) in s1.items():items[k]=(a,hx,ft,f1,B.GRIP.get(k))
g=np.array(Image.open('s3.png').convert('RGBA'))
walk={'down':[grid_cell(g,1,c) for c in range(4)],'up':[grid_cell(g,0,c) for c in range(4)]}
h3=np.median([f.shape[0] for k in walk for f in walk[k]]);f3=HEIGHT/h3
for k,fr in walk.items():
  for i,a in enumerate(fr):ys,xs=np.where(blue(a));items[f'{k}{i}']=(a,xs.mean(),a.shape[0],f3,None)
for k,r in (('sitB',0),('sitF',1),('sitS',2),('eatS',3)):
  for i in range(4):
    a=grid_cell(g,r,4+i);b=blue(a);H=a.shape[0];b[:int(H*0.75)]=False;ys,xs=np.where(b)
    items[f'{k}{i}']=(a,(xs.min()+xs.max())/2,H-2,f3,None)
print('scales',round(f1,4),round(f3,4))
# ---- 2) パレット: 高解像度の 色から（小さい 部分の 色も のこるように 重みを へらして） ----
from scipy.cluster.vq import kmeans2
OUT=np.array([26,16,12])
allp=np.concatenate([a[a[...,3]>200][:,:3] for (a,hx,ft,f,gr) in items.values()]).astype(int)
lum=allp@[0.3,0.59,0.11];allp=allp[lum>55]
bins=(allp//12);u,inv,cnt=np.unique(bins,axis=0,return_inverse=True,return_counts=True)
rng=np.random.default_rng(1);w=np.sqrt(cnt);pick=rng.choice(len(u),20000,p=w/w.sum())
samp=(u[pick]*12+6).astype(float)
cent,_=kmeans2(samp,NCOL-1,seed=3,minit='++',iter=40)
P=np.vstack([OUT,cent]).clip(0,255)
def idx_of(rgb):
  d=((rgb[...,None,:].astype(float)-P[None,None])**2).sum(-1);return d.argmin(-1)
# ---- 3) ちぢめる: 1ドットの マスの なかで いちばん おおい 色を えらぶ ----
def shrink(a,hipx,foot,f):
  H,W=a.shape[:2];S=8
  lum=a[...,:3].astype(int)@[0.3,0.59,0.11]
  ix=idx_of(a[...,:3]);ix[lum<55]=0;ix[a[...,3]<128]=-1
  ox=AX+0.5-hipx*f;oy=FY-foot*f
  sw,sh=max(1,round(W*f*S)),max(1,round(H*f*S))
  im=Image.fromarray((ix+1).astype(np.uint8)).resize((sw,sh),Image.NEAREST);up=np.array(im).astype(int)-1
  canvas=-np.ones((FH*S,FW*S),int);px,py=round(ox*S),round(oy*S)
  x0,y0=max(0,px),max(0,py);x1,y1=min(FW*S,px+sw),min(FH*S,py+sh)
  canvas[y0:y1,x0:x1]=up[y0-py:y1-py,x0-px:x1-px]
  blk=canvas.reshape(FH,S,FW,S).transpose(0,2,1,3).reshape(FH,FW,S*S)
  out=-np.ones((FH,FW),int)
  for y in range(FH):
    for x in range(FW):
      v=blk[y,x];op=v[v>=0]
      if len(op)<S*S*0.42:continue
      if (op==0).sum()>=len(op)*0.3:out[y,x]=0;continue
      c=np.bincount(op,minlength=len(P));c[0]=0;out[y,x]=c.argmax()
  return out
frames={}
for k,(a,hx,ft,f,gr) in items.items():
  o=shrink(a,hx,ft,f);op=o>=0
  lab,n=nd.label(op);sz=nd.sum(op,lab,range(1,n+1));op=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>=3]);o[~op]=-1
  # シルエットの ふちを 黒で とじる（明るい ドットが そとに むきだしに ならないように）
  edge=op&~nd.binary_erosion(op,structure=[[0,1,0],[1,1,1],[0,1,0]])
  lumP=P@[0.3,0.59,0.11]
  dark=edge&(lumP[np.maximum(o,0)]<150);o[dark]=0
  img=np.zeros((FH,FW,4),np.uint8);img[op,:3]=P[o[op]].astype(np.uint8);img[op,3]=255
  frames[k]=img
# ---- 4) 手の 位置 ----
hands={}
for k,(a,hx,ft,f,gr) in items.items():
  if gr:hands[k]=[round(AX+(gr[0]-hx)*f,1),round(FY-(ft-gr[1])*f,1)]
hands['hiku2']=[hands['hiku'][0]-1,hands['hiku'][1]+1]
sh=frames['hiku'];h2=np.zeros_like(sh);h2[1:,:-1]=sh[:-1,1:];frames['hiku2']=h2
order=[f'w{i}' for i in range(8)]+['matsu','kamae','nage','hiku','hiku2','age','hit']+[f'down{i}' for i in range(4)]+[f'up{i}' for i in range(4)]+[f'{k}{i}' for k in ('sitB','sitF','sitS','eatS') for i in range(4)]
sheet=np.concatenate([frames[k] for k in order],1);Image.fromarray(sheet).save('hero_pix.png')
json.dump({'order':order,'hands':hands,'FW':FW,'FH':FH,'AX':AX,'FY':FY},open('hero_pix.json','w'))
v=Image.new('RGBA',(sheet.shape[1],FH),(90,160,90,255));v.alpha_composite(Image.fromarray(sheet))
v.convert('RGB').resize((sheet.shape[1]*4,FH*4),Image.NEAREST).save('hero_pix_view.png')
print(len(order),sheet.shape,hands)
