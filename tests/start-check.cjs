// Run: node tests/start-check.cjs   (needs Playwright with Chromium)
// The first minutes: an empty start, tap to walk, the one-time guide, and time standing still behind 経営 and the phone.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
// 記録が あると えらぶ 画面が 出る（kiroku-check で みる）。ここでは 記録1で すぐ 動かす
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
const html=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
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
  // 丸い 窓：待っている 間だけ 出て、ウキ・主人公・ボタンに かからない
  const lens=async()=>{const p=await open();const r=await ev(p,`requestAnimationFrame=()=>0;startGame();S.lying=false;const bad=[];let seen=0;for(const [dx,dy,f] of[[1,0,.3],[1,.5,.6],[.3,1,.7],[.4,-1,.7],[1,-.2,1]]){S.mode='idle';S.x=120;S.y=968;S.cx=S.x;S.cy=S.y;cast(dx,dy,f);for(let i=0;i<120;i++){update(1/30);S.tg=null}drawWorld();hud();LENS.x=null;lensHud();
      if(S.mode!=='wait'||LENS.x==null){bad.push('none');continue}seen++;const R=lensR(),k=P/DPR,near=(x,y,w,h)=>Math.hypot(Math.max(x-LENS.x,0,LENS.x-x-w),Math.max(y-LENS.y,0,LENS.y-y-h))<R;const b=$('reelBtn').getBoundingClientRect();
      if(near((S.cp.x-S.camX)*k-6,(S.cp.y-S.camY)*k-14,12,16))bad.push('float');if(near((S.x-S.camX)*k-14,(S.y-S.camY)*k-36,28,44))bad.push('hero');if(near(b.x,b.y,b.width,b.height))bad.push('button');if(LENS.x<R||LENS.x>VW-R||LENS.y<R||LENS.y>VH-R)bad.push('edge')}
      S.mode='idle';lensHud();[seen,bad.join('+')||'clear',LENS.x].join()`);check(r==='5,clear,','the float window stays clear of everything: '+r)};
  // 竿の 力が たりない 引き合いは、いつまでも つづかないで 逃げる
  const tie=async()=>{const p=await open();const r=await ev(p,`requestAnimationFrame=()=>0;startGame();S.lying=false;let long=0;for(let n=0;n<12;n++){const i=FISH.findIndex(f=>f.n==='コイ'),f=FISH[i];S.cp={x:S.x+100,y:S.y};S.fish=i;S.size=f.min+(f.max-f.min)*.2;S.power=.6;S.stam=100;S.ten=25;S.maxD=S.dist=60;S.run=false;S.runT=1.5;S.slack=0;setMode('fight');hitFx();let t=0;while(S.mode==='fight'&&t<200){const k=S.ten/rodS().lim;S.hold=S.hold?k<.66:k<.4;update(1/20);t+=1/20}if(S.mode==='fight')long++;S.mode='idle'}long`);
    check(r===0,'a hopeless fight ends by itself: '+r)};
  await Promise.all([fresh(),stop(),bite(),lens(),tie()]);
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
