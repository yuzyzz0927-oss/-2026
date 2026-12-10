import numpy as np
from PIL import Image
def hx(h):return tuple(int(h[i:i+2],16) for i in (1,3,5))+(255,)
C=dict(O='#282525',W='#ecdbbd',w='#d2c3ab',B='#3e5678',b='#34455e',L='#6f8fb8',H='#eae3d7',h='#b0aca4',S='#f4c67f',s='#dda86d',z='#bd905b',G='#2a2a2e',g='#5a5c62',
  V='#3e5678',v='#2f3f58',T='#ecdbbd',t='#d2c3ab',P='#bd905b',p='#997752',q='#76633e',D='#504639',d='#3f3429',N='#66753c',n='#4b5730',R='#6b4a2a',r='#8a6440',Y='#8a8a8a',y='#5e5e5e',X='#c84030')
C={k:hx(v) for k,v in C.items()}
class Spr:
  def __init__(s,w=30,h=44):s.w,s.h=w,h;s.a=np.zeros((h,w,4),np.uint8);s.lock=np.zeros((h,w),bool)
  def px(s,x,y,c):
    if 0<=x<s.w and 0<=y<s.h:s.a[y,x]=C[c]
  def rect(s,x0,y0,x1,y1,c):
    for y in range(y0,y1+1):
      for x in range(x0,x1+1):s.px(x,y,c)
  def ell(s,cx,cy,rx,ry,c,y0=-99,y1=99):
    for y in range(int(cy-ry)-1,int(cy+ry)+2):
      for x in range(int(cx-rx)-1,int(cx+rx)+2):
        if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1 and y0<=y<=y1:s.px(x,y,c)
  def line(s,x0,y0,x1,y1,c,wd=1):
    n=int(max(abs(x1-x0),abs(y1-y0))*2)+1
    for i in range(n+1):
      t=i/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
      for dx in range(wd):
        for dy in range(wd):s.px(int(round(x))+dx,int(round(y))+dy,c)
  def rows(s,x0,y0,txt):
    for j,row in enumerate(txt.strip('\n').split('\n')):
      for i,ch in enumerate(row):
        if ch not in ' .':s.px(x0+i,y0+j,ch)
  def outline(s):
    m=s.a[...,3]>0;o=np.zeros_like(m)
    o[1:]|=m[:-1];o[:-1]|=m[1:];o[:,1:]|=m[:,:-1];o[:,:-1]|=m[:,1:]
    o&=~m;s.a[o]=C['O']
  def img(s):return Image.fromarray(s.a)
