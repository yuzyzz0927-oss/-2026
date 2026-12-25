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
        if(${hand}&&!${idle}&&handCarry()){/* もった ものは 自分で はこぶ */const q=handGoal();if(q)go(q[0],q[1])}
        if(${hand}&&!${idle}&&!HLP.task){/* stand where the next job is, as a player would */
          const q=D.cust.find(wantsWater),c=payCust(),t=D.cust.find(v=>v.tr?.bowls&&!v.serving),d=RS.seats.find(s=>s.dirty&&s.dirty!=='wipe'&&!s.cl),k=rack();
          if(c&&!c.serving)go(REG.mx,REG.my);else if(q)go(cupsAt().x,cupsAt().y);else if(t)go(PASS.tr[t.tr.i].x,K2);else if(d)go(d.k==='t'?d.sx:d.x,d.sy);else if(D.dirty&&k){go(k.x,k.y);S.keys=HLP.free?{u:1}:{}}else S.keys={}}
        if(HLP.task&&HLP.task.phase!=='scrub'&&HLP.task.phase!=='sink')S.keys={};
        update(1/30);if(D.cust.some(c=>/まてない/.test(c.say)&&c.t<.04))lost++}
      const tally={...HLP.tally},sold=D.sold;helpOff();for(let i=0;i<30*120;i++){save.clock=10;update(1/30)}/* 1人 食べおわるのに 1分ちかく かかる */
      return {hand:${hand},lock,tally,sold,after:D.sold-sold,lost}})()`),[hand,!!idle])};
  const [h,a,z]=await Promise.all([run(true),run(false),run(true,true)]);for(const r of[h,a,z])console.log(JSON.stringify(r));
  check(z.sold>4&&!z.lost&&Object.values(z.tally).every(n=>!n),'Mama does it all when the player is too slow');check(!h.lost,'nobody gives up');
  for(const k of['pay','wash','serve','clear','water'])check(h.tally[k]>2,k+' by hand at level 1');
  check(!h.tally.order&&!h.tally.prep,'other jobs still need levels');check(a.tally.pay>2&&!a.tally.wash&&!a.tally.serve&&!a.tally.clear&&!a.tally.water,'automatic helper starts with the register only');
  check(a.lock.join()==='false,true,true,true','the card shows what the automatic helper can do');check(h.after>0&&a.after>0,'the diner goes on after stopping');
  // もった お皿は 主人公が うごくまで そのまま。もったまま うごかないと ママが うけとる。自動で たのんだ しごとに ママは 手を 出さない
  const one=async js=>{const p=await b.newPage();p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());await p.goto('http://127.0.0.1:'+server.address().port);await p.waitForFunction(()=>window.EV);
    return p.evaluate(js=>EV(`(()=>{requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.intro=1;S.lying=false;S.mode='idle';save.hp=0;S.x=DIN.door.x;S.y=DIN.door.y+12;save.clock=10;enterRoom();const step=()=>{save.clock=10;while(save.stock.length<9)save.stock.push({f:save.stock.length%8,s:20});update(1/30)};${js}})()`),js)};
  const [carry,auto,meal,finger]=await Promise.all([
    one(`helpOn(false);let i=0;const s=RS.seats[0];s.dirty={k:'yaki'};s.freedAt=S.t-1;D.shelf--;while(!handCarry()&&i++<900){S.x=s.x;S.y=s.sy;step()}const got=handCarry()&&HLP.task.phase==='drop';for(i=0;i<150;i++)step();const still=handCarry(),d=D.dirty,q=handGoal();S.x=q[0];S.y=q[1];for(i=0;i<40;i++)step();const put=!handCarry()&&HLP.tally.clear===1;/* 置いた あと 立っていても 洗わない。はなれて もどると 洗う */for(i=0;i<150;i++)step();const pile=D.dirty===1&&!HLP.task&&!HLP.tally.wash;S.y=q[1]+40;step();S.x=q[0];S.y=q[1];S.keys={u:1};for(i=0;i<300;i++)step();S.keys={};const wash=HLP.tally.wash===1;
      s.dirty={k:'yaki'};s.freedAt=S.t-1;D.shelf--;S.x=s.x;S.y=s.sy;i=0;while(!handCarry()&&i++<900){S.x=s.x;S.y=s.sy;step()}for(i=0;i<30*27;i++)step();return[got,still,put,pile,wash,!handCarry(),drawWorld()===undefined].join()`),
    one(`save.hp=HELP_PT[99];helpMenu();$('goHelp').click();const bad=new Set();for(let i=0;i<30*200;i++){step();for(const m of D.staff)if(m.job&&['pay','serve','water','clear','wash','order','fish'].includes(m.job.k))bad.add(m.job.k)}return[[...bad].join('+')||'none',D.sold>3].join()`),
    // 料理を もったまま わたさない：ママが うけとって、その お客さんに ちゃんと 出る
    one(`helpOn(false);let i=0,c=null;while(!(handCarry()&&HLP.task.phase==='bring')&&i++<9000){const t=D.cust.find(v=>v.tr?.bowls&&!v.serving);if(!HLP.task&&t){S.x=PASS.tr[t.tr.i].x;S.y=K2}step()}c=HLP.task.c;const m=HLP.task.meal,had=!!(m.set&&m.bowls);S.x=CTR1+4;S.y=RS.counterY+30;for(i=0;i<30*27;i++)step();const back=!HLP.task;let ate=false;for(i=0;i<30*60&&!ate;i++){step();ate=c.st==='eat'}return[had,back,ate].join()`),
    // 拾っている あいだに おいた 指は、拾いおわったら そのまま きく
    one(`helpOn(false);let i=0;const s=RS.seats[0];s.dirty={k:'yaki'};s.freedAt=S.t-1;D.shelf--;while(!HLP.task&&i++<900){S.x=s.x;S.y=s.sy;step()}const pick=HLP.task.phase;const ev=(t,x,y)=>$('cv').dispatchEvent(new PointerEvent(t,{pointerId:1,isPrimary:true,clientX:x,clientY:y,bubbles:true,cancelable:true}));$('cv').setPointerCapture=()=>0;ev('pointerdown',200,400);ev('pointermove',260,400);const x0=S.x;step();const still=S.x===x0;for(i=0;i<20;i++)step();return[pick,still,S.x-x0>10].join()`)]);
  check(meal==='true,true,true','a meal held too long still reaches the customer: '+meal);check(finger==='collect,true,true','a finger put down while picking up works: '+finger);
  check(carry==='true,true,true,true,true,true,true','carrying by hand: '+carry);check(auto==='none,true','Mama leaves the automatic jobs alone: '+auto);
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
