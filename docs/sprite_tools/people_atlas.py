# リポジトリの いちばん上で python3 docs/sprite_tools/people_atlas.py（numpy・scipy・Pillow が いる）。
# assets/diner/ の 人の絵を 切り出して、70ドットくらいの people_atlas.png（80×84 の こま、18列）に ならべる。
import os,numpy as np
from PIL import Image
from scipy import ndimage as nd
D='assets/diner/'
S={'A':('川辺食堂の18人の常連客',3,6),'Ar':('右向き18人のレトロRPGスプライト',3,6),'Ab':('18人の後ろ姿ピクセルスプライト',3,6),
'B':('釣り町食堂の新顔18人',3,6),'Br':('右向き18人のレトロスプライトシート',3,6),'Bb':('18人の後ろ姿レトロスプライト',3,6),
'C':('和風食堂の新客6人スプライトシート',3,6),'E':('田舎食堂の4人客・三方向スプライト',3,4),'F':('田舎食堂の四人客、三方向ピクセルアート',3,4),
'M':('丸眼鏡の母親・三面図ピクセルスプライト',1,3),'N':('川辺食堂のお母さん9体スプライトシート',3,3)}
INK=(26,18,10);CW,CH,BOT=80,84,81
scale={'A':70/285,'Ar':70/285,'Ab':70/285,'B':70/285,'Br':70/285,'Bb':70/285,'C':70/285,'E':70/330,'F':70/330,'M':73/690,'N':73/392}
def cells(k):
    f,r,c=S[k];a=np.asarray(Image.open(D+f+'.png').convert('RGB')).astype(float)
    white=(a.min(2)>225);lab,n=nd.label(white);edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    fg=~np.isin(lab,list(edge));l2,m=nd.label(nd.binary_opening(fg),np.ones((3,3)));sz=nd.sum(fg,l2,range(1,m+1));bx=nd.find_objects(l2)
    # enclosed white holes between hair/arms: leave
    L=[]
    for i in range(m):
        if sz[i]>3000:
            b=bx[i];L.append((b[0].start,(b[1].start+b[1].stop)/2,b,l2==i+1))
    L.sort(key=lambda q:q[0]);R=[]
    H=a.shape[0]/r
    L.sort(key=lambda q:(int((q[2][0].start+q[2][0].stop)/2/H),q[1]))
    for q in L:R.append((a[q[2]],q[3][q[2]]))
    return [R[i*c:(i+1)*c] for i in range(r)]
def shrink(im,m,s):
    h,w=m.shape;out=np.zeros((CH,CW,4),np.uint8)
    foot=np.where(m[int(h*.72):].any(0))[0];cx=(foot[0]+foot[-1])/2
    for Y in range(CH):
        y1=h-(BOT-1-Y)/s;y0=y1-1/s
        if y1<=0.5 or y0>=h:continue
        for X in range(CW):
            x0=cx+(X-CW/2)/s;x1=x0+1/s
            a0,a1,b0,b1=[int(round(v)) for v in(max(0,y0),min(h,y1),max(0,x0),min(w,x1))]
            if a1<=a0 or b1<=b0:continue
            mm=m[a0:a1,b0:b1];
            if mm.sum()<.5/s/s:continue
            px=im[a0:a1,b0:b1][mm];dk=px.max(1)<95
            if dk.mean()>.42:c=px[dk].mean(0);c=INK if c.max()<48 else c
            else:c=np.median(px[~dk],0)
            out[Y,X,:3]=c;out[Y,X,3]=255
    return out
g={k:cells(k) for k in S}
P=[]
for f,s,b in(('A','Ar','Ab'),('B','Br','Bb')):
    for r in range(3):
        for c in range(6):P.append([(g[f][r][c],f),(g[s][r][c],s),(g[b][r][c],b)])
for k in 'CEF':
    for c in range(len(g[k][0])):P.append([(g[k][r][c],k) for r in range(3)])
P.append([(g['M'][0][c],'M') for c in range(3)])
P.append([(g['N'][1][c],'N') for c in range(3)]);P.append([(g['N'][2][c],'N') for c in range(3)])
print(len(P));COL=18;rows=-(-len(P)*3//COL);A=np.zeros((rows*CH,COL*CW,4),np.uint8);tops=[]
for i,p in enumerate(P):
    for j,((im,m),k) in enumerate(p):
        o=shrink(im,m,scale[k]);n=i*3+j;y,x=n//COL*CH,n%COL*CW;A[y:y+CH,x:x+CW]=o
        if o[:,0,3].any() or o[:,-1,3].any() or o[0,:,3].any():print('clip',i,j)
        if j==1: # sleeve: middle of the side body
            q=o[50:57,34:46];q=q[(q[...,3]>0)&(q[...,:3].max(2)>60)][:,:3].astype(int)
            q=q[~((q[:,0]>215)&(np.abs(q[:,1]-185)<25)&(np.abs(q[:,2]-125)<30))]
            u,ct=np.unique(q//24,axis=0,return_counts=True);b=u[ct.argmax()];t=q[(q//24==b).all(1)].mean(0).astype(int);tops.append('#%02x%02x%02x'%tuple(t))
im=Image.fromarray(A);q=im.convert('RGB').quantize(255,dither=0);al=A[...,3]>0
ar=np.asarray(q).copy();ar[~al]=255;r=Image.fromarray(ar,'P');pal=q.getpalette()[:765];r.putpalette(pal+[0]*(768-len(pal)));r.save('assets/diner/people_atlas.png',transparency=255)
print(im.size,os.path.getsize('assets/diner/people_atlas.png'),tops)
