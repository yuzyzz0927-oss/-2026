// カード屋さん（カードの 枚数・売る・ごほうび・前の セーブ）の 確認： node tests/card-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
(async()=>{
  const html=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  const run=async(f,old)=>{const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    if(old)await p.addInitScript(o=>localStorage.setItem('nushi-save',o),JSON.stringify(old));
    await p.goto('http://game.test/');await p.waitForFunction(()=>window.EV&&window.EV('booted'));
    const r=await p.evaluate(f=>EV("window.requestAnimationFrame=()=>0;save.named=1;save.intro=1;startGame();save.vol=0;S.lying=false;S.mode='idle';save.clock=10;"+f),f);await c.close();check(!er.length,er[0]);return r};
  const eq=(n,w)=>r=>check(String(r)===w,n+': '+r);
  // 図鑑に カードが ある 前の セーブ（枚数 h が ない）
  const old={c:{'ウグイ':{n:9,max:30,bt:1,rk:[1,3],d:'2026/12/24'},'アユ':{n:2,max:20,bt:3,rk:[3],d:'2026/12/24'}},cd:{'ウグイ|0|N':{t:1,n:8,max:25,d:'2026/12/24',l:'2026/12/24'},'ウグイ|0|R':{t:3,n:1,max:30,d:'2026/12/24',l:'2026/12/24'},'アユ|0|R':{t:3,n:2,max:20,d:'2026/12/24',l:'2026/12/24'}},m:4321,day:5,debt:2e6,stock:[{f:5,s:20}],biku:[{f:4,s:10}],home:3,op:1,p:[246,1620]};
  const {cd,...older}=old;
  await Promise.all([
    // 前の セーブ：お金・日・借金・魚は そのまま。カードは 1まいずつ。店の 中に 立って いたら 前へ 出る
    ...[old,older].map((o,k)=>run(`[save.m,save.day,save.debt,save.home,save.stock.length,save.biku.length,Object.keys(zkCards()).length,Object.values(zkCards()).every(o=>cdHave(o)===1),cdList().length,!!blocked(S.x,S.y)].join()`,o).then(eq('前の セーブ'+k,'4321,5,2000000,3,1,1,3,true,0,false'))),
    // 釣ると ふえる。売っても 1まいと 釣った 数は のこる
    run(`const f=FISH.findIndex(f=>f.n==='ウグイ');for(let i=0;i<3;i++)zkAddCard(f,0,1,20);const o=zkCards()['ウグイ|0|N'],a=[cdHave(o),o.n];CD.cart={'ウグイ|0|N':2};const y=cdSell();const b=[cdHave(o),o.n];CD.cart={'ウグイ|0|N':99};cdSell();[a,y,b,cdHave(o),o.n,save.m,cdSell()].join()`,old).then(eq('枚数','4,11,200,2,11,1,11,4621,0')),
    // 本当に 釣ったときも 1まい ふえる
    run(`S.fish=FISH.findIndex(f=>f.n==='ウグイ');S.size=16;S.cp={x:300,y:1500};S.rar=rarOf(S.fish,16,false,false);S.uq=S.uq2=false;caught();[cdHave(zkCards()['ウグイ|0|N']),S.cnote.box].join()`,old).then(eq('釣る','2,ビクに いれた（2/6）　カード ×2')),
    // 夜は 売れない。色ちがいは 2ばい。ぬしは 1000万円
    run(`const f=FISH.findIndex(f=>f.nushi);zkAddCard(f,0,11,120);zkAddCard(f,0,11,120);zkAddCard(5,1,4,30);zkAddCard(5,1,4,30);for(const s of cdList())CD.cart[s.key]=9;save.clock=21;const a=cdSell();save.clock=10;[a,cdList().map(cdYen),cdSell(),zkSlots().filter(s=>zkCards()[s.key]).length].join()`).then(eq('値段','0,10000000,1000,10001000,2')),
    // ごほうび：そろうまで もらえない。1回だけ
    run(`const m=save.m;const a=cdPrizeGet();for(const f of FISH)save.c[f.n]=save.c[f.n]||{n:1,max:1};const b=cdPrizeGet(),c=cdPrizeGet();for(const s of zkSlots())zkCards()[s.key]=zkCards()[s.key]||{t:1,n:1,max:1};const d=cdPrizeGet(),e=cdPrizeGet();[a,b,c,d,e,save.m-m].join()`,old).then(eq('ごほうび','0,3000000,0,30000000,0,33000000')),
    // 歩いて いけて、ボタンで 売れる。店主は お客さんに ならない
    run(`for(let i=0;i<5;i++)zkAddCard(5,0,1,20);S.x=190;S.y=1656;S.keys={r:true};for(let i=0;i<200&&S.x<246;i++)update(1/30);S.keys={};update(1/30);const q=x=>$('mc').querySelector(x),seen=!$('cdBtn').hidden;$('cdBtn').click();q('[data-cdgo=all]').click();q('[data-cdgo=ask]').click();const t=q('[data-cdgo=yes]').textContent;q('[data-cdgo=no]').click();q('[data-cd$=",-1"]').click();q('[data-cdgo=ask]').click();const m=save.m;q('[data-cdgo=yes]').click();drawWorld();let g=0;for(let i=0;i<500;i++)if(drawGuestKey(CUSTC)===CD.col)g++;[S.x>=246,seen,t,save.m-m,cdHave(zkCards()['ウグイ|0|N']),g].join()`,old).then(eq('ボタン','true,true,売る500円,400,2,0')),
    // 図鑑に ×枚数
    run(`zkAddCard(5,0,1,20);zkAddCard(5,0,1,20);const s=zkSlots().find(s=>s.key==='ウグイ|0|N'),t=zkSlots().find(s=>s.key==='アユ|0|R');[/×3</.test(zkPocket(s.i)),/class="cdx"/.test(zkPocket(t.i))].join()`,old).then(eq('図鑑','true,false')),
  ]);
  await b.close();console.log(bad?bad+' NG':'card OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.stack.slice(0,900));process.exit(1)});
