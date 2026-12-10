import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,a[:80];s=s.replace(a,b)
rep(".fz .fribbon{font-size:10.5px;gap:4px;padding-right:12px}.fz .fribbon span+span{font-size:9.5px;letter-spacing:-.3px;align-self:center}",
 ".fz .fribbon{font-size:10.5px;gap:0;padding:3px 14px 4px 12px;flex-direction:column;justify-content:center;line-height:1.08;white-space:nowrap}.fz .fribbon span+span{font-size:8.5px;letter-spacing:-.2px;opacity:.9}")
rep("box-shadow:inset 0 0 0 1px #ffffff5a}","box-shadow:inset 0 0 0 1px #ffffff78,0 0 0 .5px #6a503026}")
rep("box-shadow:inset 0 0 0 1px #ffffff66,inset 0 0 0 3px #ffffff12,","box-shadow:inset 0 0 0 1px #ffffff88,0 0 0 .5px #6a503030,inset 0 0 0 3px #ffffff14,")
rep("border:1.5px solid #ffffff50;border-top:0;box-shadow:0 0 0 .5px #6a50301c","border:1.5px solid #ffffff70;border-top:0;box-shadow:0 0 0 .5px #6a503030")
rep("transparent 41%,#ffffff2e 46%,#ffffff12 49%,transparent 54%,transparent 60%,#ffffff18 62%","transparent 41%,#ffffff40 46%,#ffffff18 49%,transparent 54%,transparent 60%,#ffffff22 62%")
open(p,'w',encoding='utf-8').write(s)
