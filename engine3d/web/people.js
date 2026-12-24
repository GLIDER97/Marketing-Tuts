// The cast in 3D. person(parent,'vipul') -> {g, head, set(look), arm('L'|'R',hand position,options), hold(...)}
// Everything is set again for every picture, so frames can be drawn in any order.
import{THREE,G,M,mat,C,geo,load,canvas,text,Ball,Cyl,Tube,clamp,mix,rad,PI,puff,glow}from'./world.js';
import{MOUTHS,EYE,ER,front}from'./forms.mjs';
const V=THREE.Vector3,HS=1.13,HY=1.36;   // head size and height above the collar
export const WHO={
 vipul:{skin:'#D09A6B',hair:'hair-vipul',body:'body-vipul',sleeve:'#F5A81C',brow:'#1f1618',bw:.06,lid:.42,iris:'#3a1d10'},
 chintu:{skin:'#D9A273',hair:'hair-chintu',body:'body-chintu',sleeve:'#19B5C4',brow:'#2b1a16',bw:.043,lid:.04,iris:'#4a2a17'},
 uncle:{skin:'#B97845',hair:'hair-uncle',body:'body-uncle',sleeve:'#2E8F6E',brow:'#19151b',bw:.045,lid:.34,iris:'#2a1710',mush:'mush-uncle',bare:1}};
const INNER=(k,m)=>MOUTHS[k][m].up+MOUTHS[k][m].dn>.05;
export const names=k=>[...Object.keys(MOUTHS[k]).flatMap(m=>INNER(k,m)?[`${k}-${m}`,`${k}-${m}-in`]:[`${k}-${m}`]),WHO[k].hair,WHO[k].body,...(WHO[k].mush?[WHO[k].mush]:[]),'arm-up','arm-fore','hand-open','hand-flat','hand-fist','hand-grip','hand-point'];
const irisTex=c=>canvas(256,128,(g,w,h)=>{g.fillStyle='#fbf8f2';g.fillRect(0,0,w,h);const x=w*.25,y=h/2;const e=(r,f)=>{g.fillStyle=f;g.beginPath();g.ellipse(x,y,r,r,0,0,7);g.fill()};e(28,'#1a0d08');e(25.5,c);const q=g.createRadialGradient(x,y+10,2,x,y,25);q.addColorStop(0,'rgba(255,190,120,.55)');q.addColorStop(1,'rgba(0,0,0,0)');e(25,q);e(14.5,'#0b0606')});
export const skinMat=(c,vc=true)=>new THREE.MeshPhysicalMaterial({color:vc?'#fff':c,vertexColors:vc,roughness:.55,sheen:.3,sheenRoughness:.5,sheenColor:C('#ff9a6a').multiplyScalar(.4)});
const clothMat=(c,vc)=>new THREE.MeshStandardMaterial({color:c,vertexColors:vc,roughness:.86});
// an eye: ball, painted iris, a lid above and below, one bright spot
export const eye=(p,x,y,z,r,skin,iris,lash='#1a0f10')=>{const g=G(p,x,y,z),b=M(g,new THREE.SphereGeometry(r,40,28),new THREE.MeshPhysicalMaterial({map:irisTex(iris),roughness:.18,clearcoat:.6,clearcoatRoughness:.12}),0,0,0,0);
 const lm=new THREE.MeshStandardMaterial({color:skin,roughness:.55,side:THREE.DoubleSide}),half=()=>new THREE.SphereGeometry(r*1.06,36,14,0,PI*2,0,PI/2);
 const up=G(g),lo=G(g);M(up,half(),lm);M(lo,half(),lm).rotation.x=PI;const rim=M(up,new THREE.TorusGeometry(r*1.06,r*.062,8,48),mat(lash,{roughness:.5}),0,0,0,0);rim.rotation.x=PI/2;
 const sp=Ball(g,r*.13,new THREE.MeshBasicMaterial({color:'#fff',toneMapped:false}),0,0,0,12,0);
 const out=x<0?-.11:.11;return{g,set(lx,ly,lid,low=.06){b.rotation.set(ly*-.55,lx*.62+(p.isEyeStraight?0:out),0,'YXZ');const a=mix(-1.45,.52,clamp(lid,0,1.02)/1.02);up.rotation.x=lid<.02?-1.6:a;up.visible=lid>=.02;lo.rotation.x=mix(1.35,.25,clamp(low));lo.visible=low>.1;
  const d=new V(lx*.5+.16,-ly*-.42+.24,1).normalize().multiplyScalar(r*1.0);sp.position.copy(d);sp.visible=lid<.75}}};
