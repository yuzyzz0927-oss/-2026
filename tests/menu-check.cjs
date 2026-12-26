// Run: node tests/menu-check.cjs   (needs Playwright with Chromium)
// 食堂の 中の「メニュー」：ふだんは 1つだけ。おすと 携帯・経営・セーブ。電話が 鳴ったら 携帯が 出る。外では 前の まま。前の セーブで つづく
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch();let bad=0;const same=(a,w,m)=>{if(JSON.stringify(a)!==JSON.stringify(w)){bad++;console.log('NG',m,JSON.stringify(a))}};
  const p=await b.newPage({viewport:{width:390,height:664}});p.on('pageerror',e=>{bad++;console.log('ERR',e.message)});
  await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
  await p.addInitScript(()=>{if(!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',JSON.stringify({c:{},op:1,intro:1,named:1,m:4567,day:9,clock:11,vol:0,at:9,nid:'q'}))});
  await p.goto('http://game.test/');await p.waitForSelector('.recgo');await p.click('.recgo');await p.waitForFunction(()=>window.EV&&EV('S.started'));
  const ev=f=>p.evaluate(f=>EV(`(()=>{${f}})()`),f),seen=async()=>{await p.waitForTimeout(150);return p.evaluate(()=>['menuBtn','phoneBtn','keiBtn','saveBtn'].filter(i=>document.getElementById(i).getClientRects().length))};
  same(await ev('return[save.m,save.day]'),[4567,9],'前の セーブで つづく');
  await ev("S.lying=false;S.mode='idle';for(const k in PH_WHY)PH.last[k]=save.day;PH.ring=0;PH.miss=null");same(await seen(),['phoneBtn','saveBtn'],'外は 前の まま');
  await ev('S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom()');same(await seen(),['menuBtn'],'中は メニューだけ');
  await p.click('#menuBtn');same(await seen(),['menuBtn','phoneBtn','keiBtn','saveBtn'],'ひらく');
  await p.click('#menuBtn');same(await seen(),['menuBtn'],'もう1回で とじる');
  await p.click('#menuBtn');await p.mouse.click(120,330);same(await seen(),['menuBtn'],'ほかを さわると とじる');
  await p.click('#menuBtn');await p.click('#keiBtn');same(await ev('return keiOpen()'),true,'経営');await ev("$('modal').classList.remove('show');M.id=''");same(await seen(),['menuBtn'],'えらぶと とじる');
  await p.click('#menuBtn');await p.click('#saveBtn');same(await p.locator('[data-sv]').count(),3,'セーブ');await p.click('[data-svx]');
  await p.click('#menuBtn');await p.click('#phoneBtn');same(await ev('return PH.open'),true,'携帯');await ev('phShut()');await p.waitForTimeout(700);
  await ev("PH.why='tori';PH.ring=9;PH.rt=0");same(await seen(),['menuBtn','phoneBtn'],'鳴ると 携帯が 出る');await p.click('#phoneBtn',{force:true});same(await ev('return PH.scr'),'ring','鳴っている 電話に 出られる');await ev('PH.ring=0;phShut()');await p.waitForTimeout(700);
  await p.click('#menuBtn');await ev('exitRoom()');same(await seen(),['phoneBtn','saveBtn'],'外に 出ると もどる');
  await b.close();console.log(bad?bad+' NG':'menu OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.stack.slice(0,800));process.exit(1)});
