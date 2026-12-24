// Cover of case 2. Title inside the middle 1080x1440.
import{THREE,world,cam,look,shot,start,spot,G,html,rad}from'world';import*as P from'props';import{fig,priceTag,chair,ropes,den}from'mini';
const s=world('#0b1220',.16),d=den(s),ch=G(s);d.on(1);chair(ch);const h=priceTag(ch);h.g.position.set(0,2.1,-.06);ropes(ch,.86,1.28);ch.rotation.y=.12;ch.scale.setScalar(1.12);
const k=fig(s,'#1b1d26',{mask:1,pants:'#14151c',s:1.22});k.g.position.set(1.5,0,-1.3);k.g.rotation.y=-.35;k.set({lean:.12,head:[.12,-.25,0],aL:[1.5,-.1,1.4],aR:[1.5,-.1,1.4]});spot(s,'#ff4a2a',5,[5,6,-4],[1.2,2.5,-1.5],40,.8);h.kick(0,1);h.eyes(.85,.15,0);const c=cam(22);
shot(0,1,()=>[s,look(c,[1.4,7.6,16.4],[.36,2.95,0],22,rad(-2)),1.15]);
html(`<div><div style="position:absolute;left:0;right:0;top:262px;text-align:center;font-family:Y;font-size:236px;line-height:1.08;color:#F5A81C;-webkit-text-stroke:34px #2A120E;paint-order:stroke fill;transform:rotate(-2.5deg)">दाम<br>किडनैप!</div><div style="position:absolute;left:50%;top:1500px;transform:translateX(-50%) rotate(-2.5deg);font-family:B;font-weight:800;font-size:92px;line-height:1;color:#FFF4DD;background:#DE3526;border:9px solid #2A120E;border-radius:22px;padding:36px 50px 12px;white-space:nowrap">किडनैपर कौन?</div></div>`);
start(1);
