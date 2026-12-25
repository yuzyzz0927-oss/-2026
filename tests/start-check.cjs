// Run: node tests/start-check.cjs   (needs Playwright with Chromium)
// The first minutes: an empty start, tap to walk, the one-time guide, and time standing still behind 経営 and the phone.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch(),errors=[];let bad=0;const check=(ok,m)=>{if(!ok){bad++;console.log('NG',m)}};
  const server=require('http').createServer((q,r)=>{r.setHeader('content-type','text/html');r.end(page)});await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const open=async save=>{const p=await b.newPage({viewport:{width:390,height:780}});p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
    if(save)await p.addInitScript(s=>localStorage.setItem('nushi-save',s),JSON.stringify(save));await p.goto('http://127.0.0.1:'+server.address().port);await p.waitForFunction(()=>window.EV);return p};
  const ev=(p,s)=>p.evaluate(s=>EV(s),s);
  const fresh=async()=>{const p=await open();check(await ev(p,"startGame();[save.m,save.biku.length,save.stock.length].join()")==='0,0,0','starts with no money and no fish');
    await ev(p,"S.lying=false;0");const x=await ev(p,'S.x'),q=await ev(p,'[(S.x-S.camX)*P/DPR,(S.y-S.camY)*P/DPR]');await p.mouse.click(q[0]-60,q[1]);await p.waitForFunction(()=>EV('!S.joy&&TUT.w'),null,{timeout:15000});
    check(Math.abs(x-30-await ev(p,'S.x'))<6,'a tap walks to that spot');
    const y=await ev(p,'S.y');await p.keyboard.press('ArrowDown');await p.waitForTimeout(500);check(await ev(p,'S.y')-y>5,'a short key press moves a little');
    // やってみたら 消えて、もう 出ない
    const r=await ev(p,`requestAnimationFrame=()=>0;tapWalk(0,0);const far=!!S.joy;S.joy=null;for(const m of['wait','fight','land']){S.mode=m;tutTick()}S.mode='idle';save.biku.push({f:0,s:9});S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();tutTick();S.y=RS.counterY+30;S.handed=false;roomTick();tutTick();[far,Object.keys(TUT).sort().join(''),JSON.parse(localStorage.getItem('nushi-save')).tut.h].join()`);
    check(r==='true,cfghsw,1','the guide ends after the first delivery: '+r)};
  const stop=async()=>{const p=await open({c:{'アユ':{n:1}},m:5});check(await ev(p,'!!TUT.h'),'no guide for a save with a catch');
    const r=await ev(p,`requestAnimationFrame=()=>0;startGame();S.lying=false;S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();let now=last;const run=()=>{const c=save.clock;for(let i=0;i<30;i++)loop(now+=33);return save.clock>c};const o=[run()];openKei();o.push(run());helpOn(true);o.push(run());helpOff();$('modal').classList.remove('show');o.push(run());phOpen();o.push(run());o.join()`);
    check(r==='true,false,true,true,false','time stands still behind the menus unless helping automatically: '+r)};
  // アタリ：ツンツンでは ならず、本当の アタリで 1回だけ 音と 振動。釣りの 間は 時計が ゆっくり、カードの 間は とまる
  const bite=async()=>{const p=await open();const r=await ev(p,`requestAnimationFrame=()=>0;startGame();S.lying=false;let early=0,n=0,v=0;SFX.bite=()=>{n++;if(S.wt<S.biteAt)early++};Object.defineProperty(navigator,'vibrate',{value:()=>{v++},configurable:true});
      cast(1,.3,.4);let i=0;while(i++<9000&&!(S.tg&&S.wt>=S.biteAt))update(1/30);for(i=0;i<8;i++)update(1/30);const hit=strike();S.mode='idle';let c=save.clock;const span=()=>{c=save.clock;for(let i=0;i<30;i++){S.stop=0;update(1/30)}return save.clock-c};
      const idle=span();S.mode='msg';S.msgT=99;const fish=span();S.mode='idle';$('modal').classList.add('show');const card=span();[early,n,v>1,hit,fish>0&&fish<idle*.5,card].join()`);
    check(r==='0,1,true,true,true,0','a real bite is announced once and time is slow while fishing: '+r)};
  await Promise.all([fresh(),stop(),bite()]);
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
