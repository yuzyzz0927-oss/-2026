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
  const dirty=`D.dirty=2;D.shelf=Math.max(0,D.shelf-2);const e=rack();S.beam=null;S.beamAt=-99;S.hw=0;`;
  same(await ev(dirty+`const s=RS.seats[0],m=save.m,h=S.sta;D.cust=[];s.dirty={k:'yaki'};s.cl=false;D.shelf--;S.x=s.sx;S.y=RS.counterY+33.6;let n=0,hits=0,was=false;while(n++<100){st();if(S.beam&&!was)hits++;was=!!S.beam}return[hits,!!S.help,save.m>=m]`),[1,false,true],'dirty hands at a job: one beam, no loss');
  same(await ev(`S.beam=null;S.beamAt=-99;S.x=60;S.y=170;let n=0,hit=false;while(n++<60){st();hit=hit||!!S.beam}return hit`),false,'no beam away from the jobs');
  same(await ev(`S.x=WASHB.x;S.y=WASHB.y+9;for(let i=0;i<40;i++)st();return!!S.help`),true,'the basin at the door works');
  same(await ev(`exitRoom();const out=!!S.help;enterRoom();return[out,!!S.help]`),[false,false],'leaving the shop ends it');
  same(await ev(`save.clock=15;`+dirty+`S.x=e.x;S.y=e.y+4;for(let i=0;i<40;i++)st();const h=!!S.help;let n=0;while(D.dirty>0&&n++<900)st();return[h,D.dirty]`),[true,0],'leftover dishes after closing, washed at the sink');
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
