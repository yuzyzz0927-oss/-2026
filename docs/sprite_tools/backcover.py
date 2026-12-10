from PIL import Image
import numpy as np,random
random.seed(9)
im=Image.open('/home/user/t/v5in/cover_tall.png');a=np.array(im).astype(float);H,W,_=a.shape
src=a[1450:1520,215:520] if False else None
orig=np.array(Image.open('/home/user/t/v5in/cover_cut.png')).astype(float)
src=orig[958:1032,215:520]
X0,X1,Y0,Y1=196,952,52,H-80
P,O=64,18;st=P-O;h=Y1-Y0;w=X1-X0
acc=np.zeros((h+P,w+P,4));wt=np.zeros((h+P,w+P,1))
w1=np.minimum(1,np.minimum(np.arange(P)+1,P-np.arange(P))/O);wm=(w1[:,None]*w1[None,:])[...,None]
for y in range(0,h+1,st):
  for x in range(0,w+1,st):
    sy=random.randint(0,src.shape[0]-P);sx=random.randint(0,src.shape[1]-P)
    acc[y:y+P,x:x+P]+=src[sy:sy+P,sx:sx+P]*wm;wt[y:y+P,x:x+P]+=wm
tex=(acc/np.maximum(wt,1e-6))[:h,:w]
b=a.copy()
# keep stitching: only replace inside inner stitch (approx x 215..935, y 70..H-100)
ix0,ix1,iy0,iy1=218,930,72,H-104
b[iy0:iy1,ix0:ix1]=tex[iy0-Y0:iy1-Y0,ix0-X0:ix1-X0]
# restore metal corners
b[:175,865:]=a[:175,865:];b[H-215:,845:]=a[H-215:,845:]
out=Image.fromarray(b.clip(0,255).astype(np.uint8),'RGBA').transpose(Image.FLIP_LEFT_RIGHT)
out.save('/home/user/t/v5in/back_tall.png')
s=out.resize((560,int(560*out.height/out.width)),Image.LANCZOS);s.save('/home/user/t/v5in/back_tall.webp',quality=84,method=6)
s.resize((280,int(280*out.height/out.width))).save('/home/user/t/v5in/bk_s.png')
