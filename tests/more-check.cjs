// ごはんの おかわりと、定食を 2つ 食べる 舞ちゃんと、ごはん 大盛りの 確認： node tests/more-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{
  const html=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8'),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  // hire：バイトの 人数、mode：手伝い なし・自分で・自動で
  await Promise.all([[0,''],[2,''],[4,''],[0,'hand'],[0,'auto']].map(async([hire,mode])=>{
    const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    await p.goto('http://game.test/');await p.waitForFunction(()=>window.EV&&window.EV("booted"));
    const r=JSON.parse(await p.evaluate(([hire,mode])=>EV(`(()=>{window.requestAnimationFrame=()=>0;save.named=1;startGame();save.vol=0;save.intro=1;S.lying=false;S.mode='idle';save.clock=7;save.hire=${hire};staffSet();
      S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();if('${mode}'){save.hp=HELP_PT[${mode==='auto'?29:0}];helpOn(${mode==='auto'})}
      const w=REGULARS.find(w=>w.big),o={ask:0,got:0,gaveUp:0,two:0,one:0,om:0,orders:0,wrong:0,stuck:0,max:0,late:0},seen=new Set(),day=save.day;regularP=1;
      for(let n=0;n<200000&&save.day<day+3;n++){const M=new Map(D.cust.map(c=>[c,[c.rf,c.st,c.paidF,save.m]]));if(w.day!==save.day)for(const r of REGULARS)if(r!==w)r.day=save.day;/* まいにち 舞ちゃんが さいしょに 来る */const m0=save.m,sold=D.sold;update(1/20);while(save.stock.length<12)save.stock.push({f:n%15,s:20});
        if(n%400===0)drawWorld();
        for(const c of D.cust){const a=M.get(c)||[];if(a[0]===.5&&c.rf===1)o.ask++;if(a[0]===1&&c.rf===2){if(c.t>=c.et-GUEST_MOTION.eat.emptyPause-.2)o.gaveUp++;else o.got++;o.max=Math.max(o.max,Math.round(c.rt))}
          if(c.want&&a[1]!=='wait'&&c.st==='wait'){o.orders++;if(c.want.om){o.om++;if(dinerPrice(c.want)!==dinerPrice({...c.want,om:false}))o.wrong++}}if(!isFinite(c.x+c.y+c.t))o.wrong++;if(c.st!=='bench'&&c.t>200&&!seen.has(c)){seen.add(c);o.stuck++}
          if(c.paidF&&!a[2]){const pay=save.m-m0,n=D.sold-sold;if(regularOf(c)===w)c.ate?o.two++:o.one++;if(pay<billOf(c)||n<(c.ate?2:1))o.wrong++}}
        if(save.clock>15&&D.cust.some(c=>c.st!=='go'))o.late++}
      return JSON.stringify(o)})()`),[hire,mode]));
    console.log(hire,mode||'-',JSON.stringify(r));
    check(!er.length,er[0]);check(r.ask>=3&&r.got>=r.ask*.8,'refills are asked for and brought');check(r.two>=2,'she eats and pays for two');check(r.om>=3&&r.om<r.orders,'some ask for a large rice');check(!r.wrong,'bills are right, large rice is free');check(!r.stuck,'nobody is stuck');check(!r.late,'everybody is gone an hour after closing')}));
  await b.close();console.log(bad?'NG '+bad:'OK');process.exit(bad?1:0)
})();
