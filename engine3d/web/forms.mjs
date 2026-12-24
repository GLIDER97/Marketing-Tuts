// Every sculpted shape: heads (one per mouth position, swapped while talking, like stop-motion), hair, bodies, hands.
// Units: a head is about 2 high. Front is +z. bake.mjs turns these into work/geo/<name>.bin
import{ell,ball,cap,box,ring,sm,sx,join,cut,both,curve,turn,hex,blend,ss,clamp,mix}from'./sdf.mjs';
export const F={};
const add=(name,f,bounds,h,colour)=>F[name]={f,bounds,h,colour};
// ---- heads ----
// mouth: w half width, up/dn opening, sm corners up(+) or down(-), y height
export const MOUTHS={
 vipul:{m0:{w:.2,up:-.045,dn:.05,sm:.045},m1:{w:.17,up:.02,dn:.06,sm:.03},m2:{w:.2,up:.03,dn:.12,sm:.045},m3:{w:.22,up:.04,dn:.19,sm:.05},o:{w:.11,up:.09,dn:.12,sm:0},flat:{w:.15,up:.004,dn:.006,sm:-.006}},
 chintu:{m0:{w:.19,up:.05,dn:-.045,sm:-.05},m1:{w:.17,up:.07,dn:.02,sm:-.04},m2:{w:.21,up:.1,dn:.1,sm:-.05},m3:{w:.25,up:.14,dn:.2,sm:-.06},o:{w:.13,up:.13,dn:.17,sm:0},grin:{w:.3,up:.015,dn:.21,sm:.09},sleep:{w:.1,up:.05,dn:.07,sm:0}},
 uncle:{m0:{w:.2,up:-.04,dn:.045,sm:.05},m1:{w:.18,up:.015,dn:.07,sm:.05},m2:{w:.22,up:.02,dn:.14,sm:.06},m3:{w:.25,up:.02,dn:.2,sm:.07},o:{w:.13,up:.1,dn:.13,sm:0}}};
const LOOK={
 vipul:{skin:'#D09A6B',stubble:.5,my:-.665,wide:1,chin:1,nose:1},
 chintu:{skin:'#D9A273',stubble:0,my:-.62,wide:1.02,chin:.86,nose:.92},
 uncle:{skin:'#B97845',stubble:.08,my:-.7,wide:1.1,chin:1.12,nose:1.22}};
export const EYE=[.27,-.09,.5],ER=.205;
function base(k){const L=LOOK[k],w=L.wide;
 const skull=ell([0,.22,-.05],[.68*w,.74,.76]),mid=ell([0,-.28,.08],[.61*w,.64,.6]),chin=ell([0,-.7,.2],[.43*L.chin*w,.3,.38]),cheek=ell([.32,-.38,.38],[.25*w,.22,.23]);
 const n=L.nose,nose=join(.05,cap([0,-.1,.64],[0,-.36,.8],.05*n,.105*n),both(ell([.085*n,-.4,.71],[.075*n,.06,.085])));
 const ear=both(cut(.05,ell([.69*w,-.2,-.05],[.09,.21,.15]),ell([.79*w,-.19,.01],[.07,.13,.085])));
 const neck=cap([0,-.7,-.12],[0,-1.75,-.2],.3,.34),brow=ell([.27,.15,.5],[.24,.1,.12]);
 return(x,y,z)=>{const X=Math.abs(x);let d=sm(sm(skull(x,y,z),mid(x,y,z),.3),chin(x,y,z),.26);d=sm(d,cheek(X,y,z),.2);d=sm(d,brow(X,y,z),.12);d=sm(d,nose(x,y,z),.09);d=sm(d,ear(x,y,z),.05);d=sm(d,neck(x,y,z),.14);
  return sx(d,-(Math.hypot(X-EYE[0],y-EYE[1],z-EYE[2])-ER-.004),.05)}}
