from poses import *
import fb3, base64, io
FR=[];NAMES=[]
side=np.array(Image.open('nat44.png'))
for i in range(8):
  s=Spr(FW,FH);s.a[PAD:PAD+44,4:39]=side[:,i*35:(i+1)*35];FR.append(s.a);NAMES.append(f'side{i}')
def pad(arr):
  s=Spr(FW,FH);s.a[PAD:PAD+44,7:39]=arr;return s.a
for k in range(4):FR.append(pad(fb3.front(k)));NAMES.append(f'down{k}')
for k in range(4):FR.append(pad(fb3.back(k)));NAMES.append(f'up{k}')
for k in ['hold','cast0','cast1','fight0','fight1','lift','hug']:FR.append(POSES[k].a);NAMES.append(k)
# front hold: both hands to center
fa=pad(fb3.front(0))
L=Spr(FW,FH)
for x0 in (14,32):
  L.line(x0,PAD+25,23,PAD+29,'S',2)
L.rect(22,PAD+28,24,PAD+30,'S');outline_layer(L.a);comp(fa,L.a);FR.append(fa);NAMES.append('fronthold')
for k in ['yank','pulled','victory','show']:FR.append(POSES[k].a);NAMES.append(k)
sheet=Image.new('RGBA',(FW*len(FR),FH))
for i,a in enumerate(FR):sheet.paste(Image.fromarray(a),(i*FW,0))
big=sheet.resize((sheet.width*2,FH*2),Image.NEAREST)
big.save('hero_full.png',optimize=True)
b=io.BytesIO();big.save(b,'PNG',optimize=True);open('uri2.txt','w').write(base64.b64encode(b.getvalue()).decode())
print(NAMES,len(open('uri2.txt').read()))
v=Image.new('RGBA',sheet.size,(60,140,70,255));v.alpha_composite(sheet);v.resize((sheet.width*3,FH*3),Image.NEAREST).save('fullv.png')
