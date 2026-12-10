import sys,numpy as np
from PIL import Image,ImageFilter
src,dst=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGBA').resize((1260,1760),Image.LANCZOS);a=np.array(im)
m=Image.open('/home/user/t/tc/fmask.png').resize((1260,1760)).filter(ImageFilter.MaxFilter(9))
ok=np.array(m)>40
H,W=ok.shape;yy,xx=np.mgrid[0:H,0:W];edge=(xx<55)|(xx>W-56)|(yy<45)|(yy>H-46)
ok=ok|edge;ok[255:992,101:1181]=False
removed=(a[...,3]>20)&~ok
print('removed px',int(removed.sum()))
a[...,3]=np.where(ok,a[...,3],0);Image.fromarray(a).save(dst)
import cv2
a=np.array(Image.open(dst));al=(a[...,3]>20).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(al,8)
for i in range(1,n):
    x,y,w,h,ar=st[i]
    corner=(y<130 or y>1630)and(x<220 or x>1040)
    if ar<400 and not corner: a[lab==i,3]=0;print('rm',x,y,w,h,ar)
Image.fromarray(a).save(dst)
