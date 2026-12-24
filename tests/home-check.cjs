// Run: node tests/home-check.cjs   (needs Playwright with Chromium)
// The house behind the diner: its door opens the house (not the diner), all 20 levels are walkable, reforming costs money and is saved, and Mama's day keeps its hours, and Mama's phone calls ring, are answered or missed.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),{chromium}=require('playwright');
const src=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),boot="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(src.split(boot).length!==2)throw Error('boot line not found');
const html=src.replace(boot,'window.EV=s=>eval(s);'+boot),errors=[];let failed=false;
const check=(ok,msg)=>{if(!ok){failed=true;console.log('NG',msg)}};
(async()=>{
  const server=http.createServer((q,r)=>{r.setHeader('content-type','text/html; charset=utf-8');r.end(html)}).listen(0,'127.0.0.1');
  await new Promise(r=>server.once('listening',r));
  const b=await chromium.launch(),url=`http://127.0.0.1:${server.address().port}/`;
  const open=async()=>{const c=await b.newContext(),p=await c.newPage();p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());await p.goto(url);await p.waitForFunction(()=>window.EV);return p};
  const house=async()=>{const p=await open(),E=s=>p.evaluate(s=>EV(s),s);
    const r=JSON.parse(await E(`(()=>{requestAnimationFrame=()=>0;startGame();save.vol=0;save.intro=1;save.clock=11;S.lying=false;S.mode='idle';const o={};
      const walk=(k,n)=>{S.keys={[k]:true};for(let i=0;i<n;i++)update(1/30);S.keys={}};
      S.x=HOMEDOOR.x;S.y=HOMEDOOR.y+14;for(let i=0;i<60&&!HOUSE;i++)walk('u',1);o.enter=HOUSE&&!ROOM;
      for(let i=0;i<60&&HOUSE;i++)walk('d',1);o.leave=!HOUSE&&!ROOM&&Math.hypot(S.x-HOMEDOOR.x,S.y-HOMEDOOR.y)<20;
      o.stuck=[];for(let l=1;l<=20;l++){save.home=l;const q=houseDim(),st=[[q.gx,q.mh-9]],seen=new Set([st[0]+'']);while(st.length){const[x,y]=st.pop();for(const[a,b]of[[3,0],[-3,0],[0,3],[0,-3]]){const n=[x+a,y+b];if(!seen.has(n+'')&&!houseBlocked(...n)&&n[1]<q.mh+16){seen.add(n+'');st.push(n)}}}
        const P=[...seen].map(s=>s.split(',').map(Number)),X=q.mw+8;if(!P.some(([x,y])=>x>X&&y<q.ty)||!P.some(([x,y])=>x>X&&y>q.ty+16))o.stuck.push(l);
        HOUSE=true;S.x=q.gx;S.y=q.mh-14;S.cx=S.x;S.cy=S.y;for(const c of[2,5.2,5.8,15.4,16.4,17.4,18.4,20,23]){save.clock=c;MH.st='home';for(let i=0;i<4;i++)update(1/30);drawWorld()}HOUSE=false;drawWorld()}
      save.home=1;save.m=HOME[1][2]-1;openHome();const tap=()=>document.querySelector('[data-home]')?.click();tap();tap();o.poor=homeLv();save.m=HOME[1][2]+5;openHome();tap();o.once=homeLv();tap();o.level=homeLv();o.left=save.m;return JSON.stringify(o)})()`));
    await p.reload();await p.waitForFunction(()=>window.EV);r.saved=await E('homeLv()');console.log(JSON.stringify(r));
    check(r.enter,'the front door opens the house, not the diner');check(r.leave,'leaving the house');check(!r.stuck.length,'toilet and bath can be reached at levels '+r.stuck);
    check(r.poor===1&&r.once===1&&r.level===2&&r.left===5,'reform costs money and needs two taps');check(r.saved===2,'house level is saved')};
  const day=async()=>{const p=await open();
    const r=JSON.parse(await p.evaluate(()=>EV(`(()=>{requestAnimationFrame=()=>0;startGame();save.vol=0;save.intro=1;save.clock=9;S.lying=false;S.mode='idle';S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();
      const o={home:null,shop:null,open:null,shut:null,sold:0},h=()=>+save.clock.toFixed(2);let day=save.day;
      for(let i=0;i<30*60*13;i++){while(save.stock.length<10)save.stock.push({f:save.stock.length,s:20});update(1/30);
        if(o.shut===null&&!MH.sign&&save.clock>=14)o.shut=h();if(o.home===null&&MH.st==='home')o.home=h();
        if(o.home!==null&&save.clock<9){if(o.shop===null&&MH.st==='shop')o.shop=h();if(o.open===null&&MH.sign)o.open=h()}}
      o.sold=D.sold;return JSON.stringify(o)})()`)));
    console.log(JSON.stringify(r));check(r.sold>0,'the diner still sells');check(r.shut>=14&&r.home>=14&&r.home<16,'Mama shuts the diner and is home after 14');check(r.shop>=6&&r.shop<=6.8,'back in the kitchen about 6:30');check(r.open>6.5&&r.open<7.1,'sign is turned by 7')};
  const phone=async()=>{const p=await open();
    const r=JSON.parse(await p.evaluate(()=>EV(`(()=>{requestAnimationFrame=()=>0;startGame();save.vol=0;save.intro=1;S.lying=false;S.mode='idle';save.stock=[];save.clock=8;S.x=11*T;S.y=100*T;const o={},run=n=>{for(let i=0;i<n;i++)update(1/30)};delete save.phoneHi;run(260);o.hi=PH.ring>0&&PH.why;PH.ring=0;run(2);
      run(5);o.ring=PH.ring>0&&PH.why;phOpen();run(30);o.scr=PH.scr;phAct('send');for(let i=0;i<8;i++){run(5);phAct('ok')}o.after=PH.scr;phAct('end');run(30);o.shut=!PH.open;run(60);o.again=PH.ring>0;
      D.cust=[];save.clock=18.05;MH.st='home';run(5);o.dinner=PH.ring>0&&PH.why;run(30*14);o.miss=PH.miss;phOpen();run(30);phAct('1');phAct('1');o.back=PH.scr;phAct('end');phAct('1');phAct('1');o.dial=PH.scr;run(70);o.talk=PH.scr;return JSON.stringify(o)})()`)));
    console.log(JSON.stringify(r));check(r.hi==='hi','the first call comes soon after going out');check(r.ring==='fish'&&r.scr==='ring'&&r.after==='menu'&&r.shut&&!r.again,'Mama calls once when fish run low');check(r.dinner==='dinner'&&r.miss==='dinner'&&r.back==='talk','a missed call can be returned');check(r.dial==='dial'&&r.talk==='talk','calling Mama')};
  await Promise.all([house(),day(),phone()]);
  check(!errors.length,errors.join('; '));console.log(failed?'FAILED':'OK');await b.close();server.close();process.exit(failed?1:0)
})().catch(e=>{console.error(e);process.exit(1)});
