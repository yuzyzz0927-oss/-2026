import numpy as np
from PIL import Image
from poses import clean_side,base
import fb2
from comp import C,Spr
a=clean_side(base)
def fhead():
  r=a[0:21,20:34];h=np.concatenate([r[:,::-1],r],1)  # 28 wide
  # tidy logo: clear blue on crown and draw one fish in middle
  W=h.shape[1]
  for y in range(1,7):
    for x in range(5,W-5):
      p=h[y,x].astype(int)
      if p[3] and p[2]>p[0]+25 and y<6:h[y,x]=C['W'] if y<5 else C['w']
  fish=["..LLLL.L","LLLLLLLL","..LLLL.L"]
  for j,row in enumerate(fish):
    for i,ch in enumerate(row):
      if ch=='L':h[3+j,10+i]=C['B']
  # narrower brim
  for y in range(6,12):
    for x in list(range(0,3))+list(range(W-3,W)):h[y,x]=0
  # beard
  rows=["...sHHHHHHHHHHHHs...","...HHHHHHzzHHHHHH...","...hHHHHHHHHHHHHh...","....hhHHHHHHHHhh....","......hhhhhhhh......"]
  for j,row in enumerate(rows):
    for i,ch in enumerate(row):
      if ch!='.':h[16+j,4+i]=C[ch]
  for j,row in enumerate(["OHHO","OHHO"]):pass
  return h
def bhead():
  f=fhead().astype(int);H,W=f.shape[:2];h=np.zeros_like(f)
  for y in range(H):
    for x in range(W):
      R,G,B,A=f[y,x]
      if not A:continue
      if y in range(6,12) and (x<5 or x>W-6):continue
      dark=R+G+B<200
      if dark and (y<6 or x<6 or x>W-7):h[y,x]=C['O'];continue
      if y<=9:h[y,x]=C['b'] if (y==9 or x==13 or x==14) else (C['L'] if y==2 and 9<x<18 else C['B'])
      elif y<=14:h[y,x]=C['m'] if y==14 else (C['h'] if (x%5==0) or x<7 or x>W-8 else C['H'])
      elif 10<=x<=17 and y<=17:h[y,x]=C['s'] if y<17 else C['z']
      else:continue
  for y in (7,8):
    for x in range(12,16):h[y,x]=C['H']
  for y in range(1,6):h[y,13]=C['B'] if y>2 else h[y,13]
  m=h[...,3]>0;o=np.zeros_like(m);o[1:]|=m[:-1];o[:-1]|=m[1:];o[:,1:]|=m[:,:-1];o[:,:-1]|=m[:,1:];o&=~m;h[o]=C['O']
  for y in range(11,15):
    for x in (5,W-6):h[y,x]=C['s']
  return h.astype(np.uint8)
def paste(dst,src,x0,y0):
  m=src[...,3]>0;H,W=src.shape[:2];dst[y0:y0+H,x0:x0+W][m]=src[m]
def front(k=0):
  s=fb2.front(k);A=s.a;oy=-1 if k%2 else 0
  A[:19+oy+1]=0  # remove old head
  A[19+oy:21+oy,7:19][A[19+oy:21+oy,7:19,3]>0]=A[19+oy:21+oy,7:19][A[19+oy:21+oy,7:19,3]>0]
  H=fhead();big=np.zeros((44,32,4),np.uint8);big[:,3:29]=0
  out=np.zeros((44,32,4),np.uint8);out[:,3:29]=A;paste(out,H,2,oy+1)
  return out
def back(k=0):
  s=fb2.back(k);A=s.a;oy=-1 if k%2 else 0
  out=np.zeros((44,32,4),np.uint8);out[:,3:29]=A
  out[:18+oy]=np.where(out[:18+oy,...,3:4]>0,out[:18+oy],0)
  # clear old head but keep rod/bobber pixels to the right
  out[:19+oy,3:25]=0
  paste(out,bhead(),2,oy+1)
  return out
if __name__=='__main__':
  side=np.array(Image.open('nat44.png').crop((0,0,35,44)))
  fr=[side]+[front(k) for k in range(4)]+[back(k) for k in range(4)]
  Wt=sum(f.shape[1]+2 for f in fr);sh=Image.new('RGBA',(Wt,44),(60,140,70,255));x=0
  for f in fr:sh.alpha_composite(Image.fromarray(f),(x,0));x+=f.shape[1]+2
  sh.resize((Wt*7,44*7),Image.NEAREST).save('fbv3.png')
