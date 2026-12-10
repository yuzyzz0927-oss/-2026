import json,re
p='/home/user/-2026/index.html'; s=open(p,encoding='utf8').read()
I=json.load(open('/home/user/t/tc/tcimg.json'))
old_start=s.index('const CARD_ART={front:{},back:{}};')
old_end=s.index('const FZ={')
new=r'''const CARD_ART={front:{},back:{},fx:{}};/* front：まどの え（魚名 / 'uq:'+魚名）。fx：ランクわく（'R','SR','SSR','UR','LR','GOD'）。back['*']：きょうつうの うら */
const TC_IMG={base:"@@BASE@@",gold:"@@GOLD@@",mask:"@@MASK@@"};
CARD_ART.back['*']="@@BACK@@";
const TC_TIER=['','N','N','R','R','SR','SR','SSR','SSR','UR','LR','GOD'];
const TCPT={};
function tcPetals(bt){if(TCPT[bt])return TCPT[bt];const n=[0,0,0,0,0,0,0,10,14,18,22,26][bt]||0,fl=bt>=11?6:bt>=10?4:bt>=9?2:0;let s=bt*977+13;const R=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296};let g='';
  const pos=()=>{const e=R()*4|0,t=R();return e===0?[20+t*760,6+R()*30]:e===1?[20+t*760,1088+R()*24]:e===2?[6+R()*40,40+t*1040]:[757+R()*38,40+t*1040]};
  for(let i=0;i<n;i++){const[x,y]=pos();g+=`<use href='%23p' transform='translate(${x|0} ${y|0}) rotate(${R()*360|0}) scale(${(0.9+R()*0.9).toFixed(2)})' opacity='${(0.75+R()*0.25).toFixed(2)}'/>`}
  const cs=[[40,40],[760,1078],[762,44],[40,1078],[400,1100],[400,18]];for(let i=0;i<fl;i++){const[x,y]=cs[i];g+=`<g transform='translate(${x} ${y}) scale(1.5)'>${[0,72,144,216,288].map(a=>`<use href='%23p' transform='rotate(${a}) translate(0 -9)'/>`).join('')}<circle r='3.2' fill='%23ffe27a'/></g>`}
  const svg=`<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 801 1119'><defs><radialGradient id='g' cy='.7'><stop offset='0' stop-color='%23fff4f7'/><stop offset='1' stop-color='%23f490b0'/></radialGradient><path id='p' d='M0 9C-7 6-9-2-5-8L-1.5-6 0-9.5 1.5-6 5-8C9-2 7 6 0 9Z' fill='url(%23g)' stroke='%23c4607e' stroke-width='.7'/></defs>${g}</svg>`;
  return TCPT[bt]=`data:image/svg+xml;utf8,${svg}`}
/* 見本（ニジマス）の カード：わく画像の上に 本当の データを のせる。ユニークは きんの わく。ランクが あがるほど ごうかに ひかる */
function tcCard(fi,uqv,CT){const f=FISH[fi],r=save.c[f.n]||{},no=String(fi+1).padStart(2,'0'),show=CT?!!CT.uq:!!(uqv&&r.uq),bt=Math.max(1,Math.min(11,CT?CT.t:(r.bt||f.r))),gd=show||bt>=10;
  const nm=show?uqName(fi):(CT&&CT.gold?'きんいろ ':'')+f.n,L=[...nm].length;
  const pw=Math.max(1,Math.min(5,Math.round(f.P/18))),likes=f.b.map((v,i)=>[v,i]).sort((a,b)=>b[0]-a[0]).slice(0,3).map(([,i])=>BAITS[i]).join('・');
  const tm=NOC.has(f.n)?'よる（くらく なってから）':TRT.has(f.n)?'あさ・ゆうがた（すずしい とき）':'いつでも';
  const sz=CT?CT.s:r.max,d=r.d?(([y,m,dd])=>`${y}年 ${m}月${dd}日`)(r.d.split('/')):'',k=RAR[bt].k.replace('＋','<sup>+</sup>');
  const art=CARD_ART.front[(show?'uq:':'')+f.n]||(show?'':CARD_ART.front[f.n])||printedFishArt(fi,bt,show?uqOf(fi).k:'',CT&&CT.gold),fx=CARD_ART.fx[TC_TIER[bt]];
  const ds=f.d||'',dl=[...ds].length;
  return`<div class="fc2 tc t${bt}${gd?' gd':''}${show?' uq':''}" style="--rc:${rcss(bt)}"><img class="tcb" src="${gd?TC_IMG.gold:TC_IMG.base}" alt="">
   <div class="tcw"><img src="${art}" alt=""></div><i class="tcfx"></i><i class="tcsh"></i>${fx?`<img class="tcfr" src="${fx}" alt="">`:bt>=7?`<i class="tcpt" style="background-image:url(&quot;${tcPetals(bt)}&quot;)"></i>`:''}${bt>=9?`<div class="tcsp">${sparks(bt)}</div>`:''}
   <b class="tcrk${[...RAR[bt].k].length>2?' l':''}">${k}</b>
   <b class="tcnm" style="font-size:${Math.min(7.6,36/L).toFixed(2)}cqw">${nm}</b>
   <em class="tcsz">${sz!=null?sz:'--'}<small>cm</small></em>
   <div class="tcrb"><span>No.${no}</span><span>${FAM[FTYPE(f.n)]}</span><i></i><span>${f.min}〜${f.max}cm</span></div>
   <div class="tcds" style="font-size:${Math.min(2.8,84/dl).toFixed(2)}cqw">${ds}</div>
   <div class="tcst">${'★'.repeat(pw)}${'<s>☆</s>'.repeat(5-pw)}</div>
   <div class="tcv" style="top:76.3%">${ZONEOF(fi)}</div><div class="tcv" style="top:81.2%">${tm}</div><div class="tcv" style="top:86.1%">${likes}</div>
   <div class="tcdt">${d}</div><div class="tcct">：${r.n||1}ひき</div>
   ${CT&&CT.tags?`<span class="rib">${CT.tags}</span>`:''}</div>`}
function bigCard(fi,uqv,CT){return tcCard(fi,uqv,CT)}
function pcard(fi,big,uqv){const f=FISH[fi],r=save.c[f.n],no=String(fi+1).padStart(2,'0');
  const sm=big?' big':' sm';
  if(!r&&!big)return`<div class="pe"><span>No.${no}</span><img class="sil" src="${artURL(fi)}" alt=""><i>？</i><em>みはっけん</em></div>`;
  if(!r)return`<button class="pc unk${sm}" data-zkc="${fi}"><div class="in"><div class="nm"><span>？？？</span><small>No.${no}</small></div><div class="art"><img src="${artURL(fi)}" alt=""></div><div class="st"><span>${big?'まだ みつけてない':'？'}</span></div><div class="dots">${rkRange(f).map(()=>'<i></i>').join('')}</div></div></button>`;
  return`<button class="pc tcx${sm}" data-zkc="${fi}">${tcCard(fi,uqv)}</button>`}
'''
for k,v in [('BASE','base'),('GOLD','gold'),('MASK','mask'),('BACK','back')]: new=new.replace('@@'+k+'@@',I[v])
s=s[:old_start]+new+s[old_end:]
css=r'''
/* 見本カード */
.fc2.tc{position:relative;container-type:inline-size;aspect-ratio:801/1119;display:block;padding:0!important;border:0!important;border-radius:16px;overflow:hidden;background:#e9dcbf!important;box-shadow:none;isolation:isolate;text-align:left;color:#3a2a1a;font-family:'M PLUS Rounded 1c',sans-serif;animation:none}
.fc2.tc::before,.fc2.tc::after{display:none!important}
.fc2.tc>*{position:absolute;margin:0}
.tc .tcb{inset:0;width:100%;height:100%;display:block;pointer-events:none;-webkit-user-drag:none}
.tc .tcw{left:8.05%;top:14.5%;width:85.65%;height:41.8%;overflow:hidden;background:#3d6a68;box-shadow:inset 0 0 6px #2a3a2066}
.tc .tcw img{width:100%;height:100%;object-fit:cover;display:block;-webkit-user-drag:none}
.tc .tcfx,.tc .tcsh{inset:0;pointer-events:none;-webkit-mask:var(--tm) 0 0/100% 100% no-repeat;mask:var(--tm) 0 0/100% 100% no-repeat}
.tc .tcsh{mix-blend-mode:screen;opacity:0;background:linear-gradient(112deg,transparent calc(var(--lx,40%) - 12%),#fff1b8 var(--lx,40%),transparent calc(var(--lx,40%) + 12%))}
.tc.t3 .tcsh,.tc.t4 .tcsh{opacity:.55}
.tc.t5 .tcsh,.tc.t6 .tcsh,.tc.t7 .tcsh,.tc.t8 .tcsh,.tc.t9 .tcsh,.tc.t10 .tcsh,.tc.t11 .tcsh{opacity:.8;background:linear-gradient(112deg,transparent calc(var(--lx,40%) - 22%),#ff9ecb55 calc(var(--lx,40%) - 12%),#fff7c8 var(--lx,40%),#8fe3ff66 calc(var(--lx,40%) + 10%),#c6a0ff44 calc(var(--lx,40%) + 16%),transparent calc(var(--lx,40%) + 24%))}
.tc.t10 .tcsh,.tc.t11 .tcsh{opacity:1}
.tc .tcfx{mix-blend-mode:color;opacity:0}
.tc.t5 .tcfx,.tc.t6 .tcfx{background:#b8c8d8;opacity:.9}
.tc.t7 .tcfx,.tc.t8 .tcfx{background:#f2a2bc;opacity:.8}
.tc.t9 .tcfx{background:linear-gradient(160deg,#e8507e,#b8406a 50%,#f08aa6);opacity:.8}
.tc.gd .tcfx{opacity:0}
.tc.t11 .tcfx{opacity:.55;background:linear-gradient(100deg,#ff5d5d,#ffc850,#6ee07a,#5ab4ff,#c38cff,#ff5d5d);background-size:300% 100%;animation:tcrb 6s linear infinite}
@keyframes tcrb{to{background-position:300% 0}}
.tc .tcpt,.tc .tcfr{inset:0;width:100%;height:100%;pointer-events:none;background-size:100% 100%}
.tc .tcsp{inset:0;pointer-events:none}.tc .tcsp .spk{display:block;opacity:.85;width:2.6cqw;height:2.6cqw;opacity:.6}
.tc .tcrk{left:16%;top:8.3%;transform:translate(-50%,-50%);font:900 7.2cqw/1 'Zen Old Mincho',serif;color:#3a2412;text-shadow:0 .15cqw 0 #fff4c8;letter-spacing:-.04em;white-space:nowrap}
.tc .tcrk sup{font-size:.55em;vertical-align:.7em}.tc .tcrk.l{font-size:4.6cqw}
.tc .tcnm{left:26.6%;top:8.4%;transform:translateY(-50%);width:39.5%;font-weight:800;line-height:1;color:#2e2118;white-space:nowrap;letter-spacing:.02em}
.tc .tcsz{left:68.5%;width:16.5%;top:8.7%;transform:translateY(-50%);text-align:center;font:700 3.9cqw/1 'Zen Old Mincho',serif;color:#2e2118;font-style:normal;white-space:nowrap}
.tc .tcsz small{font-size:.92em;margin-left:.05em}
.tc .tcrb{left:17%;width:66%;top:60%;transform:translateY(-50%);display:flex;justify-content:center;align-items:center;gap:2.4cqw;font:700 3.05cqw/1 'Zen Old Mincho',serif;color:#3a2a1a;white-space:nowrap}
.tc .tcrb i{width:.2cqw;height:3.6cqw;background:#7a5d3a99}
.tc .tcds{left:8.6%;width:86.5%;top:64.9%;transform:translateY(-50%);text-align:center;font-weight:700;line-height:1;white-space:nowrap;color:#2e2118}
.tc .tcst{left:41.5%;width:29%;top:71.25%;transform:translateY(-50%);text-align:center;font:400 5cqw/1 serif;color:#4a2c12;letter-spacing:.12em;white-space:nowrap}
.tc .tcst s{text-decoration:none;color:#4a2c12;font-size:.92em}
.tc .tcv{left:41.2%;width:52%;transform:translateY(-50%);font-weight:700;font-size:2.65cqw;line-height:1;white-space:nowrap;color:#2e2118}
.tc .tcdt{left:32.6%;top:92.85%;transform:translateY(-50%);font:700 2.95cqw/1 'Zen Old Mincho',serif;white-space:nowrap;color:#2e2118}
.tc .tcct{left:80.2%;top:92.85%;transform:translateY(-50%);font:700 2.95cqw/1 'Zen Old Mincho',serif;white-space:nowrap;color:#2e2118}
.tc .rib{right:4%;top:1.2%;left:auto;bottom:auto;font-size:3cqw;z-index:6}
.pc.tcx{padding:0!important;border:0!important;background:none!important;overflow:hidden;display:block}
.pc.tcx .fc2.tc{width:100%;height:100%;aspect-ratio:auto;margin:0;border-radius:inherit}
.face.back:has(.cimgb){border:0;background:#1c3354}
.face.back:has(.cimgb)::before,.face.back:has(.cimgb)::after{display:none}
'''
css=css.replace('var(--tm)','url("'+I['mask']+'")')
i=s.index('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf8').write(s)
print('ok')
