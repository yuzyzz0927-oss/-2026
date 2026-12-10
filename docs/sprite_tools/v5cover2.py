from PIL import Image
import numpy as np,random,sys
random.seed(5)
im=Image.open('/home/user/t/v5in/cover_cut.png');a=np.array(im).astype(float)
H,W,_=a.shape;asp=float(sys.argv[1]);NH=int(W/asp);add=NH-H
y0,y1=372,396;ins=384;X0,X1=200,948
band=np.array([a[random.randint(y0,y1-1)] for _ in range(add)])
src=a[958:1032,215:520]  # clean leather
P,O=64,18;st=P-O
acc=np.zeros((add+P,X1-X0+P,4));wt=np.zeros((add+P,X1-X0+P,1))
w1=np.minimum(1,np.minimum(np.arange(P)+1,P-np.arange(P))/O)
wm=(w1[:,None]*w1[None,:])[...,None]
for y in range(0,add+1,st):
  for x in range(0,X1-X0+1,st):
    sy=random.randint(0,src.shape[0]-P);sx=random.randint(0,src.shape[1]-P)
    acc[y:y+P,x:x+P]+=src[sy:sy+P,sx:sx+P]*wm;wt[y:y+P,x:x+P]+=wm
tex=(acc/np.maximum(wt,1e-6))[:add,:X1-X0]
# match brightness to band region average
tex*= (a[y0:y1,X0:X1,:3].mean()/tex[...,:3].mean()) if False else 1
band[:,X0:X1]=tex
# soft blend near X0/X1 (8px)
for k in range(8):
  t=(k+1)/9
  band[:,X0+k]=band[:,X0+k]*t+np.array([a[random.randint(y0,y1-1)][X0+k] for _ in range(add)])*(1-t)
out=np.concatenate([a[:ins],band,a[ins:]],0).clip(0,255).astype(np.uint8)
o=Image.fromarray(out,'RGBA');o.save('/home/user/t/v5in/cover_tall.png')
s=o.resize((560,int(560*o.height/o.width)),Image.LANCZOS);s.save('/home/user/t/v5in/cover_tall.webp',quality=84,method=6);print(s.size)
