# index.html -> test copy with zukan fully unlocked, separate save key
import sys
s=open(sys.argv[1],encoding='utf8').read()
assert s.count("'nushi-save'")==2
s=s.replace("'nushi-save'","'nushi-save-test'")
b="ui();setMode('idle');requestAnimationFrame(loop);"
assert s.count(b)==1
fill=("FISH.forEach(f=>{const L=rkRange(f),m=Math.round((f.min+f.max)/2);"
 "save.c[f.n]={d:'2026/12/11',max:m,n:3,bt:Math.max(...L),rk:L.slice(),uq:!f.nushi,uq2:!!UQ2[f.n]}});persist();")
s=s.replace(b,fill+b)
s=s.replace("<title>つりものがたり</title>","<title>つりものがたり テスト</title>")
open(sys.argv[2],'w',encoding='utf8').write(s)
