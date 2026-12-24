// Cover of case 1. Title inside the middle 1080x1440.
import{THREE,world,cam,look,shot,start,spot,load,geo,M,G,mat,html,rad}from'world';import{person,names}from'people';import*as P from'props';import{TOP,shop,blanketOn,holdChai,cupArm}from'/engine3d/web/shop.js';
await Promise.all([...['vipul','chintu'].flatMap(names),'blanket','shoe','leg'].map(n=>load([n])));
const s=world('#0d1a1c',.3);shop(s,{sign:0});spot(s,'#fff0d8',3.6,[-3.5,12,10],[0,5,-1],36,.7,1);spot(s,'#ff3a22',2.6,[7,9,-3.4],[1,5,-1],40,.8);spot(s,'#7fd0ff',3,[-5,9,-3.6],[0,5,0],44,.7);
const ch=person(s,'chintu',{badge:'छाता CEO'}),hero=person(s,'vipul'),co=P.coin(s),c=cam(34);blanketOn(ch);holdChai(hero,1);co.g.scale.setScalar(.74);
P.tape(s,[-4.6,1.55,1.3],[4.6,2.35,1.3],.1);
shot(0,1,()=>{ch.g.position.set(-1.65,5.95,-2.35);ch.g.rotation.y=.14;ch.set({open:1,mouth:'m3',by:1.7,ba:1.3,lid:0,lx:.55,ly:.45,roll:.07});ch.arm(-1,-1.15,-.35,.75,{hand:'open',pole:[-1,-.8,-.1]});ch.arm(1,1.5,-.75,.7,{hand:'open',pole:[1,-.8,-.1]});
 hero.g.position.set(1.8,6.05,-2.75);hero.g.rotation.y=-.16;hero.set({mouth:'flat',lid:.42,eR:1.5,eL:-.4,lx:-.55,ly:.3,roll:-.05});cupArm(hero,1,.62,-1.75,1.15);hero.arm(-1,-1.05,-2.75,.8,{hand:'fist'});
 co.g.position.set(.1,TOP,.35);co.set({y:1.86,open:.7,smile:-1,by:1.4,ba:1.2,armL:[-1.02,-.45,.42],armR:[1.02,-.45,.42],rL:[0,0,Math.PI-.5],rR:[0,0,Math.PI+.5],bendL:[-1.75,-.9,.1],bendR:[1.75,-.9,.1],roll:.05});
 return[s,look(c,[.1,5.9,15.4],[.05,5.55,0],34,rad(-1.5)),1.08]});
html(`<div><div style="position:absolute;left:0;right:0;top:262px;text-align:center;font-family:Y;font-size:250px;line-height:1.1;color:#F5A81C;-webkit-text-stroke:34px #2A120E;paint-order:stroke fill;transform:rotate(-2.5deg)">₹1 ग़ायब!</div><div style="position:absolute;left:50%;top:1520px;transform:translateX(-50%) rotate(-2.5deg);font-family:B;font-weight:800;font-size:84px;line-height:1;color:#FFF4DD;background:#DE3526;border:9px solid #2A120E;border-radius:22px;padding:36px 46px 12px;white-space:nowrap">चोर पैसे रख गया?!</div></div>`);
start(1);
