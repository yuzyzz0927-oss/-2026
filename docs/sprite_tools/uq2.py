p='/home/user/-2026/index.html';s=open(p,encoding='utf8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
# data
rep('/* ユニーク個体：','/* 2つめの ユニーク（ある魚だけ） */\nconst UQ2={"ウグイ":{"fn":"恋色ウグイ","k":"momo"}};const UQ2N=Object.keys(UQ2).length;\n/* ユニーク個体：')
# roll uq2 at hit
rep("S.uq=!FISH[S.fish].nushi&&Math.random()<0.025;","S.uq=!FISH[S.fish].nushi&&Math.random()<0.025;S.uq2=S.uq&&!!UQ2[FISH[S.fish].n]&&Math.random()<0.5;")
# save: uq only for first unique, uq2 for second
rep("uq:(rec&&rec.uq)||RR.uq};","uq:(rec&&rec.uq)||(RR.uq&&!S.uq2),uq2:(rec&&rec.uq2)||(RR.uq&&!!S.uq2)};")
rep("bigCard(S.fish,false,{s:S.size,t:tt,gold:RR.gold?1:0,uq:RR.uq,tags})","bigCard(S.fish,false,{s:S.size,t:tt,gold:RR.gold?1:0,uq:RR.uq?(S.uq2?2:1):0,tags})")
# count
rep("if(r&&r.uq)uq++});return{got,all,uq}}","if(r&&r.uq)uq++;if(r&&r.uq2)uq++});return{got,all,uq}}")
rep("(FISH.length+all+FISH.length-1)*100)","(FISH.length+all+FISH.length-1+UQ2N)*100)")
rep("['ユニーク',uq,FISH.length-1,'#a070c0']","['ユニーク',uq,FISH.length-1+UQ2N,'#a070c0']")
# card
rep("show=CT?!!CT.uq:!!(uqv&&r.uq),","u2=CT?CT.uq===2:(uqv===2&&!!r.uq2),show=u2||(CT?!!CT.uq:!!(uqv&&uqv!==2&&r.uq)),")
rep("const nm=show?uqName(fi):(CT&&CT.gold?'きんいろ ':'')+f.n,L=[...nm].length;","const nm=u2?UQ2[f.n].fn:show?uqName(fi):(CT&&CT.gold?'きんいろ ':'')+f.n,L=[...nm].length;")
rep("const art=CARD_ART.front[(show?'uq:':'')+f.n]||(show?'':CARD_ART.front[f.n])||printedFishArt(fi,bt,show?uqOf(fi).k:'',CT&&CT.gold)",
    "const art=CARD_ART.front[(u2?'uq2:':show?'uq:':'')+f.n]||(show?'':CARD_ART.front[f.n])||printedFishArt(fi,bt,u2?UQ2[f.n].k:show?uqOf(fi).k:'',CT&&CT.gold)")
# zukan buttons
rep("${r&&r.uq?`<button class=\"btn\" data-zkuq=\"${fi}\" data-v=\"${uqv?0:1}\">${uqv?'ふつうの すがた':'ユニークの すがた'}を 見る</button>`:''}",
    "${r?[[0,'ふつうの すがた',true],[1,uqName(fi),r.uq],[2,UQ2[f.n]?UQ2[f.n].fn:'',r.uq2]].filter(([v,,ok])=>ok&&v!==(+uqv||0)).map(([v,l])=>`<button class=\"btn\" data-zkuq=\"${fi}\" data-v=\"${v}\">${l}を 見る</button>`).join(''):''}")
rep("if(u){openPc(+u.dataset.zkuq,u.dataset.v==='1');SFX.pop();return}","if(u){openPc(+u.dataset.zkuq,+u.dataset.v);SFX.pop();return}")
open(p,'w',encoding='utf8').write(s);print('ok')
