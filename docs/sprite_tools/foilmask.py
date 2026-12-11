# foil masks (white + alpha) for card base / gold base / back
import numpy as np, sys
from PIL import Image, ImageFilter
W=400
def hsv(im):
    a=np.asarray(im.convert('RGB')).astype(float)/255
    r,g,b=a[...,0],a[...,1],a[...,2];mx=a.max(-1);mn=a.min(-1);d=mx-mn+1e-6
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60
    s=np.where(mx>0,(mx-mn)/(mx+1e-6),0);return h,s,mx
def win(m,H,Wd):
    y0,y1=int(.145*H)+2,int((.145+.418)*H)-2;x0,x1=int(.0805*Wd)+2,int((.0805+.8565)*Wd)-2
    m[y0:y1,x0:x1]=0;return m
def soft(m,lo,hi):return np.clip((m-lo)/(hi-lo),0,1)
def make(src,kind):
    im=Image.open(src).convert('RGBA');H0=im.height*W//im.width;im=im.resize((W,H0),Image.LANCZOS)
    h,s,v=hsv(im);al=np.asarray(im)[...,3]/255
    if kind=='base':
        m=((h>30)&(h<58)).astype(float)*soft(s,.55,.7)*soft(v,.5,.7);m=win(m,H0,W)
    elif kind=='gold':
        m=((h>30)&(h<58)).astype(float)*soft(s,.55,.7)*soft(v,.5,.7);m=win(m,H0,W)
    else:
        m=((h>25)&(h<65)).astype(float)*soft(s,.18,.35)*soft(v,.5,.75)
    m=m*al
    mi=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6))
    mm=np.asarray(mi).astype(float)/255
    hgt=np.asarray(mi.filter(ImageFilter.GaussianBlur(2.2))).astype(float)/255
    gy,gx=np.gradient(hgt)
    d=(gx+gy)/np.sqrt(2)  # >0: height rises toward down-right => edge faces up-left
    A=np.clip(d*14,0,1)*mm; B=np.clip(-d*14,0,1)*mm
    out=[]
    for k,arr in [('',mm),('A',A),('B',B)]:
        rgba=np.zeros((H0,W,4),'uint8');rgba[...,:3]=255;rgba[...,3]=(np.clip(arr,0,1)*255).astype('uint8')
        Image.fromarray(rgba).save(f'/home/user/t/foil/{kind}{k}.webp',quality=70,method=6)
        out.append(arr)
    return out
for kind in ['base','gold','back']:
    o=make(f'/tmp/img_{kind}.png',kind)
    print(kind,[round(float(a.mean()),3) for a in o])
