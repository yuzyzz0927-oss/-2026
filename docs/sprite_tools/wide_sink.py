from PIL import Image
import base64,io,re,sys
# もとの 水道の絵（index.html の kitchenSheet）を よこ 2倍に 広げる。python3 docs/sprite_tools/wide_sink.py index.html > sink.b64
src=open(sys.argv[1],encoding='utf8').read()
s=Image.open(io.BytesIO(base64.b64decode(re.search(r"kitchenSheet\.src='data:image/png;base64,([^']+)'",src)[1]))).convert('RGBA').crop((0,112,44,154));W=88
o=Image.new('RGBA',(W,42))
def col(c,y0,y1,x,w=1): o.paste(s.crop((c,y0,c+1,y1)).resize((w,y1-y0),0),(x,y0))
def part(a,b,y0,y1,x): o.paste(s.crop((a,y0,b,y1)),(x,y0)); return x+b-a
# top: worktop | basin | rack
x=part(0,5,0,20,0)
col(9,0,20,x,22)
top=[(196,205,201),(182,192,189),(172,183,181),(166,178,177),(163,175,174),(160,172,172),(163,175,174),(168,180,178),(172,184,182),(180,190,187)]
for i in range(22):
    for k,y in enumerate(range(9,19)): o.putpixel((x+i,y),top[k]+(255,))
    if i%7==3:
        for y in (12,16): o.putpixel((x+i,y),(188,199,196,255))
x+=22
o.putpixel((x-1,9),(110,124,128,255))
x=part(5,12,0,20,x); col(9,0,20,x,6); x+=6
x=part(12,26,0,20,x); col(25,0,20,x,3); x+=3; x=part(26,30,0,20,x)
rk=W-x-14
for k in range(rk): col(30+k%3,0,20,x+k)
part(30,44,0,20,x+rk)
# front: four doors
x=part(0,5,20,42,0)
for i,(a,b,ex) in enumerate([(5,22,2),(22,39,3),(5,22,2),(22,39,3)]):
    p=a+3; x=part(a,p,20,42,x); col(p,20,42,x,ex); x+=ex; x=part(p,b,20,42,x)
    if i==1: col(21,20,42,x-1)
part(39,44,20,42,W-5)
R=5;t=Image.new('RGBA',(W,42+R));t.paste(o.crop((0,0,W,15)),(0,0))
for k in range(R): t.paste(o.crop((0,14,W,15)),(0,15+k))
t.paste(o.crop((0,15,W,42)),(0,15+R))
t=t.resize((80,43),0)
b=io.BytesIO();t.save(b,'PNG');print(base64.b64encode(b.getvalue()).decode(),end='')
