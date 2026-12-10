import cv2,numpy as np
im=cv2.imread('front.png')
H,W=im.shape[:2]
boxes={'rk':(88,55,168,128),'name':(212,58,478,128),'size':(548,78,684,118),
'rib':(168,618,652,656),'desc':(68,672,764,708),'stars':(340,732,566,780),
'r1':(325,790,745,828),'r2':(325,842,745,882),'r3':(325,895,745,930),
'fd':(255,965,450,1003),'fc':(640,965,740,1003)}
mask=np.zeros((H,W),np.uint8)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
for k,(x0,y0,x1,y1) in boxes.items():
    sub=g[y0:y1,x0:x1]
    thr=np.percentile(sub,70)-45 if k!='stars' else 150
    m=(sub<thr).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((5,5),np.uint8),iterations=1)
    mask[y0:y1,x0:x1]=np.maximum(mask[y0:y1,x0:x1],m)
cv2.imwrite('mask.png',mask)
out=cv2.inpaint(im,mask,6,cv2.INPAINT_TELEA)
cv2.imwrite('front_clean.png',out)
