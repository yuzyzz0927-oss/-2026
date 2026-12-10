from PIL import Image,ImageDraw;import numpy as np;from scipy import ndimage as nd
a=np.array(Image.open('s4.png').convert('RGBA'))
bg=a[...,3]<110
m=~bg;lab,n=nd.label(nd.binary_closing(m,iterations=2))
sz=nd.sum(m,lab,range(1,n+1));objs=nd.find_objects(lab)
big=[(i+1,o) for i,o in enumerate(objs) if sz[i]>800]
big.sort(key=lambda t:(t[1][0].start//200,t[1][1].start))
def get(j):
  i,o=big[j];mm=(lab==i)&m;mm=nd.binary_dilation(mm,iterations=1)&(a[...,3]>=60)
  sub=a.copy();sub[~mm]=0;sub=sub[o[0].start:o[0].stop,o[1].start:o[1].stop];return sub
if __name__=='__main__':
  ims=[get(j) for j in range(len(big))]
  W=260;H=250;cols=10;rows=4
  sh=Image.new('RGB',(W*cols,H*rows),(90,160,90));d=ImageDraw.Draw(sh)
  for j,s in enumerate(ims):
    im=Image.fromarray(s);x=(j%cols)*W;y=(j//cols)*H;bgc=Image.new('RGBA',im.size,(90,160,90,255));bgc.alpha_composite(im);sh.paste(bgc.convert('RGB'),(x+5,y+20));d.text((x+5,y+3),str(j),fill=(255,255,0))
  sh.resize((sh.width//2,sh.height//2)).save('all4.png')
