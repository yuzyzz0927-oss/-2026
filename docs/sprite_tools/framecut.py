import numpy as np,cv2
from PIL import Image,ImageFilter
import sys
SRC,K=sys.argv[1],sys.argv[2]
s=Image.open(SRC).convert('RGB').resize((1260,1760),Image.LANCZOS)
a=np.array(s);hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV_FULL).astype(float)
h=hsv[...,0]*360/255;sat=hsv[...,1]/255;v=hsv[...,2]/255
gold=(h>32)&(h<62)&(sat>.42)&(v>.5)
sak=((h>290)|(h<12))&(sat>.06)&(sat<.42)&(v>.72)
gem=((h>300)|(h<8))&(sat>.5)&(v>.25)
white=(sat<.12)&(v>.9)  # petal highlights
pur=(h>250)&(h<300)&(sat>.3)&(v>.3)
blu=(h>185)&(h<245)&(sat>.25)&(v>.35)
dec=gold|sak|gem|pur|blu
m=Image.open('/home/user/t/tc/fmask.png').resize((1260,1760)).filter(ImageFilter.MaxFilter(9))
ok=np.array(m)>40
H,W=ok.shape;yy,xx=np.mgrid[0:H,0:W];edge=(xx<60)|(xx>W-61)|(yy<50)|(yy>H-51)
zone=(ok|edge);zone[255:992,101:1181]=False;zone[40:262,80:335]=False
if K=='LR':
    zone[225:262,300:1185]=False;zone[990:1080,140:1120]=False;zone[1000:1700,95:1165]=False
    zone[18:430,1075:1242]=True;zone[255:992,101:1181]=False;zone[100:200,840:1075]=False
if K=='GOD':
    zone[:]=False;zone[:60,:]=True;zone[-60:,:]=True;zone[:,:62]=True;zone[:,-62:]=True
    zone[255:1700,:98]=True;zone[255:1700,-98:]=True;zone[255:992,101:1181]=False
    dec=np.ones_like(dec);white=np.zeros_like(white)
zone[:18,:]=False;zone[-18:,:]=False;zone[:,:18]=False;zone[:,-18:]=False
d=(dec&zone).astype(np.uint8)
# include petal whites only adjacent to sakura
sk=cv2.dilate(((sak|blu)&zone).astype(np.uint8),np.ones((7,7),np.uint8))
d=d|((white&zone).astype(np.uint8)&sk)
d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(d,8)
keep=np.zeros_like(d)
for i in range(1,n):
    if st[i,4]>=60: keep[lab==i]=1
al=cv2.GaussianBlur(keep.astype(np.float32)*255,(3,3),0)
out=np.dstack([a,al.astype(np.uint8)])
Image.fromarray(out).save('/home/user/-2026/assets/cards/frame/'+K+'.png')
b=Image.open('/home/user/-2026/docs/card_ref/template/card_base.png').convert('RGBA');b.alpha_composite(Image.fromarray(out))
b.convert('RGB').resize((630,880)).save('/tmp/'+K+'c.png')
dk=Image.new('RGBA',(1260,1760),(30,30,50,255));dk.alpha_composite(Image.fromarray(out));dk.convert('RGB').resize((630,880)).save('/tmp/'+K+'a.png')
