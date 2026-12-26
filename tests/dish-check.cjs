// 閉店の ときに 食器が「もどし中」の まま 止まらない 確認： node tests/dish-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
(async()=>{
  const html=pick1(fs.readFileSync(process.argv[2]||path.join(__dirname,'../index.html'),'utf8')),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  const run=async(f,want,name)=>{const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    await p.addInitScript(o=>{if(!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',o)},JSON.stringify({c:{},op:1,intro:1,phoneHi:1,day:2,clock:15,m:5000}));
    await p.goto('http://game.test/',{timeout:60000});await p.waitForFunction(()=>window.EV);
    const r=String(await p.evaluate(f=>EV('(()=>{'+f+'})()'),"window.requestAnimationFrame=()=>0;startGame();save.vol=0;S.lying=false;chapLater=0;const tick=s=>{for(let t=0;t<s;t+=.05)dinerTick(.05)};"+f).catch(e=>e.message.slice(0,300)));await c.close();check(!er.length,name+' '+er[0]);check(r===want,name+': '+r)};
  await Promise.all([
    // ママが 帰ると きめた ちょうど その時に、もどす 食器が できる → つぎの 朝に ちゃんと もどす
    run(`save.clock=15;MH.st='shop';MH.noren=MH.sign=true;D.cust=[];D.mom.job=null;D.mom.carry=null;D.shelf=7;D.cleanDishes=3;D.dirty=0;MH.idle=1.19;dinerTick(.05);
      const a=MH.st+(D.mom.job?'/しごと '+D.mom.job.k:'');for(let i=0;i<2000&&MH.st!=='home';i++)dinerTick(.05);save.day++;save.clock=6.5;tick(90);return[a,D.shelf,D.cleanDishes,D.haul,D.returning].join()`,'leave,10,0,0,false','帰る とき'),
    // もどす 人が いないのに「もどし中」に なっていても、自分で なおる
    run(`save.clock=9;MH.st='shop';MH.noren=MH.sign=true;D.mom.x=RS.door.x;D.mom.y=RS.door.y-30;D.shelf=0;D.cleanDishes=6;D.haul=4;D.returning=true;save.stock=[];tick(60);return[D.shelf,D.cleanDishes,D.haul,D.returning].join()`,'10,0,0,false','自分で なおる')]);
  await b.close();console.log(bad?bad+' NG':'dish-check OK');process.exit(bad?1:0)})();
