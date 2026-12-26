"""From the repository root, run python tests/fast_play.py [rounds].
Requires pip install playwright and playwright install chromium, or set
CHROMIUM to an installed executable. Only a private browser copy is modified.
Simulation skips rendering, story, walking to the tank and card dialogs.
Set FIRST_SEED to replay a specific round. Each round uses a seeded random stream starting after the game has loaded.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import os, json, sys
from playwright.sync_api import sync_playwright

# Instrument only the copy delivered to a fresh offline browser context.
hook = """
window.edges=()=>{
 let seed=314;Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0))/4294967296;
 save.vol=0;startGame();wakeForPad();
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 const tick=()=>update(1/30);
 const until=(fn,limit=4500)=>{while(!fn()&&limit-->0)tick();check(fn(),'timeout '+S.mode)};
 const before=staNow();
 for(let i=0;i<5;i++)cast(-1,0,.5);
 const loss=before-staNow();
 check(S.mode==='idle','invalid cast');
 let messages=[];
 for(const tactic of ['ignore','hold','loose']){
  cast(1,0,.47);
  until(()=>S.mode==='wait'&&S.tg&&S.wt>=S.biteAt+.24);
  if(tactic!=='ignore'){check(strike(),'strike');S.hold=tactic==='hold'}
  until(()=>S.mode==='msg'||S.mode==='land');
  check(S.mode==='msg'&&!save.biku.length,'unexpected landing');
  messages.push(S.msg);
  until(()=>S.mode==='idle',150);
 }
 testBiku();enterRoom();S.x=TANK.x+TANK.w+2;S.y=TANK.y+5;
 const original=save.biku.slice();
 save.stock=Array.from({length:PTANK-2},()=>({...original[0]}));
 roomTick();roomTick();
 check(save.stock.length===PTANK&&save.biku.length===original.length-2,'partial handoff');
 S.handed=false;roomTick();
 check(save.stock.length===PTANK&&save.biku.length===original.length-2,'full tank');
 return {loss,messages,stock:save.stock.length,bag:save.biku.length};
};
window.trial=(seed)=>{
 Math.random=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
 save.vol=0;startGame();wakeForPad();save.vol=0;
 const check=(ok,msg)=>{if(!ok)throw Error(msg)};
 const tick=()=>{update(1/30);tutTick();check(Number.isFinite(save.m+S.x+S.y+save.clock)&&save.biku.length<=bikuCap()&&save.stock.length<=PTANK,'state')};
 let waits=[],hits=0,catches=0,full=0,attempts=0,fail=[],seconds=0;
 const count=()=>Object.values(save.c).reduce((n,c)=>n+c.n,0);
 const start=count();
 for(let a=0;a<24;a++){
  attempts++;cast(1,0,.47);
  check(S.mode==='fly','cast '+S.mode);
  let hooked=false,landed=false;
  for(let i=0;i<30*600;i++){
   tick();seconds+=1/30;
   if(S.mode==='wait'&&S.tg&&S.wt>=S.biteAt+.24){
    waits.push(S.wt);hooked=strike();if(hooked)hits++;
   }
   if(S.mode==='fight')S.hold=S.ten<rodS().lim*(S.run?.27:.70);
   if(S.mode==='land'){landed=true;landSkip()}
   if(S.mode==='msg'){fail.push(S.msg);break}
   if(S.mode==='idle')break;
  }
  S.hold=false;
  if(S.mode==='msg')for(let i=0;i<150&&S.mode==='msg';i++)tick();
  check(S.mode==='idle','600s test limit, cast '+attempts+', mode '+S.mode+', wait '+S.wt);
  if(landed){catches++;if(catches>bikuCap())full++}
  check(count()===start+catches&&save.biku.length===Math.min(catches,bikuCap()),'catch accounting');
  $('modal').classList.remove('show');M.id='';
  if(full)break;
 }
 const fish=save.biku.length, money=save.m, sold=D.sold;
 enterRoom();tutTick();S.x=TANK.x+TANK.w+2;S.y=TANK.y+5;roomTick();tutTick();
 check(!save.biku.length&&save.stock.length===fish,'handoff');
 let seen=new Set(),time=0;
 for(;time<30*1200;time++){
  tick();for(let c of D.cust)seen.add(c.st);
  if(!save.stock.length&&!D.cust.length)break;
 }
 return {attempts,hits,catches,full,fish,waits,fail,seconds,known:known(),sales:D.sold-sold,yen:save.m-money,remaining:save.stock.length,guests:D.cust.map(c=>c.st),time:time/30,seen:[...seen],day:save.day,clock:save.clock};
};
"""
marker='ui();setMode(\'idle\');last=performance.now();requestAnimationFrame(loop);'
html=Path('index.html').read_text()
assert html.count(marker)==1
body=html.replace(marker,marker.split('requestAnimationFrame')[0]+hook).encode()
with TemporaryDirectory() as directory, sync_playwright() as pw:
    # Avoid sending the full embedded artwork over Playwright for each round.
    copy=Path(directory)/'trial.html'
    copy.write_bytes(body)
    exe=os.getenv('CHROMIUM')
    browser=pw.chromium.launch(**({'executable_path':exe} if exe else {}))
    errors=[]
    first=int(os.getenv('FIRST_SEED','1'))
    rounds=int(sys.argv[1]) if len(sys.argv)>1 else 10
    for seed in [0,*range(first,first+rounds)]:
        page=browser.new_page(viewport={'width':375,'height':812},has_touch=True,is_mobile=True)
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.route('**/*',lambda r:r.continue_() if r.request.url==copy.as_uri() else r.abort())
        page.goto(copy.as_uri())
        page.wait_for_function('typeof window.trial==="function"',timeout=10000)
        if seed == 0:
            result=page.evaluate('edges()')
        else:
            result=page.evaluate('seed=>trial(seed)',seed)
        print(json.dumps(dict(seed=seed,**result),ensure_ascii=False),flush=True)
        page.close()
        if seed and (result['sales']!=result['fish'] or result['guests'] or
                     result['remaining'] or not result['full'] or result['yen']<=0):
            raise RuntimeError(f'Incomplete service or bag test in round {seed}')
        if errors: raise RuntimeError(errors)
    browser.close()