for(const k in MOUTHS){const L=LOOK[k],B=base(k),S=hex(L.skin),dark=hex('#4c0f16'),lip=blend(S,hex('#8d3a34'),.75),red=hex('#D9604A'),beard=hex('#3b2b27'),tooth=hex('#FFF9EE'),tong=hex('#E0636C'),ear=blend(S,hex('#9a4e30'),.5);
 for(const m in MOUTHS[k]){const o=MOUTHS[k][m],w=o.w,open=o.up+o.dn>.05,TH=open?.004:.013;
  const yu=x=>{const q=clamp(x*x/w/w,0,1.4);return L.my+o.up*(1-q)+o.sm*q},yl=x=>{const q=clamp(x*x/w/w,0,1.4);return L.my-o.dn*(1-q)+o.sm*q};
  const m2=(x,y)=>{const s=1/Math.sqrt(1+(2*(o.sm+Math.max(o.up,o.dn))*x/w/w)**2);return Math.max((y-yu(x))*s,(yl(x)-y)*s,Math.abs(x)-w)-TH};
  const depth=open?.2:.03;
  const teeth=(x,y,z,d)=>open&&m!='sleep'&&m!='o'?sx(Math.max(m2(x,y)-.035,-(d+.17)),sx(d+.03,(yu(x)-.034-.26*Math.min(.17,o.up+o.dn))-y,.03),.02):9;
  const tongue=(x,y,z,d)=>open&&o.up+o.dn>.1?Math.max(m2(x,y)-.02,ell([0,L.my-o.dn-.005,.5],[w*.62,.4*(o.up+o.dn),.4])(x,y,z),d+.05):9;
  const f=(x,y,z)=>{let d=B(x,y,z);if(z<.2||y>-.25||y<-1.1||Math.abs(x)>.5)return d;const lipd=m2(x,y),bump=open?.028*Math.exp(-(((lipd-.02)/.032)**2)):.012*Math.exp(-(((lipd-.03)/.03)**2));d-=bump;const c=sx(d,-Math.max(lipd,-(d+depth)),.022);return c};
  const colour=(x,y,z,a,b,c)=>{let C=S;const X=Math.abs(x),front=ss(.05,.35,z);
   // stubble: from the sideburns down over the jaw, lighter round the mouth corners, never on the neck
   if(L.stubble){const line=mix(-.34,-.47,ss(.5,.12,X))+.02*Math.sin(X*9),t=ss(line+.05,line-.05,y)*ss(-1.06,-.9,y+z*.25)*ss(-.3,-.1,z);C=blend(C,beard,t*L.stubble)}
   C=blend(C,red,.34*Math.exp(-(((X-.4)/.15)**2+((y+.36)/.1)**2))*front);
   if(X>.66*L.wide&&y<.05&&y>-.42)C=blend(C,ear,ss(.72*L.wide,.76*L.wide,X)*.5);
   if(z>.2&&y>-1.05&&y<-.3&&X<.45){const d=B(x,y,z),e=m2(x,y);if(e<.0)return dark;C=blend(C,lip,ss(.045,.005,e)*(open?.8:.35));if(!open)C=blend(C,dark,ss(.012,-.002,e))}
   return C};
  add(`${k}-${m}`,f,[[-.95,-1.95,-1],[.95,1.1,1.05]],.023,colour);
  // teeth and tongue are their own finely cut piece, so their edges stay clean
  if(open)add(`${k}-${m}-in`,(x,y,z)=>{const d=B(x,y,z);return Math.min(teeth(x,y,z,d),tongue(x,y,z,d))},[[-.42,-1.12,.12],[.42,-.36,.98]],.0105,(x,y,z)=>{const d=B(x,y,z);return teeth(x,y,z,d)<tongue(x,y,z,d)?tooth:tong})}}
