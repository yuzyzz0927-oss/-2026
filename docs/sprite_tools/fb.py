from comp import *
def mir(half,mid=None):
  out=[]
  for r in half:
    r=r.ljust(11);out.append(r+r[::-1])
  return out
def mir13(half):
  out=[]
  for r in half:
    r=r.ljust(13);out.append(r+r[::-1])
  return out
FHEAD=mir13([
"        BBWWW",
"      BBWWWWW",
"    BBBWWWWWW",
"   BBBWWWWWWL",
"  BBBWWWWWWLL",
"  BBWWWWWWWWL",
" BBBWWWWWWWWW",
" BBBwwwwwwwww",
"BBBBBBBBBBBBB",
" bbbbbbbbbbbb",
"  HHsssssssss",
"  HHhGGGGGGGG",
"  HHhGggGGGGs",
"  HHhSGGGGGSS",
" sHHhSSSSSSSs",
"  HhhsHHHHHHH",
"   hHHHHHHHzz",
"   hHHHHHHHHH",
"    hhHHHHHHH",
"     hhhHHHHH",
"       hhhhhh"])
BHEAD=mir13([
"        BBBBB",
"      BBBBBBB",
"    BBBBBBBBB",
"   BBBBBBBBBB",
"  BBBBBBBBBBB",
"  BBBBBBBBBBb",
" BBBBBBBBBbbb",
" BBBBBBBBbHHH",
" bbbbbbbbbbHH",
"  HHHHHHHHHHH",
" sHhHHHhHHHhH",
" sHhHHHhHHHhH",
"  hhHHhhHHhhH",
"   hhhhhhhhhh",
"     hhhhssss",
"        sssss"])
def front(k=0):
  s=Spr(26,44);oy=-1 if k%2 else 0;ll=2 if k==1 else 0;rl=2 if k==3 else 0;sw=(1 if k==1 else -1 if k==3 else 0)
  # legs
  s.rect(7,32+oy,18,35+oy,'P');s.rect(12,33+oy,13,35+oy,'p')
  s.rect(7,35+oy,11,39-ll,'P');s.rect(14,35+oy,18,39-rl,'P');s.rect(7,36,7,39-ll,'p');s.rect(18,36,18,39-rl,'p')
  s.rect(6,39-ll,11,42-ll,'D');s.rect(6,42-ll,11,42-ll,'d');s.rect(14,39-rl,19,42-rl,'D');s.rect(14,42-rl,19,42-rl,'d')
  # bag behind on viewer-left hip
  s.rect(2,28+oy,5,33+oy,'N');s.rect(2,32+oy,5,33+oy,'n')
  # torso
  s.rect(6,19+oy,19,32+oy,'V');s.rect(10,19+oy,15,31+oy,'T');s.rect(11,19+oy,14,20+oy,'t')
  s.rect(6,19+oy,6,32+oy,'v');s.rect(19,19+oy,19,32+oy,'v');s.rect(7,25+oy,9,26+oy,'v');s.rect(16,25+oy,18,26+oy,'v')
  s.line(15,20+oy,10,30+oy,'q');s.rect(10,31+oy,15,31+oy,'v');s.rect(6,32+oy,19,32+oy,'q')
  # arms
  for side,x0 in((0,3),(1,20)):
    d=sw if side==0 else -sw
    s.rect(x0,20+oy,x0+2,24+oy,'T');s.rect(x0,23+oy,x0+2,24+oy,'t')
    s.rect(x0,25+oy,x0+2,28+oy+d,'S');s.rect(x0,29+oy+d,x0+2,30+oy+d,'s')
    s.rect(x0+(2 if side==0 else 0),25+oy,x0+(2 if side==0 else 0),28+oy+d,'s')
  s.rows(0,0+oy,'\n'.join(FHEAD))
  s.outline();return s
def back(k=0):
  s=Spr(26,44);oy=-1 if k%2 else 0;ll=2 if k==1 else 0;rl=2 if k==3 else 0;sw=(1 if k==1 else -1 if k==3 else 0)
  s.rect(7,32+oy,18,35+oy,'P');s.rect(12,33+oy,13,35+oy,'p')
  s.rect(7,35+oy,11,39-ll,'P');s.rect(14,35+oy,18,39-rl,'P');s.rect(11,36,11,39-ll,'p');s.rect(14,36,14,39-rl,'p')
  s.rect(6,39-ll,11,42-ll,'D');s.rect(6,42-ll,11,42-ll,'d');s.rect(14,39-rl,19,42-rl,'D');s.rect(14,42-rl,19,42-rl,'d')
  for side,x0 in((0,3),(1,20)):
    d=-sw if side==0 else sw
    s.rect(x0,20+oy,x0+2,24+oy,'T');s.rect(x0,23+oy,x0+2,24+oy,'t');s.rect(x0,25+oy,x0+2,28+oy+d,'S');s.rect(x0,29+oy+d,x0+2,30+oy+d,'s')
  s.rect(6,18+oy,19,32+oy,'V');s.rect(6,18+oy,19,19+oy,'v');s.rect(12,22+oy,13,31+oy,'v');s.rect(6,32+oy,19,32+oy,'q')
  s.rect(15,27+oy,21,33+oy,'N');s.rect(15,32+oy,21,33+oy,'n');s.rect(17,28+oy,18,28+oy,'n')
  s.line(6,34+oy,22,2+oy,'R',2);s.line(7,34+oy,22,3+oy,'r');s.rect(9,30+oy,11,32+oy,'Y');s.rect(9,32+oy,11,32+oy,'y')
  s.rows(0,1+oy,'\n'.join(BHEAD))
  s.line(23,3+oy,24,11+oy,'h');s.rect(23,11+oy,25,13+oy,'X');s.rect(23,13+oy,25,13+oy,'W')
  s.outline();return s
if __name__=='__main__':
  side=Image.open('nat44.png').crop((0,0,35,44))
  fr=[front(k).img() for k in range(4)]+[back(k).img() for k in range(4)]
  W=35+sum(f.width for f in fr)+9*2;sh=Image.new('RGBA',(W,44),(60,140,70,255));sh.alpha_composite(side,(0,0));x=37
  for f in fr:sh.alpha_composite(f,(x,0));x+=f.width+2
  sh.resize((W*7,44*7),Image.NEAREST).save('fbv.png')
