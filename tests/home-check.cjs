// Run: node tests/home-check.cjs   (needs Playwright with Chromium)
// The house behind the diner: its door opens the house (not the diner), all 20 levels are walkable, reforming costs money and is saved, and Mama's day keeps its hours, and Mama's phone calls ring, are answered or missed. Sleeping brings the morning, and the names are kept.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),{chromium}=require('playwright');
// 記録が あると えらぶ 画面が 出る（kiroku-check で みる）。ここでは 記録1で すぐ 動かす
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
const src=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),boot="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(src.split(boot).length!==2)throw Error('boot line not found');
const html=src.replace(boot,'window.EV=s=>eval(s);'+boot),errors=[];let failed=false;
const check=(ok,msg)=>{if(!ok){failed=true;console.log('NG',msg)}};
(async()=>{
  const server=http.createServer((q,r)=>{r.setHeader('content-type','text/html; charset=utf-8');r.end(html)}).listen(0,'127.0.0.1');
  await new Promise(r=>server.once('listening',r));
  const b=await chromium.launch(),url=`http://127.0.0.1:${server.address().port}/`;
  const open=async()=>{const c=await b.newContext(),p=await c.newPage();p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());await p.goto(url);await p.waitForFunction(()=>window.EV);return p};
  const house=async()=>{const p=await open(),E=s=>p.evaluate(s=>EV(s),s);
    const r=JSON.parse(await E(`(()=>{requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.intro=1;save.clock=11;S.lying=false;S.mode='idle';const o={};
      const walk=(k,n)=>{S.keys={[k]:true};for(let i=0;i<n;i++)update(1/30);S.keys={}};
      S.x=HOMEDOOR.x;S.y=HOMEDOOR.y+14;for(let i=0;i<60&&!HOUSE;i++)walk('u',1);o.enter=HOUSE&&!ROOM;
      for(let i=0;i<60&&HOUSE;i++)walk('d',1);o.leave=!HOUSE&&!ROOM&&Math.hypot(S.x-HOMEDOOR.x,S.y-HOMEDOOR.y)<20;
      o.stuck=[];o.beds=[];for(let l=1;l<=20;l++){save.home=l;const q=houseDim(),st=[[q.gx,q.mh-9]],seen=new Set([st[0]+'']);while(st.length){const[x,y]=st.pop();for(const[a,b]of[[3,0],[-3,0],[0,3],[0,-3]]){const n=[x+a,y+b];if(!seen.has(n+'')&&!houseBlocked(...n)&&n[1]<q.mh+16){seen.add(n+'');st.push(n)}}}
        const P=[...seen].map(s=>s.split(',').map(Number)),X=q.mw+8;if(!P.some(([x,y])=>x>X&&y<q.ty)||!P.some(([x,y])=>x>X&&y>q.ty+16))o.stuck.push(l);
        /* ベッドは 2台 ならび、家具と かさならない。ボクの ところまで 歩いて行って、とまると ねる */
        const I=houseItems(),n=I.filter(i=>/^bed/.test(i.k)),hit=I.some((a,i)=>I.some((b,j)=>j>i&&a.x<b.x+b.w&&b.x<a.x+a.w&&a.y<b.y+b.h&&b.y<a.y+a.h)),z=P.some(([x,y])=>{const b=bedSpot().b;if(b?!(x-b.x-b.w>3&&x-b.x-b.w<12&&y>b.y&&y<b.y+b.h):!(Math.abs(x-bedSpot().x)<10&&y>bedSpot().y&&y<bedSpot().y+24))return false;HOUSE=true;MH.st='home';save.clock=21.5;S.sleep=null;S.x=x;S.y=y;S.fuT=0;for(let i=0;i<40&&!S.sleep;i++)update(1/30);const ok=!!S.sleep;S.sleep=null;HOUSE=false;return ok});
        if(n.length!==(l<9?1:2)||hit||!z)o.beds.push([l,n.length,hit,z].join());
        HOUSE=true;S.x=q.gx;S.y=q.mh-14;S.cx=S.x;S.cy=S.y;for(const c of[2,5.2,5.8,15.4,18.4,19.4,20.4,21.4,23]){save.clock=c;MH.st='home';for(let i=0;i<4;i++)update(1/30);drawWorld()}HOUSE=false;drawWorld()}
      o.meals=[];for(const c of[5.7,15.1,19.2]){save.home=1;HOUSE=true;save.clock=c;MH.st='home';MH.near=0;MH.eat=0;const t=houseItems().find(i=>i.k==='table');S.x=t.x-12;S.y=t.y+8;save.sta=30;for(let i=0;i<45;i++)update(1/30);const a=MH.eat>0,full=save.meal.p<.2;for(let i=0;i<330;i++)update(1/30);o.meals.push(a&&full&&save.meal.p===1&&save.sta>60&&!MH.eat);walk('l',3)}HOUSE=false;
      o.sleep=[];for(const c of[10,15.3,18.5,23,3]){HOUSE=true;MH.st='home';save.clock=c;save.day=5;S.sleep=null;goSleep();const z=!!S.sleep;for(let i=0;i<130;i++)update(1/30);o.sleep.push([z,save.day,save.clock>5.5&&save.clock<6].join())}HOUSE=false;
      /* ママが まだ 店に いる 夜でも ねられて、うりあげは 入る */
      {MH.st='shop';D.cust=[];save.clock=10;for(let i=0;i<1800&&D.cust.length<2;i++){while(save.stock.length<12)save.stock.push({f:save.stock.length%15,s:20});update(1/15)}save.clock=22;enterHouse();const n=D.cust.length,m=save.m;goSleep();for(let i=0;i<130;i++)update(1/30);o.late=[n>1,D.cust.length,save.m>m,MH.st,save.clock<6,save.sta].join();exitHouse()}
      /* 体力：歩くと へり、じっとすると もどる。0でも 歩ける */
      {save.clock=10;save.sta=50;S.x=11.9*T;S.y=WALKY;const x=S.x;walk('r',60);const a=save.sta;for(let i=0;i<300;i++)update(1/30);const b=save.sta;save.sta=0;const x1=S.x;walk('l',30);o.sta=[a<50&&a>48,b>a+2,x1-S.x>40&&x1-S.x<75].join()}
      save.home=1;save.m=HOME[1][2]-1;openHome();const tap=()=>document.querySelector('[data-home]')?.click();tap();tap();o.poor=homeLv();save.m=HOME[1][2]+5;openHome();tap();o.once=homeLv();tap();o.level=homeLv();o.left=save.m;return JSON.stringify(o)})()`));
    await p.reload();await p.waitForFunction(()=>window.EV);r.saved=await E('homeLv()');console.log(JSON.stringify(r));
    check(r.enter,'the front door opens the house, not the diner');check(r.leave,'leaving the house');check(!r.beds.length,'two beds side by side, and walking to the hero\'s one sleeps '+r.beds.join('|'));check(!r.stuck.length,'toilet and bath can be reached at levels '+r.stuck);
    check(r.meals.every(Boolean),'eating with Mama at breakfast, snack and dinner '+r.meals);
    check(r.late==='true,0,true,home,true,100','sleeping while Mama is still at the diner '+r.late);check(r.sta==='true,true,true','stamina '+r.sta);
    check(r.sleep.join('|')==='false,5,false|false,5,false|true,6,true|true,6,true|true,5,true','sleeping brings the morning '+r.sleep.join('|'));
    check(r.poor===1&&r.once===1&&r.level===2&&r.left===5,'reform costs money and needs two taps');check(r.saved===2,'house level is saved')};
  const day=async()=>{const p=await open();
    const r=JSON.parse(await p.evaluate(()=>EV(`(()=>{requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.intro=1;save.clock=9;S.lying=false;S.mode='idle';S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();
      const o={rest:null,back:null,told:null,home:null,shop:null,open:null,shut:null,sold:0},h=()=>+save.clock.toFixed(2);let day=save.day;
      for(let i=0;i<30*60*19;i++){while(save.stock.length<10)save.stock.push({f:save.stock.length,s:20});update(1/30);
        if(save.clock>=15&&save.clock<16.2){if(MH.st==='home'&&o.rest===null)o.rest=h();if(MH.st==='shop'&&MH.sign&&o.rest!==null&&o.back===null)o.back=h()}if(o.shut===null&&!MH.sign&&save.clock>=18)o.shut=h();{const q=S.toasts.find(q=>/うりあげ/.test(q.s));if(q&&!o.told)o.told=q.s.replace(/,/g,'').includes(save.today.y+'円')}if(o.home===null&&save.clock>=18&&MH.st==='home')o.home=h();
        if(o.home!==null&&save.clock<9){if(o.shop===null&&MH.st==='shop')o.shop=h();if(o.open===null&&MH.sign)o.open=h()}}
      o.sold=D.sold;return JSON.stringify(o)})()`)));
    console.log(JSON.stringify(r));check(r.sold>0,'the diner still sells');check(r.told,'the closing message has the whole day of sales');check(r.rest>15&&r.rest<15.5&&r.back>15.5&&r.back<=16.05,'a break at home from 15, open again by 16 '+r.rest+' '+r.back);check(r.shut>=18&&r.home>=18&&r.home<19.3,'Mama shuts the diner and is home after 18');check(r.shop>=6&&r.shop<=6.8,'back in the kitchen about 6:30');check(r.open>6.5&&r.open<7.1,'sign is turned by 7')};
  const phone=async()=>{const p=await open();
    const r=JSON.parse(await p.evaluate(()=>EV(`(()=>{requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.intro=1;S.lying=false;S.mode='idle';save.stock=[];save.clock=8;S.x=11*T;S.y=100*T;const o={},run=n=>{for(let i=0;i<n;i++)update(1/30)};delete save.phoneHi;run(260);o.hi=PH.ring>0&&PH.why;PH.ring=0;run(2);
      run(5);o.ring=PH.ring>0&&PH.why;phOpen();run(30);o.scr=PH.scr;phAct('send');for(let i=0;i<8;i++){run(5);phAct('ok')}o.after=PH.scr;phAct('end');run(30);o.shut=!PH.open;run(60);o.again=PH.ring>0;
      D.cust=[];save.clock=19.05;MH.st='home';run(5);o.dinner=PH.ring>0&&PH.why;run(30*14);o.miss=PH.miss;phOpen();run(30);phAct('1');phAct('1');o.back=PH.scr;phAct('end');phAct('1');phAct('1');o.dial=PH.scr;run(70);o.talk=PH.scr;return JSON.stringify(o)})()`)));
    console.log(JSON.stringify(r));check(r.hi==='hi','the first call comes soon after going out');check(r.ring==='fish'&&r.scr==='ring'&&r.after==='menu'&&r.shut&&!r.again,'Mama calls once when fish run low');check(r.dinner==='dinner'&&r.miss==='dinner'&&r.back==='talk','a missed call can be returned');check(r.dial==='dial'&&r.talk==='talk','calling Mama')};
  const names=async()=>{const p=await open(),E=s=>p.evaluate(s=>EV(s),s);
    const asked=await E("delete save.named;startGame();const o=$('modal').classList.contains('show');openNames();o");await p.fill('#nmShop','  ゆず<亭>  ');await p.fill('#nmHero','ゆず');await p.click('#nmOk');await p.reload();await p.waitForFunction(()=>window.EV);
    const r=await E("(()=>{const o=[shopName(),heroName(),HI()];startGame();o.push($('modal').classList.contains('show'));openNames();o.push($('nmShop').value);$('nmShop').value=' ';saveNames();o.push(shopName());return o})()");
    console.log(JSON.stringify(r));check(r[0]==='ゆず<亭>'&&r[1]==='ゆず'&&r[2].includes('ゆず')&&r[3]===false&&r[4]==='ゆず<亭>'&&r[5]==='川辺食堂'&&asked===false,'names are never asked at start, kept and shown as typed')};
  await Promise.all([house(),day(),phone(),names()]);
  check(!errors.length,errors.join('; '));console.log(failed?'FAILED':'OK');await b.close();server.close();process.exit(failed?1:0)
})().catch(e=>{console.error(e);process.exit(1)});
