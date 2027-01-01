// Run: node tests/oji-check.cjs   (needs Playwright with Chromium)
// ヒントを くれる 釣りのおじさん：1日目に 声を かける、話すと ヒント、3時の 前は おやつ、お客さんに ならない、前の セーブで つづく
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),end="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(html.split(end).length!==2)throw Error('startup line changed');
const page=html.replace(end,'window.EV=s=>eval(s);'+end);
(async()=>{const b=await chromium.launch();let bad=0;const ok=(a,m)=>{if(!a){bad++;console.log('NG',m)}};
 for(const[w,h]of[[320,568],[390,664]]){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});p.on('pageerror',e=>{bad++;console.log('ERR',e.message)});
  await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
  await p.addInitScript(()=>{if(!localStorage.getItem('nushi-save'))localStorage.setItem('nushi-save',JSON.stringify({c:{},op:1,intro:1,named:1,m:777,day:1,clock:8,vol:0,at:9,nid:'q',p:[7.7*16,57.5*16]}))});
  await p.goto('http://game.test/');await p.click('.recload');await p.click('.recgo');await p.waitForFunction(()=>window.EV&&EV('S.started'));
  const ev=f=>p.evaluate(f=>EV(`(()=>{${f}})()`),f),shot=async n=>{if(process.argv[2])await p.screenshot({path:`${process.argv[2]}/oji_${w}_${n}.png`})};
  ok(await ev('return save.m===777&&!blocked(S.x,S.y)'),'おじさんの 場所で セーブしても うごける');
  await ev("S.lying=false;S.mode='idle';for(const k in PH_WHY)PH.last[k]=save.day;S.x=7.5*T;S.y=60.5*T");await p.waitForTimeout(700);
  ok(await ev("return OJI.sayT>0&&$('ojiBtn').hidden"),'1日目は むこうから 声を かける');await shot('声');
  await ev('S.y=58.9*T');await p.waitForTimeout(300);await shot('そば');await p.click('#ojiBtn');
  const t=()=>p.locator('#mc p').innerText();ok((await t()).includes('3時')&&(await t()).includes('体力が 回復'),'はじめは おやつの ヒント');await shot('話');
  await p.click('[data-oji]');ok((await t()).includes('ちょん'),'2つめ');await p.click('#mc [data-close]');await p.waitForTimeout(300);ok(await p.locator('#ojiBtn').isVisible(),'とじる');
  await ev('save.clock=14');await p.click('#ojiBtn');ok((await t()).includes('もうすぐ 3時'),'3時の 前は おやつ');await p.click('[data-oji]');ok(!(await t()).includes('もうすぐ'),'おやつは 1日 1回');await p.click('#mc [data-close]');
  const r=await ev("const out=[];for(let d=2;d<=7;d++){save.day=d;out.push(ojiCall())}let c=0;for(let i=0;i<400;i++)if(drawGuestKey(CUSTC)===OJI.col)c++;for(let i=0;i<40;i++)ojiHint();save.clock=20;return[out.join(),c,OJI.col!==UO.col,OJI_TIPS.length]");
  ok(r[0]==='false,false,true,false,false,true'&&r[1]===0&&r[2],'3日に 1回・お客さんに ならない '+r);await p.waitForTimeout(300);ok(!await p.locator('#ojiBtn').isVisible(),'夜は いない');
  await p.close()}
 await b.close();console.log(bad?bad+' NG':'oji OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.stack.slice(0,800));process.exit(1)});
