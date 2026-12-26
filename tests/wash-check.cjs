// Run: node tests/wash-check.cjs   (needs Playwright with Chromium)
// Hand washing: guests wash before sitting; Mama's beam only hits a hero who stands at a job with dirty hands; washing at the sink or the basin lets him help until he leaves.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch(),errors=[];let bad=0;const check=(ok,m)=>{if(!ok){bad++;console.log('NG',m)}};
  const server=require('http').createServer((q,r)=>{r.setHeader('content-type','text/html');r.end(page)});await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const p=await b.newPage();p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
  await p.goto('http://127.0.0.1:'+server.address().port);await p.waitForFunction(()=>window.EV);
  const ev=f=>p.evaluate(f=>EV(`(()=>{${f}})()`),f),same=(got,want,m)=>check(JSON.stringify(got)===JSON.stringify(want),m+': '+JSON.stringify(got));
  await ev(`requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.op=1;save.intro=1;S.lying=false;S.mode='idle';save.clock=9;save.stock=Array.from({length:20},()=>({f:4,s:12}));S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();S.x=60;S.y=170;window.st=()=>update(.05)`);
  same(await ev(`let k=0,sat=0,un=0;const seen=new Set();while(k++<4000&&D.cust.length<3){st();for(const c of D.cust)if(c.hw>0)seen.add(c)}for(k=0;k<600;k++){st();for(const c of D.cust)if(c.hw>0)seen.add(c)}for(const c of D.cust)if(c.seat){sat++;if(!seen.has(c))un++}return[sat>0,un]`),[true,0],'every seated guest washed first');
  const dirty=`D.cust=[];D.spawn=1e9;for(const q of RS.seats){q.dirty=null;q.cl=false}D.dirty=2;D.shelf=8;D.cleanDishes=0;for(const m of D.staff){m.job=null;m.slot=null}const e=rack();S.beam=null;S.beamAt=-99;S.hw=0;`;
  same(await ev(dirty+`const s=RS.seats[0],m=save.m,h=S.sta;D.cust=[];s.dirty={k:'yaki'};s.cl=false;D.shelf--;S.x=s.sx;S.y=RS.counterY+33.6;let n=0,hits=0,was=false;while(n++<100){for(const m of D.staff)if(m.job?.k==='clear')m.job=null;s.cl=false;st();if(S.beam&&!was)hits++;was=!!S.beam}return[hits,!!S.help,save.m>=m]`),[1,false,true],'dirty hands at a job: one beam, no loss');
  same(await ev(`S.beam=null;S.beamAt=-99;S.x=60;S.y=170;let n=0,hit=false;while(n++<60){st();hit=hit||!!S.beam}return hit`),false,'no beam away from the jobs');
  same(await ev(`S.x=WASHB.x;S.y=WASHB.y+9;for(let i=0;i<40;i++)st();return!!S.help`),true,'the basin at the door works');
  same(await ev(`exitRoom();const out=!!S.help;enterRoom();return[out,!!S.help]`),[false,false],'leaving the shop ends it');
  same(await ev(`save.clock=15;`+dirty+`S.x=e.x;S.y=e.y+4;for(let i=0;i<40;i++)st();const h=!!S.help,g=()=>{let n=0;while(D.dirty>0&&n++<900)st();S.keys={};return D.dirty};for(const m of D.staff){m.job=null;m.slot=null}D.cust=[];for(const q of RS.seats){q.dirty=null;q.cl=false}D.dirty=2;const still=g();S.keys={u:1};return[h,still,g()]`),[true,2,0],'leftover dishes after closing: standing leaves them, up washes them');
  // お皿を 置いた ときの「上」では 洗わない。もう1回 上で 洗う。洗っている とちゅうで 下に 行くと 後まわし。タップでも 同じ
  same(await ev(dirty+`S.keys={u:1};S.x=e.x;S.y=e.y+4;HLP.scrubOn=HLP.free=false;for(let i=0;i<60;i++)st();const a=D.dirty;S.keys={};st();S.keys={u:1};for(let i=0;i<12;i++)st();const b=HLP.task?.phase;S.keys={d:1};for(let i=0;i<30;i++)st();const c=[HLP.task?.phase||'',D.dirty,S.y>e.y+20];S.keys={};S.x=e.x;S.y=e.y+16;st();tapWalk(e.x,e.y-14);let n=0;while(D.dirty>0&&n++<900)st();return[a,b,...c,D.dirty]`),[2,'scrub','',2,true,0],'up washes, down leaves it');
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
