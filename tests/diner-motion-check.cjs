// Run: node tests/diner-motion-check.cjs   (needs Playwright with Chromium)
// Plays the real index.html in a headless browser: serves 40 meals at 3, 12 and 22 seats, then checks save and title.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),{chromium}=require('playwright');
// 記録が あると えらぶ 画面が 出る（kiroku-check で みる）。ここでは 記録1で すぐ 動かす
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
const src=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),boot="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(src.split(boot).length!==2)throw Error('boot line not found');
const html=src.replace(boot,'window.EV=s=>eval(s);'+boot);
const errors=[];let failed=false;
const check=(ok,msg)=>{if(!ok){failed=true;console.log('NG',msg)}};
(async()=>{
  const server=http.createServer((q,r)=>{r.setHeader('content-type','text/html; charset=utf-8');r.end(html)}).listen(0,'127.0.0.1');
  await new Promise(r=>server.once('listening',r));
  const url=`http://127.0.0.1:${server.address().port}/`,b=await chromium.launch();
  const open=async()=>{const c=await b.newContext({viewport:{width:393,height:760},hasTouch:true}),p=await c.newPage();
    p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
    await p.goto(url);await p.waitForFunction(()=>window.EV);return p};
  const ev=(p,s)=>p.evaluate(s=>EV(s),s);
  const serve=async([level,hire])=>{const p=await open();const r=await ev(p,`(()=>{
    requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;SEAT_STEPS=SHOP.length;save.shop=level=${level};save.hire=${hire};save.fire=2;save.prep=1;save.stock=Array.from({length:40},(_,i)=>({f:i%8,s:20}));
    layout();staffSet();D.spawnT=0;let lost=0,bad=0,i=0;const sold=D.sold,seats=new Set();
    for(;i<84000;i++){/* 3席 40食は ふつう 2350〜2430びょう。おかわりで ゆれるので 2800びょうまで */ S.t+=1/30;save.clock=10;dinerTick(1/30);carTick(1/30);
      const d=dishCounts();if(d.used<0||Object.values(d).some(v=>v<0||v>TABLEWARE))lost++;
      for(const c of D.cust){if(!Number.isFinite(c.x+c.y))bad++;if(c.st==='eat')seats.add(c.seat)}
      if(!save.stock.length&&!D.cust.length&&D.staff.every(m=>!m.job)&&RS.seats.every(s=>!s.dirty))break}
    return {seats:RS.seats.length,sold:D.sold-sold,used:dishCounts().used,lost,bad,seatsUsed:seats.size,seconds:Math.round(i/30)}})()`.replace('level=',''));
    console.log(r);check(r.sold===40&&!r.lost&&!r.bad&&r.used===0,'serving at level '+level)};
  const keep=async()=>{const p=await open();await p.click('#stSkip');check(await p.isVisible('#title'),'title is shown');check(!await ev(p,'S.started'),'waits for a tap');
    await p.mouse.click(196,650);check(await ev(p,'S.started'),'starts on tap');
    check(await ev(p,'save.shop=20;layout();RS.seats.length')===3,'only 3 seats for now');check(!(await ev(p,'KV="";keiHtml()')).includes('席を ふやす'),'no seat button for now');
    await ev(p,'save.shop=1;layout();save.m=777;persist()');await p.reload();await p.waitForFunction(()=>window.EV);check(await ev(p,'save.m')===777,'money is saved')};
  await Promise.all([[1,0],[10,2],[20,4]].map(serve).concat(keep()));
  check(!errors.length,errors.join(' / '));await b.close();server.close();console.log(failed?'FAILED':'OK');process.exitCode=failed?1:0
})();
