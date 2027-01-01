// Run: node tests/bag-teach-check.cjs [folder for pictures]   (needs Playwright with Chromium)
// A full first ビク teaches how to get a bigger one: hand fish over and save up, then buy it on the phone.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright'),out=process.argv[2];
const PK='const start=()=>{if(running)return;',src=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(src.split(PK).length!==2||src.split(end).length!==2)throw Error('startup changed');
const page=src.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}').replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch(),errors=[];let bad=0;const check=(ok,m)=>{if(!ok)bad++;console.log(ok?'ok':'NG',m)};
 const server=require('http').createServer((q,r)=>{r.setHeader('content-type','text/html');r.end(page)});await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const open=async o=>{const p=await b.newPage({viewport:{width:390,height:780}});p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
  await p.addInitScript(s=>{if(!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',s)},JSON.stringify({c:{'アユ':{n:1,max:10,rk:[]}},phoneHi:1,op:1,named:1,biku:Array(6).fill({f:0,s:10}),...o}));
  await p.goto('http://127.0.0.1:'+server.address().port);await p.waitForFunction(()=>window.EV);await p.evaluate(()=>EV("startGame();S.lying=false;PH.last.tori=save.day;0"));await p.waitForTimeout(700);return p};
 const ev=(p,s)=>p.evaluate(s=>EV(s),s),shot=async(p,n)=>{if(out)await p.screenshot({path:path.join(out,n+'.png')})};
 const tap=async(p,x,y)=>{const r=await p.evaluate(()=>{const r=document.getElementById('phoneCv').getBoundingClientRect();return[r.left,r.top,r.width,r.height]});await p.mouse.click(r[0]+x/120*r[2],r[1]+y/240*r[3]);await p.waitForTimeout(250)};
 // お金が たりない：わたす ことと 値段。わたしたら もう 出ない
 let p=await open({m:500});check(await ev(p,"bagTeach()+bagHud()")==='savetrue','too little money: hand over and save up');await shot(p,'1_save');
 await ev(p,"save.biku.length=0;0");await p.waitForTimeout(200);check(await ev(p,"save.biku=Array(6).fill({f:0,s:10});TUT.a+bagTeach()")==='1','shown only until the first delivery');
 check(await ev(p,"save.m=9000;bagTeach()")==='buy','with enough money it teaches the phone');await p.close();
 // たりる：携帯 → カワゾン → ビク → 買う、を 画面の とおりに おす
 p=await open({m:9000});check(await p.locator('#phoneBtn.teach').count()===1,'the phone button glows');await shot(p,'2_buy');
 await p.click('#phoneBtn');await p.waitForTimeout(600);await shot(p,'3_menu');await tap(p,60,70);await shot(p,'4_kawazon');await tap(p,60,75);await shot(p,'5_list');await tap(p,60,49);await shot(p,'6_item');await tap(p,60,82);await shot(p,'7_sure');await tap(p,60,82);
 check(await ev(p,"[save.bagk,save.m,bikuCap(),bagTeach()].join()")==='b1,1000,10,','following the marks buys the bigger one');await p.close();
 // 見たけど 買わない：もう 言わない。途中で とじたら また 教える
 p=await open({m:9000});await p.click('#phoneBtn');await p.waitForTimeout(600);await ev(p,"phShut();0");await p.waitForTimeout(500);check(await ev(p,"bagTeach()")==='buy','closing early keeps the hint');
 await p.click('#phoneBtn');await p.waitForTimeout(600);await tap(p,60,70);await tap(p,60,75);await ev(p,"phShut();0");await p.waitForTimeout(500);check(await ev(p,"bagTeach()+JSON.parse(localStorage.getItem('nushi-save')).tut.b")==='1','seeing the list ends the hint, and it is saved');await p.close();
 // もう 大きい ビクの 人には 出ない
 p=await open({m:9000,bagk:'b1',biku:Array(10).fill({f:0,s:10})});check(await ev(p,"bagTeach()")==='','no hint after buying one');
 await b.close();server.close();for(const e of errors)console.log('ERR',e);console.log(bad||errors.length?'FAILED':'OK');process.exit(bad||errors.length?1:0)})();
