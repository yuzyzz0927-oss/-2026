// 川辺の 魚屋（買う・お店に 送る・ビクに 入れる）の 確認： node tests/uoya-check.cjs
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
// 記録が あると えらぶ 画面が 出る（kiroku-check で みる）。ここでは 記録1で すぐ 動かす
const PK='const start=()=>{if(running)return;',pick1=h=>{if(h.split(PK).length!==2)throw Error('record picker changed');return h.replace(PK,PK+'if(K.list()[0]){K.first=K.list()[0];run();return}')};
(async()=>{
  const html=pick1(fs.readFileSync(path.join(__dirname,'../index.html'),'utf8')),i=html.lastIndexOf('requestAnimationFrame(loop)'),page0=html.slice(0,i)+'window.EV=s=>eval(s);'+html.slice(i);
  const b=await chromium.launch();let bad=0;const check=(ok,t)=>{if(!ok){bad++;console.log('NG',t)}};
  const run=async(f,old)=>{const c=await b.newContext({viewport:{width:390,height:780}}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
    await p.route('http://game.test/**',r=>r.fulfill({contentType:'text/html; charset=utf-8',body:page0}));await p.route(u=>u.hostname!=='game.test',r=>r.abort());
    if(old)await p.addInitScript(o=>localStorage.setItem('nushi-save',o),JSON.stringify(old));
    await p.goto('http://game.test/');await p.waitForFunction(()=>window.EV&&window.EV('booted'));
    const r=await p.evaluate(f=>EV("window.requestAnimationFrame=()=>0;save.named=1;save.intro=1;startGame();save.vol=0;S.lying=false;S.mode='idle';save.clock=8;"+f),f);await c.close();check(!er.length,er[0]);return r};
  await Promise.all([
    // 60日ぶんの 品ぞろえ：レア・うなぎ・ぬしは ない。どの レシピでも 買い値は いつも 定食より 安い
    run(`let ok=true,lo=9,hi=0;save.rcp=[];for(let d=1;d<=60;d++){save.day=d;if(d===30)save.rcp=RCP.slice(1).map(r=>r.k);const L=uoList();if(L.length!==5||new Set(L.map(q=>q.f)).size!==5)ok=false;for(const q of L){if(rarOf(q.f,q.s).t>2||isEel(q.f)||FISH[q.f].nushi)ok=false;const k=dinerPrice(q)/uoYen(q);lo=Math.min(lo,k);hi=Math.max(hi,k)}}
      [ok,lo>1.5,uoList().every(q=>q.n===10&&uoYen(q)===Math.floor(dinerPrice(q)*.65/10)*10-100)].join()`).then(r=>check(r==='true,true,true','list: '+r)),
    // 朝に 料理を えらびなおしても、買った 魚の 値段は かわらない
    run(`save.rcp=RCP.slice(1).map(r=>r.k);save.m=1e7;const L=uoList();UO.cart={0:3,1:3};const y=uoSum();uoBuy('biku');save.stock=save.biku.splice(0);let ok=true;for(let i=0;i<50;i++){freshMenu();if(save.stock.reduce((a,o)=>a+dinerPrice(o),0)<=y)ok=false}ok+''`).then(r=>check(r==='true','keep: '+r)),
    // お金が たりない・ビクが いっぱい・配達中・夜は 買えない。買いすぎも できない
    run(`const L=uoList(),t=f=>{UO.cart={0:1};return f()};save.biku=[];save.stock=[];save.m=uoYen(L[0])-1;const a=t(()=>uoBuy('shop'));save.m=1e6;save.biku=Array(6).fill({f:4,s:10});const b=t(()=>uoBuy('biku'));save.biku=[];save.clock=19;const c=t(()=>uoBuy('shop'));save.clock=8;UO.st='back';const d=t(()=>uoBuy('shop'));UO.st='shop';
      const m=save.m,e=t(()=>uoBuy('biku'));[a,b,c,d,e,save.biku.length,m-save.m===uoYen(L[0]),L[0].n].join()`).then(r=>check(r==='false,false,false,false,true,1,true,9','limits: '+r)),
    // 送る：すぐ 歩きだし、着くまで 生簀に 入らない。通れない ところを 通らず、ちゃんと 店に 帰ってくる。わが家の レベルが かわっても 道が ある
    ...[1,10,20].map(h=>run(`save.home=${h};save.debt=0;save.fin=1;bake();save.stock=[];save.biku=[];save.m=1e6;uoList();UO.cart={0:2,3:1};const ok=uoBuy('shop'),st=[UO.st];let all=0,grass=0,wall=0,early=0,t=0,arr=0;
      for(;t<120&&UO.st!=='shop';t+=1/30){uoTick(1/30);if(UO.st!==st.at(-1))st.push(UO.st);if(['out','in'].includes(UO.st)&&save.stock.length)early++;if(!arr&&save.stock.length)arr=t;if(['out','back'].includes(UO.st)&&UO.walk){if(blocked(UO.ox,UO.oy))wall++;all++;if(!'pqQaAP'.includes(tile(Math.floor(UO.ox/T),Math.floor((UO.oy+2)/T))))grass++}}
      [ok,st.join('>'),early,save.stock.length,save.uo.go.length,wall<15,arr>3&&arr<25,t<60,grass/all<.05].join()+' arr'+arr.toFixed(1)+' grass'+grass+'/'+all+(wall?' wall'+wall:'')`).then(r=>check(/^true,out>in>put>leave>back>shop,0,3,0,true,true,true,true/.test(r),`walk ${h}: `+r))),
    // 食堂の 中で 見ていても 動く。画面を かく ところも
    run(`save.stock=[];save.m=1e6;uoList();UO.cart={0:2};uoBuy('shop');enterRoom();for(let i=0;i<30*60&&UO.st!=='shop';i++){update(1/30);if(i%5===0)drawWorld();if(UO.st==='back'&&ROOM){exitRoom()}}[UO.st,save.stock.length+D.cust.length>=2].join()`).then(r=>check(r==='shop,true','room: '+r)),
    // 届ける とちゅうで とじても 魚は なくならない
    run(`[save.stock.length,save.uo.go.length].join()`,{c:{},day:2,stock:[],uo:{d:2,L:[],go:[{f:4,s:10,r:'yaki',b:1},{f:5,s:20,r:'yaki',b:1}]}}).then(r=>check(r==='2,0','resume: '+r)),
    // ボタンを おして 買う
    run(`save.m=1e6;save.phoneHi=1;S.x=UOS.x+34;S.y=UOS.y+66;uoTick(.03);const b=$('uoBtn'),seen=!b.hidden;b.click();$('mc').querySelector('[data-uo="0,1"]').click();$('mc').querySelector('[data-uo="0,1"]').click();$('mc').querySelector('[data-uo="0,-1"]').click();const w=$('mc').querySelector('.uorow').getBoundingClientRect().height;const n=uoCount();$('mc').querySelector('[data-uogo=shop]').click();[seen,n,w<86,UO.st,$('modal').classList.contains('show')].join()`).then(r=>check(r==='true,1,true,out,false','buttons: '+r)),
    // 「全部」：お金と いけすの あきの 中で。前の 版の きょうの ぶんは 7ひき ふえる
    run(`save.phoneHi=1;S.x=UOS.x+34;S.y=UOS.y+66;uoTick(.03);save.stock=[];const L=uoList(),q=()=>$('mc').querySelector('[data-uo="0,99"]').click(),o=[];save.m=1e6;$('uoBtn').click();q();o.push(uoCount());UO.cart={};save.m=uoYen(L[0])*4+5;q();uoDraw();$('mc').querySelector('[data-uo="0,99"]').click();o.push(uoCount());UO.cart={};save.m=1e6;save.stock=Array(PTANK-3).fill({f:4,s:9});uoDraw();q();o.push(uoCount());o.join()`).then(r=>check(r==='10,4,3','all: '+r)),
    run(`uoList().map(q=>q.n).join()`,{c:{},day:2,uo:{d:2,L:[{f:4,s:10,r:'yaki',n:3},{f:5,s:20,r:'yaki',n:0}],go:[]}}).then(r=>check(r==='10,7','old list: '+r)),
    // 魚屋さんは お客さんとして 来ない
    run(`let n=0;for(let i=0;i<500;i++)if(drawGuestKey(CUSTC)===UO.col)n++;n+''`).then(r=>check(r==='0','guest: '+r))
  ]);
  await b.close();console.log(bad?bad+' NG':'uoya OK');process.exit(bad?1:0)})();
