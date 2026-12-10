import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,a[:80];s=s.replace(a,b)
rep("if(S.zkPage>=NP)zkShut(false,true);else zkToEnd();return}","if(S.zkPage>=NP){if(!S.zkFl&&performance.now()>(S.zkEndT||0))zkShut(false,true)}else zkToEnd();return}")
rep("if(Math.abs(dx)>45){S.zkSwipe=true;setTimeout(()=>S.zkSwipe=false,50);const d=","if(Math.abs(dx)>45){S.zkSwipe=true;setTimeout(()=>S.zkSwipe=false,50);if(S.zkFl)S.zkFl.finish();const d=")
rep("if(zp&&!zp.disabled){const d=+zp.dataset.zkp;","if(zp&&!zp.disabled){if(S.zkFl)S.zkFl.finish();const d=+zp.dataset.zkp;")
rep("zkFlip(NP,1,true);S.zkPage=NP}","zkFlip(NP,1,true);S.zkPage=NP;S.zkEndT=performance.now()+900}")
open(p,'w',encoding='utf-8').write(s)
