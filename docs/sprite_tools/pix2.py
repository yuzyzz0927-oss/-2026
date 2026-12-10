"""少年の ドット絵シート（2026-12 版）。
s4.png（よこあるき・つり・きもち・上下のつり）と s3.png（上下あるき・すわる）から つくる。
1ドット = マップの 1マス、高さ 32ドット、全コマ きょうつうの パレット。"""
from PIL import Image,ImageDraw;import numpy as np;from scipy import ndimage as nd;import json
from scipy.cluster.vq import kmeans2
import seg   # s4.png の 切り出し
FW,FH,AX,FY,HEIGHT,NCOL=44,36,19,34,28,30
BIG=999
# --- s4: 番号 → なまえ・けす ところ・手（または さおの さき） ---
S4={
 'w0':27,'w1':28,'w2':29,'w3':30,'w4':31,'w5':32,'w6':33,'w7':34,
 'kamae':0,'furi':1,'nage':2,'matsu':3,'hit':4,'hiku0':5,'hiku1':6,'hiku2':7,'age':8,'daku':9,
 'gakkari0':23,'gakkari1':24,'banzai0':25,'banzai1':26,
 'upF0':10,'upF1':11,'upF2':12,'dnF0':17,'dnF1':18,'dnF2':19}
CUT={'kamae':[[(110,95),(BIG,95),(BIG,150),(110,150)]],
 'furi':[[(132,80),(142,72),(150,60),(150,0),(BIG,0),(BIG,100),(146,100)]],
 'matsu':[[(116,80),(BIG,80),(BIG,135),(116,135)]],
 'hit':[[(101,100),(BIG,100),(BIG,145),(101,145)]],
 'hiku0':[[(101,100),(BIG,100),(BIG,145),(101,145)]],
 'hiku1':[[(113,60),(BIG,60),(BIG,125),(113,125)]],
 'hiku2':[[(113,60),(BIG,60),(BIG,122),(113,122)]],
 'age':[[(142,55),(BIG,55),(BIG,112),(142,112)],[(132,90),(138,70),(146,58),(146,90)]]}
GRIP={'kamae':(106,137),'furi':(140,85),'nage':(165,115),'matsu':(112,120),'hit':(96,132),'hiku0':(97,132),
 'hiku1':(108,112),'hiku2':(108,110),'age':(137,98),'daku':(118,122)}
TIP={'upF0':(128,3),'upF1':(130,3),'upF2':(155,17),'dnF0':(68,168),'dnF1':(62,168),'dnF2':(62,168)}
def anchors(a):
  r,g,b=[a[...,i].astype(int) for i in range(3)];op=a[...,3]>0
  sh=op&(b>r+35)&(b>g+12)&(b>70)&(b<200)
  ys,xs=np.where(op);foot=ys.max()+1
  if sh.sum()>20:
    sy,sx=np.where(sh);hip=sx.mean()
  else:hip=(xs.min()+xs.max())/2
  return hip,foot
def prep(name,j):
  a=seg.get(j).copy();H,W=a.shape[:2]
  cut=np.zeros((H,W),bool)
  for poly in CUT.get(name,[]):
    im=Image.new('L',(W,H),0);ImageDraw.Draw(im).polygon([(min(x,W+5),min(y,H+5)) for x,y in poly],fill=1);cut|=np.array(im)>0
  if name=='daku':   # かかえた さかなを けす（ゲームの さかなを かく）
    r,g,b=[a[...,i].astype(int) for i in range(3)];yy,xx=np.mgrid[0:H,0:W]
    zone=(xx>=72)&(yy>=72)&(yy<=165)
    fish=zone&(a[...,3]>0)&(((b>r+12)&(b>110))|((np.minimum(np.minimum(r,g),b)>205)&(b>=r)))
    fish=nd.binary_closing(fish,iterations=2)&zone
    near=nd.binary_dilation(fish,iterations=4)&zone&(a[...,:3].max(-1)<70)   # さかなの ふち
    cut|=fish|near
  removed=(a[...,3]>0)&cut
  keep=(a[...,3]>0)&~cut
  lab,n=nd.label(keep);sz=nd.sum(keep,lab,range(1,n+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>50])
  edge=keep&nd.binary_dilation(removed,iterations=1)
  a[~keep]=0;a[edge,:3]=(26,16,12);a[edge,3]=255
  return a
def grid_cell(src,r,c,inset=7):
  CX=[0,222,445,667,887,1112,1333,1554,1774];RY=[0,219,441,659,886]
  a=src[RY[r]+inset:RY[r+1]-inset,CX[c]+inset:CX[c+1]-inset].copy();m=a[...,3]>60
  lab,n=nd.label(m);sz=nd.sum(m,lab,range(1,n+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>40])
  a[~nd.binary_dilation(keep,iterations=1)]=0;a[a[...,3]<=60]=0
  ys,xs=np.where(a[...,3]>0);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
