// Run: node tests/clock-check.cjs   (needs Playwright with Chromium)
// 右上の 時計が いつも 見える。「直す」は ない。上の ボタンと かさならない。前の セーブで つづく
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch();let bad=0;const same=(a,w,m)=>{if(JSON.stringify(a)!==JSON.stringify(w)){bad++;console.log('NG',m,JSON.stringify(a))}};
 for(const[w,h]of[[320,568],[375,553],[390,664]]){const p=await b.newPage({viewport:{width:w,height:h}});p.on('pageerror',e=>{bad++;console.log('ERR',e.message)});
  await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
  await p.addInitScript(()=>{if(!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',JSON.stringify({c:{},op:1,intro:1,named:1,m:12345678,day:119,clock:12.4,vol:0,at:9,nid:'q'}))});
  await p.goto('http://game.test/');same(await p.locator('#clk').isVisible(),false,'タイトルでは 出ない');
  await p.click('.recload');await p.click('.recgo');await p.waitForFunction(()=>window.EV&&EV('S.started'));
  const ev=f=>p.evaluate(f=>EV(`(()=>{${f}})()`),f),shot=async n=>{if(process.argv[2])await p.screenshot({path:`${process.argv[2]}/${w}_${n}.png`})};
  const clock=async(n,c,t,open)=>{await ev(`save.clock=${c}`);await p.waitForTimeout(200);same(await p.evaluate(()=>{const e=document.getElementById('clk');return[e.innerText.replace(/\s+/g,' '),e.classList.contains('open')]}),['119日目 '+t,open],w+n);same(await p.locator('#clk').isVisible(),true,w+n+' 見える');await shot(n)};
  same(await ev('return[save.m,save.day]'),[12345678,119],'前の セーブで つづく');same(await p.locator('#fixBtn,#sndBtn').count(),0,'「直す」と 音は ない');
  await ev("S.lying=false;S.mode='idle';for(const k in PH_WHY)PH.last[k]=save.day;PH.ring=0;PH.miss=null");await p.waitForTimeout(process.argv[2]?5000:0);
  await clock('川',12.4,'12:20',true);
  same(await p.evaluate(()=>{const q=[...document.querySelectorAll('.top>*,#clk')].filter(e=>e.getClientRects().length&&!e.classList.contains('sp')).map(e=>e.getBoundingClientRect());return q.some((a,i)=>a.right>innerWidth||q.some((b,j)=>j>i&&a.left<b.right-.5&&b.left<a.right-.5&&a.top<b.bottom-.5&&b.top<a.bottom-.5))}),false,w+' かさならない');
  same(await p.locator('#eqBtn').innerText(),'餌：'+await ev('return BAITS[S.bait]'),'餌の 名前');
  await p.click('#setBtn');const v=await ev('return save.vol');await p.click('[data-svo]');same([await ev('return save.vol'),await p.locator('[data-svo]').innerText()],[(v+2)%3,'音：音楽と 効果音'],'設定で 音');await shot('設定');await p.click('[data-svx]');await ev('save.vol=0;volApply()');
  for(const dx of[20,34,48]){await ev(`save.clock=10;save.phoneHi=1;S.x=UOS.x+${dx};S.y=UOS.y+66;S.cx=S.x;S.cy=S.y`);await p.waitForTimeout(900);await shot('魚屋'+dx);
   const q=await p.evaluate(()=>{const r=document.getElementById('uoBtn').getBoundingClientRect(),[x,y]=EV('[(S.x-S.camX)*P/DPR,(S.y-S.camY)*P/DPR]');return[r.width>0,Math.abs(r.left+r.width/2-x)<60,r.top>y&&r.top-y<90,r.left>=0&&r.right<=innerWidth]});same(q,[true,true,true,true],w+'魚屋の ボタンは 主人公の そば')}
  await p.click('#uoBtn');same(await p.locator('.uorow').count()>0,true,'魚屋が ひらく');same((await p.locator('#mc h2').innerText()).includes('所持金 12,345,678円'),true,'所持金');await shot('買う');
  const fit=()=>p.evaluate(()=>{const c=document.querySelector('#modal .card'),q=[...document.querySelectorAll('[data-uogo],#mc [data-close]')].map(e=>e.getBoundingClientRect());return[document.querySelectorAll('.uorow').length,c.scrollHeight<=c.clientHeight+1,q.length===3&&q.every(r=>r.bottom<=innerHeight)]});
  same(await fit(),[3,true,true],w+' 魚屋は 1画面');await p.click('[data-uo="1,1"]');await p.click('[data-uopg="1"]');await p.click('[data-uo="4,1"]');same(await fit(),[2,true,true],w+' 次の ページ');same(await ev('return uoCount()'),2,'前の ページで えらんだ ぶんも のこる');await shot('買う2');await ev("$('modal').classList.remove('show');M.id='';S.x=12*16;S.y=60*16");
  await ev("S.cp={x:S.x+40,y:S.y-10};S.bT=0;setMode('wait');S.biteAt=Infinity");await clock('まつ',13.5,'13:30',true);
  await ev("S.fish=5;S.size=20;S.maxD=S.dist=60;S.stam=100;S.ten=10;setMode('fight')");await clock('引っぱり合い',15.1,'15:00',false);
  await ev("setMode('idle');S.cp=null;S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom()");await clock('食堂',9,'9:00',true);
  await p.click('#menuBtn');await p.waitForTimeout(100);await shot('メニュー');await p.click('#setBtn');same(await p.locator('[data-svo]').count(),1,'食堂の 設定');await p.click('[data-svx]');
  await ev('exitRoom();enterHouse()');await clock('わが家',20.9,'20:50',false);
  const okae=c=>ev(`S.sleep=null;if(HOUSE)exitHouse();save.clock=${c};save.meal=null;Object.assign(MH,{st:'home',say:'',sayT:0,cool:9,call:3});MH.call=${c>18?2:1};enterHouse();let out=[];for(let i=0;i<90;i++){update(1/30);if(MH.sayT>0&&!out.includes(MH.say))out.push(MH.say)}return out.some(t=>/おかえり！$/.test(t))`);
  same([await okae(15.3),await okae(18.5),await okae(23)],[true,true,false],w+' おかえり');await ev("exitHouse();save.clock=20;MH.st='home';MH.sayT=0;enterHouse()");await p.waitForTimeout(1500);await shot('おかえり');
  await ev("save.clock=20.3;MH.st='home';MH.sayT=0;S.x=20;S.y=30");await p.waitForTimeout(500);await shot('おふろ');same(await ev("const q=houseDim();return[!!MH.bath,houseBlocked(q.mw+10,q.ty+26)]"),[true,true],'おふろに 入る・のぞけない');
  await ev("save.clock=21.2");await p.waitForTimeout(300);same(await ev("const q=houseDim();return[!!MH.bath,houseBlocked(q.mw+2,q.ty+26)]"),[false,false],'おふろから 出る');
  await ev("exitHouse();save.clock=10;save.biku=[{f:4,s:10.2},{f:5,s:20}]");await p.waitForTimeout(200);await p.click('#bikuBtn');same(await p.evaluate(()=>[document.querySelectorAll('.bikul img').length,document.querySelector('#mc h2').innerText.replace(/\s+/g,'')]),[2,'ビクの中2/6'],'ビクの 中');await shot('ビク');await p.click('#mc [data-close]');
await p.close()}
 await b.close();console.log(bad?bad+' NG':'clock OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.stack.slice(0,800));process.exit(1)});
