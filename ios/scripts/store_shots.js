// お店ページ用のスクリーンショットを、いまの index.html から作りなおす（1206×2622・App Store Connect で必須の中型 iPhone）。
//   つかいかた: node ios/scripts/store_shots.js 出力フォルダ
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), os = require('os'), path = require('path');

const W = 402, H = 874;
const out = path.resolve(process.argv[2] || 'store_shots');
const web = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'tsuri-')), 'Web');
execFileSync(path.join(__dirname, 'copy_game.sh'), [web]);
const boot = "ui();setMode('idle');last=performance.now();requestAnimationFrame(loop);";
const html = fs.readFileSync(path.join(web, 'index.html'), 'utf8');
if (html.split(boot).length !== 2) throw new Error('index.html の起動の行が見つからない');
fs.writeFileSync(path.join(web, 'index.html'), html.replace(boot, 'window.RUN=s=>eval(s);' + boot));
fs.mkdirSync(out, { recursive: true });

const fish = n => `FISH.findIndex(f=>f.n==='${n}')`;
const at = (c, r) => `S.x=${c}*T;S.y=${r}*T;S.cx=S.x;S.cy=S.y;S.lying=false;`;
const fill = "FISH.forEach(f=>{const L=rkRange(f);save.c[f.n]={d:'2026/12/23',max:Math.round((f.min+f.max)/2),n:3,bt:Math.max(...L),rk:L.slice()}});save.vol=0;";
const go = 'save.named=1;save.intro=1;save.vol=0;Object.assign(TUT,{w:1,c:1,f:1,g:1,h:1,s:1});startGame();S.lying=false;';
const shop = `save.m=183400;save.day=12;save.clock=8;save.hire=1;save.rcp=RCP.slice(1,5).map(r=>r.k);save.stock=Array.from({length:18},(_,i)=>({f:i%9,s:22+i}));S.x=DIN.door.x;S.y=DIN.door.y+12;enterRoom();S.x+=30;S.y-=70;for(let i=0;i<2600;i++)update(1/30);S.toasts=[];`;
const SHOTS = [
  ['1', 'ボクが釣ったら\nママが売る。', [go + shop, 7000]],
  ['2', 'ひいて、まいて、\nつりあげろ！', [`${go}${at(9, 60)}save.clock=12;cast(1,0,.5)`, 1500],
    [`S.fish=${fish('ニジマス')};S.size=48;S.gold=false;S.uq=false;S.stam=70;S.ten=45;S.maxD=60;S.dist=32;S.run=false;S.runT=9;setMode('fight');hitFx();S.hold=true`, 900]],
  ['3', 'つった さかなは\nカードに なる', [`${go}${at(9, 60)}save.clock=12;S.fish=${fish('ニジマス')};S.size=52;S.gold=false;S.uq=false;S.rar=rarOf(S.fish,S.size,false,false);caught()`, 3500]],
  ['4', 'ボロ屋から はじまる\nママとの くらし', [`${go}save.home=6;save.clock=18.2;MH.st='home';enterHouse();MH.st='home';{const t=houseItems().find(i=>i.k==='table');S.x=t.x-12;S.y=t.y+8}`, 6500]],
  ['5', 'ずかんを\nぜんぶ うめよう', [`${go}${fill}openZk(0)`, 3500]],
];

const frame = (img, text) => `<style>@import url(file://${web}/fonts/fonts.css);
body{margin:0;width:${W}px;height:${H}px;background:linear-gradient(#2f9e8c,#12453f);overflow:hidden;text-align:center}
h1{margin:0;height:160px;display:flex;align-items:center;justify-content:center;white-space:pre-line;color:#fff6dc;font:31px/1.45 DotGothic16;text-shadow:0 3px 0 #0b2e2b}
img{width:322px;border-radius:34px;border:6px solid #0b2e2b;box-shadow:0 14px 40px #0008}</style><h1>${text}</h1><img src="${img}">`;

(async () => {
  const browser = await chromium.launch();
  await Promise.all(SHOTS.map(async ([name, text, ...steps]) => {
    const ctx = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 3, hasTouch: true, isMobile: true });
    const page = await ctx.newPage();
    page.on('pageerror', e => console.log(name, e.message));
    await page.goto('file://' + web + '/index.html');
    await page.waitForTimeout(1500);
    for (const [code, wait] of steps) { await page.evaluate(c => { RUN(c); }, code); await page.waitForTimeout(wait); }
    const raw = path.join(web, name + '.png');
    await page.screenshot({ path: raw });
    const card = path.join(web, name + '.html');
    fs.writeFileSync(card, '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">' + frame(name + '.png', text));
    await page.goto('file://' + card);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    await page.screenshot({ path: path.join(out, name + '.png') }); // 不透明な PNG
    await ctx.close();
  }));
  await browser.close();
})();
