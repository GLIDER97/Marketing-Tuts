// The channel's own POV, "ग्राहक का चश्मा": the same moment as चिंटू sees it, and as the customer sees it
window.SIZE=[1080,2060];
const bg=el(`<div class="sc" style="background:${BR.malai}"></div>`);
el(`<div class="abs" style="left:0;right:0;top:36px;text-align:center;font:400 92px Y;color:${BR.chai}">ग्राहक का चश्मा</div>`,bg);
[['चिंटू को दिखता है',40,BR.mirch],['ग्राहक को दिखता है',550,BR.dhaniya]].forEach(([t,x,c])=>el(`<div class="abs" style="left:${x}px;top:172px;width:490px;text-align:center;font-size:44px;line-height:1;padding:16px 0 10px;border-radius:30px;background:${c};color:#fff">${t}</div>`,bg));
const cell=(col,row,c,line)=>{const b=el(`<div class="abs" style="left:${40+col*510}px;top:${262+row*592}px;width:490px;height:572px;border-radius:44px;background:${c};overflow:hidden"></div>`,bg);
 el(`<div class="abs" style="left:0;right:0;bottom:0;background:${BR.chai};color:#fff;text-align:center;font-size:40px;line-height:1;padding:20px 0 12px;z-index:60">${line}</div>`,b);if(col)specs(b,490,500);return b};
const who=(b,k,x,top,s,mood,v,o={})=>{const h=Char(b,{...CAST[k],x:x-400,y:top-1120+1150*s,s,mood,...o});h.set(0,{br:.001,...v});return h};
const sign=(b,t,o={})=>el(`<div class="abs" style="left:${o.x??45}px;top:${o.y??40}px;width:${o.w??400}px;text-align:center;background:${o.bg||BR.haldi};color:${o.c||BR.chai};border:6px solid ${BR.chai};border-radius:18px;font:${o.f||'800 50px B'};line-height:1.05;padding:16px 6px 8px;z-index:5;transform:rotate(${o.r||0}deg)">${t}</div>`,b);
const say1=(b,t,x,y,r=0)=>el(`<div class="abs" style="left:${x}px;top:${y}px;background:#fff;color:${BR.chai};font-size:30px;line-height:1;padding:12px 18px 6px;border-radius:20px;z-index:20;transform:rotate(${r}deg)">${t}</div>`,b);
const ghost=c=>{c.n.style.filter='grayscale(.6) brightness(1.5) drop-shadow(0 0 14px #bfe8ff)';c.set(0,{op:.8});return c};
// reel 2
{let b=cell(0,0,'#FFE1A0','"वाह, क्या लाइन है!"');rays(b,'#fff',.6,-600);sign(b,'360°<br>SOLUTIONS');who(b,'chintu',245,196,.4,'grin',{by:1,tilt:-5,uL:150,fL:30,uR:-150,fR:-30}).hand('L','fist').hand('R','fist');
 b=cell(1,0,'#E8E2D6','"ये क्या लिखा है?"');sign(b,'ढिं%ग ३#6@<br>ढैं?ग ढुं*श',{bg:'#d9d2c2',c:'#7d7468',x:85,w:320,y:58,f:'700 42px K',r:-3});who(b,'chintu',245,210,.4,'grin',{by:1,tilt:-5});say1(b,'ब्ला ब्ला ब्ला',276,214,5)}
// reel 3
{let b=cell(0,1,'#FFB9A8','"रिकॉर्ड सेल!"');rays(b,'#fff',.4,-600);sign(b,'110% छूट!',{bg:BR.mirch,c:'#fff',f:'800 74px B'});who(b,'chintu',245,176,.42,'grin',{by:1.1,tilt:6,uL:150,fL:30}).hand('L','fist');
 b=cell(1,1,'#CFE8C4','"अरे, बाज़ू लंबी है!"');const c=CAST.gKurta.c,SL=`<path d="M-54 -40Q0 -84 54 -40L70 196Q34 226 2 198T-68 204Z" fill="${c}" stroke="${dk(c,.3)}" stroke-width="6"/>`;
 const h=who(b,'gKurta',245,74,.38,'worry',{by:.8,ba:1,lx:-.7,ly:.7,tilt:4,uL:16,fL:152,uR:-16,fR:-152});grip(h,'L',SL,168,-24,-110);grip(h,'R',SL,-168,24,-110)}
// reel 4
{let b=cell(0,2,'#1B2350','"ग्राहक भूत है!"');stars(b,30,420);ghost(who(b,'gRahul',245,96,.42,'smile',{by:.6,tilt:-6,uL:60,fL:60,uR:-60,fR:-60}));say1(b,'सोच के बताता हूँ...',24,30,-3);
 b=cell(1,2,'#232B5E','"भूत तो चिंटू है!"');stars(b,30,420);ghost(who(b,'chintu',255,110,.42,'grin',{by:1.4,lid:0,tilt:5,uL:60,fL:60,uR:-60,fR:-60}));[['Hi!',60,130,-6],['Sir?',364,120,6],['Hello!',44,330,5],['ज़िंदा हो?',300,396,-4]].forEach(a=>say1(b,...a))}
