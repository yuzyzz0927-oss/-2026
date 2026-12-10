from comp import *
import numpy as np
PAD=8;FW=40;FH=52
base=np.array(Image.open('nat44.png').crop((0,0,35,44)))
def clean_side(a):
  a=a.copy()
  for y in range(44):
    lim=8 if y<=16 else 9 if y<=22 else 12 if y<=27 else -1
    a[y,:lim+1]=0
  for y in range(5,26):
    for x in range(0,14):
      r,g,b,al=[int(v) for v in a[y,x]]
      if al and r-b>10 and r<120:a[y,x]=0
  return a
def frame_from(a,dx=0):
  s=Spr(FW,FH);s.a[PAD:PAD+44,dx:dx+35]=a;return s
def outline_layer(layer):
  m=layer[...,3]>0;o=np.zeros_like(m);o[1:]|=m[:-1];o[:-1]|=m[1:];o[:,1:]|=m[:,:-1];o[:,:-1]|=m[:,1:];o&=~m;layer[o]=C['O'];return layer
def comp(dst,layer):
  m=layer[...,3]>0;dst[m]=layer[m]
def side_pose(lean=0,drop=0,hands=None,far=None,behind=False):
  a=clean_side(base)
  # erase near arm -> vest
  for y in range(23,29):
    for x in range(14,19):
      if a[y,x,3]:a[y,x]=C['V'] if x<18 else C['v']
  for y in range(29,33):
    for x in range(14,20):
      if a[y,x,3]:a[y,x]=C['V'] if y<31 else C['q']
  s=Spr(FW,FH)
  # legs (rows 33+) stay, upper body shifted
  up=a[:33].copy();lo=a[33:].copy()
  s.a[PAD+33:PAD+44,4:39]=lo
  ys=PAD+drop;s2=np.zeros_like(s.a);s2[ys:ys+33,max(0,4+lean):39+lean]=up[:,max(0,-(4+lean)):35-max(0,4+lean+35-FW)]
  comp(s.a,s2)
  # waist fill gap when leaning
  sh=(22+lean,PAD+23+drop)  # shoulder
  def arm(hx,hy,col_s,col_hand,behind):
    L=Spr(FW,FH);x0,y0=sh;d=max(1,((hx-x0)**2+(hy-y0)**2)**.5);k=min(1,3.5/d);ex,ey=x0+(hx-x0)*k,y0+(hy-y0)*k
    L.line(x0-1,y0,ex-1,ey,'T',3);L.line(ex,ey,hx,hy,col_s,2);L.rect(hx-1,hy-1,hx+1,hy+1,col_hand)
    outline_layer(L.a)
    if behind:m=(L.a[...,3]>0)&(s.a[...,3]==0);s.a[m]=L.a[m]
    else:comp(s.a,L.a)
  if far:arm(far[0],far[1],'s','z',True)
  if hands:arm(hands[0],hands[1],'S','S',behind)
  return s
POSES={}
POSES['hold']=side_pose(0,0,(29,PAD+28),(30,PAD+27))
POSES['cast0']=side_pose(-2,1,(9,PAD+11),(11,PAD+10),True)
POSES['cast1']=side_pose(2,0,(32,PAD+19),(33,PAD+18))
POSES['fight0']=side_pose(-2,1,(27,PAD+27),(28,PAD+26))
POSES['fight1']=side_pose(-3,2,(26,PAD+29),(27,PAD+28))
POSES['lift']=side_pose(0,0,(33,PAD+9),(34,PAD+8))
POSES['hug']=side_pose(-1,1,(29,PAD+25),(30,PAD+26))
POSES['yank']=side_pose(-4,2,(25,PAD+17),(27,PAD+16))
POSES['pulled']=side_pose(3,1,(35,PAD+30),(36,PAD+29))
POSES['victory']=side_pose(-1,0,(34,PAD+7),(22,PAD-3),True)
POSES['show']=side_pose(-2,0,(37,PAD+16),(25,PAD+30))
if __name__=='__main__':
  ks=list(POSES);W=(FW+2)*len(ks);sh=Image.new('RGBA',(W,FH),(60,140,70,255))
  for i,k in enumerate(ks):sh.alpha_composite(POSES[k].img(),(i*(FW+2),0))
  sh.resize((W*6,FH*6),Image.NEAREST).save('posev.png')