// ---- hair ----
// strands run out from the parting p like the lines of a fan
const strands=(p,seed=0)=>{const l=Math.hypot(...p),[a,b,c]=p.map(v=>v/l),u=[b,-a,0],m=Math.hypot(...u);u[0]/=m;u[1]/=m;const v=[b*u[2]-c*u[1],c*u[0]-a*u[2],a*u[1]-b*u[0]];return(x,y,z)=>{const r=Math.hypot(x,y,z)||1,X=(x*u[0]+y*u[1]+z*u[2])/r,Y=(x*v[0]+y*v[1]+z*v[2])/r,t=Math.atan2(Y,X),q=Math.hypot(X,Y);return[t+seed,q]}};
{const st=strands([.42,.74,.5]);
 const capd=join(.16,ell([0,.32,-.12],[.76,.76,.84]),ell([-.12,.66,.12],[.6,.42,.62]),both(cap([.655,.2,.02],[.67,-.12,.1],.075,.035)));
 // the face opening: a slanted fringe with one small parting
 const line=x=>.5-.16*ss(.25,-.62,x)-.1*ss(.34,.62,x)-.055*Math.exp(-(((x-.2)/.075)**2)*1)+.1*Math.exp(-(((x-.31)/.05)**2));
 const face=(x,y,z)=>{const s=Math.max(y-line(x),Math.abs(x)-.585-.05*ss(.2,-.3,y),.1-z);return s};
 const nape=(x,y,z)=>Math.max(y+.36-.25*ss(-.2,.25,z),-(z+2));
 const f=(x,y,z)=>{let d=capd(x,y,z);if(d>.3)return d;const[t,q]=st(x,y-.2,z),g=ss(.12,.55,q);d-=g*(.03*Math.sin(t*9+q*2.2)+.012*Math.sin(t*27+q*5)+.006*Math.sin(t*61));d=sx(d,-face(x,y,z),.06);d=sx(d,-nape(x,y,z),.05);return d};
 const A=hex('#1d1517'),B=hex('#4a3a3b');
 add('hair-vipul',f,[[-1,-.7,-1.15],[1,1.35,1]],.021,(x,y,z)=>{const[t,q]=st(x,y-.2,z);return blend(A,B,clamp(.28+.3*Math.sin(t*27+q*5)+.2*Math.sin(t*61))*.8)})}
{const cp=ell([0,.3,-.12],[.75,.7,.82]),sp=[];const R=(i=>()=>(i=(i*16807)%2147483647)/2147483647)(77);
 for(let i=0;i<30;i++){const u=i/30,a=i*2.39996,e=Math.acos(1-u*.86);const n=[Math.sin(e)*Math.cos(a),Math.cos(e),Math.sin(e)*Math.sin(a)];if(n[2]>.55&&n[1]<.6)continue;const p=[n[0]*.55,.3+n[1]*.55,-.12+n[2]*.6],l=.34+.16*R()+.1*n[1],q=[p[0]+n[0]*l*.8+.1*(R()-.5),p[1]+n[1]*l+.2,p[2]+n[2]*l*.7+.04];sp.push(cap(p,q,.27,.02))}
 for(const[x,a]of[[-.46,-.1],[-.24,.02],[0,-.05],[.22,.06],[.45,.02]])sp.push(cap([x,.7,.42],[x*1.14+a,.42,.76],.2,.02));
 const face=(x,y,z)=>Math.max(y-.47,Math.abs(x)-.6,.12-z),nape=(x,y,z)=>y+.34-.3*ss(-.2,.25,z),side=both(cap([.665,.2,.0],[.68,-.1,.08],.07,.03));
 const f=(x,y,z)=>{let d=cp(x,y,z);d=sx(d,-face(x,y,z),.05);d=sm(d,side(x,y,z),.06);for(const s of sp)d=sm(d,s(x,y,z),.05);return sx(d,-nape(x,y,z),.05)};
 add('hair-chintu',f,[[-1.4,-.6,-1.45],[1.4,1.8,1.2]],.024,(x,y,z)=>blend(hex('#241512'),hex('#5b3a2c'),ss(.5,1.5,y+.25*Math.abs(x)))) }
{const st=strands([-.5,.7,.45]),cp=join(.12,ell([0,.3,-.12],[.8,.7,.82]),both(cap([.72,.2,0],[.735,-.1,.08],.07,.035)));const line=x=>.5-.12*ss(-.2,.65,x)+.05*Math.exp(-(((x+.42)/.07)**2));
 const f=(x,y,z)=>{let d=cp(x,y,z);if(d>.3)return d;const[t,q]=st(x,y-.2,z);d-=ss(.1,.5,q)*(.014*Math.sin(t*22)+.006*Math.sin(t*55));d=sx(d,-Math.max(y-line(x),Math.abs(x)-.64,.1-z),.05);return sx(d,-(y+.36-.25*ss(-.2,.25,z)),.05)};
 add('hair-uncle',f,[[-1,-.65,-1.1],[1,1.2,.95]],.023,()=>hex('#19151b'));
 const mo=both(curve([[0,-.5,.76],[.17,-.47,.76],[.31,-.6,.6]],[.055,.06,.014],7));add('mush-uncle',(x,y,z)=>mo(x,y,z)-.005*Math.sin(x*60),[[-.45,-.8,.4],[.45,-.3,.95]],.014,()=>hex('#19151b'))}
