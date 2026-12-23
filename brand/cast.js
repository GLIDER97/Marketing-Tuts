// Cast sheet
window.SIZE=[1080,2060];
const bg=el(`<div class="sc" style="background:${BR.malai}"></div>`);
el(`<div class="abs" style="left:0;right:0;top:40px;text-align:center;font:400 96px Y;color:${BR.chai}">बाक़ी मंडली</div>`,bg);
const box=(x,y,w,c,n,l,k,m,v,pre,o={})=>{const b=el(`<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;height:600px;border-radius:44px;background:${c};overflow:hidden"></div>`,bg),s=o.s||.44;
 const h=Char(b,{...CAST[k],x:w/2-400,y:(o.t??44)-1120+1150*s,s,mood:m});h.set(0,{br:.001,...v});if(pre)pre(h,b);
 el(`<div class="abs" style="left:0;right:0;bottom:0;background:${BR.chai};color:#fff;text-align:center;line-height:1;padding:16px 0 12px;z-index:9"><div style="font-size:46px;color:${BR.haldi}">${n}</div><div style="font-size:${o.f||32}px;font-weight:600;margin-top:8px">${l}</div></div>`,b)};
const JAR=`<g><rect x="-54" y="-100" width="108" height="130" rx="22" fill="#fff" opacity=".55"/><path d="M-48 -66H48V6Q48 24 30 24H-30Q-48 24 -48 6Z" fill="#C8501E"/><g fill="#7DB72F">${[[-22,-40],[16,-48],[26,-10],[-14,-4],[4,-26]].map(([x,y],i)=>`<ellipse cx="${x}" cy="${y}" rx="14" ry="10" transform="rotate(${i*40} ${x} ${y})"/>`).join('')}</g><rect x="-58" y="-128" width="116" height="34" rx="10" fill="#DE3526"/><rect x="-40" y="-52" width="80" height="44" rx="6" fill="#FFF4DD"/><text y="-18" font-family="B" font-weight="800" font-size="34" fill="#2A120E" text-anchor="middle">अचार</text></g>`;
const CALC=`<g transform="translate(0,-40)"><rect x="-54" y="-80" width="108" height="160" rx="14" fill="#2b2f45"/><rect x="-42" y="-68" width="84" height="36" rx="6" fill="#BFE3A0"/>${[0,1,2].map(r=>[0,1,2].map(q=>`<rect x="${-42+q*30}" y="${-20+r*30}" width="24" height="22" rx="5" fill="${r==2&&q==2?'#DE3526':'#fff'}"/>`).join('')).join('')}</g>`;
const STICK=`<g><path d="M0 -40V420" stroke="#7a4a22" stroke-width="20" stroke-linecap="round"/><path d="M-60 -34Q-60 -84 -24 -84Q0 -84 0 -40" fill="none" stroke="#7a4a22" stroke-width="20" stroke-linecap="round"/></g>`;
box(40,180,490,'#A9E6EC','चिंटू','हर हफ़्ते नया धंधा','chintu','grin',{by:1,tilt:-7,uL:150,fL:30,uR:-150,fR:-30},h=>h.hand('L','fist').hand('R','fist'));
box(550,180,490,'#F3D2B0','शर्मा अंकल','"मेरा माल ख़ुद बोलता है!"','sharma','flat',{ba:-.9,by:.2,tilt:3,uR:-14,fR:150},h=>grip(h,'R',CALC,136,0,-6,`<g transform="scale(-1,1)">${FINGERS(CAST.sharma.skin,3,-66,60,-6)}</g>`));
box(40,800,490,'#F8BFD4','मीरा','घर का अचार, तेज़ दिमाग़','meera','smirk',{eR:1.1,tilt:-4,uL:14,fL:-150},h=>grip(h,'L',JAR,-136,0,-10,FINGERS(CAST.meera.skin,3,-66,70,-2)),{t:84});
box(550,800,490,'#D9CBEE','दादी','"बेटा, बेचते क्या हो?"','dadi','smile',{by:.7,ba:.3,tilt:5,uR:-20,fR:-146},h=>h.hand('R','point'));
box(40,1420,326,'#CFE8C4','ग्राहक 1','मोल-भाव','gUncle','flat',{eL:1.2,ba:-.3,tilt:-4},null,{s:.4,t:60,f:30});
box(377,1420,326,'#D8CDF5','ग्राहक 2','जल्दी में','gCollege','grin',{by:.6,tilt:5},null,{s:.4,t:60,f:30});
box(714,1420,326,'#BFDDF5','ग्राहक 3','"सोच के बताती हूँ"','gMadam','smirk',{by:.4,lx:.7,ly:-.5,tilt:-4},null,{s:.4,t:60,f:30});
