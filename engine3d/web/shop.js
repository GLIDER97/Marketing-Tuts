// चिंटू's small shop, for the "ग्राहक ग़ायब" cases: floor, walls, rack, sign and counter. Also: a blanket, and a glass of chai in a hand.
import{THREE,M,G,mat,Box,Tube,text,PI,geo}from'world';import*as P from'props';
export const TOP=3.35;                     // counter height
export const HX=[-2.5,-1.25,0,1.25,2.5];
export function shop(s,{stock=0,sign=1}={}){const o={};
 const f=M(s,new THREE.PlaneGeometry(26,26),mat('#fff',{map:P.tiles('#6d2b28','#7d352f',6,6),roughness:.38}),0,0,4);f.rotation.x=-PI/2;
 M(s,new THREE.PlaneGeometry(26,14),mat('#fff',{map:P.plaster('#3a8f86',.16,2,1),roughness:.9}),0,7,-4);Box(s,26,.5,.2,mat('#5b2f16'),0,.25,-3.9);
 for(const x of[-1,1]){const w=M(s,new THREE.PlaneGeometry(20,14),mat('#fff',{map:P.plaster('#2f7a72',.16,2,1),roughness:.9}),x*7.5,7,4);w.rotation.y=-x*PI/2}
 const w=mat('#fff',{map:P.wood('#8d5528','#4a2710',2,.3),roughness:.5});Box(s,7.4,.36,.22,w,0,8.72,-3.84,.05);
 const br=mat('#e0b04a',{metalness:.9,roughness:.3});o.hooks=HX.map(x=>{Tube(s,[[x,8.72,-3.72],[x,8.66,-3.45],[x,8.5,-3.32],[x,8.62,-3.18]],.045,br,16);return x});
 // pale shapes on the wall where the umbrellas hung for years
 if(!stock){const sh=new THREE.Shape();[[.05,-3.55],[.2,-2.6],[.3,-1.35],[.24,-1.12],[.07,-1],[.07,-.1],[-.07,-.1],[-.07,-1],[-.24,-1.12],[-.3,-1.35],[-.2,-2.6],[-.05,-3.55]].forEach(([x,y],i)=>i?sh.lineTo(x*1.15,y):sh.moveTo(x*1.15,y));const pm=new THREE.MeshStandardMaterial({color:'#bfe6dc',transparent:true,opacity:.42,roughness:1,depthWrite:false});HX.forEach(x=>{const m=M(s,new THREE.ShapeGeometry(sh),pm,x,8.55,-3.97,0);m.renderOrder=1});o.ring=G(s,0,8.52,-3.32);Tube(o.ring,[[0,0,0],[.1,-.35,0],[0,-.7,0],[-.1,-.35,0],[0,0,0]],.03,mat('#DE3526'),30)}
 else o.stock=HX.map((x,i)=>{const u=P.folded(s,P.PAL[[1,0,2,3,4][i]]);u.position.set(x-.16,8.62,-3.25);return u});
 if(sign){const b=P.sign(s,6.6,1.5,(g,w,h)=>{g.fillStyle='#F5A81C';g.fillRect(0,0,w,h);g.strokeStyle='#2A120E';g.lineWidth=9;g.strokeRect(20,20,w-40,h-40);text(g,'चिंटू छाता भंडार',w/2,h*.69,190,'#2A120E',{font:'Y'})});b.position.set(0,10.35,-3.85)}
 // counter
 const c=G(s,0,0,-1.2);o.counter=c;Box(c,8.6,.26,2.1,mat('#fff',{map:P.wood('#a86a35','#5b3113',2,.5,7),roughness:.32}),0,TOP-.13,0,.06);Box(c,8.2,TOP-.2,1.7,mat('#fff',{map:P.wood('#6f3d1b','#3a1d0c',2,2,2),roughness:.6}),0,(TOP-.2)/2,0,.03);for(const x of[-2.7,0,2.7])Box(c,2.4,2.3,.1,mat('#fff',{map:P.wood('#82491f','#46230d',1,1,4),roughness:.5}),x,1.6,.87,.05);
 return o}
export const blanketOn=p=>M(p.body,geo('blanket'),mat('#fff',{vertexColors:true,roughness:.95}));
export const holdChai=(p,s=-1)=>{const c=P.chai(p.ARM[s].hold,1.18);return c};
export const cupArm=(p,s,x,y,z,o={})=>p.arm(s,x,y,z,{hand:'grip',cup:1,pole:[s*.9,-1,-.25],...o});
