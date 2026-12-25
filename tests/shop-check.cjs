// レシピ本・新しい 値段・海女さんの 確認： node tests/shop-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{
  const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  const run=async f=>{const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    await p.goto('http://game.test/');await p.waitForFunction(()=>window.EV&&window.EV('booted'));
    const r=await p.evaluate(f=>EV("window.requestAnimationFrame=()=>0;save.named=1;save.intro=1;startGame();save.vol=0;S.lying=false;S.mode='idle';save.biku=[];save.stock=[];"+f),f);await p.close();check(!er.length,er[0]);return r};
  await Promise.all([
    run(`save.m=5e4-1;const a=amzBuy(RCP[1]);save.m=1e5;const b=amzBuy(RCP[1]),c=amzBuy(RCP[1]);[a,b,c,save.m,hasRcp('ni')].join()`).then(r=>check(r==='false,true,false,50000,true','books: '+r)),
    // 本が ない ときは ぜんぶ 焼き魚。15種類 そろうと、うなぎだけが うな重か スペシャル。スペシャルは 1日 2食まで
    run(`const F=n=>FISH.findIndex(f=>f.n===n),fill=()=>{save.stock=[];for(let i=0;i<40;i++)save.stock.push({f:i%2?F('ウナギ'):F('アユ')>=0?F('アユ'):0,s:40});save.stock.forEach(rcpFor)};
      fill();const a=save.stock.every(o=>o.r==='yaki');save.rcp=RCP.slice(1).map(r=>r.k);let two=0,ok=true;for(let k=0;k<60;k++){fill();const n=save.stock.filter(o=>o.r==='sp').length;if(n===2)two++;if(n>2)ok=false;for(const o of save.stock)if(isEel(o.f)?!['don','sp'].includes(o.r):['don','sp'].includes(o.r))ok=false;for(const o of save.stock)if(o.r==='sp'&&dinerPrice(o)!==50000)ok=false}
      [a,ok,two>40].join()`).then(r=>check(r==='true,true,true','recipes: '+r)),
    run(`[RCP.length,HOME_YEN.reduce((a,b)=>a+b)*1e4,HOME.slice(1).every((h,i)=>h[2]===HOME_YEN[i]*1e4)].join()`).then(r=>check(r==='15,100000000,true','prices: '+r)),
    ...[0,1].map(k=>run(`const a=AMA[${k}],y0=a.yen[0];save.clock=8;save.m=y0-1;const no=amaBuy(a);save.m=y0;const yes=amaBuy(a),m=save.m,noon=save.stock.length;save.clock=15.01;update(.05);const d1=save.stock.length;update(.05);const same=save.stock.length;
      save.day++;save.clock=5.6;update(.05);const am=save.stock.length;save.day++;update(.05);const slept=save.stock.length;save.m=1e8;while(amaBuy(a));const eel=save.stock.some(o=>isEel(o.f)||!(o.s>0));
      for(let i=0;i<400;i++){save.clock=9;update(.05);S.y=a.y+(i%2?30:-30);S.x=a.x;S.cy=S.y;if(i%9===0)drawWorld()}
      while(save.stock.length<58)save.stock.push(save.stock[0]);const mm=save.m;save.clock=15.1;update(.05);
      [no,yes,m,noon,d1/a.num[0],same/a.num[0],am/a.num[0],slept/a.num[0],amaN(a)===a.num.at(-1),eel,save.stock.length,save.m>mm].join()`).then(r=>check(r==='false,true,0,0,1,1,1,2,true,false,60,true',`diver ${k}: `+r))),
    // 竿：買うと つかう。必殺技は たまったら フリックで 飛び、魚の 体力と きょりが へる。はじめの 竿には ない
    run(`const fight=()=>{S.x=12*16;S.y=30*16;S.cp={x:20*16,y:30*16};S.fish=7;S.size=60;S.stam=100;S.ten=25;S.maxD=S.dist=60;S.run=false;S.runT=9;S.slack=0;S.wz=1;S.waza=null;setMode('fight');hitFx();S.stop=0};
      const K=RODL.find(r=>r.k==='kaze');fight();const none=wazaGo();S.mode='idle';save.m=K.book-1;const no=amzBuy(K);save.m=K.book;const yes=amzBuy(K),again=amzBuy(K);fight();S.wz=.5;const half=wazaGo();S.wz=1;const go=wazaGo(),twice=wazaGo();let hi=0;for(let i=0;i<40;i++){S.ten=30;update(1/30);hi=Math.max(hi,S.dist);if(i%8===0){drawWorld();hud()}}
      [none,no,yes,again,save.m,rodNow().k,half,go,twice,S.stam<85,hi-S.dist>2/* 引き 約4.3 に、魚の ゆれ ±1.4 */,S.mode].join()`).then(r=>check(r==='false,false,true,false,0,kaze,false,true,false,true,true,fight','rod: '+r)),
    // ならび：必殺技の ない 2本が 先で、必殺技つきは それより 高い。どの 竿でも 投げる・まく 絵が 出る
    run(`const L=RODL.slice(1),free=L.filter(r=>!r.waza);save.m=1e9;for(const r of RODL){if(r.book)amzBuy(r);S.x=12*16;S.y=30*16;S.cp={x:20*16,y:30*16};setMode('fly');for(const f of[.2,.4,.6]){S.ft=f;drawWorld()}setMode('wait');S.nib=[];S.biteAt=99;for(const f of[.1,.4,.7]){S.wt=f;drawWorld()}S.fish=7;S.size=60;S.stam=100;S.ten=25;S.maxD=S.dist=60;S.runT=9;S.slack=0;S.wz=.5;S.waza=null;setMode('fight');S.hold=true;for(let i=0;i<8;i++){update(1/30);drawWorld();hud()}S.hold=false;S.mode='idle'}
      [L.slice(0,2).map(r=>r.k).join('+'),free.length,L.every((r,i)=>!i||r.book>L[i-1].book)].join()`).then(r=>check(r==='haya+riki,2,true','rod order: '+r)),
    // 火は 当たったあとも もえて へる。氷は 凍っている あいだ にげない
    run(`const go=k=>{const r=RODL.find(o=>o.k===k);save.m=r.book;amzBuy(r);S.x=12*16;S.y=30*16;S.cp={x:20*16,y:30*16};S.fish=7;S.size=60;S.stam=100;S.ten=25;S.maxD=S.dist=60;S.run=true;S.runT=9;S.slack=0;S.waza=null;S.burn=S.ice=0;setMode('fight');S.wz=1;S.stop=0;const w=wazaGo();let i=0;while(!(S.burn>0||S.ice>0)&&i++<60){S.ten=30;update(1/30)}const a=S.stam,b=[S.burn>0,S.ice>0];for(i=0;i<30;i++){S.ten=30;update(1/30);if(i%8===0){drawWorld();hud()}}return[w,...b,S.stam<a-3,S.run]};
      const f=go('hino'),i=go('yuki');[...f.slice(0,4),i[0],i[1],i[2],i[4]].join()`).then(r=>check(r==='true,true,false,true,true,false,true,false','burn and ice: '+r)),
    // 入れもの：買うと もてる 数が ふえる。生簀は そばなら どこからでも、いっぱいなら のこりは もったまま
    run(`save.m=1e8;const c0=bikuCap();amzBuy(BAGL[2]);const c1=bikuCap(),low=amzBuy(BAGL[1]);amzBuy(BAGL[5]);const c2=bikuCap();enterRoom();const put=(x,y,st,n)=>{S.x=x;S.y=y;S.handed=false;save.stock=Array.from({length:st},()=>({f:0,s:20}));save.biku=Array.from({length:n},()=>({f:0,s:20}));roomTick();return save.biku.length};
      [c0,c1,low,c2,put(TANK.x-8,RS.counterY+40,0,5),put(TANK.x-8,RH-30,0,5),put(40,RS.counterY+90,0,5),put(TANK.x-8,RS.counterY+80,98,5)].join()`).then(r=>check(r==='6,15,false,50,0,0,5,3','bag and tank: '+r)),
    // エサ：はじめは パンだけ。ミミズ・ミノーは カワゾンで。川の 場所で 小物・大物の わりあいが かわり、エサに 合わない 魚は かからない
    run(`const own=()=>BAITL.filter(r=>hasBait(r.k)).map(r=>r.k).join('+'),a=own();save.m=4999;const no=amzBuy(BAITL[1]);save.m=205000;amzBuy(BAITL[1]);amzBuy(BAITL[2]);const b=own(),m=save.m;save.clock=10;
      const share=zi=>{const n=[0,0,0];for(let i=0;i<4000;i++)n[fishRank(FISH[riverFish(zi,todMul,F=>!F.nushi)])]++;return n.map(v=>v/4000)},up=share(0),mid=share(1),low=share(2);
      const bite=[0,1,2].map(bt=>{S.bait=bt;const k=new Set();for(let i=0;i<600;i++)k.add(fishRank(FISH[riverFish(1,todMul,F=>!F.nushi&&F.b[bt]>0)]));return[...k].sort().join('')});
      [a,no,b,m,Math.abs(up[2]-.7)<.04,low[0]>.75&&low[2]>.02&&low[2]<.12,mid.every(v=>v>.25),...bite].join()`).then(r=>check(r==='pan,false,pan+mimi+mino,0,true,true,true,0,01,012','bait and river: '+r)),
    // とじた 経営が、つぎの カードを 上書きしない
    run(`openKei();$('mc').querySelector('[data-close]').click();S.fish=3;S.size=20;M.id='keiei';caught();M.id`).then(r=>check(r===''||r==null,'card id: '+r)),
    run(`[save.ama.mi||0,AMA.map(a=>{const V=new Set(),K=(x,y)=>x+','+y,q=[[Math.round(DIN.door.x/8),Math.round((DIN.door.y+14)/8)]];V.add(K(...q[0]));while(q.length){const[x,y]=q.shift();if(Math.hypot(x*8-a.x,y*8-a.y)<30)return 1;for(const[i,j]of[[1,0],[-1,0],[0,1],[0,-1]]){const u=x+i,v=y+j;if(V.has(K(u,v))||blocked(u*8,v*8))continue;V.add(K(u,v));q.push([u,v])}}return 0}).join('')].join()`).then(r=>check(r==='0,11','walk to the divers: '+r))]);
  await b.close();console.log(bad?'NG '+bad:'OK');process.exit(bad?1:0)
})();
