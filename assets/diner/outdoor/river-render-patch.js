(function(root){
  // 仁淀川の景観を参考にした描画のみ。MAP・walk・wet・SD・移動・建物は変更しない。
  function applyDinerRiverArt(html){
    if(html.includes('/* NIYODO_RIVER_ART_V1 */'))return html;
    function once(a,b){
      const i=html.indexOf(a);
      if(i<0||html.indexOf(a,i+a.length)>=0)throw new Error('river artwork anchor missing or ambiguous: '+a.slice(0,70));
      html=html.slice(0,i)+b+html.slice(i+a.length);
    }
    once("const GZ=[['#3f8a2a','#5ea832','#80c43e','#a6dc58'],['#4a9a2c','#6cb834','#90d042','#b8e65e'],['#559e2e','#78bc38','#9cd248','#c2e868'],['#2f6e2a','#46872e','#62a23a','#86bc4a']].map(a=>a.map(hex));",
      "/* NIYODO_RIVER_ART_V1 */\n  const GZ=[['#477a38','#659641','#8aaf50','#b0c66a'],['#4f8238','#74a04a','#9ab860','#bccb78'],['#578544','#7b9f51','#9eb768','#c0ce84'],['#35633c','#548048','#70994e','#93b36e']].map(a=>a.map(hex));\n  const NIYODO_WATER=[['#c6e9dc','#93daca','#61c7bb','#3cafa9','#278d96','#206b80','#194b65','#16354b'],['#e0edcd','#a9dfca','#73cdbd','#45b5ad','#2b969e','#22788b','#1e526e','#183d56'],['#e2e8d2','#bddbc4','#8bcbbb','#5fb6b0','#409c9c','#327e87','#285e73','#24495c'],['#c5e8dc','#91d3ca','#61b9b8','#399da7','#25808f','#21657c','#1b4661','#13304a']];");
    once("const STN=['#5d5a55','#8e8b84','#b4b1a8','#d6d3c8'].map(hex),GRV=['#cdbf9f','#b8aa8a','#9d9686','#e2d8bc'].map(hex);",
      "const STN=['#73776e','#a4a79b','#c5c7bc','#e3e0ce'].map(hex),GRV=['#c6c1a8','#b7b39f','#99998e','#e0deca'].map(hex);");
    once("const stone=(x,y,sz)=>{const row=Math.floor(y/sz),ox=(row&1)*(sz>>1),cx=Math.floor((x+ox)/sz),lx=(x+ox)-cx*sz,ly=y-row*sz,h=ih(cx,row,77);\n    if(lx===0||ly===0||(h>0.8&&lx===sz-1))return STN[0];if(lx===1&&ly<=2||ly===1&&lx<=2)return STN[3];if(lx>=sz-2||ly>=sz-2)return STN[1];return h>0.5?STN[2]:lerpC(STN[2],STN[1],0.35)};",
      `const stone=(x,y,sz)=>{
      // 不規則に並ぶ丸い礫。格子状の石垣にはしない。
      const gy=Math.floor(y/sz),gx=Math.floor(x/sz);
      for(let yy=gy-1;yy<=gy+1;yy++)for(let xx=gx-1;xx<=gx+1;xx++){
        const h=ih(xx,yy,77),cx=xx*sz+Math.floor(ih(xx,yy,78)*sz),cy=yy*sz+Math.floor(ih(xx,yy,79)*sz);
        const rx=1+Math.floor(h*3),ry=1+Math.floor(ih(xx,yy,80)*2),dx=x-cx,dy=y-cy;
        if(dx*dx/(rx*rx)+dy*dy/(ry*ry)<=1.12){
          if(dy===ry||dx===rx)return STN[0];
          if(dy<0&&dx<=0)return STN[3];
          return h>.48?STN[2]:STN[1];
        }
      }
      return GRV[ih(x,y,83)>.94?2:0];
    };`);
    once("WP=ZONES[za].wp.map((h,i)=>lerpC(hex(h),hex(ZONES[zb].wp[i]),zt))",
      "WP=NIYODO_WATER[za].map((h,i)=>lerpC(hex(h),hex(NIYODO_WATER[zb][i]),zt))");
    once("if(f<0.2&&th<0.6)col=FOAM;else col=WP[Math.max(0,Math.min(7,Math.floor(dep*7+th)))];",
      "if(f<0.12&&th<0.22)col=FOAM;else if(f<0.90&&vn(x/5,y/5,96)>0.62)col=lerpC(WP[Math.min(3,Math.floor(dep*7+th))],stone(x,y,5),0.30);else col=WP[Math.max(0,Math.min(7,Math.floor(dep*7+th)))];");
    once("const q=vn(x/3,y/3,9);col=q>0.72?(n>0.5?STN[2]:STN[1]):q>0.66?STN[0]:GRV[Math.min(2,Math.floor(vn(x/6,y/6,2)*2+th*0.9))];if(n>0.97)col=GRV[3];",
      "const q=vn(x/10,y/10,9);col=q>0.43?stone(x,y,6):GRV[Math.min(2,Math.floor(vn(x/8,y/8,2)*2+th*0.6))];if(n>0.985)col=GRV[3];");
    once("const lx=x&15,ly=y&15,e=", "if(n>.965)col=GRV[2];\n        const lx=x&15,ly=y&15,e=");
    const start=html.indexOf("    if(t==='b'){const up=tile(c,r-1)");
    const end=html.indexOf("\n    if(t==='R'&&r===1)",start);
    if(start<0||end<0)throw new Error('wood bridge anchor missing');
    html=html.slice(0,start)+`    if(t==='b'){
      const up=tile(c,r-1)!=='b',dn=tile(c,r+1)!=='b',left=tile(c-1,r)!=='b',right=tile(c+1,r)!=='b';
      // 49–51: 木造の橋。79–81: 水面に近い欄干なしの沈下橋。
      if(r<65){
        R(x,y,16,16,'#ab8357');
        for(let k=0;k<16;k+=4){
          R(x+k,y,1,16,'#79563b');
          R(x+k+1,y,1,16,'#c7a374');
          if(ih(c,r,k+99)>.5)R(x+k+2,y+3,1,7,'#96704a');
        }
        if(up){R(x,y,16,3,'#664b35');R(x,y,16,1,'#bc9768');R(x+2,y,2,4,'#493b2c')}
        if(dn){R(x,y+13,16,3,'#664b35');R(x,y+13,16,1,'#bc9768');R(x+2,y+12,2,4,'#493b2c')}
      }else{
        R(x,y,16,16,'#c2c3b9');
        for(let k=0;k<5;k++){const xx=x+Math.floor(ih(c,r,k+100)*14),yy=y+Math.floor(ih(c,r,k+120)*15);R(xx,yy,2,1,k%2?'#adb2a9':'#d1d1c7')}
        if((c%3)===0)R(x,y,1,16,'#a0a59e');
        if(up){R(x,y,16,1,'#e4e3d5');R(x,y+1,16,1,'#a9b1a8')}
        if(dn){R(x,y+13,16,1,'#dbe0d4');R(x,y+14,16,2,'#7d8c86');if(c%3===1&&!left&&!right)R(x+6,y+14,4,2,'#626f6a')}
        if(left||right){R(x+(right?14:0),y,2,16,'#a7a79a')}
      }
    }`+html.slice(end);
    // 街の橋は車道・歩道・欄干の位置を維持し、欄干の素材感だけ変更する。
    once("R(x+1,y-5,w-2,2,'#d8d2c2');R(x,y+1,w,3,K);R(x+1,y+1,w-2,2,'#a9a292');",
      "R(x+1,y-5,w-2,2,'#c5ccc7');R(x,y+1,w,3,K);R(x+1,y+1,w-2,2,'#85958f');");
    return html;
  }
  if(typeof module!=='undefined'&&module.exports)module.exports=applyDinerRiverArt;
  else root.applyDinerRiverArt=applyDinerRiverArt;
})(typeof globalThis!=='undefined'?globalThis:this);
