// Run: node tests/diner-motion-check.cjs
// Real game logic, with a minimal environment adapter; no browser rendering.
const fs=require('node:fs'), vm=require('node:vm'), path=require('node:path');
const s=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const cut=(a,b)=>{const x=s.indexOf(a),y=s.indexOf(b,x);if(x<0||y<0)throw Error('Missing '+a);return s.slice(x,y)};
const pre=`
const T=16,COLS=30,ROOM=false,TW={din:{x:16,y:1600,w:128,h:48}},S={t:0,help:false,started:true,mode:'idle',x:0,y:0};
const save={c:{},clock:12,shop:1,hire:0,fire:0,prep:0};
const FISH=[{n:'ヤマメ',min:10,max:30},{n:'ウナギ',min:10,max:60},{n:'ギギ',min:10,max:30}];
const price=()=>100,pickLook=()=>0,persist=()=>{},sfxOn=()=>false,toast=()=>{},todOf=()=>1,SFX={};
`;
const post=`
let cases=0;
for(const [level,hire] of [[1,0],[8,2],[20,4]]){
  D.staff.splice(1);D.cust=[];D.clean=10;D.dirty=D.washed=D.returning=0;D.spawnT=0;
  Object.assign(D.mom,newStaff(0));CARS.forEach(c=>{c.st=0;c.cu=null});
  save.shop=level;save.hire=hire;save.clock=12;save.stock=Array.from({length:40},(_,i)=>({f:i%3,s:25}));
  layout();RS.seats.forEach(s=>{s.dirty=null;s.cl=false;s.glass=false;s.chair=0});staffSet();
  let sold=D.sold,min=10,max=0,viol=0,phases={},crossings=0,badCrossings=0;
  for(let i=0;i<48000;i++){
    S.t+=.05;const before=D.staff.map(m=>[m.x,m.y]);carTick(.05);dinerTick(.05);
    const occ=D.cust.filter(c=>c.tr||c.st==='eat'||(c.serving&&D.staff.some(m=>m.job?.c===c&&m.carry==='tray'))).length;
    const n=D.clean+D.dirty+D.washed+D.returning+occ+RS.seats.filter(s=>s.dirty&&s.dirty!=='wipe').length+D.staff.filter(m=>m.carry==='dish').length;
    min=Math.min(min,n);max=Math.max(max,n);if(n!==10)viol++;
    D.staff.forEach((m,j)=>{if(m.job)phases[m.job.k]=1;const [x,y]=before[j],cy=RS.counterY;
      if((y<cy&&m.y>=cy)||(y>cy&&m.y<=cy)){crossings++;const hit=x+(m.x-x)*(cy-y)/(m.y-y);if(hit<CTR1||hit>CTR2)badCrossings++}
    });
    if(save.stock.length===0&&D.cust.length===0&&D.staff.every(m=>!m.job))break;
  }
  const r={level,seats:shopNow().seats,hire,sold:D.sold-sold,min,max,viol,crossings,badCrossings,phases};
  if(r.sold!==40)console.log('debug',D.staff.map(m=>({i:m.i,x:m.x,y:m.y,k:m.job?.k,j:m.job?.i,c:m.job?.c?.st,t:m.t,slot:m.slot,goal:m.goal,path:m.path,carry:m.carry})),D.cust.map(c=>({st:c.st,seat:c.seat,serving:c.serving,want:c.want,fire:c.fire,tr:c.tr,x:c.x,y:c.y})),{clean:D.clean,dirty:D.dirty,washed:D.washed});console.log(r);if(viol||r.sold!==40||badCrossings)process.exitCode=1;cases++;
}
for(const f of [0,1,2]){
 const c={st:'eat',et:22,t:0,dish:dishOf(f),water:true,eatingPhase:.4};c.mealPlan=makeMealPlan(c);
 let last={rice:1,fish:1,miso:1,water:1},held=new Set();
 for(let i=0;i<=440;i++){c.t=i*.05;const v=mealFrame(c);for(const k of ['rice','fish','miso','water']){if(v[k]>last[k]+1e-6||v[k]<0||v[k]>1)throw Error('meal progress '+k);last[k]=v[k]}if(v.active?.held)held.add(v.active.kind)}
 if(!held.has('bite')||!held.has('miso')||!held.has('water')||(f!==1&&!held.has('rice'))||last.fish!==0||last.miso!==0)throw Error('meal sequence '+f);cases++;
}
console.log('Cases:',cases);
`;
let seed=284;const math=Object.create(Math);math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
vm.runInNewContext(pre+cut('const DIN=','/* ---- 経営の タブ')+cut('const LOOKS=','/* ---- outside:')+cut('const SPOTY=','const toneC=')+cut('function makeMealPlan','const mealLean=')+post,{console,process,Math:math});
