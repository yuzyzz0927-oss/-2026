"""少年の スプライトシートを つくる。src.png（もらった絵）から切り出し、ゲームの コマ順に ならべる。"""
from PIL import Image, ImageDraw;import numpy as np;from scipy import ndimage as nd
import json,sys
UW,UH,AX,FY,PX=64,56,28,52,4          # 1コマ: 64x56ユニット, 腰の位置 x=28, 足もと y=52, 1ユニット=4px
HERO_H=44                              # ぼうしの上から 足もとまで 44ユニット
src=np.array(Image.open('src.png'))
R={'walk':(50,245,390,1560),'act':(270,480,360,1560)}
F={'w0':('walk',9),'w1':('walk',7),'w2':('walk',3),'w3':('walk',4),'w4':('walk',5),'w5':('walk',6),'w6':('walk',2),'w7':('walk',8),
   'kamae':('act',12),'nage':('act',9),'matsu':('act',15),'hit':('act',11),'hiku':('act',13),'age':('act',7)}
# けす ところ（切り出した絵の 座標）: てに もっている さおの 先・いと・みず・さかな
BIG=999
CUT={'kamae':[[(100,85),(106,75),(113,66),(113,85)],[(113,30),(BIG,30),(BIG,100),(113,100)]],
     'nage':[[(115,63),(121,55),(127,49),(127,63)],[(127,0),(BIG,0),(BIG,82),(127,82)]],
     'matsu':[[(89,72),(BIG,72),(BIG,124),(89,124)],[(112,55),(BIG,55),(BIG,BIG),(112,BIG)]],
     'hit':[[(97,73),(100,58),(104,45),(108,35),(108,73)],[(106,40),(BIG,40),(BIG,100),(106,100)],[(114,0),(BIG,0),(BIG,40),(114,40)],[(128,0),(BIG,0),(BIG,BIG),(128,BIG)]],
     'hiku':[[(98,84),(98,70),(100,60),(103,50),(108,44),(111,40),(113,30),(116,18),(125,0),(BIG,0),(BIG,BIG),(125,BIG),(125,105)]],
     'age':[[(108,45),(BIG,45),(BIG,128),(108,128)],[(127,112),(BIG,112),(BIG,BIG),(127,BIG)]]}
GRIP={'kamae':(106,92),'nage':(121,68),'matsu':(84,104),'hit':(101,76),'hiku':(98,86),'age':(104,78)}
labs={}
for nm,(y0,y1,x0,x1) in R.items():labs[nm]=nd.label(src[y0:y1,x0:x1,3]>40)[0]
def crop(k):
  nm,i=F[k];y0,y1,x0,x1=R[nm];lab=labs[nm];m=nd.binary_dilation(lab==i,iterations=2)
  ys,xs=np.where(lab==i);sub=src[y0:y1,x0:x1].copy();sub[~m]=0
  return sub[ys.min():ys.max()+1,xs.min():xs.max()+1].copy()
def clean(k):
  a=crop(k);H,W=a.shape[:2];rgb=a[...,:3].astype(int);al=a[...,3].copy()
  opaque=al>60
  # かげ: 下のほうの 青っぽい はい色
  r,g,b=rgb[...,0],rgb[...,1],rgb[...,2];mx=rgb.max(-1);mn=rgb.min(-1)
  yy=np.arange(H)[:,None]*np.ones((1,W))
  sh=opaque&(b>=r-2)&(mx-mn<45)&(mx>40)&(mx<160)&(yy>H-34)
  sh|=opaque&(al<235)&(yy>H-6);sh|=opaque&(al<200)&(yy>H-34)&(mx-mn<45)
  keep=opaque&~sh
  # 手に もっている さおなど
  cut=np.zeros((H,W),bool)
  for poly in CUT.get(k,[]):
    im=Image.new('L',(W,H),0);ImageDraw.Draw(im).polygon([(min(x,W+5),min(y,H+5)) for x,y in poly],fill=1);cut|=np.array(im)>0
  removed=keep&cut;keep&=~cut
  # はなれた 小さい かけらを けす
  lab,n=nd.label(keep);sizes=nd.sum(keep,lab,range(1,n+1))
  big=np.argmax(sizes)+1;keep=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>60 or i+1==big])
  # 切った ところに ふちどりを つける
  edge=keep&nd.binary_dilation(removed,iterations=1)
  out=a.copy();out[~keep]=0
  out[edge,:3]=(26,16,12);out[edge,3]=255
  # 腰（ズボンの 青）と 足もと
  shorts=keep&(b>r+35)&(b>g+12)&(b>90)
  sy,sx=np.where(shorts);hipx=sx.mean()
  ky,kx=np.where(keep);foot=ky.max()+1;top=ky.min()
  return out,hipx,foot,top
def main():
  info={k:clean(k) for k in F}
  hs=[info[f'w{i}'][2]-info[f'w{i}'][3] for i in range(8)]
  s=HERO_H/np.median(hs)*PX   # src px -> sheet px
  print('walk heights',hs,'scale',round(s,3))
  frames={};hands={}
  for k,(out,hipx,foot,top) in info.items():
    im=Image.fromarray(out);w,h=im.size;nw,nh=max(1,round(w*s)),max(1,round(h*s))
    sm=im.resize((nw,nh),Image.LANCZOS)
    F_=Image.new('RGBA',(UW*PX,UH*PX),(0,0,0,0));ox=round(AX*PX-hipx*s);oy=round(FY*PX-foot*s)
    F_.alpha_composite(sm,(ox,oy)) if ox>=0 and oy>=0 else F_.paste(sm,(ox,oy),sm)
    frames[k]=F_
    if k in GRIP:gx,gy=GRIP[k];hands[k]=[round((ox+gx*s)/PX,1),round((oy+gy*s)/PX,1)]
    if ox<0 or oy<0 or ox+nw>UW*PX or oy+nh>UH*PX:print('!! clipped',k,ox,oy,nw,nh)
  return frames,hands
if __name__=='__main__':
  frames,hands=main()
  order=[f'w{i}' for i in range(8)]+[f'w{i}' for i in (0,2,4,6)]*2+['matsu','kamae','nage','hiku','hiku2','age','age','matsu','hit','hiku','age','age']
  frames['hiku2']=Image.new('RGBA',frames['hiku'].size);frames['hiku2'].paste(frames['hiku'].crop((PX,0,UW*PX,(UH-1)*PX)),(0,PX))
  hands['hiku2']=[hands['hiku'][0]-1,hands['hiku'][1]+1]
  sheet=Image.new('RGBA',(UW*PX*len(order),UH*PX))
  for i,k in enumerate(order):sheet.alpha_composite(frames[k],(i*UW*PX,0))
  sheet.save('boy_sheet.png');sheet.save('boy_sheet.webp','WEBP',lossless=True,method=6)
  v=Image.new('RGBA',sheet.size,(90,160,90,255));v.alpha_composite(sheet);v.convert('RGB').save('boy_view.png')
  json.dump({'order':order,'hands':{k:[float(v[0]),float(v[1])] for k,v in hands.items()}},open('boy_info.json','w'),ensure_ascii=False)
  print(hands)
