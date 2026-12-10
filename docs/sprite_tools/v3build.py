"""新しい設計図（hero_sprite_sheet_v2.png）から 少年の ドット絵シートを つくる。
ゲームの コマ番号 0〜54 の じゅんに ならべる（HS.col は 0..54 の そのまま）。"""
import json,sys;from PIL import Image;import numpy as np;from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
SRC='../hero_sprite_sheet_v3.png';OUTDIR=sys.argv[1]
import os
DARK=float(os.environ.get('DARK',0.3))
FW,FH,AX,FY,HEIGHT,NCOL=int(os.environ.get('FW',44)),int(os.environ.get('FH',36)),int(os.environ.get('AX',19)),int(os.environ.get('FY',34)),int(os.environ.get('HT',28)),30
a=np.asarray(Image.open(SRC).convert('RGB')).astype(int)
mn=a.min(-1);mx=a.max(-1);bg=(mn>205)&(mx-mn<30)
lab,n=nd.label(~bg);boxes=eval(open('v3_boxes.txt').read())
def comp(k):
  y0,x0,y1,x1,_=boxes[k];sub=lab[y0:y1,x0:x1];ids,c=np.unique(sub[sub>0],return_counts=True);L=ids[c.argmax()]
  m=nd.binary_fill_holes(lab[y0:y1,x0:x1]==L);rgb=a[y0:y1,x0:x1].copy();return rgb,m
DISK=lambda r:(np.add.outer(np.arange(-r,r+1)**2,np.arange(-r,r+1)**2)<=r*r)
def norod(m,r=4):
  op=nd.binary_opening(m,structure=DISK(r));l2,n2=nd.label(op);sz=nd.sum(op,l2,range(1,n2+1))
  keep=np.isin(l2,[i+1 for i,s in enumerate(sz) if s>300]);body=m&nd.binary_dilation(keep,structure=DISK(r+1))
  gone=m&~body;base=gone&nd.binary_dilation(body,iterations=6)
  grip=None
  if base.sum()>5:
    gl,gn=nd.label(base);gs=nd.sum(base,gl,range(1,gn+1));gi=gs.argmax()+1;ys,xs=np.where(gl==gi);grip=(xs.mean(),ys.mean())
  return body,grip
def colrod(rgb,m):
  r,g,b=rgb[...,0],rgb[...,1],rgb[...,2];H,W=m.shape;yy,xx=np.mgrid[0:H,0:W];lum=rgb@[0.3,0.59,0.11]
  br=m&(r-b>40)&(g<125)&(r<205)&(r>45)&(r>g+15)&(xx>W*0.42)&(yy<H*0.72)
  l2,n2=nd.label(br);sz=nd.sum(br,l2,range(1,n2+1));br=np.isin(l2,[i+1 for i,s in enumerate(sz) if s>25])
  rod=br|(nd.binary_dilation(br,iterations=2)&m&(lum<90))
  skin=m&~rod&(r>200)&(g>140)&(b>90)&(b<190)
  base=rod&nd.binary_dilation(skin,iterations=2);ys,xs=np.where(base)
  if len(ys):
    k=ys>=np.percentile(ys,75);grip=(xs[k].mean(),ys[k].mean())
  else:grip=None
  rest=m&~rod;filled=nd.binary_fill_holes(nd.binary_closing(rest,iterations=2))&m
  hole=filled&~rest
  if hole.any():
    _,(iy,ix)=nd.distance_transform_edt(~rest,return_indices=True);rgb[hole]=rgb[iy[hole],ix[hole]]
  body,_=norod(filled,3)
  return body,grip
def nofish(rgb,m,big=False):
  r,g,b=rgb[...,0],rgb[...,1],rgb[...,2];H,W=m.shape;xx=np.mgrid[0:H,0:W][1]
  lb=m&(b>170)&(b>r+40)&(xx>W*0.45)
  if big:
    yy=np.mgrid[0:H,0:W][0];lb|=m&(b>120)&(b>r+60)&(yy<H*0.62)&(xx>W*0.35)
    lb=nd.binary_closing(lb,iterations=4);lb|=m&(rgb.min(-1)>185)&nd.binary_dilation(lb,iterations=6)&(xx>W*0.4)
  lb=nd.binary_closing(lb,iterations=3);fill=nd.binary_fill_holes(nd.binary_dilation(lb,iterations=2))
  fish=fill&m;near=nd.binary_dilation(fish,iterations=3)&m&(rgb.max(-1)<80)
  cut=fish|near;body=m&~cut
  l2,n2=nd.label(body);sz=nd.sum(body,l2,range(1,n2+1));body=np.isin(l2,[i+1 for i,s in enumerate(sz) if s>300]) if not big else (l2==(sz.argmax()+1))
  base=fish&nd.binary_dilation(body,iterations=3);ys,xs=np.where(base if base.sum()>3 else fish)
  return body,(xs.mean(),ys.mean())
