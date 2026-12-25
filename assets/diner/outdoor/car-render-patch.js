(function(root){
  const renderer="/* 車の表示だけ差し替え。車両状態、移動、当たり判定は既存コードを使用。 */\nconst DINER_CAR_ART_IMG = new Image();\nDINER_CAR_ART_IMG.src = __CAR_ART_SOURCE__;\nconst DINER_CAR_ART_RECTS = [\n  [[133,103,425,237],[709,60,217,294]],\n  [[114,454,465,227],[703,401,232,292]],\n  [[83,788,525,235],[699,745,249,301]],\n  [[115,1118,447,283],[701,1101,226,302]]\n];\nfunction drawCar(c,ox,oy){\n  if(!DINER_CAR_ART_IMG.complete || !DINER_CAR_ART_IMG.naturalWidth) return drawCarLegacy(c,ox,oy);\n  const side=c.st===1||c.st===5;\n  const color=String(c.col||''); let hash=0;\n  for(let i=0;i<color.length;i++) hash=(hash*31+color.charCodeAt(i))>>>0;\n  const kind=(hash+(Number(c.i)||0))%DINER_CAR_ART_RECTS.length;\n  const [sx,sy,sw,sh]=DINER_CAR_ART_RECTS[kind][side?0:1];\n  const scale=Math.min((side?36:26)/sw,(side?26:38)/sh);\n  const w=Math.max(1,Math.round(sw*scale)),h=Math.max(1,Math.round(sh*scale));\n  const x=Math.round(c.x-ox),y=Math.round(c.y-oy);\n  g.save();\n  g.fillStyle='rgba(0,0,0,.28)';\n  g.fillRect(x-(side?19:13),y+(side?8:16),side?38:26,side?4:5);\n  g.imageSmoothingEnabled=false;\n  g.drawImage(DINER_CAR_ART_IMG,sx,sy,sw,sh,x-Math.floor(w/2),y+(side?12:20)-h,w,h);\n  g.restore();\n}\n";
  function applyDinerCarArt(html,source='assets/diner/outdoor/cars.png'){
    const old='function drawCar(c,ox,oy){', mark='/* ---- かわら屋根';
    if(html.includes('const DINER_CAR_ART_IMG')) return html;
    const idx=html.indexOf(old); if(idx<0||html.indexOf(old,idx+old.length)!==-1) throw new Error('drawCar signature changed');
    const after=html.indexOf(mark,idx); if(after<0) throw new Error('car render end marker missing');
    return html.slice(0,idx)+html.slice(idx,after).replace(old,'function drawCarLegacy(c,ox,oy){')+'\n'+renderer.replace('__CAR_ART_SOURCE__',JSON.stringify(source))+'\n'+html.slice(after);
  }
  if(typeof module!=='undefined'&&module.exports) module.exports=applyDinerCarArt;
  else root.applyDinerCarArt=applyDinerCarArt;
})(typeof globalThis!=='undefined'?globalThis:this);
