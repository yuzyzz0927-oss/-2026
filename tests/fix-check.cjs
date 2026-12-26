// 止まらない・「直す」・体力・おやつの 電話 の 確認： node tests/fix-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
// 記録が あると えらぶ 画面が 出る（kiroku-check で みる）。ここでは 記録1で すぐ 動かす
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
(async()=>{
  const html=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  const run=async(f,want,name,still=true)=>{const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    await p.addInitScript(o=>{if(!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',o)},JSON.stringify({c:{},op:1,intro:1,phoneHi:1,day:2,clock:9,m:5000}));
    await p.goto('http://game.test/',{timeout:60000});await p.waitForFunction(()=>window.EV);
    const r=String(await p.evaluate(f=>EV('(async()=>{'+f+'})()'),(still?"window.requestAnimationFrame=()=>0;":'')+"startGame();save.vol=0;S.lying=false;chapLater=0;"+f).catch(e=>e.message.slice(0,300)));await c.close();check(!er.length,name+' '+er[0]);check(r===want,name+': '+r)};
  await Promise.all([
    // ぜんぶの 魚の ふつう・金・ユニークを、引っぱり合い（ジャンプ・へとへと）と 釣り上げで かく
    run(`S.x=12*16;S.y=60*16;S.cp={x:20*16,y:60*16};for(let k=0;k<9;k++)update(.05);const bad=[];
      for(let i=0;i<FISH.length;i++)for(const v of[0,1,2,3]){const f=FISH[i];S.fish=i;S.size=(f.min+f.max)/2;S.stam=100;S.ten=25;S.maxD=S.dist=60;setMode('fight');hitFx();S.gold=v===1;S.uq=v>1;S.uq2=v===3&&!!UQ2[f.n];S.stop=0;
        try{fightMove(.05);S.fm.jt=.4;S.fm.jh=9;drawWorld();hud();S.fm.jt=-1;S.stam=0;drawWorld();startLand();S.landT=1.2;drawWorld();S.outDone=true;S.landT=3.1;burst();drawWorld();hud()}catch(e){bad.push(f.n+v+e.message)}}
      return bad.join()||'ok'`,'ok','fish'),
    // 1コマ こけても 止まらない。ずっと こけたら 自分で 直す
    run(`const w=n=>new Promise(r=>setTimeout(r,n));let n=0;const o=dinerHud;const t0=S.t;S.rar={t:99};S.mode='land';S.landT=2;S.land={x0:NaN,y0:0};S.fish=999;await w(2500);const a=S.t;await w(300);return[S.mode,S.t>a,Number.isFinite(S.x)].join()`,'idle,true,true','loop',false),
    // 「直す」：引っぱり合いの とちゅう・画面が 開いた まま でも もどる。お金・魚・図鑑は そのまま
    run(`save.biku=[{f:4,s:10}];save.stock=[{f:5,s:20}];save.c={'アユ':{n:1,max:20}};S.x=12*16;S.y=60*16;S.cp={x:20*16,y:960};S.fish=5;S.size=20;S.maxD=S.dist=60;setMode('fight');hitFx();showCard('x');S.x=NaN;S.stop=1e9;const k=()=>JSON.stringify([save.m,save.biku,save.stock,save.c]),a=k();$('fixBtn').click();for(let i=0;i<40;i++){update(.05);drawWorld();hud()}
      const x=S.x;S.keys={l:true};for(let i=0;i<20;i++)update(.05);return[S.mode,a===k(),$('modal').classList.contains('show'),!blocked(S.x,S.y),S.x<x-5].join()`,'idle,true,false,true,true','fix'),
    // 店の中・家の中でも 出入口に 立つ
    run(`enterRoom();S.x=NaN;fixGame();const a=ROOM&&Math.abs(S.x-RS.door.x)<1;exitRoom();enterHouse();S.x=NaN;fixAt=-1e9;fixGame();return[a,HOUSE&&!blocked(S.x,S.y)].join()`,'true,true','fix in'),
    // おやつ：食べたら 鳴らない・開きなおしても 1日 1回・つぎの 日は また 鳴る。晩ごはんは 鳴る
    run(`save.meal={id:'2s',k:1,p:1};const a=phCall('snack'),d=phCall('dinner');PH.ring=0;save.meal={id:'2b',k:2,p:1};const c=phCall('snack');PH.ring=0;const e=phCall('snack'),sv=JSON.parse(localStorage.getItem('nushi-save')).phl.snack;save.day=3;return[a,d,c,e,sv,phCall('snack')].join()`,'false,true,true,false,2,true','snack'),
    // セーブ：おしたら のこる。引っぱり合いの 間は 出ない。店の中でも 出る
    run(`S.x=9*16;S.y=60*16;save.m=777;update(.05);dinerHud();$('saveBtn').click();document.querySelector('[data-sv="1"]').click();await new Promise(r=>setTimeout(r,60));const o=JSON.parse(localStorage.getItem('nushi-save')),v=()=>{const e=$('saveBtn');return e.offsetWidth>0&&getComputedStyle(e).visibility==='visible'};(hud(),drawWorld(),dinerHud());const a=v();setMode('fight');dinerHud();const b=v();setMode('idle');enterRoom();update(.05);drawWorld();dinerHud();$('menuBtn').click();return[o.m,o.p[0],S.toasts.some(t=>t.s==='記録1に セーブしたよ'),a,b,v()].join()`,'777,144,true,true,false,true','save'),
    // 体力：1日目は 釣りで よけいに へる。10日目からは へらない
    run(`const f=d=>{save.day=d;save.sta=100;save.clock=9;S.ckP=9;S.mode='wait';for(let i=0;i<100;i++){save.clock+=.01;lifeTick(.05)}S.mode='idle';return Math.round((100-save.sta)*10)/10};const a=f(1),b=f(10);save.sta=15;staHud();return[a>2&&a<5,b,$('sta').className,$('sta').getBoundingClientRect().left<12].join()`,'true,0,win low,true','stamina')
  ]);
  await b.close();console.log(bad?bad+' NG':'fix OK');process.exit(bad?1:0)})();