# ゲームの コマ → 設計図の 番号
G=[32,33,34,35,32,33,34,35, 24,25,26,27, 28,29,30,31,
   54,53,48,50,51,55,56,24,49,51,76,55,
   28,28,28,28, 62,66,68,70, 62,63,64,65, 66,67,68,69,
   89,79,76,76, 28,28,28, 24,24,24, 52]
ROD={16,17,18,54};CROD={19,20,24,25};FISHF={21,22,27}
items=[];hands={}
for gi,k in enumerate(G):
  rgb,m=comp(k);grip=None
  if gi in ROD: m,grip=norod(m)
  if gi in CROD: m,grip=colrod(rgb,m)
  if gi in FISHF: m,grip=nofish(rgb,m,gi==22)
  items.append((gi,k,rgb,m,grip))
hs=[m.shape[0] for gi,k,rgb,m,g in items if k in (24,25,26,27)];f=HEIGHT/np.median([np.ptp(np.where(m.any(1))[0])+1 for gi,k,rgb,m,g in items if k in (24,25,26,27)])
print('scale',f)
OUT=np.array([26,16,12])
SW=[[254,214,137],[254,195,121],[238,163,84],[166,99,49],[117,64,29],[253,202,101],[146,164,56],[74,91,32],[60,53,62],[67,144,223],[64,120,187],[38,73,128],[20,35,72],[248,55,40],[184,189,199],[158,158,161],[250,250,248],[255,224,190],[250,180,140],[90,80,80]]
P=np.vstack([OUT,np.array(SW)]).astype(float)
def idx_of(rgb):return ((rgb[...,None,:].astype(float)-P[None,None])**2).sum(-1).argmin(-1)
def anchor(rgb,m):
  r,g,b=rgb[...,0],rgb[...,1],rgb[...,2];sh=m&(b>r+35)&(b>g+12)&(b>70)&(b<200);ys,xs=np.where(m);foot=ys.max()+1
  H=m.shape[0];sh[:int(H*0.45)]=False
  hip=np.where(sh)[1].mean() if sh.sum()>20 else (xs.min()+xs.max())/2
  return hip,foot
frames=[]
for gi,k,rgb,m,grip in items:
  hip,foot=anchor(rgb,m);S=8;H,W=m.shape
  lum=rgb@[0.3,0.59,0.11]
  ox=AX+0.5-hip*f;oy=FY-foot*f
  o=-np.ones((FH,FW),int);H,W=m.shape
  for y in range(FH):
    sy0=(y-oy)/f;sy1=(y+1-oy)/f
    if sy1<=0 or sy0>=H:continue
    for x in range(FW):
      sx0=(x-ox)/f;sx1=(x+1-ox)/f
      if sx1<=0 or sx0>=W:continue
      Y0,Y1,X0,X1=max(0,int(np.floor(sy0))),min(H,int(np.ceil(sy1))),max(0,int(np.floor(sx0))),min(W,int(np.ceil(sx1)))
      mm=m[Y0:Y1,X0:X1];tot=mm.size
      if tot==0 or mm.sum()<tot*0.42:continue
      L=lum[Y0:Y1,X0:X1][mm];C=rgb[Y0:Y1,X0:X1][mm]
      dk=(L<60)&~((C[:,2]>C[:,0]+25)&(C[:,2]>50))
      if dk.mean()>=DARK:o[y,x]=0;continue
      col=np.median(C[~dk],0)
      o[y,x]=((P[1:]-col)**2).sum(1).argmin()+1
  op=o>=0;l2,n2=nd.label(op);sz=nd.sum(op,l2,range(1,n2+1));op=np.isin(l2,[i+1 for i,s in enumerate(sz) if s>=3]);o[~op]=-1
  edge=op&~nd.binary_erosion(op,structure=[[0,1,0],[1,1,1],[0,1,0]]);lumP=P@[0.3,0.59,0.11];o[edge&(lumP[np.maximum(o,0)]<150)]=0
  Pc=P[np.maximum(o,0)];sat=Pc.max(-1)-Pc.min(-1);lP=Pc@[0.3,0.59,0.11];yy=np.mgrid[0:FH,0:FW][0]
  op&=~((sat<28)&(lP>120)&(yy>=FY-2*FH//36))
  img=np.zeros((FH,FW,4),np.uint8);img[op,:3]=P[o[op]].astype(np.uint8);img[op,3]=255;frames.append(img)
  if grip:hands[gi]=[round(AX+0.5+(grip[0]-hip)*f,1),round(FY-(foot-grip[1])*f,1)]
hands.setdefault(16,[27.0*FH/36,24.0*FH/36])
sheet=np.concatenate(frames,1);Image.fromarray(sheet).save(OUTDIR+'/hero_pix.png')
json.dump({'src_ids':G,'hands':hands,'FW':FW,'FH':FH,'AX':AX,'FY':FY,'scale':f},open(OUTDIR+'/hero_pix.json','w'),ensure_ascii=False)
print(hands)
