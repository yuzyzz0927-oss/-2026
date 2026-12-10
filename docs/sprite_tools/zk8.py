import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def rep(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
# remove bottom nav, add page number
i=s.index('<div class="fnav"><button class="fprev"');j=s.index('</div></div></div>`}',i)
s=s[:i]+'<span class="fpgno">${pg+1} / ${NP}</span>'+s[j+6:]
# remove side tabs
rep("${ftabs}<img class=\"fcorner a\"","<img class=\"fcorner a\"")
# remove end nav
i=s.index('<div class="fendnav">');j=s.index('</div>',s.index('<b>しまう</b>',i))+6
s=s[:i]+s[j:]
# swipe beyond first/last page closes
rep("const d=dx<0?1:-1,np=S.zkPage+d;if(np>=0&&np<=NP+1)openZk(np,d)}})}",
    "const d=dx<0?1:-1,np=S.zkPage+d;if(np<0||np>=NP){if(!S.zkFl&&performance.now()>(S.zkSwT||0))zkShut(np>=NP)}else{S.zkSwT=performance.now()+700;openZk(np,d)}}})}")
rep("if(dir>0&&pg>=NP&&$('fsw')){if(S.zkPage>=NP){if(!S.zkFl&&performance.now()>(S.zkEndT||0))zkShut(false,true)}else zkToEnd();return}","if(dir>0&&pg>=NP&&$('fsw')){zkShut(true);return}")
CSS=""".fz .fpgno{display:block;text-align:right;margin:6px 4px 0 0;font:700 12px 'Zen Old Mincho',serif;color:#6a5434;letter-spacing:.12em;opacity:.85;text-shadow:0 1px 0 #fff8}
.fz .fpgno::before{content:'';display:inline-block;width:22px;height:1px;background:#8a704880;vertical-align:middle;margin-right:6px}
"""
rep("</style>\n<div id=\"pad\"",CSS+"</style>\n<div id=\"pad\"")
open(p,'w',encoding='utf-8').write(s)