// ---- bodies ----
const torso=(w=1,bel=0)=>join(.3,ell([0,-2.35,-.12],[.86*w,.95,.54+bel*.4]),cap([-.68*w,-1.92,-.14],[.68*w,-1.92,-.14],.3),ell([0,-3.5,-.08+bel*.2],[.82*w+bel*.3,1.25,.54+bel]),cap([0,-1.5,-.2],[0,-1.8,-.2],.42,.55));
export const front=(x,y,off=.1)=>{const T=torso();let z=1.2;while(z>-.5&&T(x,y,z)>off)z-=.01;return z};   // where the chest is, for things hung on it
const flat=(x,y,z)=>y<-4.6?-(y+4.6):-9;
{const T=torso(),tee=hex('#FFF1D6'),J=hex('#F5A81C'),D=hex('#D88E10'),K=hex('#9b6206');
 const open=y=>mix(.27,.36,ss(-1.6,-2.6,y))-.02*ss(-3.2,-4.4,y);
 const lap=(x,y)=>{const X=Math.abs(x),o=open(y),w=.36*ss(-2.62,-2.3,y)*ss(-1.35,-1.62,y)+.0;return Math.max(o-.02-X,X-o-w,y+1.4,-2.62-y)};
 const fold=(x,y,z)=>.02*Math.sin(y*7+Math.abs(x)*5)*ss(-2.6,-3.4,y)*ss(.2,.7,Math.abs(x));
 const jac=(x,y,z)=>{const t=T(x,y,z),l=lap(x,y);let d=t-.075-fold(x,y,z)-(z>0?.05*ss(.03,-.03,l):0);
  if(z>0){d=sx(d,open(y)-Math.abs(x),.04);const pk=Math.hypot(Math.max(Math.abs(x-.62)-.17,0),y+2.95+.12*(x-.6));d+=.035*Math.exp(-((pk/.028)**2))}
  return d};
 const collar=(x,y,z)=>{const X=Math.abs(x),r=Math.hypot(x,(z+.16)*.95),yy=y+1.52-.12*ss(.1,-.5,z);return sx(sx(Math.abs(r-.5-(-yy)*.35)-.05,Math.abs(yy)-.17,.06),z-.2-.0*X,.06)};
 const neck=ring([0,-1.62,-.14],.4,.05);
 const f=(x,y,z)=>{const t=sm(T(x,y,z),neck(x,y,z),.03);return Math.max(Math.min(t,sm(jac(x,y,z),collar(x,y,z),.05)),flat(x,y,z))};
 add('body-vipul',f,[[-1.35,-4.65,-1],[1.35,-1.25,1]],.024,(x,y,z)=>{const j=Math.min(jac(x,y,z),collar(x,y,z)),t=T(x,y,z);if(t<j-.004)return tee;const l=z>0?lap(x,y):9;let c=J;if(l<.0||collar(x,y,z)<.02)c=D;if(z>0){const e=Math.abs(x)-open(y);if(y<-2.4)c=blend(c,K,.7*ss(.05,.0,e));c=blend(c,K,Math.exp(-((Math.hypot(Math.max(Math.abs(x-.62)-.17,0),y+2.95+.12*(x-.6))/.03)**2)))}return c})}
{const T=torso(),C=hex('#19B5C4'),D=hex('#0f8593'),W=hex('#ffffff');
 const hood=join(.12,ring([0,-1.55,-.2],.52,.17,1),ell([0,-1.75,-.62],[.52,.4,.26]));const pouch=box([0,-3.75,.5],[.5,.34,.12],.08);
 const str=both(cap([.17,-1.72,.42],[.19,-2.55,.46],.028));const zf=(x,y,z)=>.018*Math.sin(y*8+x*3)*ss(-2.4,-3.2,y);
 const b=(x,y,z)=>T(x,y,z)-.07-zf(x,y,z),s2=(x,y,z)=>{const X=Math.abs(x);if(X>.4||z<0)return 9;const l=Math.max(Math.abs(X-.17)-.03,y+1.7,-2.62-y);return Math.max(l,Math.abs(T(x,y,z)-.09)-.03)};
 const f=(x,y,z)=>Math.max(sm(sm(b(x,y,z),hood(x,y,z),.06),pouch(x,y,z),.04),flat(x,y,z));
 add('body-chintu',f,[[-1.35,-4.65,-1.1],[1.35,-1.2,1]],.03,(x,y,z)=>hood(x,y,z)<.03?blend(C,D,.55):pouch(x,y,z)<.02?blend(C,D,.3):C);
 // the grey rescue blanket: round the shoulders, open at the front, heavy folds
 const O=join(.35,ell([0,-2.5,-.12],[1.22,1.2,.72]),cap([-1,-2.1,-.12],[1,-2.1,-.12],.4),ell([0,-3.9,-.1],[1.36,1.7,.86]));
 const fo=(x,y,z)=>{const a=Math.atan2(x,z+.1);return(.055*Math.sin(a*11+y*.6)+.03*Math.sin(a*23-y))*ss(-1.7,-3,y)};
 const op=(x,y,z)=>z<0?9:Math.abs(x)-mix(.42,.7,ss(-1.8,-4.4,y));
 const bl=(x,y,z)=>{const o=O(x,y,z)-fo(x,y,z);let d=Math.max(o,-(o+.09));d=sx(d,-op(x,y,z),.07);return sx(d,y+1.62-.22*ss(.2,-.5,z),.09)};
 add('blanket',(x,y,z)=>Math.max(bl(x,y,z),flat(x,y,z)),[[-1.65,-4.65,-1.25],[1.65,-1.2,1.1]],.034,(x,y,z)=>{const g=hex('#8a8f98'),r=hex('#c23b2c'),s=Math.abs(y+4.05);return s<.1||Math.abs(y+3.75)<.035?r:blend(g,hex('#6d727c'),.5+.5*Math.sin(Math.atan2(x,z)*60)*Math.sin(y*50))})}
{const T=torso(1.12,.16),G=hex('#2E8F6E'),D=hex('#1f6a51'),Y=hex('#FFD23F'),W=hex('#ffffff'),R=hex('#E8462F');
 const op=(x,y,z)=>z<0?9:Math.max(Math.abs(x)-.24*ss(-2.35,-1.6,y),-2.35-y),col=(x,y,z)=>{const X=Math.abs(x);if(z<-.1)return 9;return Math.max(.24*ss(-2.35,-1.6,y)-X,X-.24*ss(-2.35,-1.6,y)-.26*ss(-2.2,-1.8,y),-2.3-y,y+1.5)};
 const sh=(x,y,z)=>{let d=T(x,y,z)-.07-.018*Math.sin(y*7+x*4)*ss(-2.6,-3.4,y)-.04*ss(.03,-.03,col(x,y,z));return sx(d,-op(x,y,z),.03)};
 const f=(x,y,z)=>Math.max(Math.min(T(x,y,z),sh(x,y,z)),flat(x,y,z));const fl=[];for(let i=0;i<54;i++)fl.push([(i%9)/9*6.283+(Math.floor(i/9)%2)*.35,-1.95-Math.floor(i/9)*.5+.08*Math.sin(i*5),i%2]);
 add('body-uncle',f,[[-1.6,-4.65,-1.3],[1.6,-1.25,1.3]],.03,(x,y,z)=>{if(T(x,y,z)<sh(x,y,z)-.004)return hex(LOOK.uncle.skin);let c=col(x,y,z)<0?D:G;const a=Math.atan2(x,z+.12);for(const[p,q,k]of fl){let da=Math.atan2(Math.sin(a-p),Math.cos(a-p))*.85,dy=y-q,r=Math.hypot(da,dy);if(r<.2){const t=Math.atan2(dy,da),pet=.1+.055*Math.cos(t*5);if(r<.045)return R;if(r<pet)return k?W:Y}}return c})}
