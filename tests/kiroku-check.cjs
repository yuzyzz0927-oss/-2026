// 記録が 消えない ことの 確認（スマホの 中が 毎回 からっぽでも、アカウントから つづく）： node tests/kiroku-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{
  const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  // o.wipe＝開くたびに スマホの 中を 消す、o.off＝localStorage が つかえない、o.db＝アカウントの 置き場（ページの 外に ある）、o.slow＝答えが おそい、o.out＝ログイン していない
  const open=async(db,o={})=>{const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage();p.er=[];p.on('pageerror',e=>p.er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    await p.exposeFunction('dbSet',(k,v)=>{if(o.deny)return false;db[k]=JSON.parse(JSON.stringify(v));db.n=(db.n||0)+1;return true});await p.exposeFunction('dbGet',async k=>{if(o.slow)await new Promise(r=>setTimeout(r,o.slow));return db[k]||null});
    await p.addInitScript(o=>{if(o.wipe)localStorage.clear();if(o.ls&&!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',JSON.stringify(o.ls));if(o.off)Object.defineProperty(window,'localStorage',{get(){throw new Error('no')}});
      if(o.plain)return;const doc=k=>({onSnapshot(f){f({exists:false,data(){},metadata:{fromCache:true}});dbGet(k).then(v=>f({exists:!!v,data:()=>v||undefined,metadata:{fromCache:false}}));return()=>{}},set:async v=>{if(!await dbSet(k,v))throw{code:'invalid_argument'}}});
      window.claude={use:async n=>o.out?null:n==='db'?{doc}:n==='user'?{id:async()=>'u_a'}:null}},o);
    await p.goto('http://game.test/',{timeout:90000});p.up=async n=>{const t=Date.now();while(!await p.evaluate(()=>!!window.EV).catch(()=>false)){const q=p.locator(n?`[data-rec="${n}"]`:'.rec.last .recgo');if(await q.count())await q.click().catch(()=>{});await p.waitForTimeout(100);if(Date.now()-t>60000)throw Error('not booted')}};if(!o.stay)await p.up(o.rec);p.ev=f=>p.evaluate(f=>EV(f),f);p.end=()=>c.close();return p};
  const play=async(p,m)=>{await p.ev(`startGame();S.lying=false;save.op=1;save.intro=1;save.m=${m};save.day=4;save.biku=[{f:4,s:10}];persist()`)},K='data/users/u_a/now';
  await Promise.all([
    (async()=>{for(const o of[{wipe:1},{off:1}]){const db={};let p=await open(db,o);await play(p,45678);await p.click('#saveBtn');await p.click('[data-sv="1"]');await p.waitForFunction(()=>EV("S.toasts.map(t=>t.s).join()").includes('記録1に セーブしたよ'));await p.end();
      for(let k=0;k<3;k++){p=await open(db,o);check(await p.ev('[save.m,save.day,save.biku.length].join()')==='45678,4,1','つづき '+JSON.stringify(o)+k);if(k===1){await p.reload();await p.waitForTimeout(300);await p.up();check(await p.ev('save.m')===45678,'reload')}check(!p.er.length,p.er[0]);await p.end()}}})(),
    // 自動の セーブだけでも アカウントに のこる・まとめて 書く
    (async()=>{const db={},p=await open(db,{wipe:1});await play(p,100);for(let k=0;k<30;k++)await p.ev(`save.m=${200+k};persist()`);await p.waitForTimeout(6000);check(JSON.parse(db[K].save).m===229&&db.n<=4,'auto '+db.n);await p.ev("KIROKU.note('ため し')");for(let k=0;k<50&&!JSON.stringify(db['data/users/u_a/log']||'').includes('ため し');k++)await p.waitForTimeout(100);check(JSON.stringify(db['data/users/u_a/log']||'').includes('ため し'),'log');
      await p.ev('save.m=999;fixAt=performance.now();fixGame()');await p.waitForTimeout(1500);await p.waitForTimeout(300);await p.up();check(await p.ev('save.m')===999,'直す 2回');await p.end()})(),
    // 新しい ほうを つかう。まえからの スマホの 記録は そのまま アカウントへ
    (async()=>{const old={c:{},op:1,intro:1,m:777,day:9},db={};let p=await open(db,{ls:old});check(await p.ev('save.m')===777,'移す');await p.ev('persist()');await p.waitForTimeout(1500);check(JSON.parse(db[K].save).m===777,'移す db');await p.end();
      db[K]={save:JSON.stringify({...old,m:5,at:10,nid:'a'})};p=await open(db,{ls:{...old,m:6,at:20,nid:'a'}});check(await p.ev('save.m')===6,'スマホが 新しい');await p.end();db[K]={save:JSON.stringify({...old,m:5,at:10,nid:'a'})};p=await open(db,{ls:{...old,m:6,at:5,nid:'b'}});check(await p.ev('save.m')===5,'アカウントが 新しい');await p.waitForTimeout(300);check(JSON.parse(db['data/users/u_a/mae'].save).m===6,'ちがう 記録は のこす');await p.end()})(),
    // 答えが おそい：上書き しないで きく
    (async()=>{const db={[K]:{save:JSON.stringify({c:{},op:1,intro:1,m:5555,day:7,at:10,nid:'z'})}},o={wipe:1,slow:12000};const p=await open(db,o);await play(p,1);await p.waitForSelector('[data-late="1"]',{timeout:20000});check(JSON.parse(db[K].save).m===5555,'上書き しない');o.slow=0;await p.click('[data-late="1"]');await p.waitForTimeout(2000);await p.waitForTimeout(300);await p.up();check(await p.ev('save.m')===5555&&await p.ev('KIROKU.list().map(q=>q&&q.m).join()')==='5555,1,','おそい 記録で つづける '+await p.ev('KIROKU.list().map(q=>q&&q.m).join()'));await p.end()})(),
    // ログイン していない・書けない・claude.ai の 外：スマホの 中だけで いつも どおり
    (async()=>{for(const o of[{out:1},{deny:1},{plain:1}]){const p=await open({},o);await play(p,321);await p.click('#saveBtn');await p.click('[data-sv="1"]');await p.waitForFunction(()=>EV("S.toasts.map(t=>t.s).join()").includes('記録1に セーブしたよ'));await p.reload();await p.waitForTimeout(300);await p.up();check(await p.ev('save.m')===321,'スマホの 中 '+JSON.stringify(o));check(!p.er.length,p.er[0]);await p.end()}})(),
    // 3つの 記録：2に セーブすると そこから 2で つづく。1は その ときの まま。上書きは きく。消す・はじめから
    (async()=>{for(const o of[{wipe:1},{plain:1}]){const db={},J=JSON.stringify(o);let p=await open(db,o);await play(p,100);await p.click('#saveBtn');check(await p.locator('[data-sv]').count()===3,'3つ '+J);await p.click('[data-sv="2"]');await p.waitForFunction(()=>EV("KIROKU.slot")===2);
      await p.ev('save.m=200;save.day=6;persist()');check(await p.ev('KIROKU.list().map(q=>q&&q.m).join()')==='100,200,','2で つづく '+J);
      await p.click('#saveBtn');await p.click('[data-sv="1"]');check(await p.locator('[data-svy="1"]').count()===1,'上書き きく '+J);await p.click('[data-svn]');check(await p.ev('KIROKU.list()[0].m')===100,'やめる '+J);await p.click('[data-svx]');await p.ev('KIROKU.flush()');
      const again=async n=>{if(o.plain){await p.reload();await p.waitForSelector('.recgo');if(n)await p.up(n)}else{await p.end();p=await open(db,{...o,stay:1});await p.waitForSelector('.recgo');if(n)await p.up(n)}};
      await again();check(!await p.evaluate(()=>!!window.EV),'えらぶまで まつ '+J);const t=await p.locator('#recs').innerText();check(/記録1[^]*100円[^]*記録2[^]*6日目[^]*200円[^]*記録3[^]*はじめから/.test(t),'ならび '+t);check(await p.locator('.rec.last [data-rec="2"]').count()===1,'さいご '+J);
      await p.up(1);check(await p.ev('[save.m,S.started,KIROKU.slot].join()')==='100,true,1','1を えらぶ '+J);await p.ev('KIROKU.flush()');
      await again(3);check(await p.ev('[save.m,!!save.op,S.started,KIROKU.slot].join()').then(v=>/^0,false,(false|),3$/.test(v)),'はじめから '+await p.ev('[save.m,!!save.op,S.started,KIROKU.slot].join()'));await p.ev('persist();KIROKU.flush()');await p.waitForTimeout(300);
      await again();await p.click('[data-del="2"]');await p.click('[data-no]');check(await p.locator('[data-del="2"]').count()===1,'消すの やめる');await p.click('[data-del="2"]');await p.click('[data-yes="2"]');await p.waitForTimeout(400);check(await p.locator('[data-del="2"]').count()===0,'消す');
      await again();check(/100円[^]*記録2\s*はじめから/.test(await p.locator('#recs').innerText()),'消したまま '+J);if(!o.plain)check(JSON.parse(db['data/users/u_a/mae'].save).m===200,'消した 記録の ひかえ');check(!p.er.length,p.er[0]);await p.end()}})(),
    // ものがたりを 見たら、また えらぶ
    (async()=>{const p=await open({},{plain:1,stay:1,ls:{c:{},op:1,intro:1,m:7,day:2,at:9,nid:'q'}});await p.click('[data-st]');await p.waitForFunction(()=>window.EV&&EV('STY.k')==='open');await p.ev('stEnd()');await p.waitForTimeout(300);await p.waitForSelector('.recgo');check(!await p.evaluate(()=>!!window.EV).catch(()=>true),'ものがたりの あと');await p.end()})(),
  ]);
  await b.close();console.log(bad?bad+' NG':'kiroku OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.stack.slice(0,900));process.exit(1)});
