// 手伝いの 立ち方（洗い場に もぐらない・お水3つ）、上の段の ボタン、竿の 通し番号（ゆず 2027-01-01）
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(!html.includes(end))throw Error('end');const page=html.replace(end,'window.EV=s=>eval(s);'+end);let bad=0;const ok=(v,n,x='')=>{if(!v){bad++;console.log('NG',n,x)}};
(async()=>{const b=await chromium.launch();
for(const[w,h]of[[320,568],[390,664]]){const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>{bad++;console.log('ERR',e.message)});
 await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
 await p.addInitScript(()=>localStorage.setItem('nushi-save',JSON.stringify({c:{},op:1,intro:1,named:1,m:4e9,day:30,clock:10,vol:0,at:9,nid:'q',phoneHi:1,hwOk:1,washHi:9,stowHi:9,hp:2000,rodl:['mizu'],rodk:'mizu'})));
 await p.goto('http://game.test/');await p.click('.recload');await p.click('.recgo');await p.waitForFunction(()=>window.EV&&EV('S.started'));
 const ev=f=>p.evaluate(f=>EV(`(()=>{${f}})()`),f),row=async(n,ids)=>{await p.waitForTimeout(300);const q=await p.evaluate(ids=>ids.map(i=>{const r=document.getElementById(i).getBoundingClientRect();return[r.left,r.right,r.top,r.bottom,r.width]}),ids);
  ok(q.every((r,i)=>r[4]>40&&r[0]>=0&&r[1]<=w&&(!i||r[0]>=q[i-1][1]-.5)),n+w,JSON.stringify(q));ok(q.every(r=>Math.abs(r[2]-q[0][2])<3&&Math.abs(r[3]-q[0][3])<3),n+w+' たかさ',JSON.stringify(q))};
 ok(await ev('return rodNow().full')==='水竿 なぎ','前の 竿の 記録で つかえる');
 await ev("S.lying=false;S.mode='idle';for(const k in PH_WHY)PH.last[k]=1e9;PH.ring=0;save.clock=19.5;enterHouse()");await row('家',['sta','homeBtn','sleepBtn','clk']);
 await ev("exitHouse();save.clock=10;S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom()");await row('店',['sta','facBtn','clk']);
 await p.click('#facBtn');ok((await p.locator('#modal').innerText()).includes('厨房施設拡張'),'設備を 追加');await ev("$('modal').classList.remove('show');M.id=''");
 if(w===390){
  const r=await ev("exitRoom();PH.ring=0;phOpen();PH.a=1;phAct('2');phAct('2');const o=[];for(const k of'1234567890'){phAct(k);o.push(PH.book?.k);phAct('2')}phAct('r1');o.push(PH.book.k);phAct('2');phAct('back');o.push(PH.shop);phAct('5');o.push(PH.scr);phShut();PH.open=false;PH.a=0;return[o,RODL.slice(1).map(r=>r.k)]");
  ok(r[0].slice(0,10).join()===r[1].join()&&r[0][10]==='ten'&&r[0][11]===''&&r[0][12]==='menu','竿の 番号',r[0].join());
  const q=await ev(`window.requestAnimationFrame=()=>0;S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();helpOn(false);let cups=0,sink=99,wash=99,feet=0;const kinds=new Set();
   {let i=0;const go=f=>{while(!f()&&i++<30*600){while(save.stock.length<12)save.stock.push({f:i%15,s:20});save.clock=10;S.x=DIN.door.x;S.y=132;D.cust.forEach(c=>{if(c.pat!=null)c.pat=Math.max(c.pat,50)});update(1/30)}};go(()=>!HLP.task&&D.cust.filter(c=>['seat','menu','call','wait'].includes(c.st)).length>=3);D.cust.forEach(c=>{if(c.st!=='eat')c.water=c.wtr=false});
    for(let u=0;u<90;u++){const q=cupsAt();S.x=q.x;S.y=q.y;update(1/30);cups=Math.max(cups,cupsOf(HLP.task).length)}
    for(let u=0;u<900&&HLP.task?.kind==='water';u++){const g=handGoal();if(g&&u%60===0){S.x=g[0];S.y=g[1]}update(1/30)}}
   const served=HLP.tally.water;helpOn(true);
   for(let i=0;i<30*500;i++){while(save.stock.length<12)save.stock.push({f:i%15,s:20});save.clock=10;save.hp=2000;update(1/30);const a=HLP.task;if(!a)continue;kinds.add(a.kind);cups=Math.max(cups,cupsOf(a).length);if(S.y<34.3-8)feet++}
   return{served,cups,feet,kinds:[...kinds],water:HLP.tally.water}`);
  ok(q.cups===3,'お水の 数',JSON.stringify(q));ok(q.served>=2,'つづけて くばる',q.served);ok(q.feet===0,'洗い場の 線より 上に 行かない',q.feet);console.log(JSON.stringify(q))}
 await p.close()}
await b.close();console.log(bad?bad+' NG':'near OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.stack.slice(0,800));process.exit(1)});