items={}
raw4={k:prep(k,j) for k,j in S4.items()}
h4=np.median([raw4[f'w{i}'].shape[0] for i in range(8)]);f4=HEIGHT/h4
for k,a in raw4.items():
  hip,foot=anchors(a)
  if k.startswith(('upF','dnF')):hip=a.shape[1]*0.42 if k.startswith('upF') else a.shape[1]/2
  if k in ('upF2',):hip=a.shape[1]*0.40
  items[k]=(a,hip,foot,f4,GRIP.get(k) or TIP.get(k))
g=np.array(Image.open('s3.png').convert('RGBA'))
w3={'down':[grid_cell(g,1,c) for c in range(4)],'up':[grid_cell(g,0,c) for c in range(4)]}
h3=np.median([f.shape[0] for k in w3 for f in w3[k]]);f3=HEIGHT/h3
for k,fr in w3.items():
  for i,a in enumerate(fr):hip,foot=anchors(a);items[f'{k}{i}']=(a,hip,foot,f3,None)
for k,r in (('sitB',0),('sitF',1),('sitS',2),('eatS',3)):
  for i in range(4):
    a=grid_cell(g,r,4+i);r_,g_,b_=[a[...,q].astype(int) for q in range(3)];b=(a[...,3]>0)&(b_>r_+35)&(b_>g_+12)&(b_>70)
    H=a.shape[0];b[:int(H*0.75)]=False;ys,xs=np.where(b);items[f'{k}{i}']=(a,(xs.min()+xs.max())/2,H-2,f3,None)
print('scale',round(f4,4),round(f3,4))
# ---- パレット ----
OUT=np.array([26,16,12])
allp=np.concatenate([a[a[...,3]>200][:,:3] for (a,hx,ft,f,gr) in items.values()]).astype(int)
lum=allp@[0.3,0.59,0.11];allp=allp[lum>55]
bins=(allp//12);u,cnt=np.unique(bins,axis=0,return_counts=True)
rng=np.random.default_rng(1);w=np.sqrt(cnt);pick=rng.choice(len(u),20000,p=w/w.sum())
cent,_=kmeans2((u[pick]*12+6).astype(float),NCOL-1,seed=3,minit='++',iter=40)
P=np.vstack([OUT,cent]).clip(0,255)
def idx_of(rgb):
  d=((rgb[...,None,:].astype(float)-P[None,None])**2).sum(-1);return d.argmin(-1)
def shrink(a,hipx,foot,f):
  H,W=a.shape[:2];S=8
  lum=a[...,:3].astype(int)@[0.3,0.59,0.11]
  ix=idx_of(a[...,:3]);ix[lum<55]=0;ix[a[...,3]<128]=-1
  ox=AX+0.5-hipx*f;oy=FY-foot*f
  sw,sh=max(1,round(W*f*S)),max(1,round(H*f*S))
  up=np.array(Image.fromarray((ix+1).astype(np.uint8)).resize((sw,sh),Image.NEAREST)).astype(int)-1
  canvas=-np.ones((FH*S,FW*S),int);px,py=round(ox*S),round(oy*S)
  x0,y0=max(0,px),max(0,py);x1,y1=min(FW*S,px+sw),min(FH*S,py+sh)
  if px<0 or py<0 or px+sw>FW*S:print('  clip',px,py,sw)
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
  edge=op&~nd.binary_erosion(op,structure=[[0,1,0],[1,1,1],[0,1,0]])
  lumP=P@[0.3,0.59,0.11];o[edge&(lumP[np.maximum(o,0)]<150)]=0
  img=np.zeros((FH,FW,4),np.uint8);img[op,:3]=P[o[op]].astype(np.uint8);img[op,3]=255;frames[k]=img
hands={}
for k,(a,hx,ft,f,gr) in items.items():
  if gr:hands[k]=[round(AX+(gr[0]-hx)*f,1),round(FY-(ft-gr[1])*f,1)]
order=list(frames)
sheet=np.concatenate([frames[k] for k in order],1);Image.fromarray(sheet).save('hero_pix.png')
json.dump({'order':order,'hands':hands,'FW':FW,'FH':FH,'AX':AX,'FY':FY},open('hero_pix.json','w'),ensure_ascii=False)
v=Image.new('RGBA',(sheet.shape[1],FH),(90,160,90,255));v.alpha_composite(Image.fromarray(sheet))
v.convert('RGB').resize((sheet.shape[1]*4,FH*4),Image.NEAREST).save('hero_pix_view.png')
print(len(order),hands)
