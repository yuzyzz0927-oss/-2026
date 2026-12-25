// Run: node tests/help-hand-check.cjs   (needs Playwright with Chromium)
// Helping by hand at level 1: register, dishes, serving, clearing and water all work from the start, while the automatic helper only does the register.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch(),errors=[];let bad=0;const check=(ok,m)=>{if(!ok){bad++;console.log('NG',m)}};
  const server=require('http').createServer((q,r)=>{r.setHeader('content-type','text/html');r.end(page)});await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const run=async(hand,idle)=>{const p=await b.newPage();p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
    await p.goto('http://127.0.0.1:'+server.address().port);await p.waitForFunction(()=>window.EV);
    return p.evaluate(([hand,idle])=>EV(`(()=>{requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.intro=1;S.lying=false;S.mode='idle';save.clock=10;save.hp=0;S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();
      helpMenu();const lock=['Pay','Wash','Serve','Clear'].map(k=>$('h'+k).disabled);$(${hand}?'byHand':'goHelp').click();let lost=0;
      const go=(x,y)=>{S.x=x;S.y=y};
      for(let i=0;i<30*400;i++){save.clock=10;save.hp=0;while(save.stock.length<9)save.stock.push({f:save.stock.length%8,s:20});
        if(${hand}&&!${idle}&&!HLP.task){/* stand where the next job is, as a player would */
          const q=D.cust.find(wantsWater),c=payCust(),t=D.cust.find(v=>v.tr?.bowls&&!v.serving),d=RS.seats.find(s=>s.dirty&&s.dirty!=='wipe'&&!s.cl),k=rack();
          if(c&&!c.serving)go(REG.mx,REG.my);else if(q)go(cupsAt().x,cupsAt().y);else if(t)go(PASS.tr[t.tr.i].x,K2);else if(d)go(d.k==='t'?d.sx:d.x,d.sy);else if(D.dirty&&k)go(k.x,k.y)}
        update(1/30);if(D.cust.some(c=>/まてない/.test(c.say)&&c.t<.04))lost++}
      const tally={...HLP.tally},sold=D.sold;helpOff();for(let i=0;i<30*120;i++){save.clock=10;update(1/30)}/* 1人 食べおわるのに 1分ちかく かかる */
      return {hand:${hand},lock,tally,sold,after:D.sold-sold,lost}})()`),[hand,!!idle])};
  const [h,a,z]=await Promise.all([run(true),run(false),run(true,true)]);for(const r of[h,a,z])console.log(JSON.stringify(r));
  check(z.sold>4&&!z.lost&&Object.values(z.tally).every(n=>!n),'Mama does it all when the player is too slow');check(!h.lost,'nobody gives up');
  for(const k of['pay','wash','serve','clear','water'])check(h.tally[k]>2,k+' by hand at level 1');
  check(!h.tally.order&&!h.tally.prep,'other jobs still need levels');check(a.tally.pay>2&&!a.tally.wash&&!a.tally.serve&&!a.tally.clear&&!a.tally.water,'automatic helper starts with the register only');
  check(a.lock.join()==='false,true,true,true','the card shows what the automatic helper can do');check(h.after>0&&a.after>0,'the diner goes on after stopping');
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
