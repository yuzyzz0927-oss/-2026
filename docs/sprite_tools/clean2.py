import numpy as np
from PIL import Image
from scipy import ndimage as nd
im=np.array(Image.open('/mnt/user-data/attachments/96814dd0-20d5-53a3-ab38-45dfb8ae37d7/4090243d-6C011934-E2C3-4DB9-BC58-F7AB90426B06.png').convert('RGBA')).astype(int)
r,g,b,a=[im[...,i] for i in range(4)]
mx=np.maximum(np.maximum(r,g),b);mn=np.minimum(np.minimum(r,g),b);luma=(r*3+g*6+b)/10
sat=(mx-mn)/np.maximum(mx,1)
bgish=(a<200)|((sat<0.16)&(luma>110))
barrier=nd.binary_dilation(~bgish,iterations=4)
lab,n=nd.label(~barrier)
edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]);edge.discard(0)
bg0=np.isin(lab,list(edge))
bg=nd.binary_dilation(bg0,iterations=6)&bgish
fg=~bg
fg=nd.binary_opening(fg,iterations=1)
out=im.copy();out[~fg]=0;out[fg,3]=255
Image.fromarray(out.astype(np.uint8)).save('clean.png')
cols=fg.sum(0);rows=np.nonzero(fg.sum(1))[0];print(rows[0],rows[-1])
runs=[];inr=False
for x in range(fg.shape[1]):
  if cols[x]>0 and not inr:s=x;inr=True
  if cols[x]==0 and inr:runs.append((s,x));inr=False
print(runs)
