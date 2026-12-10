from comp import *
C['m']=hx('#8a8680');C['k']=hx('#1e1e22')
FH=["OOOOOOOOOO","OOBWWWWWWWWBOO","OBBWWWWWWWWWWBBO","OBBWWWWWLLLLWWWWWBBO","OBBBWWWLLLLLLLLWWWBBBO","OBBBWWWWLLLLLLWWWWBBBO",
"OBBBwWWWWWWWWWWWWwBBBO","ObbBwwwwwwwwwwwwwwBbbO","OOBBBBBBBBBBBBBBBBBBBBOO","OObbbbbbbbbbbbbbbbbbbbOO"]
FACE=[("HHh","zssssssssssssssz","hHH"),("HHh","GGGGGGGGGGGGGGGG","hHH"),("HHh","GggGGGGssGggGGGG","hHH"),("hHh","SGGGGGGSSGGGGGGS","hHh"),
(" hh","SSSSSSSzzSSSSSSS","hh "),(" hH","sSSHHHHHHHHHHSSs","Hh "),("  h","mHHHHHHzzHHHHHHm","h  "),("  h","hHHHHHHHHHHHHHHh","h  "),
("   "," hhHHHHHHHHHHhh ","   "),("   ","   hhhhhhhhhh   ","   ")]
BH=["OOOOOOOOOO","OOBBBBBBBBBBOO","OBBBBBBBBBBBBBBO","OBBBBBBBBBBBBBBBBBBO","OBBBBBBBBBbBBBBBBBBBBO","OBBBBBBBBBbBBBBBBBBBBO",
"OBBBBBBBBOHHOBBBBBBBBO","ObbbbbbbbOHHObbbbbbbbO","OObbbbbbbbbbbbbbbbbbbbOO","hHHHHHHHHHHHHHHHHHHHHh","ShHhHHHhHHHHhHHHhHHhHS",
"ShHHhHHHHhHHHHhHHHHhHS"," hhHHhHHHHHHHHhHHHhhh ","  hhhhhHHHHHHhhhhh  ","     hhhhhhhhhhhh     ","        ssssss        "]
W=26;CX=13
def put(s,y,row):
  x0=CX-len(row)//2
  for i,ch in enumerate(row):
    if ch not in ' .':s.px(x0+i,y,ch)
def legs(s,oy,ll,rl,front=True):
  s.rect(8,31+oy,17,34+oy,'P');s.rect(12,32+oy,13,34+oy,'p')
  s.rect(8,34+oy,12,39-ll,'P');s.rect(13,34+oy,17,39-rl,'P');s.px(12,35,'O');s.px(13,35,'O')
  s.rect(12,35+oy,12,39-ll,'p');s.rect(17,35+oy,17,39-rl,'p')
  s.rect(7,39-ll,12,42-ll,'D');s.rect(7,41-ll,12,42-ll,'d');s.rect(8,39-ll,9,39-ll,'g')
  s.rect(13,39-rl,18,42-rl,'D');s.rect(13,41-rl,18,42-rl,'d');s.rect(16,39-rl,17,39-rl,'g')
  s.rect(12,39-max(ll,rl),13,42,'.') if False else None
def arm(s,x0,oy,d,shade_right):
  s.rect(x0,20+oy,x0+2,23+oy,'T');s.rect(x0,23+oy,x0+2,23+oy,'t')
  s.rect(x0,24+oy,x0+2,27+oy+d,'S');s.rect(x0+(2 if shade_right else 0),24+oy,x0+(2 if shade_right else 0),27+oy+d,'s')
  s.rect(x0,28+oy+d,x0+2,29+oy+d,'S');s.rect(x0,29+oy+d,x0+2,29+oy+d,'s')
def front(k=0):
  s=Spr(W,44);oy=-1 if k%2 else 0;ll=2 if k==1 else 0;rl=2 if k==3 else 0;sw=1 if k==1 else -1 if k==3 else 0
  legs(s,oy,ll,rl)
  s.rect(3,27+oy,6,32+oy,'N');s.rect(3,31+oy,6,32+oy,'n')
  # torso
  s.rect(7,19+oy,18,31+oy,'V');s.rect(7,19+oy,7,31+oy,'v');s.rect(18,19+oy,18,31+oy,'v')
  s.rect(11,19+oy,14,30+oy,'T');s.rect(11,19+oy,11,30+oy,'t');s.px(10,20+oy,'O');s.px(15,20+oy,'O')
  s.rect(10,21+oy,10,30+oy,'v');s.rect(15,21+oy,15,30+oy,'v');s.rect(8,25+oy,9,26+oy,'v');s.rect(16,25+oy,17,26+oy,'v')
  s.line(14,19+oy,11,29+oy,'q');s.rect(7,31+oy,18,31+oy,'O')
  arm(s,4,oy,sw,True);arm(s,19,oy,-sw,False)
  for i,r in enumerate(FH):put(s,i+oy,r)
  for j,(a,b,c) in enumerate(FACE):put(s,len(FH)+j+oy,a+b+c)
  s.outline();return s
def back(k=0):
  s=Spr(W,44);oy=-1 if k%2 else 0;ll=2 if k==1 else 0;rl=2 if k==3 else 0;sw=1 if k==1 else -1 if k==3 else 0
  legs(s,oy,ll,rl,False)
  arm(s,4,oy,-sw,False);arm(s,19,oy,sw,True)
  s.rect(7,18+oy,18,31+oy,'V');s.rect(7,18+oy,18,19+oy,'v');s.rect(12,21+oy,13,30+oy,'v');s.rect(7,31+oy,18,31+oy,'O')
  s.rect(15,26+oy,21,32+oy,'N');s.rect(15,31+oy,21,32+oy,'n');s.rect(17,27+oy,19,27+oy,'n')
  s.line(6,33+oy,21,3+oy,'R',2);s.line(7,33+oy,21,4+oy,'r');s.rect(8,29+oy,10,31+oy,'Y');s.rect(8,31+oy,10,31+oy,'y')
  for i,r in enumerate(BH):put(s,i+oy+1,r)
  s.line(22,2+oy,23,10+oy,'h');s.rect(22,10+oy,24,12+oy,'X');s.rect(22,12+oy,24,12+oy,'W')
  s.outline();return s
if __name__=='__main__':
  side=Image.open('nat44.png').crop((0,0,35,44))
  fr=[front(k).img() for k in range(4)]+[back(k).img() for k in range(4)]
  Wt=35+sum(f.width+2 for f in fr)+2;sh=Image.new('RGBA',(Wt,44),(60,140,70,255));sh.alpha_composite(side,(0,0));x=37
  for f in fr:sh.alpha_composite(f,(x,0));x+=f.width+2
  sh.resize((Wt*7,44*7),Image.NEAREST).save('fbv2.png')
