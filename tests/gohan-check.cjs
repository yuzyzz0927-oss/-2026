// Run: node tests/gohan-check.cjs   (needs Playwright with Chromium)
// Helping by hand: up-right at the sink for a second puts the dry dishes back; the rice pot fills a tray with rice and soup, Mama adds the main dish.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end),shots=process.argv[2];
(async()=>{const b=await chromium.launch(),errors=[];let bad=0;
  const server=require('http').createServer((q,r)=>{r.setHeader('content-type','text/html');r.end(page)});await new Promise(r=>server.listen(0,'127.0.0.1',r));
  const run=async(name,want,js)=>{const p=await b.newPage({viewport:{width:390,height:780},deviceScaleFactor:2});p.on('pageerror',e=>errors.push(name+' '+e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
    const pics=[];await p.exposeFunction('pic',(n,d)=>{pics.push([n,d])});
    await p.goto('http://127.0.0.1:'+server.address().port);await p.waitForFunction(()=>window.EV);
    await p.evaluate(v=>{window.SHOTS=v},!!shots);const got=await p.evaluate(js=>EV(`(()=>{requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.op=1;save.intro=1;S.lying=false;S.mode='idle';save.hp=0;save.clock=10;save.stock=[];S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();
      const seen=new Set(),snap=n=>{if(!window.SHOTS||seen.has(n))return;seen.add(n);drawWorld();pic(n,$('cv').toDataURL())};
      const step=()=>{save.clock=10;while(save.stock.length<9)save.stock.push({f:save.stock.length%8,s:20});update(1/30);const a=HLP.task;if(a&&a.t>a.dur*.6&&['return','bowls'].includes(a.kind))snap(a.phase);if(!(i0++%7))drawWorld()};let i0=0,i=0;
      const sets=()=>D.shelf+D.dirty+D.cleanDishes+D.haul+D.cust.filter(c=>c.tr||c.dish&&['eat'].includes(c.st)).length+RS.seats.filter(s=>s.dirty&&s.dirty!=='wipe').length+D.staff.filter(m=>m.carry==='tray'||m.carry==='dish').length;
      const quiet=()=>{D.cust=[];D.spawnT=1e9;for(const q of RS.seats){q.dirty=null;q.cl=false}for(const m of D.staff){m.job=null;m.slot=null;m.carry=null}helpOn(false);HLP.scrubOn=HLP.free=false};const e=rack();${js}})()`),js).catch(e=>'ERR '+e.message.slice(0,300));
    if(shots)for(const[n,d]of pics)fs.writeFileSync(path.join(shots,n+'.png'),Buffer.from(d.split(',')[1],'base64'));
    await p.close();const ok=JSON.stringify(got)===JSON.stringify(want);if(!ok)bad++;console.log(ok?'ok':'NG',name,ok?'':JSON.stringify(got))};
  await Promise.all([
    // 右上 0.8びょうでは まだ、1びょうで もどす。よごれた お皿が あっても 洗いはじめない
    run('up-right puts the dishes back',[true,true,9,0,0,1,1],`quiet();D.dirty=1;D.cleanDishes=2;D.shelf=7;S.x=e.x;S.y=e.y+4;S.keys={u:1,r:1};for(i=0;i<24;i++)step();snap('hold');const a=!HLP.task&&D.cleanDishes===2;for(i=0;i<12;i++)step();const q=HLP.task?.kind==='return';S.keys={};for(i=0;i<30*8;i++)step();return[a,q,D.shelf,D.cleanDishes,D.haul,D.dirty,HLP.tally.return]`),
    // まっすぐ 上は 今までどおり 洗い物。洗いおわって すぐは ママが とらない
    run('straight up still washes',['scrub',0,3,7],`quiet();D.dirty=1;D.cleanDishes=2;D.shelf=7;S.x=e.x;S.y=e.y+4;step();S.keys={u:1};for(i=0;i<20;i++)step();const p=HLP.task?.phase;for(i=0;i<30*10;i++)step();S.keys={};for(i=0;i<30*2;i++)step();return[p,D.dirty,D.cleanDishes,D.shelf]`),
    // 食器が かわいていない ときの 右上は ただの 上
    run('up-right with nothing to put away washes',['wash'],`quiet();D.dirty=2;D.cleanDishes=0;D.shelf=8;S.x=e.x;S.y=e.y+4;step();S.keys={u:1,r:1};for(i=0;i<20;i++)step();return[HLP.task?.kind]`),
    // 右上を タップ
    run('tapping the dry dishes works',[10,0],`quiet();D.dirty=0;D.cleanDishes=2;D.shelf=8;S.x=e.x;S.y=e.y+4;tapWalk(e.x+13,e.y-20);for(i=0;i<30*8;i++)step();return[D.shelf,D.cleanDishes]`),
    // 自分で しなければ、ママが あとで もどす
    run('Mama still puts them away later',[10,0],`quiet();D.dirty=0;D.cleanDishes=3;D.shelf=7;D.cleanAt=S.t;S.x=60;S.y=170;for(i=0;i<30*30;i++)step();return[D.shelf,D.cleanDishes]`),
    // 料理が まだの うちに ごはん。そのあと ママが おかずを のせて、お客さんが 食べる
    run('rice and soup before the main dish',[true,true,false,false,true,true,true,10],`helpOn(false);const r=ST.rice[0];let c;while(!(c=D.cust.find(c=>c.st==='wait'&&!c.fire&&!c.tr))&&i++<9000)step();
      S.x=r.x;S.y=r.y;let n=0;while(!HLP.tally.bowls&&n++<300)step();const v=D.cust.find(c=>c.tr?.bowls);snap('ready');const t=n<30*6,set=!!v?.tr.set,fish=!!v?.tr.fish,rdy=trayReady(v),free=!HLP.task;S.x=60;S.y=170;let at=false;for(i=0;i<30*120&&!at;i++){step();at=v.st==='eat'}return[t,set,fish,rdy,free,at,!v.bw,sets()]`),
    // とちゅうで やめても、おぼんは なくならない
    run('stopping half way loses nothing',[true,false,true,10],`helpOn(false);const r=ST.rice[0];while(!D.cust.some(c=>c.st==='wait'&&!c.fire&&!c.tr)&&i++<9000)step();S.x=r.x;S.y=r.y;let n=0;while(HLP.task?.phase!=='soup'&&n++<300)step();const v=HLP.task.c,had=!!v.tr;helpOff();return[had,!!v.bw,!v.tr,sets()]`),
    // 長く くりかえしても、お皿の 数が あって、だれも おこって 帰らない
    run('a long day at the rice pot',[true,true,0,10],`helpOn(false);const r=ST.rice[0];let lost=0;for(i=0;i<30*400;i++){if(!HLP.task){if(canStow()){S.x=e.x;S.y=e.y+4;S.keys={u:1,r:1}}else{S.keys={};S.x=r.x;S.y=r.y}}step();if(D.cust.some(c=>/まてない/.test(c.say)&&c.t<.04))lost++}S.keys={};S.x=60;S.y=170;return[HLP.tally.bowls>4,D.sold>4,lost,sets()]`)]);
  await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
