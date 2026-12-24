// Hero in 3D: the approved face, checked from the front and from the side
import{THREE,R,world,cam,look,shot,start,spot,sun,load,M,mat,G,BR,rad,PI}from'world';import{person,names}from'people';
const who=['vipul','chintu','uncle'];for(const k of who)await load(names(k));await load(['blanket']);
window.SIZE=[1920,1920];
const s=world('#20262f',.35);spot(s,'#ffe2bd',3.4,[4,5,8],[0,-.6,0],34,.6,1);spot(s,'#6fb7ff',5,[-6,3,-4],[0,-.5,0],40,.6);spot(s,'#ff7a4a',3,[6,2,-5],[0,-.5,0],40,.6);
const P=[['vipul',-3.4,1.9],['vipul',0,1.9],['vipul',3.4,1.9],['chintu',-3.4,-2.2],['chintu',0,-2.2],['uncle',3.4,-2.2]].map(([k,x,y])=>{const p=person(s,k,{badge:'छाता CEO'});p.g.position.set(x,y,y>0?-1:0);return p});
M(s,new THREE.PlaneGeometry(40,40),mat('#2c3440'),0,0,-4);
M(P[4].body,(await import('world')).geo('blanket'),mat('#fff',{vertexColors:true,roughness:.95}));
const c=cam(30);window.ASPECT=1;
shot(0,1,()=>{P[0].set({});P[0].arm(-1,-.55,-2.35,1.0,{hand:'grip'});P[1].set({open:.8,by:.7,roll:.1,turn:.25});P[2].set({eR:1.5,eL:-.6,lid:.5,mouth:'flat',roll:-.09,lx:.4,turn:-.6});
 P[1].arm(1,1.0,-1.7,1,{hand:'point'});P[3].set({open:.9,by:1.4,ba:1.2,lid:0});P[3].arm(1,1.6,-1.3,.6,{hand:'open'});P[3].arm(-1,-1.6,-1.3,.6,{hand:'open'});P[4].set({mouth:'m0',ba:1,by:.8,turn:-.3,ly:.3});P[5].set({open:.7,by:.5,roll:.12,turn:-.2});P[5].arm(1,.95,-.5,.15,{hand:'grip',pole:[1,-.6,.2]});return[s,look(c,[0,-.3,17],[0,-.3,0],38)]});
start(1);