// ---- arms (white, coloured by the material): the joint is at 0,0,0 and the limb runs down to y=-len ----
add('arm-up',(x,y,z)=>{const w=.012*Math.sin(y*16)*ss(-.5,-1,y);return cap([0,0,0],[0,-1.12,0],.31,.25)(x,y,z)-w},[[-.4,-1.5,-.4],[.4,.4,.4]],.035);
add('arm-fore',(x,y,z)=>{const w=.016*Math.sin(y*17+x*3)*ss(-.6,-.1,y);const a=cap([0,0,0],[0,-.98,0],.255,.2)(x,y,z)-w,c=Math.max(Math.hypot(x,z)-.235,Math.abs(y+.98)-.09);return Math.max(sm(a,c,.04),-(y+1.06))},[[-.35,-1.15,-.35],[.35,.35,.35]],.03,(x,y,z)=>y<-.88?[.78,.78,.78]:[1,1,1]);
add('leg',(x,y,z)=>Math.max(cap([0,0,0],[0,-2.1,0],.36,.27)(x,y,z)-.014*Math.sin(y*9),y-.1),[[-.5,-2.5,-.5],[.5,.2,.5]],.04);
{const s=join(.12,ell([0,-.05,.3],[.25,.2,.42]),ell([0,.02,0],[.22,.26,.26]));add('shoe',(x,y,z)=>Math.max(s(x,y,z),-(y+.18)),[[-.4,-.4,-.4],[.4,.4,.85]],.03);}
// ---- right hands (mirrored for the left). Wrist at 0,0,0, fingers towards -y, palm towards +z, thumb on the +x side ----
const fing=(a,b,c,r=.066)=>curve([a,b,c],[r,r,r*.86],5),palm=join(.08,ell([0,-.2,0],[.2,.22,.1]),cap([0,.12,0],[0,-.08,0],.135,.13)),X4=[.15,.055,-.045,-.14];
const HANDS={
 open:join(.045,palm,...X4.map((x,i)=>fing([x,-.34,0],[x*1.25,-.5,.0],[x*1.75,-.62+.05*Math.abs(i-1.3),.03])),fing([.13,-.12,.03],[.3,-.2,.05],[.38,-.33,.06],.07)),
 flat:join(.045,palm,...X4.map((x,i)=>fing([x,-.34,0],[x*1.02,-.5,.02],[x*1.02,-.65+.05*Math.abs(i-1.3),.06])),fing([.13,-.12,.03],[.27,-.22,.05],[.3,-.36,.07],.07)),
 fist:join(.045,palm,...X4.map(x=>fing([x,-.36,.0],[x,-.5,.2],[x*.95,-.27,.22],.075)),fing([.14,-.14,.06],[.26,-.3,.2],[.04,-.36,.3],.072)),
 grip:join(.045,palm,...X4.map(x=>fing([x,-.34,.02],[x*1.02,-.62,.24],[x*.98,-.36,.42],.07)),fing([.14,-.12,.05],[.3,-.12,.3],[.17,-.2,.44],.072)),
 point:join(.045,palm,fing([.15,-.34,0],[.16,-.52,.01],[.17,-.74,.0],.07),...X4.slice(1).map(x=>fing([x,-.36,0],[x,-.5,.2],[x*.95,-.27,.22],.075)),fing([.14,-.14,.06],[.24,-.3,.18],[.05,-.38,.28],.072))};
for(const k in HANDS)add('hand-'+k,HANDS[k],[[-.45,-.95,-.25],[.55,.35,.65]],.02,(x,y,z)=>blend([1,1,1],[1,.8,.72],.35*ss(-.45,-.65,y)));
