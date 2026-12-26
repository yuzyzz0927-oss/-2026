// カードの 枚数・図鑑の ごほうび・カード屋さんを なくした あとの 前の セーブ の 確認： node tests/card-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
(async()=>{
  const html=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  const run=async(f,old)=>{const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    if(old)await p.addInitScript(o=>localStorage.setItem('nushi-save',o),JSON.stringify(old));
    await p.goto('http://game.test/');await p.waitForFunction(()=>window.EV&&window.EV('booted'));
    const r=await p.evaluate(f=>EV("window.requestAnimationFrame=()=>0;save.named=1;save.intro=1;startGame();save.vol=0;S.lying=false;S.mode='idle';save.clock=10;"+f),f);await c.close();check(!er.length,er[0]);return r};
  const eq=(n,w)=>r=>check(String(r)===w,n+': '+r);
  // 図鑑に カードが ある 前の セーブ（枚数 h が ない）
  const old={c:{'ウグイ':{n:9,max:30,bt:1,rk:[1,3],d:'2026/12/24'},'アユ':{n:2,max:20,bt:3,rk:[3],d:'2026/12/24'}},cd:{'ウグイ|0|N':{t:1,n:8,max:25,d:'2026/12/24',l:'2026/12/24'},'ウグイ|0|R':{t:3,n:1,max:30,d:'2026/12/24',l:'2026/12/24'},'アユ|0|R':{t:3,n:2,max:20,d:'2026/12/24',l:'2026/12/24'}},m:4321,day:5,debt:2e6,stock:[{f:5,s:20}],biku:[{f:4,s:10}],home:3,op:1,p:[246,1620]};
  const {cd,...older}=old;
  // カード屋さんで 遊んだ セーブ：売って のこった 枚数 h と、もらった ごほうび zb
  const shop={...old,cd:{...cd,'ウグイ|0|N':{...cd['ウグイ|0|N'],h:3}},zb:{fish:4}};
  await Promise.all([
    // 前の セーブ：お金・日・借金・魚・カードは そのまま。店が あった 場所で とじて いても 歩ける
    ...[[old,'1,1,1'],[older,'1,1,1'],[shop,'3,1,1']].map(([o,h],k)=>run(`const a=[save.m,save.day,save.debt,save.home,save.stock.length,save.biku.length,!!blocked(S.x,S.y)],x=S.x;S.keys={l:true};for(let i=0;i<30;i++)update(1/30);[...a,x-S.x>8,...Object.values(zkCards()).map(cdHave)].join()`,o).then(eq('前の セーブ'+k,'4321,5,2000000,3,1,1,false,true,'+h))),
    // 店が あった ところは どこに 立って いても はまらない
    run(`let n=0;for(let x=205;x<=279;x+=4)for(let y=1592;y<=1656;y+=4)if(blocked(x,y))n++;[n,typeof drawCdShop,!!$('cdBtn')].join()`,old).then(eq('空き地','0,undefined,false')),
    // 本当に 釣ったときも 1まい ふえる
    run(`S.fish=FISH.findIndex(f=>f.n==='ウグイ');S.size=16;S.cp={x:300,y:1500};S.rar=rarOf(S.fish,16,false,false);S.uq=S.uq2=false;caught();[cdHave(zkCards()['ウグイ|0|N']),S.cnote.box].join()`,old).then(eq('釣る','2,ビクに いれた（2/6）　カード ×2')),
    // ごほうび：そろったら その場で、1回だけ
    run(`const m=save.m,go=()=>{const a=save.m;for(let i=0;i<70;i++)update(1/30);return save.m-a};const a=go();for(const f of FISH)save.c[f.n]=save.c[f.n]||{n:1,max:1};const b=go(),c=go();for(const s of zkSlots())zkCards()[s.key]=zkCards()[s.key]||{t:1,n:1,max:1};const d=go(),e=go();[a,b,c,d,e].join()`,old).then(eq('ごほうび','0,3000000,0,30000000,0')),
    // カード屋さんで もう もらった 人は 2回 もらえない
    run(`for(const f of FISH)save.c[f.n]=save.c[f.n]||{n:1,max:1};[zkPrize(),save.zb.fish].join()`,shop).then(eq('もらった あと','0,4')),
    // 図鑑に ×枚数。絵も かける
    run(`zkAddCard(5,0,1,20);zkAddCard(5,0,1,20);S.x=246;S.y=1640;drawWorld();const s=zkSlots().find(s=>s.key==='ウグイ|0|N'),t=zkSlots().find(s=>s.key==='アユ|0|R');[/×3</.test(zkPocket(s.i)),/class="cdx"/.test(zkPocket(t.i))].join()`,old).then(eq('図鑑','true,false')),
  ]);
  await b.close();console.log(bad?bad+' NG':'card OK');process.exit(bad?1:0)})().catch(e=>{console.log('NG',e.stack.slice(0,900));process.exit(1)});
