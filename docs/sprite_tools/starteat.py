import sys,re
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
rep("S.lying=!save.intro;","S.lying=true;/* 開始時：川べりに すわって ごはんを たべている（タップ・操作で 立ちあがる） */")
i=s.index("  if(S.lying){g.fillStyle='rgba(0,0,0,.3)';g.fillRect(x-6,y+5,12,2);");j=s.index("\n",i)
s=s[:i]+s[j+1:]
rep("  else S.sat=0;\n","  else S.sat=0;\n  if(S.lying){pf=HF.eatS+Math.floor(S.t/0.4)%4;S.faceR=true}\n")
open(p,'w',encoding='utf-8').write(s)
