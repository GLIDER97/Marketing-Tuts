// Hero sheet: विपुल भैया in six expressions
window.SIZE=[1080,2060];
const bg=el(`<div class="sc" style="background:${BR.malai}"></div>`);
el(`<div class="abs" style="left:0;right:0;top:40px;text-align:center;font:400 96px Y;color:${BR.chai}">विपुल भैया</div>`,bg);
const M=[
['शांत: "बोलो, क्या हुआ?"','smile',{tilt:-3,uL:14,fL:-150},'#F9D27A','open',{uR:-14,fR:8}],
['सूखा तंज़: "अच्छा जी?"','flat',{eR:1.5,eL:-.6,lid:.38,tilt:5,lx:.4,uL:14,fL:-150},'#BFE3D3','open',{uR:-14,fR:8}],
['ज़ोर की हँसी','grin',{by:.7,tilt:-8,lid:.12,sm:.55,uL:30,fL:-150},'#FFB48A','open',{uR:-20,fR:104}],
['सोच में: "हिसाब लगाते हैं"','flat',{eL:.9,ba:.25,lx:.8,ly:-.9,tilt:6,lid:.1,uL:14,fL:-150},'#C9D3F2','point',{uR:-12,fR:162}],
['झटका: "कितना?!"','gasp',{by:1.5,ba:.35,lid:0,tilt:-4,uL:34,fL:-150},'#F7A79E','open',{uR:-20,fR:-136}],
['पकड़ा गया: "ग़लती मेरी थी"','worry',{by:.7,ba:1.2,lx:-.9,ly:.15,tilt:9,lid:.16,uL:14,fL:-150},'#E7C3E6','open',{uR:-138,fR:-66}]];
M.forEach(([n,m,v,c,hand,arm],i)=>{const x=40+(i%2)*510,y=180+Math.floor(i/2)*620,b=el(`<div class="abs" style="left:${x}px;top:${y}px;width:490px;height:600px;border-radius:44px;background:${c};overflow:hidden"></div>`,bg);
 const h=withChai(Char(b,{...CAST.vipul,x:-155,y:-500,s:.5,mood:m}),v.uL,v.fL);h.hand('R',hand);h.set(0,{br:.001,...v,...arm});
 const H=handAt({x:-155,y:-500,s:.5,uL:v.uL,fL:v.fL},-1);steam(b,H[0],H[1]-52,8,.6);
 el(`<div class="abs" style="left:0;right:0;bottom:0;background:${BR.chai};color:#fff;text-align:center;font-size:40px;line-height:1;padding:20px 0 12px;z-index:9">${n}</div>`,b)});
