const $=(s,r=document)=>r.querySelector(s),st=()=>$('#st');
const el=(html,p=st())=>{const t=document.createElement('template');t.innerHTML=html.trim();const n=t.content.firstChild;p.append(n);return n};
const T=gsap.timeline({paused:true});window.seek=t=>{T.time(t,false)};
const pop=(e,t,o={})=>T.fromTo(e,{scale:0,opacity:0,...(o.from||{})},{scale:1,opacity:1,duration:o.d||.5,ease:o.ease||'back.out(2)',...(o.to||{})},t);
const out=(e,t,o={})=>T.to(e,{opacity:0,duration:.2,...o},t);
// headline: words spring in one by one
const head=(txt,t,t2,o={})=>{const h=el(`<div class="h" style="top:${o.top||250}px;font-size:${o.size||118}px;color:${o.color||'#fff'};z-index:${o.z||20}">${txt.split('|').map(l=>`<div>${l.split(' ').map(w=>`<span style="display:inline-block;margin:0 .12em${w[0]=='*'?';color:'+(o.hot||'#FFC93C'):''}">${w.replace('*','')}</span>`).join('')}</div>`).join('')}</div>`,o.p||st());
 const w=h.querySelectorAll('span');T.fromTo(w,{y:90,opacity:0,rotation:5,scale:.8},{y:0,opacity:1,rotation:0,scale:1,duration:.42,stagger:o.st||.09,ease:'back.out(1.8)'},t);if(t2)T.to(h,{y:-60,opacity:0,duration:.18,ease:'power2.in'},t2-.18);return h};
const scene=(bg,t,t2,o={})=>{const s=el(`<div class="sc" style="background:${bg};visibility:hidden"></div>`);T.set(s,{visibility:'visible'},t);if(t2)T.set(s,{visibility:'hidden'},t2);
 if(o.wipe)T.fromTo(s,{clipPath:`circle(0px at ${o.wipe})`},{clipPath:`circle(2300px at ${o.wipe})`,duration:.55,ease:'power2.in'},t);return s};
const float=(e,t,t2,a=14)=>T.to(e,{y:`-=${a}`,duration:(t2-t)/2,ease:'sine.inOut',yoyo:true,repeat:1},t);
const push=(s,t,t2)=>T.fromTo(s,{scale:1.03,transformOrigin:'50% 35%'},{scale:1.065,duration:t2-t,ease:'none'},t);
const bubble=(p,txt,x,y,o={})=>el(`<div class="abs" style="left:${x}px;top:${y}px;background:${o.bg||'#fff'};color:${o.c||'#1b1420'};font-size:${o.s||72}px;line-height:1.1;padding:.36em .55em .26em;border-radius:.62em;border-bottom-${o.side||'left'}-radius:.08em;white-space:nowrap;box-shadow:0 14px 26px rgba(0,0,0,.18);transform-origin:${o.side||'left'} bottom;transform:rotate(${o.r||0}deg)">${txt}</div>`,p);
const rays=(p,c='#fff',o=.35,y=-140,t=0,d=15)=>{const r=el(`<svg class="abs" viewBox="-1000 -1000 2000 2000" style="left:-660px;top:${y}px;width:2400px;height:2400px;opacity:${o}">${[...Array(16)].map((_,i)=>`<path d="M0 0L-90 -1000H90Z" fill="${c}" transform="rotate(${i*22.5})" opacity=".5"/>`).join('')}</svg>`,p);T.to(r,{rotation:d*7,transformOrigin:'50% 50%',duration:d,ease:'none'},t);return r};
const shake=(s,t,a=16)=>T.to(s,{keyframes:[{x:-a,y:a*.8},{x:a,y:-a*.6},{x:-a/2,y:a/3},{x:0,y:0}],duration:.28},t);
const counter=(s,z=5)=>{const c=el(`<div class="abs" style="left:-20px;top:1740px;width:1120px;height:200px;background:#A35F33;border-top:46px solid #C98149;z-index:${z}"></div>`,s);return c};
const drift=(e,t,t2,o={y:-14})=>T.to(e,{...o,duration:t2-t,ease:'none'},t);
const TICK=`<svg viewBox="0 0 60 34" width="78"><path d="M3 18L14 29L36 5M22 26L26 29L50 5" fill="none" stroke="#1D9BF0" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
