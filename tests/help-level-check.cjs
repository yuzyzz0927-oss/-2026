// Run: node tests/help-level-check.cjs   (needs Playwright with Chromium)
// Lets the automatic helper work at several levels: only learned jobs run, points and dishes stay right, stopping midway leaves nothing stuck.
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),{chromium}=require('playwright');
const src=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),boot="ui();setMode('idle');last=performance.now();requestAnimationFrame(loop)";
if(src.split(boot).length!==2)throw Error('boot line not found');
const html=src.replace(boot,'window.EV=s=>eval(s);'+boot),errors=[];let failed=false;
const check=(ok,msg)=>{if(!ok){failed=true;console.log('NG',msg)}};
(async()=>{
  const server=http.createServer((q,r)=>{r.setHeader('content-type','text/html; charset=utf-8');r.end(html)}).listen(0,'127.0.0.1');
  await new Promise(r=>server.once('listening',r));
  const b=await chromium.launch();
  const run=async level=>{const p=await b.newPage();p.on('pageerror',e=>errors.push(e.message));await p.route(u=>u.hostname!=='127.0.0.1',r=>r.abort());
    await p.goto(`http://127.0.0.1:${server.address().port}/`);await p.waitForFunction(()=>window.EV);
    const r=await p.evaluate(level=>EV(`(()=>{
      requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.intro=1;save.clock=10;save.hp=HELP_PT[${level-1}];S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();
      helpMenu();$('goHelp').click();let bad=0,drops=0,hold=0;const step=()=>{save.clock=10;save.hp=Math.min(save.hp,HELP_PT[${level}]-1||1e9);while(save.stock.length<9)save.stock.push({f:save.stock.length%8,s:20});update(1/30);
        const d=dishCounts();if(d.used<0||Object.values(d).some(v=>v<0||v>TABLEWARE)||!Number.isFinite(S.x+S.y))bad++;hold=Math.max(hold,HLP.task?.stack?.length||0);for(const c of D.cust)if(c.mood===0&&!c.seen){c.seen=1;drops++}};
      for(let i=0;i<24000;i++)step();const tally={...HLP.tally},sold=D.sold;
      for(let k=0;k<60;k++){helpOff();for(let i=0;i<20;i++)step();helpOn(true);for(let i=0;i<37+k*3;i++)step()}
      helpOff();const s1=D.sold;for(let i=0;i<9000;i++)step();
      return {level:helpLv(),tally,sold,after:D.sold-s1,bad,drops,hold,learned:HELP_JOB.filter(h=>canHelp(h.k)).map(h=>h.k)}})()`),level);
    console.log(JSON.stringify(r));check(r.level===level,'level '+level);check(!r.bad&&!r.drops,'dishes and guests at level '+level);check(r.sold>10&&r.after>2,'the diner keeps going at level '+level);
    for(const k in r.tally)check(r.tally[k]>0===r.learned.includes(k),`${k} at level ${level}`);check(level>=30||!r.hold,'no stacking at level '+level)};
  await Promise.all([1,5,20,50,80,100].map(run));
  check(!errors.length,errors.join(' / '));await b.close();server.close();console.log(failed?'FAILED':'OK');process.exitCode=failed?1:0
})();
