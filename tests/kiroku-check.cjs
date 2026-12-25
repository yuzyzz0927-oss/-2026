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
    await p.goto('http://game.test/',{timeout:90000});await p.waitForFunction(()=>window.EV,null,{timeout:60000});p.ev=f=>p.evaluate(f=>EV(f),f);p.end=()=>c.close();return p};
  const play=async(p,m)=>{await p.ev(`startGame();S.lying=false;save.op=1;save.intro=1;save.m=${m};save.day=4;save.biku=[{f:4,s:10}];persist()`)},K='data/users/u_a/now';
  await Promise.all([
    (async()=>{for(const o of[{wipe:1},{off:1}]){const db={};let p=await open(db,o);await play(p,45678);await p.click('#saveBtn');await p.waitForFunction(()=>EV("S.toasts.map(t=>t.s).join()").includes('セーブしたよ'));await p.end();
      for(let k=0;k<3;k++){p=await open(db,o);check(await p.ev('[save.m,save.day,save.biku.length].join()')==='45678,4,1','つづき '+JSON.stringify(o)+k);if(k===1){await p.reload();await p.waitForFunction(()=>window.EV);check(await p.ev('save.m')===45678,'reload')}check(!p.er.length,p.er[0]);await p.end()}}})(),
    // 自動の セーブだけでも アカウントに のこる・まとめて 書く
    (async()=>{const db={},p=await open(db,{wipe:1});await play(p,100);for(let k=0;k<30;k++)await p.ev(`save.m=${200+k};persist()`);await p.waitForTimeout(6000);check(JSON.parse(db[K].save).m===229&&db.n<=4,'auto '+db.n);await p.ev("KIROKU.note('ため し')");await p.waitForTimeout(1900);check(JSON.stringify(db['data/users/u_a/log']).includes('ため し'),'log');
      await p.ev('save.m=999;fixAt=performance.now();fixGame()');await p.waitForTimeout(1500);await p.waitForFunction(()=>window.EV);check(await p.ev('save.m')===999,'直す 2回');await p.end()})(),
    // 新しい ほうを つかう。まえからの スマホの 記録は そのまま アカウントへ
    (async()=>{const old={c:{},op:1,intro:1,m:777,day:9},db={};let p=await open(db,{ls:old});check(await p.ev('save.m')===777,'移す');await p.ev('persist()');await p.waitForTimeout(1500);check(JSON.parse(db[K].save).m===777,'移す db');await p.end();
      db[K]={save:JSON.stringify({...old,m:5,at:10,nid:'a'})};p=await open(db,{ls:{...old,m:6,at:20,nid:'a'}});check(await p.ev('save.m')===6,'スマホが 新しい');await p.end();p=await open(db,{ls:{...old,m:6,at:5,nid:'b'}});check(await p.ev('save.m')===5,'アカウントが 新しい');await p.waitForTimeout(300);check(JSON.parse(db['data/users/u_a/mae'].save).m===6,'ちがう 記録は のこす');await p.end()})(),
    // 答えが おそい：上書き しないで きく
    (async()=>{const db={[K]:{save:JSON.stringify({c:{},op:1,intro:1,m:5555,day:7,at:10,nid:'z'})}},o={wipe:1,slow:12000};const p=await open(db,o);await play(p,1);await p.waitForSelector('[data-late="1"]',{timeout:20000});check(JSON.parse(db[K].save).m===5555,'上書き しない');o.slow=0;await p.click('[data-late="1"]');await p.waitForTimeout(2000);await p.waitForFunction(()=>window.EV);check(await p.ev('save.m')===5555,'おそい 記録で つづける');await p.end()})(),
    // ログイン していない・書けない・claude.ai の 外：スマホの 中だけで いつも どおり
    (async()=>{for(const o of[{out:1},{deny:1},{plain:1}]){const p=await open({},o);await play(p,321);await p.click('#saveBtn');await p.waitForFunction(()=>EV("S.toasts.map(t=>t.s).join()").includes('セーブしたよ'));await p.reload();await p.waitForFunction(()=>window.EV);check(await p.ev('save.m')===321,'スマホの 中 '+JSON.stringify(o));check(!p.er.length,p.er[0]);await p.end()}})(),
  ]);
  await b.close();console.log(bad?bad+' NG':'kiroku OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.message.slice(0,400));process.exit(1)});
