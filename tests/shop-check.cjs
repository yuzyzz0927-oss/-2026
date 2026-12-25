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
    run(`[save.ama.mi||0,AMA.map(a=>{const V=new Set(),K=(x,y)=>x+','+y,q=[[Math.round(DIN.door.x/8),Math.round((DIN.door.y+14)/8)]];V.add(K(...q[0]));while(q.length){const[x,y]=q.shift();if(Math.hypot(x*8-a.x,y*8-a.y)<30)return 1;for(const[i,j]of[[1,0],[-1,0],[0,1],[0,-1]]){const u=x+i,v=y+j;if(V.has(K(u,v))||blocked(u*8,v*8))continue;V.add(K(u,v));q.push([u,v])}}return 0}).join('')].join()`).then(r=>check(r==='0,11','walk to the divers: '+r))]);
  await b.close();console.log(bad?'NG '+bad:'OK');process.exit(bad?1:0)
})();
