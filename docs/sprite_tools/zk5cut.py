import numpy as np,json,base64,io
from PIL import Image
from scipy import ndimage
im=np.asarray(Image.open('/home/user/t/zk5/ref.png').convert('RGB')).astype(float)
B={'ringF':(596,170,696,220),'bar':(471,216,489,241),'paper':(628,427,797,624),'inside':(813,426,1004,626),'cover':(1028,409,1241,630)}
OUT={}
for k,(x0,y0,x1,y1) in B.items():
    c=im[y0:y1,x0:x1]
    edge=np.concatenate([c[0],c[-1],c[:,0],c[:,-1]]);bg=np.median(edge,axis=0)
    d=np.sqrt(((c-bg)**2).sum(2))
    if k=='bar':
        a=np.ones(c.shape[:2])
    elif k=='ringF':
        lum=c.mean(2);a=np.clip((lum-bg.mean()-6)/30,0,1)
    else:
        a=np.clip((d-18)/22,0,1)
        m=ndimage.binary_fill_holes(a>0.5);a=np.maximum(a,m.astype(float));a=ndimage.gaussian_filter(a,0.6)
        lab,n=ndimage.label(a>0.5);
        if n>1:
            sz=ndimage.sum(np.ones_like(a),lab,range(1,n+1));keep=lab==(1+int(np.argmax(sz)));a=a*ndimage.binary_dilation(keep,iterations=2)
    rgba=np.dstack([c,a*255]).astype(np.uint8);img=Image.fromarray(rgba,'RGBA')
    bb=img.getbbox();img=img.crop(bb);img.save(f'/home/user/t/zk5/{k}.png')
    b=io.BytesIO();img.save(b,'WEBP',quality=88);OUT[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    print(k,img.size,len(OUT[k])//1024)
json.dump(OUT,open('/home/user/t/zk5/parts.json','w'))