export function person(parent,k,o={}){const W=WHO[k],g=G(parent),tilt=G(g),body=G(tilt),neck=G(body,0,-1.45,-.15),hd=G(neck,0,HY,.15);
 const skin=skinMat(W.skin),heads={};for(const m of Object.keys(MOUTHS[k])){const h=M(hd,geo(`${k}-${m}`),skin);if(INNER(k,m)){const q=M(h,geo(`${k}-${m}-in`),mat('#fff',{vertexColors:true,roughness:.3}));q.castShadow=false}h.visible=false;heads[m]=h}
 M(hd,geo(W.hair),new THREE.MeshPhysicalMaterial({vertexColors:true,roughness:.5,clearcoat:.25,clearcoatRoughness:.45}));if(W.mush)M(hd,geo(W.mush),mat('#fff',{vertexColors:true,roughness:.6}));
 const torso=M(body,geo(W.body),clothMat('#fff',true));
 if(k=='chintu'){const w=mat('#fff',{roughness:.8});for(const s of[-1,1])Tube(body,[-1.78,-2.0,-2.3,-2.62].map((y,i)=>[s*(.16+i*.012),y,front(s*.17,y,.1)]),.026,w,20);
  if(o.badge!=''){const red=mat('#DE3526',{roughness:.6}),z=y=>front(.3,y,.13);for(const s of[-1,1])Tube(body,[[s*.42,-1.62,.25],[s*.36,-2.1,z(-2.1)],[s*.1-.02,-2.75,z(-2.75)+.02]],.022,red,20);
   const cd=G(body,-.02,-3.02,z(-3.0)+.06);cd.rotation.z=.06;const tx=canvas(256,180,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#DE3526';g.fillRect(0,0,w,46);text(g,o.badge||'CEO',w/2,136,o.badge?62:88,'#2A120E')});Cyl;M(cd,new THREE.BoxGeometry(.74,.52,.03),[0,1,2,3].map(()=>mat('#eee')).concat(mat('#fff',{map:tx,roughness:.5}),mat('#eee')))}}
 const eyes=[-1,1].map(s=>eye(hd,EYE[0]*s,EYE[1],EYE[2],ER,W.skin,W.iris));
 const brows=[-1,1].map(s=>{const p=G(hd,EYE[0]*s,.2,.655),b=W.bw,pts=[[-.2,-.035,-.075],[-.09,.03,.01],[.05,.045,.02],[.19,-.02,-.05]].map(([x,y,z])=>new V(x*s,y,z));const c=new THREE.CatmullRomCurve3(s<0?pts:pts);const t=new THREE.TubeGeometry(c,26,b,12),P=t.attributes.position;/* thick near the nose, thin outside */for(let i=0;i<=26;i++){const u=i/26,q=c.getPointAt(u),w=mix(.92,.5,u)*(u<.08?.75:1);for(let j=0;j<=12;j++){const n=i*13+j;P.setXYZ(n,q.x+(P.getX(n)-q.x)*w,q.y+(P.getY(n)-q.y)*w*1.15,q.z+(P.getZ(n)-q.z)*w)}}t.computeVertexNormals();const m=mat(W.brow,{roughness:.75});M(p,t,m,0,0,0,0);for(const e of[0,1]){const q=c.getPointAt(e);Ball(p,b*(e?.5:.69),m,q.x,q.y,q.z,12,0)}return p});
 const sm=clothMat(W.sleeve),ARM={};
 for(const s of[-1,1]){const a=G(body,1.0*s,-1.98,-.12),u=G(a),f=G(body),h=G(body);M(u,geo('arm-up'),sm);M(f,geo('arm-fore'),W.bare?skinMat(W.skin,false):Object.assign(clothMat(W.sleeve,true)));
  const hands={},hm=skinMat(W.skin,false);hm.vertexColors=true;for(const n of['open','flat','fist','grip','point']){const e=M(h,geo('hand-'+n),hm);e.visible=false;if(s<0)e.scale.x=-1;hands[n]=e}
  if(k=='vipul'&&s<0){Cyl(f,.225,.225,.1,mat('#1c1c22',{roughness:.4}),0,-1.1,0,28);const w=Cyl(f,.13,.13,.06,mat('#e9c25a',{metalness:.9,roughness:.25}),0,-1.1,.22,28);w.rotation.x=PI/2}
  ARM[s]={a,u,f,h,hands,hold:G(h,0,-.42,.22)}}
 const L1=1.12,L2=1.12,up=new V(0,1,0),tmp=new V,q=new THREE.Quaternion;
 const P={g,tilt,body,torso,hd,neck,eyes,brows,ARM,k,
  // look: open 0..1 mouth, mood, lx ly eyes, lid, by both brows up, eL eR one brow, ba worried(+) angry(-), turn nod roll of the head, lean
  set(o={}){const{open=0,mouth,round=0,lx=0,ly=0,lid=W.lid,low=.06,by=0,eL=0,eR=0,ba=0,turn=0,nod=0,roll=0,lean=0,sway=0,sq=0}=o,Ms=MOUTHS[k];
   let m=mouth||'m0';if(open>.12)m=round&&open>.3?'o':open<.34?'m1':open<.66?'m2':'m3';if(!Ms[m])m='m0';for(const n in heads)heads[n].visible=n==m;
   eyes[0].set(lx,ly,lid+(o.lidL||0),low);eyes[1].set(lx,ly,lid+(o.lidR||0),low);
   brows.forEach((b,i)=>{const s=i?1:-1,e=(by+(i?eR:eL))*.085;b.position.set(EYE[0]*s,.2+e-Math.max(0,-ba)*.045-lid*.02,.655-e*.35);b.rotation.set(0,s*.32,s*(-ba*.32+(i?eR:eL)*.1))});
   neck.rotation.set(nod,turn,-roll,'YXZ');tilt.rotation.set(lean,0,-sway);hd.scale.set(HS*(1+sq*.5),HS*(1-sq),HS*(1+sq*.5));hd.position.y=HY-sq*.8},
  // put a hand at (x,y,z) measured from the middle of the body; pole = which way the elbow points; rx ry rz turn the hand
  arm(s,x,y,z,{hand='open',pole=[s*.8,-1,-.5],rx=0,ry=0,rz=0,along=1,cup=0}={}){const A=ARM[s],S=A.a.position,T=new V(x,y,z),D=T.clone().sub(S);let d=clamp(D.length(),.35,L1+L2-.02);D.normalize();T.copy(S).addScaledVector(D,d);
   const c=(L1*L1+d*d-L2*L2)/(2*L1*d),H=Math.sqrt(Math.max(0,1-c*c))*L1,p=new V(...pole);p.addScaledVector(D,-p.dot(D)).normalize();const E=S.clone().addScaledVector(D,c*L1).addScaledVector(p,H);
   A.u.quaternion.setFromUnitVectors(tmp.set(0,-1,0),E.clone().sub(S).normalize());const fd=T.clone().sub(E).normalize();
   A.f.position.copy(E);const z0=new V(0,0,1).addScaledVector(fd,-fd.z).normalize(),y0=fd.clone().negate(),x0=new V().crossVectors(y0,z0);A.f.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x0,y0,z0));
   A.h.position.copy(T);if(cup){A.h.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(new V(0,s,0),new V(0,0,-1),new V(-s,0,0)))}else if(along)A.h.quaternion.copy(A.f.quaternion);else A.h.quaternion.identity();A.h.quaternion.multiply(q.setFromEuler(new THREE.Euler(rx,ry,rz,'YXZ')));A.hold.quaternion.copy(A.h.quaternion).invert();for(const n in A.hands)A.hands[n].visible=n==hand},
  rest(s){P.arm(s,s*1.12,-4.0,.05,{hand:'open',pole:[s,0,-.6]})}};
 // legs for full-length shots; walk(phase) swings them
 P.legs=(c='#3b4a6b',sh='#2a1a14')=>{const m=clothMat(c),k=mat(sh,{roughness:.4});P.L=[-1,1].map(s=>{const h=G(body,.42*s,-4.45,-.08);M(h,geo('leg'),m);const f=G(h,0,-2.25,0);M(f,geo('shoe'),k);return{h,f}});M(body,new THREE.SphereGeometry(.86,24,18),m,0,-4.4,-.06).scale.set(1.02,.55,.68);P.walk=(a,k=.45)=>P.L.forEach((l,i)=>{const q=Math.sin(a+i*PI)*k;l.h.rotation.x=-q;l.f.rotation.x=q*.6})};
 // sitting on a stool: thighs forward, shins down to the floor (floor = how far below the middle of the body)
 P.sit=(floor=5.55,c='#3b4a6b',sh='#e8e2d6')=>{const m=clothMat(c),k=mat(sh,{roughness:.5});for(const s of[-1,1]){const h=G(body,.46*s,-4.3,.1),t=M(h,geo('leg'),m);t.scale.y=.68;t.rotation.x=-PI/2+.08;t.rotation.z=s*.12;const n=G(h,.62*s*.3,.06,1.5),l=floor-4.3-.1;const q=M(n,geo('leg'),m);q.scale.set(.86,l/2.35,.86);const f=M(body,geo('shoe'),k,.46*s+.19*s,-floor+.2,1.6);f.scale.setScalar(1.05)}M(body,new THREE.SphereGeometry(.9,24,18),m,0,-4.35,-.02).scale.set(1.04,.5,.7);
  const w=mat('#8a5327',{roughness:.5}),g=G(body,0,-4.75,0);Cyl(g,1.0,1.0,.18,w,0,-.05,0,36);for(const[x,z]of[[-.7,-.5],[.7,-.5],[-.7,.5],[.7,.5]])Cyl(g,.07,.09,floor-4.8,w,x,-(floor-4.8)/2-.08,z,12)};
 P.set();P.rest(1);P.rest(-1);return P}
