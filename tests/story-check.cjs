// Run: node tests/story-check.cjs   (needs Playwright with Chromium)
// The opening (new games only, tap / skip / replay), the 3,000,000 yen debt on the phone, the weekly call, the chapters and the ending.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
// 記録が あると えらぶ 画面が 出る（kiroku-check で みる）。ここでは 記録1で すぐ 動かす
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
const html=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch(),errors=[];let bad=0;const check=(ok,m)=>{if(!ok){bad++;console.log('NG',m)}};
  const server=require('http').createServer((q,r)=>{r.setHeader('content-type','text/html');r.end(page)});await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const open=async save=>{const p=await b.newPage({viewport:{width:390,height:780}});p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
    if(save)await p.addInitScript(s=>{if(!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',s)},JSON.stringify(save));await p.goto('http://127.0.0.1:'+server.address().port);await p.waitForFunction(()=>window.EV);return p};
  const ev=(p,s)=>p.evaluate(s=>EV(s),s),through="let n=0;while(STY.k&&n++<200){stTick(.03);STY.lt=1;stNext()}";
  // はじめての 人：タップで 最後まで → タイトル。2回目は 出ない。タイトルから もう1回 見られる
  const opening=async()=>{const p=await open();check(await ev(p,'STY.k')==='open','a new game opens with the story');
    await ev(p,'STY.ch=2;STY.lt=1');await p.mouse.click(195,600);check(await ev(p,'STY.ch>=STY.s.length'),'a tap finishes the line');await ev(p,'STY.lt=1');await p.mouse.click(195,600);check(await ev(p,'STY.li')===1,'the next tap goes on');
    check(await ev(p,`requestAnimationFrame=()=>0;${through}[STY.k,save.op,S.started,$('story').hidden].join()`)===',1,false,true','the opening ends at the title');
    await p.reload();await p.waitForFunction(()=>window.EV);check(await ev(p,'STY.k')===null,'the opening plays once');await p.click('#stPlay');check(await ev(p,'STY.k')==='open','it can be watched again');await p.click('#stSkip');check(await ev(p,'[STY.k,S.started].join()')===',false','and skipped');
    check(await ev(p,"Object.values(STORY).flat().flatMap(q=>q.l).every(l=>[...(Array.isArray(l)?l[1]:l)].length<=34&&!/父/.test(l))"),'short lines')};
  // 前の セーブ：オープニングなし、借金 300万円。電話 → 返す → ごちそう → 2章 → なかま → 3章 → 豪邸 → おわり
  const debt=async()=>{const p=await open({c:{'アユ':{n:1}},m:1000,intro:1,phoneHi:1,day:2,home:3});
    const r=JSON.parse(await ev(p,`(()=>{requestAnimationFrame=()=>0;const o={start:[STY.k,save.debt,save.ch].join()};startGame();save.vol=0;S.lying=false;S.mode='idle';save.clock=9;while(save.stock.length<9)save.stock.push({f:0,s:20});
      const wait=()=>{for(let i=0;i<20&&!PH.ring;i++)phoneTick(.1);return PH.ring>0&&PH.why},talk=()=>{phOpen();PH.a=1;phAct('send');let n=0;while(PH.scr==='talk'&&n++<30)phAct('ok');return PH.scr};
      o.call=wait();o.scr=talk();for(const k of'400')phAct(k);phAct('ok');o.once=save.debt;phAct('ok');o.paid=[save.debt,save.m].join();
      for(const k of'9999999')phAct(k);phAct('ok');phAct('ok');o.most=[save.debt,save.m].join();phShut();PH.open=false;PH.a=0;
      save.day=8;PH.last={};PH.ring=0;o.quiet=toriDue();save.day=9;save.clock=9;o.week=toriDue();o.thanks=toriLines()[1];save.day=16;o.scold=toriLines()[1];
      save.home=19;save.m=9e8;homeUp();o.gate=homeLv();const m0=save.m;PH.scr='debt';phAct('#');phAct('ok');phAct('ok');o.clear=[save.debt,m0-save.m].join();PH.open=false;PH.a=0;save.home=3;
      const step=()=>{$('modal').classList.remove('show');M.id='';S.sleep=null;S.mode='idle';STY.k||stWatch(.1);const k=STY.k;${through}return(k||'-')+save.ch};
      o.s=[step(),step()];save.hire=1;o.s.push(step());save.home=15;o.s.push(step());save.m=9e8;save.home=19;homeUp();o.s.push(step(),step());o.fin=save.fin;return JSON.stringify(o)})()`));
    const want={start:',3000000,1',call:'tori',scr:'debt',once:3000000,paid:'2999600,600',most:'2999000,0',quiet:false,week:true,thanks:'今週は 1,000円 返したな。',scold:'今週は 1円も 返してないな。',gate:19,clear:'0,2999000',s:['clear2','-2','naka2','yume3','end3','-3'],fin:1};
    check(JSON.stringify(r)===JSON.stringify(want),'debt and chapters: '+JSON.stringify(r))};
  // もう 豪邸の セーブには 借金なし
  const rich=async()=>{const p=await open({c:{'アユ':{n:1}},m:5,intro:1,home:20});check(await ev(p,'[STY.k,save.debt,save.ch].join()')===',0,3','a finished house has no debt')};
  await Promise.all([opening(),debt(),rich()]);
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
