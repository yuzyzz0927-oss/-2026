import cv2,numpy as np,base64,io
from PIL import Image,ImageDraw,ImageFilter
W,H=801,1119
im=cv2.imread('front_clean.png')
m=np.zeros(im.shape[:2],np.uint8); cv2.rectangle(m,(160,70),(182,95),255,-1)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); m=((g<170)&(m>0)).astype(np.uint8)*255; m=cv2.dilate(m,np.ones((5,5),np.uint8))
im=cv2.inpaint(im,m,5,cv2.INPAINT_TELEA)
im=im[0:1062,0:801]
pil=Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)).resize((W,H),Image.LANCZOS)
def rmask(w,h,r):
    a=Image.new('L',(w*4,h*4),0);ImageDraw.Draw(a).rounded_rectangle((0,0,w*4-1,h*4-1),r*4,fill=255);return a.resize((w,h),Image.LANCZOS)
al=rmask(W,H,30)
# green frame selection
hsv=np.array(pil.convert('HSV')).astype(float)
h=hsv[...,0]*360/255; s=hsv[...,1]/255; v=hsv[...,2]/255
grn=((h>55)&(h<170)&(s>.18)).astype(float)
# exclude art window
grn[int(155/1062*H):int(597/1062*H),65:750]=0
gm=Image.fromarray((grn*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
gmf=np.array(gm).astype(float)/255
# gold variant
rgb=np.array(pil).astype(float)
lum=(rgb@[.299,.587,.114])[...,None]/255
gold=np.clip(np.concatenate([lum*1.25*255+40,lum*1.0*255+18,lum*.45*255],-1),0,255)
gold=gold*np.array([1.05,.93,.62])+[18,8,0]
gold=np.clip(gold,0,255)
gr=rgb*(1-gmf[...,None])+gold*gmf[...,None]
gpil=Image.fromarray(gr.astype(np.uint8))
def enc(p,a,q=80):
    p=p.copy();p.putalpha(a);b=io.BytesIO();p.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
out={}
out['base']=enc(pil,al); out['gold']=enc(gpil,al)
fm=gm.resize((200,280),Image.LANCZOS); b=io.BytesIO(); Image.merge('LA',(fm,fm)).save(b,'PNG',optimize=True)
out['mask']='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
s=Image.open('sample.png').convert('RGB').crop((1037,250,1385,710)).resize((W,H),Image.LANCZOS)
out['back']=enc(s,al,78)
pil.save('base.png');gpil.save('gold.png');s.save('backup.png');gm.save('fmask.png')
import json;json.dump(out,open('tcimg.json','w'))
print({k:len(v)//1024 for k,v in out.items()})
