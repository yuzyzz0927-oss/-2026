from PIL import Image, ImageOps
import numpy as np
from collections import deque
im=Image.open('/home/user/t/v5in/cover.png').convert('RGB');a=np.array(im).astype(int);H,W,_=a.shape
mx=a.max(2);mn=a.min(2);bg=(mn>200)&(mx-mn<18)
vis=np.zeros((H,W),bool);q=deque()
for x in range(W):
  for y in (0,H-1):
    if bg[y,x]:vis[y,x]=1;q.append((y,x))
for y in range(H):
  for x in (0,W-1):
    if bg[y,x] and not vis[y,x]:vis[y,x]=1;q.append((y,x))
while q:
  y,x=q.popleft()
  for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
    ny,nx=y+dy,x+dx
    if 0<=ny<H and 0<=nx<W and bg[ny,nx] and not vis[ny,nx]:vis[ny,nx]=1;q.append((ny,nx))
alpha=np.where(vis,0,255).astype(np.uint8)
rgba=np.dstack([a.astype(np.uint8),alpha]);img=Image.fromarray(rgba,'RGBA')
bb=img.getbbox();print('bbox',bb);img=img.crop(bb)
img.save('/home/user/t/v5in/cover_cut.png')
