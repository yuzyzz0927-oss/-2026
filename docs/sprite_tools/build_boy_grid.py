"""3まいめの絵（マス区切り）から 上歩き・下歩き・すわる・たべる を切り出す。"""
from PIL import Image;import numpy as np;from scipy import ndimage as nd;import json
UW,UH,AX,FY,PX=64,56,28,52,4;HERO_H=44
src=np.array(Image.open('s3.png').convert('RGBA'))
CX=[0,222,445,667,887,1112,1333,1554,1774];RY=[0,219,441,659,886]
def cell(r,c,inset=7):
  a=src[RY[r]+inset:RY[r+1]-inset,CX[c]+inset:CX[c+1]-inset].copy();m=a[...,3]>60
  lab,n=nd.label(m);sz=nd.sum(m,lab,range(1,n+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>40])
  a[~nd.binary_dilation(keep,iterations=1)]=0;a[a[...,3]<=60]=0
  ys,xs=np.where(a[...,3]>0);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
def blue(a):
  r,g,b=[a[...,i].astype(int) for i in range(3)];return (a[...,3]>0)&(b>r+35)&(b>g+12)&(b>70)
walk={'up':[cell(0,c) for c in range(4)],'down':[cell(1,c) for c in range(4)]}
sit={'sitB':[cell(0,c) for c in range(4,8)],'sitF':[cell(1,c) for c in range(4,8)],'sitS':[cell(2,c) for c in range(4,8)],'eatS':[cell(3,c) for c in range(4,8)]}
hs=[f.shape[0] for k in walk for f in walk[k]];s=HERO_H/np.median(hs)*PX;print('heights',hs,'scale',round(s,3))
def place(a,anchor_x,foot):
  im=Image.fromarray(a);w,h=im.size;sm=im.resize((max(1,round(w*s)),max(1,round(h*s))),Image.LANCZOS)
  F=Image.new('RGBA',(UW*PX,UH*PX));ox=round(AX*PX-anchor_x*s);oy=round(FY*PX-foot*s);F.alpha_composite(sm,(ox,oy))
  if ox<0 or oy<0 or ox+sm.width>UW*PX:print('!! clip',ox,oy)
  return F
out={}
for k,fr in walk.items():
  out[k]=[]
  for a in fr:
    ys,xs=np.where(blue(a));out[k].append(place(a,xs.mean(),a.shape[0]))
for k,fr in sit.items():
  out[k]=[]
  # クッション（いちばん下の青）の まんなか、そこを 足もとに
  for a in fr:
    b=blue(a);H=a.shape[0];bb=b.copy();bb[:int(H*0.75)]=False;ys,xs=np.where(bb)
    cx=(xs.min()+xs.max())/2 if len(xs) else a.shape[1]/2
    out[k].append(place(a,cx,H-2))
order=[(k,i) for k in ['down','up','sitB','sitF','sitS','eatS'] for i in range(4)]
sheet=Image.new('RGBA',(UW*PX*len(order),UH*PX))
for j,(k,i) in enumerate(order):sheet.alpha_composite(out[k][i],(j*UW*PX,0))
sheet.save('extra_sheet.png');json.dump([f'{k}{i}' for k,i in order],open('extra_order.json','w'))
v=Image.new('RGBA',sheet.size,(90,160,90,255));v.alpha_composite(sheet);v=v.convert('RGB')
v.resize((v.width//2,v.height//2)).save('extra_view.png');print(sheet.size)
