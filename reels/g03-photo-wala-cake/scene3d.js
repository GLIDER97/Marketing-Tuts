// Case 3: डिब्बे में कोई और था. Heist style, a mystery that ends warm. Every shot is a function of time.
import{THREE,world,cam,look,shot,start,say,sfx,len,html,spot,sun,load,M,G,mat,Box,Cyl,Ball,Tube,canvas,text,glow,puff,beam,part,go,keys,mix,clamp,wob,jolt,rnd,rad,BR,PI}from'world';
import{names,eye}from'people';import*as P from'props';import{fig,label,arrow,aim,tiny,dust,heroIn,chashma,crowd,sky,chip,handAt}from'mini';
import{realCake,cutout,cakeBox,phone,picture}from'/reels/g03-photo-wala-cake/cake.js';
await Promise.all(names('vipul').map(n=>load([n])));
// ---- the timetable ----
const n1=.35,tw=n1+1.22,t2=n1+len('n1')+.2,n2=t2+.4,ty=n2+1.72,t3=n2+len('n2')+.62,n3=t3+.4,tp=n3+1.62,tg=n3+len('n3')+.05,t4=tg+1.2,t5=t4+.72+len('v1')+.72,tf=t5+1.0,t6=t5+2.75,v2=t6+.62,
 g1=v2+1.3,g2=v2+1.88,g3=v2+2.42,tl=g3+.35,tz=v2+len('v2')+.42,t7=tz+.95,v3=t7+.42,tk=v3+2.5,t8=v3+len('v3')+2.35,v4=t8+.62,t9=v4+len('v4')+.42,n4=t9+.42,END=n4+len('n4')+.3;
tiny(T=>T<t4||T>=t5&&T<t6||T>=t8);
const shock=(k,w=0)=>({aL:[mix(.3,1.45,k),mix(.15,.62,k)+w*.3,mix(.3,1.95,k)],aR:[mix(.3,1.45,k),mix(.15,.62,k)-w*.3,mix(.3,1.95,k)]});

// ==== the party room, used for 1, 2 and 8 ====
const party=(s,day)=>{const f=M(s,new THREE.PlaneGeometry(40,40),mat('#fff',{map:P.tiles(day?'#f3c592':'#b98a68',day?'#e8b27a':'#a87856',14,14,day?'#c9935c':'#7d5638'),roughness:.8}),0,0,0);f.rotation.x=-PI/2;
 const w=mat('#fff',{map:P.plaster(day?'#2fa39a':'#1d6b78',.13,3,1),roughness:.95});Box(s,24,8,.4,w,0,4,-4.4,0);Box(s,24,.5,.5,mat('#FFF4DD'),0,.25,-4.35,0);
 const q=[];for(let i=0;i<=12;i++){const x=-6+i;q.push([x,4.75-.5*Math.sin(((x+6)%4)/4*PI),-4.1])}Tube(s,q,.02,mat('#FFF4DD'),80);q.forEach(([x,y],i)=>{const t=new THREE.Shape([[-.3,0],[.3,0],[0,-.62]].map(a=>new THREE.Vector2(...a)));M(s,new THREE.ShapeGeometry(t),mat(P.PAL[i%8],{side:THREE.DoubleSide}),x,y,-4.08)});
 const cl=mat('#F5A81C',{roughness:.8});Cyl(s,2.2,2.36,1,cl,0,.5,0,64);Cyl(s,2.24,2.24,.07,mat('#FFC658',{roughness:.7}),0,1.02,0,64);
 const B=[[-3.1,2.9,-3,'#DE3526'],[-2.5,3.5,-3.4,'#19B5C4'],[3,3.1,-3,'#7C5BD6'],[2.5,3.7,-3.4,'#E0457B']].map(([x,y,z,c])=>{const g=G(s,x,y,z),b=Ball(g,.46,new THREE.MeshPhysicalMaterial({color:c,roughness:.25,clearcoat:.6}),0,0,0,24);b.scale.y=1.18;Tube(g,[[0,-.52,0],[.08,-1.2,0],[-.05,-2.4,.1]],.012,mat('#fff'),16);return g});
 const box=cakeBox(s);box.g.position.y=1.06;const ck=realCake(s,.88);
 if(day){s.background=sky('#8fd3ff','#fff0c9');sun(s,'#fff0d0',2.5,[-7,14,9],[0,1,0],1,9)}else{spot(s,'#6f94ff',2.6,[-8,10,8],[0,1,0],44,1);spot(s,'#ff9a5c',1.8,[8,8,4],[0,1,-1],44,1)}
 return{B,box,ck,key:day?null:spot(s,'#ffe2b0',7,[.6,11,2.6],[0,1,0],20,.55,1)}};
// the box bursts: lid at a, walls at b
const burst=(q,T,a,b,k=1)=>{const e=T-a,u=clamp(e/.95),sh=e<0?Math.sin(T*70)*.025*k:0;q.box.g.rotation.z=sh;q.box.lid.position.set(2.9*u*k,q.box.h+.06+(e>0?6.6*u-4.4*u*u:0),-2.2*u);q.box.lid.rotation.set(-5*u,0,-4.2*u);q.box.lid.visible=u<1;q.box.open(go(T,b,b+.34,'bounce'))};
const SEAT=[[-2.75,.7],[2.75,.7],[-2.5,-1.3],[2.5,-1.3],[-.85,-2.75],[.85,-2.75]];

// ==== 1. a stranger in the box ====
part(0,t2,()=>{const s=world('#0f1c2a',.2),q=party(s),F=crowd(s,6),D=dust(s,14,'#ffe9c4'),c=cam(24),j0=.36;
 shot(0,t2,(t,u,T)=>{burst(q,T,.1,tw);const hop=go(T,.3,.5,'out')*(1-go(T,.5,.66,'in')),lk=keys(T,[[.6,[0,0]],[.85,[-1,.1],'out'],[1.15,[-1,.1]],[1.3,[1,.1],'out'],[1.75,[1,.1]],[1.9,[0,-.1],'out'],[2.3,[0,-.1]],[2.45,[-.7,0],'out']]),sh=Math.sin(T*46)*.02*go(T,tw,tw+.2);
  q.ck.g.position.set(sh,1.1+.92*hop+(.7+.05*Math.sin(T*9))*go(T,.5,.66)*(1-go(T,tw-.05,tw+.12)),0);q.ck.set({x:lk[0],y:lk[1],lid:T>1.98&&T<2.08?1:0,m:T<tw+.3?'o':'sad',brow:1,up:1});
  F.forEach((f,i)=>{const[x,z]=SEAT[i],l=Math.hypot(x,z),a=j0+i*.018,k=go(T,a,a+.4,'line'),y=k>0&&k<1?4*k*(1-k)*1.0:0,o=.95*go(T,a,a+.4,'out'),sit=i<2?go(T,a+.34,a+.46):0;f.g.position.set(x*(1+o/l)*mix(.93,1,k),y,z*(1+o/l));f.face(-x,-z);
   const w=.12*Math.sin(T*24+i)*(1-sit);f.set({y:-.6*sit,lean:mix(.42,-.32,k),head:[mix(.25,-.1,k),0,0],...(sit?{aL:[mix(2.7,-.7,sit),.5,.1],aR:[mix(2.7,-.7,sit),.5,.1]}:shock(go(T,a,a+.12),w)),gL:[1.45*sit+.5*(k>0&&k<1),.2],gR:[1.45*sit-.3*(k>0&&k<1),.2]})});
  D(T-.12,[0,2,0],1.6);q.B.forEach((b,i)=>b.rotation.z=.08*Math.sin(T*2+i)+.3*Math.exp(-Math.max(0,T-.12)*3)*Math.sin(T*16+i));q.key.intensity=T<.1?5:T<.18?16:mix(8.5,7.5,u);
  const z=go(T,tw-.35,t2,'io'),j=jolt(T,.12,.3,.1);return[s,look(c,[mix(-.6,.3,z)+j[0],mix(11.2,7.0,z)+j[1],mix(22,14.6,z)],[0,mix(1.65,1.72,z),0],24,rad(mix(-1.5,0,z))),1.12]});
 sfx('dhoom',.02,.42);sfx('whoosh',.1,.8);sfx('thud',.78,.7);sfx('flap',tw-.02,.6)});
label('ये वो केक नहीं!',-1,t2,{size:134,top:292});say('n1',n1,'डिब्बे में...||*कोई *और *था।',{upto:t2-.02,pg:[1.47]});

// ==== 2. what was ordered, what came ====
part(t2,t3,()=>{const s=world('#0f1c2a',.24),q=party(s);q.box.lid.visible=false;q.box.open(1);q.box.g.position.x=-.62;q.ck.g.position.set(-.66,1.1,.1);const ph=phone(s,1.3),ar=G(s),sl=mat('#7C5BD6',{roughness:.7}),sk=mat('#d9a57c',{roughness:.55}),c=cam(24);ph.pic.material.color.setScalar(1.12);
 const pl=(r,l,m,x,y,z,rz=0,rx=0)=>{const o=M(ar,new THREE.CapsuleGeometry(r,l,8,16),m,x,y,z);o.rotation.set(rx,0,rz);return o};pl(.3,2.2,sl,1.98,.62,.25,.62);pl(.2,.5,sk,1.02,1.34,.12,.9);for(let i=0;i<4;i++)pl(.082,.3,sk,.55,1.5-i*.18,.16,PI/2+.1);pl(.095,.3,sk,.78,1.86,.2,.75);
 const bl=G(s,-1.62,2.3,-.9),bb=Ball(bl,.4,new THREE.MeshPhysicalMaterial({color:'#DE3526',roughness:.25,clearcoat:.6}),0,.95,0,28),st=Tube(bl,[[0,.5,0],[.06,-.2,0],[0,-1.2,0]],.014,mat('#fff'),16),gl=glow(s,'#ffd2e2',4.6,.92,2.4,-.35,0);
 shot(t2,t3,(t,u,T)=>{const i=go(T,t2+.08,t2+.42,'back'),yo=T>=ty;ph.g.position.set(mix(4.2,.9,i),1.06,.5);ph.g.rotation.set(-.1,-.16,.04*Math.sin(T*2));ar.position.set(ph.g.position.x,1.0,.52);gl.position.x=ph.g.position.x;gl.material.opacity=.5*i;
  const lk=keys(T,[[t2+.3,[0,0]],[t2+.45,[1,.12],'out'],[ty-.35,[1,.12]],[ty-.2,[-.1,-1],'out'],[ty+.7,[-.1,-1]],[ty+.85,[1,.1],'out'],[ty+1.35,[1,.1]],[ty+1.5,[0,-.75],'out']]);q.ck.set({x:lk[0],y:lk[1],lid:mix(0,.3,go(T,ty,ty+.4)),m:T<t2+.75?'o':'sad',brow:1.1,up:T<ty?1:0});const dr=go(T,ty,ty+.8);q.ck.b.scale.set(1+.05*dr,1-.09*dr,1+.05*dr);q.ck.ch.position.y=1.07;q.ck.b.rotation.z=.02*Math.sin(T*30)*(1-dr);q.ck.b.rotation.y=mix(.28,.0,dr)*go(T,t2+.3,t2+.5);
  const d=go(T,ty+.55,t3-.05,'io');bb.scale.set(1-.62*d,1.18-.72*d,1-.62*d);bb.position.set(.14*Math.sin(T*26)*d*(1-d)*3,.95-1.25*d,0);bl.rotation.z=.05*Math.sin(T*2.2);st.scale.set(1,1-.55*d,1);
  q.key.intensity=8;return[s,look(c,[mix(-.5,.15,u),mix(5.7,5.3,u),mix(16.4,15.0,u)],[.02,2.12,0],24),1.12]});
 sfx('swish',t2+.08,.9);sfx('ding',t2+.4,.5);sfx('squeak',ty+1.02,.5);sfx('wah',t3-.72,.5)});
chip('ऑर्डर',735,410,n2-.05,t3,{bg:BR.dhaniya,size:104,rot:3});chip('आया',420,640,ty-.05,t3,{bg:BR.mirch,size:112});say('n2',n2,'ऑर्डर *ये किया था।||आया... *ये।',{upto:t3-.3,pg:[1.7]});

// ==== the line-up room, used for 3 and 5 ====
const X1=-1.38,X2=1.42,lineup=s=>{const f=M(s,new THREE.PlaneGeometry(40,24),mat('#4a5568',{roughness:.6}),0,0,6);f.rotation.x=-PI/2;const t=canvas(2048,1024,(g,w,h)=>{g.fillStyle='#cfd6df';g.fillRect(0,0,w,h);const r=rnd(3);for(let i=0;i<220;i++){g.fillStyle=`rgba(${r()>.5?'255,255,255':'60,80,110'},.05)`;g.fillRect(r()*w,r()*h,r()*420,r()*120)}for(let i=1;i<6;i++){const y=h-i*h/6.4;g.fillStyle='#34435c';g.fillRect(0,y-5,w,10);for(const x of[190,1024,1858])text(g,i+' फुट',x,y-18,64,'#34435c')}});
 M(s,new THREE.PlaneGeometry(13.6,6.8),mat('#fff',{map:t,roughness:.9}),0,3.4,-1.75);Box(s,14,.35,.3,mat('#34435c'),0,.17,-1.6,0);
 const wd=mat('#fff',{map:P.wood('#9a6a3a','#5a3414',.6,.5),roughness:.7});Box(s,1.75,.74,1.5,wd,X2,.37,0,.03);for(const y of[.12,.62])Box(s,1.8,.12,1.55,mat('#7a4a22'),X2,y,0,.02);
 const no=(n,x)=>{const b=P.sign(s,.78,.78,(g,w,h)=>{g.fillStyle='#FFC21A';g.fillRect(0,0,w,h);text(g,n,w/2,h*.84,170,'#2A120E')},{d:.07,edge:'#2A120E'});b.position.set(x,.42,.98);b.rotation.x=-.18;return b};const N=[no('1',X1),no('2',X2)];
 const cut=cutout(s,1.06);cut.g.position.set(X1,.02,0);const ck=realCake(s,1);ck.g.position.set(X2,.76,0);const F=crowd(s,4,1);
 const L=[[X1,'#fff3da'],[X2,'#fff3da']].map(([x,q])=>spot(s,q,0,[x,12,2.4],[x,0,.1],13,.5,1));spot(s,'#7fa2ff',2.3,[-7,9,9],[0,1,0],46,1);return{cut,ck,F,L,N}};
const PX=[-2.45,-.55,.3,2.5],PZ=2.75;
// ==== 3. who is the liar? ====
part(t3,t4,()=>{const s=world('#0b111b',.16),q=lineup(s),c=cam(24);
 shot(t3,t4,(t,u,T)=>{const on=T<t3+.1?0:T<t3+.16?1:T<t3+.24?.2:1,g=(T-tg)/.4,al=T<tg?[1,1]:g<1?[1,.16]:g<2?[.16,1]:[1,1];q.L.forEach((l,i)=>l.intensity=9*on*al[i]);q.cut.f.material.color.setScalar(mix(.12,1,on*al[0]));
  const sh=Math.sin(T*44)*.028,p=go(T,tp,tp+.14,'back'),dn=T>tp;q.ck.b.position.x=sh;q.ck.b.rotation.z=sh*.8;const lk=keys(T,[[t3+.5,[-1,.2]],[t3+1.1,[-1,.2]],[t3+1.25,[.3,.1],'out'],[tp,[.3,.1]],[tp+.12,[-.3,-.5],'out']]);q.ck.set({x:lk[0],y:lk[1],lid:dn?mix(0,1.02,go(T,tg+.1,tg+.3)):0,m:'sad',brow:1.2,up:dn?0:1});
  const cr=T-(tp+.25);q.ck.ch.position.set(cr>0?.0:.0,1.07,cr>0?Math.min(.62,cr*1.1):0);q.ck.ch.position.y=1.07-(cr>.56?0:0);q.ck.ch.rotation.x=cr>0?Math.min(.62,cr*1.1)*5:0;
  q.F.forEach((f,i)=>{const e=go(T,tp+i*.03,tp+.13+i*.03,'back');f.g.position.set(PX[i],0,PZ);const dx=X2-PX[i],dz=-PZ;f.face(mix(i%2?.4:-.4,dx,e),dz);f.set({lean:.1+.12*e,head:[-.05,(1-e)*.5*Math.sin(T*3+i*2),0],aL:[.2,.15,.3],aR:[.2,.15,.3],[i==3?'aR':i?'aL':'none']:[mix(.3,1.95,e),.5*e,.2*(1-e)]})});
  return[s,look(c,[mix(-.7,.5,u),mix(12.4,11.9,u),mix(21.6,20.4,u)],[.02,1.12,0],24),1.08]});
 sfx('lampclick',t3+.1,1.0);sfx('tubelight',t3+.1,.4);sfx('swish',tp-.04,.7);[0,1,2].forEach(i=>sfx('tick',tg+i*.4,1.7));sfx('heart',tg+.02,.8);sfx('heart',tg+.62,.8)});
// the witness glass in front of the room
html(`<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px"><path d="M-60 900L520 0H700L-60 1180Z" fill="#fff" opacity=".07"/><path d="M620 1920L1140 1110V1290L735 1920Z" fill="#fff" opacity=".06"/><rect x="9" y="9" width="1062" height="1902" fill="none" stroke="#0a0e15" stroke-width="46"/><rect x="34" y="34" width="1012" height="1852" fill="none" stroke="#aebdd4" stroke-opacity=".4" stroke-width="4"/></svg>`,(n,T)=>n.style.display=T>=t3&&T<t4?'block':'none');
label('झूठा कौन? 1 या 2',n3+.85,t4,{size:122,top:292});say('n3',n3,'आप *गवाह हो।||इनमें *झूठा कौन है?',{upto:tg+.1,pg:[1.2]});

// ==== 4. the detective ====
heroIn(t4,t5,'v1','झूठा...||*नंबर *एक है।',[1.23]);

// ==== 5. a little wind ====
part(t5,t6,()=>{const s=world('#0b111b',.2),q=lineup(s),c=cam(24),D=dust(s,16,'#cdd6e4'),w=[0,1,2].map(i=>{const t=Tube(s,[[-1.4,0,0],[-.5,.12,0],[.4,-.05,0],[1.2,.1,0]],.022,new THREE.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.6}),24,0);t.castShadow=false;return t});q.N[0].visible=false;spot(s,'#fff3da',4.5,[-1,15,6],[-.7,0,2.2],17,.7);
 shot(t5,t6,(t,u,T)=>{const e=T-tf,wb=go(T,t5+.3,tf)*(1-go(T,tf,tf+.1)),f=e<0?0:go(T,tf,tf+.52,'in');q.L.forEach(l=>l.intensity=9);q.cut.g.rotation.x=.05*Math.sin(T*19)*wb+PI/2*f+(e>.52?-.05*Math.abs(Math.sin((e-.52)*16))*Math.exp(-(e-.52)*7):0);q.cut.g.position.set(X1,.03+.02*f,0);
  w.forEach((o,i)=>{const k=clamp((T-t5-.22-i*.13)/.62);o.visible=k>0&&k<1;o.position.set(mix(-1.2,1.0,k)+X1,1.1+i*.95,mix(-1.0,.9,k));o.material.opacity=.75*Math.sin(k*PI)});
  const op=go(T,tf+.78,tf+1.25);q.ck.set({x:-1*go(T,tf+.8,tf+1),y:mix(0,-.45,go(T,tf+.8,tf+1)),lid:mix(1.02,0,op),m:e>1.0?'o':'sad',brow:mix(1.2,.5,op),up:op});q.ck.b.position.x=Math.sin(T*44)*.022*(1-op);q.ck.ch.position.z=.62;
  q.F.forEach((o,i)=>{const b=go(T,tf+.06,tf+.4,'out'),[x,z]=[[-3.05,4.4],[-.1,5.2],[1.1,5.0],[2.85,4.0]][i],hp=go(T,tf+.5,tf+.62)*(1-go(T,tf+.62,tf+.78));o.g.position.set(mix(PX[i],x,b),.4*hp,mix(PZ,z,b));o.face(mix(X2-PX[i],X1-x,b),-PZ-b*2);const k=go(T,tf+.05,tf+.25);o.set({lean:mix(.2,-.12,k),head:[mix(-.05,.35,k),0,0],aL:[mix(i%3?1.95:.2,1.45,k),mix(i%3?.5:.15,.62,k),1.95*k],aR:[mix(i==3?1.95:.2,1.45,k),mix(i==3?.5:.15,.62,k),1.95*k]})});D(T-tf-.5,[X1,0,1.9],1.9);
  const z=go(T,tf+.1,tf+.75),j=jolt(T,tf+.52,.35,.13);return[s,look(c,[mix(-.5,-.2,z)+j[0],mix(11.6,18.6,z)+j[1],mix(20.0,14.6,z)],[mix(-.2,.02,z),mix(1.12,.45,z),mix(0,1.0,z)],24),1.1]});
 sfx('leaves',t5+.24,.9);sfx('squeak',t5+.55,.5);sfx('squeak',t5+.8,.6);sfx('swish',tf+.1,.8);sfx('thud',tf+.5,1.7);sfx('poof',tf+.52,.9);sfx('ding',tf+1.1,.5)});
label('ये तो फ़ोटो है!',tf+.62,t6,{size:134,top:292});

// ==== 6. through the customer's glasses ====
part(t6,t7,()=>{const s=world('#ffe2b0',.55);s.background=sky('#ffe9c0','#f7b98a');const f=M(s,new THREE.PlaneGeometry(40,30),mat('#fff',{map:P.plaster('#f2b98a',.08,4,4),roughness:.9}),0,0,0);f.rotation.x=-PI/2;Box(s,30,12,.3,mat('#fff',{map:P.plaster('#ffdca8',.08,3,1),roughness:.95}),0,6,-3.4,0);sun(s,'#fff0d4',2.4,[-6,12,9],[0,1,0],1,9);
 Cyl(s,.2,.62,1.15,mat('#19998f',{roughness:.4}),.45,.57,0,40);Cyl(s,1.35,1.2,.13,mat('#FFF4DD',{roughness:.35}),.45,1.2,0,56);const ck=realCake(s,1);ck.g.position.set(.45,1.27,0);const cut=cutout(s,1),me=fig(s,'#2f8fd8',{pants:'#2b3350'});const hr=[0,1,2].map(i=>{const t=canvas(128,128,(g,w)=>{g.fillStyle='#DE3526';g.beginPath();g.moveTo(64,112);g.bezierCurveTo(-20,50,24,2,64,36);g.bezierCurveTo(104,2,148,50,64,112);g.fill()}),m=new THREE.Sprite(new THREE.SpriteMaterial({map:t,transparent:true,toneMapped:false}));s.add(m);return m}),c=cam(24),D=dust(s,12,'#fff3d8');
 shot(t6,t7,(t,u,T)=>{const st=(a)=>go(T,a,a+.2,'back'),out=go(T,tz,tz+.3,'in'),bk=go(T,tz+.16,tz+.42,'back'),q=st(g1),r=st(g2),v=st(g3);
  cut.g.visible=T>g1-.05;cut.g.scale.setScalar(.72+.36*r+.42*v);cut.g.position.set(mix(5.6,.55,go(T,g1-.04,g1+.2,'out'))+7*out,.0,-1.35);cut.g.rotation.z=.03*Math.sin(T*3)-.25*out;
  const k=mix(1.28-.4*q-.38*r-.27*v,1.3,bk);ck.g.scale.setScalar(k);const sad=T>g1&&T<tz+.2;ck.b.rotation.z=sad?.015*Math.sin(T*38):.05*Math.sin(T*3.2);ck.set({x:sad?0:-.55*(1-go(T,g1-.1,g1)),y:sad?.55:.0,m:sad?(T>g2?'sad':'o'):'smile',brow:sad?1.1:-.1,lid:0,low:sad?0:.25,up:1});
  const lv=go(T,tl,tl+.75,'line'),cm=go(T,tz+.2,tz+.62,'out'),x=mix(mix(-1.38,-4.6,lv),-1.38,cm),wk=lv>0&&lv<1||cm>0&&cm<1;me.g.position.set(x,0,1.15);if(wk){me.g.rotation.y=cm>0?PI/2:-PI/2;me.walk(T*17,.95,{head:[cm>0?0:.35,0,0]})}else{me.face(1.7,-1.0);const up=T>g1&&T<tl;const hp=!up?.22*Math.abs(Math.sin(T*9)):0;me.set({y:hp,lean:up?-.1:.12,head:[up?-.25-.12*r:.02,up&&T>g3?.5*Math.sin(T*18):0,0],aL:up?[.2,.12,.2]:[2.3,.35,.9],aR:up?[.2,.12,.2]:[2.3,.35,.9]})}
  hr.forEach((m,i)=>{const e=((T-t6)*1.1+i*.33)%1,o=(T<g1-.05||T>tz+.5)?1:0;m.visible=!!o;m.position.set(.45+(i-1)*.85,2.9+1.0*e,.4);m.scale.setScalar(.34*Math.sin(e*PI)+.02);m.material.opacity=Math.sin(e*PI)});D(T-tz-.2,[.45,1.3,0],1.3);
  const z=go(T,g1-.1,g3+.2);return[s,look(c,[mix(.7,.1,z),mix(6.2,5.8,z),mix(17.2,20.4,z)],[mix(.0,-.02,z),mix(1.75,2.05,z),0],24),1.02]});
 sfx('swish',g1-.06,.7);sfx('zip',g2,.45);sfx('zip',g3,.45);sfx('step',tl+.2,.5);sfx('step',tl+.45,.5);sfx('whoosh',tz,.7);sfx('pop',tz+.2,1);sfx('chime',tz+.26,.7)});
chashma(t6,t7);say('v2',v2,'केक *वही है...||*झूठी *फ़ोटो *ने||छोटा कर दिया।',{top:1372,size:88,upto:tz-.02,pg:[1.33,2.24]});

// ==== 7. its own photo, near a window ====
part(t7,t8,()=>{const s=world('#26303f',.26),f=M(s,new THREE.PlaneGeometry(30,24),mat('#fff',{map:P.tiles('#c9a889','#b9967a',12,10,'#86684f'),roughness:.75}),0,0,4);f.rotation.x=-PI/2;const w=mat('#fff',{map:P.plaster('#3f7f86',.12,3,1),roughness:.95});Box(s,20,2.0,.3,w,0,1.0,-1.9,0);Box(s,20,3.2,.3,w,0,6.35,-1.9,0);Box(s,1.4,3,.3,w,-3.7,3.4,-1.9,0);Box(s,9,3,.3,w,4.9,3.4,-1.9,0);
 M(s,new THREE.PlaneGeometry(5,4),new THREE.MeshBasicMaterial({map:sky('#5fb4ea','#c9ebff')}),-1.4,3.4,-2.6,0);const fr=mat('#FFF4DD');for(const x of[-2.95,-1.3,.35])Box(s,.14,2.9,.2,fr,x,3.35,-1.8,.01);for(const y of[1.95,3.35,4.75])Box(s,3.5,.14,.22,fr,-1.3,y,-1.8,.01);for(const x of[-3.35,.75])for(let i=0;i<3;i++)Cyl(s,.16,.19,3.3,mat('#F5A81C'),x+(i-1)*.22,3.3,-1.6+(i%2)*.08,14);
 Box(s,4.2,1.15,1.1,mat('#8a5327'),3.6,.57,-1.1,.03);Box(s,4.4,.12,1.3,mat('#FFF4DD'),3.6,1.2,-1.1,.03);for(let i=0;i<3;i++)Cyl(s,.3,.24,.42,mat(P.PAL[i+1]),2.4+i*.85,1.47,-1.1,24);
 const key=spot(s,'#ffe3ad',0,[-6.5,9.5,6],[-.6,1.8,.4],30,.7,1),am=spot(s,'#8fb2ff',1.5,[5,9,10],[0,1.5,0],46,1),bm=beam(s,'#ffe9b0',.6,2.6,8,.0);bm.position.set(-2.6,6.6,-1.2);bm.rotation.set(-.32,0,.4);const b=fig(s,'#E8743B',{skin:'#a86a42',hair:'bun',pants:'#5a2147',s:1.12});Box(b.tor,.56,.8,.05,mat('#FFF4DD'),0,.3,.23,.03);Box(b.tor,.3,.24,.05,mat('#F5A81C'),0,.2,.255,.02);
 const ph=G(s);Box(ph,.3,.56,.05,mat('#17181f'),0,0,0,.03);const ck=realCake(s,.62),gl=glow(s,'#ffe7a8',4.2,0,0,0,0),c=cam(24);
 shot(t7,t8,(t,u,T)=>{c.clearViewOffset();const a=go(T,t7,v3+.55,'line'),lt=go(T,v3+.3,v3+.95),up=go(T,v3+1.12,v3+1.5,'back'),pc=go(T,v3+1.85,v3+2.2,'back'),card=T>=tk,sm=T>v3+1.75;
  b.g.position.set(mix(2.15,.62,a),0,.55);b.g.rotation.y=a<1?mix(-PI/2,-PI/2+.3,a):mix(-PI/2+.3,-.12,go(T,v3+.55,v3+.85));const carry=[1.25,-.08,.5];if(a<1)b.walk(T*15,.75,{aL:carry,aR:carry});else b.set({head:[mix(.15,-.05,up),-.55*up,0],lean:-.04*up,aL:up>0?[mix(1.25,1.95,up),mix(-.08,.95,up),mix(.5,.1,up)]:carry,aR:up>0?[mix(1.25,mix(.3,1.5,pc),up),mix(-.08,mix(.15,-.2,pc),up),mix(.5,mix(.3,1.0,pc),up)]:carry});
  const h1=handAt(b,-1,.46),h2=handAt(b,1,.46),mid=h1.clone().lerp(h2,.5);ck.g.position.lerpVectors(mid,h1,up);ck.g.position.y+=.06+.02*Math.sin(T*3);ck.g.rotation.y=mix(-.55,.12,go(T,v3+.6,v3+1.1));ck.b.rotation.z=sm?.045*Math.sin(T*4):0;
  ck.set({x:sm?(card?.1:.6):keys(T,[[v3,[0]],[v3+.6,[-1]],[v3+1.2,[-.6]]])[0]??0,y:sm?0:.35*lt,lid:card&&(T-tk)%1.5>1.36?1:0,low:sm?.28:0,m:sm?'smile':lt>.6?'o':'sad',brow:sm?-.15:mix(1.1,.2,lt),up:1});
  ph.visible=pc>.05;ph.position.copy(h2);ph.position.y+=.2;ph.lookAt(ck.g.position.x,ck.g.position.y+.3,ck.g.position.z);key.intensity=11*lt;am.intensity=mix(2.6,1.3,lt);bm.material.uniforms.o.value=.34*lt;gl.position.set(ck.g.position.x,ck.g.position.y+.4,ck.g.position.z-.6);gl.material.opacity=sm?.35:0;
  if(card){const p=ck.g.position;look(c,[p.x+.3,p.y+3.0,p.z+12.4],[p.x+.06,p.y+.34,p.z],24);c.setViewOffset(1080,1920,540-263,960-716,1080,1920)}else{const z=go(T,v3+.7,tk);look(c,[mix(.9,.1,z),mix(6.6,5.3,z),mix(18.0,14.0,z)],[mix(.35,-.05,z),mix(1.75,1.62,z),0],24)}return[s,c,1.08]});
 sfx('step',t7+.12,.7);sfx('step',t7+.36,.7);sfx('birds',v3-.1,.45);sfx('camera',tk-.02,1);sfx('chime',tk+.25,.8)});
html(`<div style="position:absolute;inset:0;background:#fff"></div>`,(n,T)=>{const e=T-tk;n.style.display=e>-.04&&e<.3?'block':'none';n.style.opacity=e<0?1:1-e/.3});
const row=(i,t)=>`<div class="r" style="position:absolute;left:396px;top:${192+i*160}px;display:flex;align-items:center;gap:18px;white-space:nowrap"><span style="font:800 66px/92px B;width:88px;height:88px;border-radius:50%;background:#F5A81C;color:#2A120E;text-align:center">${i+1}</span><span style="font:800 62px/1 B;color:#2A120E;padding-top:14px">${t}</span></div>`;
html(`<div style="position:absolute;left:62px;top:288px;width:900px;height:1000px;border-radius:42px;box-shadow:0 0 0 2000px rgba(24,10,8,.5),0 24px 50px rgba(0,0,0,.5)"><div style="position:absolute;inset:0;border-radius:42px;overflow:hidden"><div style="position:absolute;left:36px;top:178px;width:330px;height:500px;border-radius:26px;box-shadow:0 0 0 2000px #FFF4DD"></div></div>
 <div style="position:absolute;left:0;right:0;top:42px;text-align:center;font:400 112px/1 Y;color:#DE3526">खिड़की वाली फ़ोटो</div>${row(0,'खिड़की के पास')}${row(1,'हाथ में')}${row(2,'अपना माल')}
 <div style="position:absolute;left:36px;right:36px;top:712px;height:252px;border-radius:26px;background:#0E8A63;color:#fff;font:800 64px/1.2 B;text-align:center;padding-top:22px"><div style="font-size:44px;color:#FFD98A;line-height:1.25;margin-top:-6px">फ़ोटो के साथ लिखो</div>हमने बनाया है। जो दिख<br>रहा है, वही मिलेगा।</div></div>`,(n,T)=>{const e=T-tk;n.style.display=e>=0&&T<t8?'block':'none';if(e<0)return;n.style.transform=`rotate(${mix(-5,-1,go(T,tk,tk+.3,'out'))}deg) scale(${mix(1.12,1,go(T,tk,tk+.3,'back'))})`;[...n.querySelectorAll('.r')].forEach((r,i)=>{const q=go(T,tk+.25+i*.16,tk+.45+i*.16,'back');r.style.opacity=clamp(q*2);r.style.transform=`translateX(${(1-q)*60}px)`})});
say('v3',v3,'*खिड़की के पास जाओ।||माल *हाथ में लो।||*अपनी फ़ोटो लगाओ।',{top:1322,size:88,upto:v3+len('v3')+.2,pg:[1.23,2.43]});

chip(`<svg viewBox="0 0 24 30" style="width:.62em;height:.78em;vertical-align:.02em;margin-right:.3em"><path d="M3 2H21V27L12 19.5L3 27Z" fill="#2A120E"/></svg>सेव कर लो`,512,1330,v3+len('v3')+.3,t8,{bg:BR.haldi,fg:BR.chai,size:92,rot:-1});sfx('pop',v3+len('v3')+.32,.5);

// ==== 8. the same box, the same jump, but joy ====
const tj=t8+.14,tu=t8+.5;
part(t8,t9,()=>{const s=world('#8fd3ff',.5),q=party(s,1),F=crowd(s,6),c=cam(24),cf=[...Array(80)].map((_,i)=>{const r=rnd(i+3),m=M(s,new THREE.PlaneGeometry(.2,.13),mat(P.PAL[i%8],{side:THREE.DoubleSide}),0,0,0,0);m.v=[(r()-.5)*8,r()*8,(r()-.5)*7,r()*6,2+r()*2];return m});
 shot(t8,t9,(t,u,T)=>{burst(q,T,tj,tj+.12,.95);const l=go(T,tu+.1,tu+.55,'back'),b=Math.abs(Math.sin((T-tu)*8.2))*l;q.ck.g.position.set(0,1.1+1.62*l+.28*b,2.55*l);q.ck.g.scale.setScalar(.88+.22*l);q.ck.b.rotation.z=.09*Math.sin((T-tu)*8.2)*l;q.ck.set({x:.5*Math.sin(T*4),m:'smile',brow:-.15,low:.3,up:1});
  F.forEach((f,i)=>{const[x,z]=SEAT[i],a=tj+.2+i*.02,k=go(T,a,a+.12),w=Math.sin(T*13+i),cr=i<2;const cx=cr?mix(x,Math.sign(x)*1.02,l):x,cz=cr?mix(z,2.6,l):z;f.g.position.set(cx,.62*Math.abs(Math.sin((T-a)*(cr?8.2:7.4+i*.2)))*k*(cr?1-.55*l:1),cz);cr?f.g.rotation.y=mix(x>0?-1.3:1.3,x>0?-.35:.35,l):f.face(-x,-z*.3+1.2);f.set({lean:mix(.35,-.08,k),head:[-.12*k,.2*w,0],aL:[mix(.4,2.85,k),cr?mix(.4,x<0?-.42:.42,l):.42+.18*w,.1],aR:[mix(.4,2.85,k),cr?mix(.4,x<0?.42:-.42,l):.42-.18*w,.1],gL:[.45*w*k,.2],gR:[-.45*w*k,.2]})});
  cf.forEach(m=>{const[a,y,z,r,v]=m.v,e=T-tj;m.visible=e>.05;m.position.set(a*Math.min(1,.3+e*1.6)+.3*Math.sin(T*2+r),((y+4-e*v)%8+8)%8+.3,z);m.rotation.set(T*5+r,T*4+r,r)});q.B.forEach((o,i)=>{o.position.y+=0;o.rotation.z=.14*Math.sin(T*4+i)});
  return[s,look(c,[mix(-.9,.6,u),8.6,mix(22.4,20.6,u)],[0,2.05,.6],24),1]});sfx('pop',tj,1);sfx('success',tj+.18,.8);sfx('stamp',v4-.1,.6)});
html(`<div style="position:absolute;left:220px;top:292px;width:640px;text-align:center;font:400 170px/1 Y;color:#0E8A63;border:18px solid #0E8A63;border-radius:26px;padding:52px 0 4px;background:rgba(255,244,221,.95);box-shadow:inset 0 0 0 9px #FFF4DD,inset 0 0 0 15px #0E8A63,0 20px 40px rgba(0,0,0,.25)">केस बंद</div>`,(n,T)=>{const on=T>=v4-.2&&T<t9;n.style.display=on?'block':'none';n.style.transform=`rotate(-5deg) scale(${mix(2.2,1,go(T,v4-.2,v4-.07,'in'))})`;n.style.opacity=go(T,v4-.2,v4-.12)});say('v4',v4,'',{cap:0});

// ==== 9. the sofa ====
const ta=t9+.12,tb=t9+.5,ts=n4+1.3;
part(t9,END,()=>{const s=world('#1a1420',.24),f=M(s,new THREE.PlaneGeometry(40,40),mat('#fff',{map:P.wood('#a96f3e','#6e4220',6,6),roughness:.6}),0,0,0);f.rotation.x=-PI/2;Box(s,24,8,.4,mat('#fff',{map:P.plaster('#7a3f58',.13,3,1),roughness:.95}),0,4,-4.6,0);Box(s,24,.5,.5,mat('#FFF4DD'),0,.25,-4.55,0);const rg=Cyl(s,3.3,3.3,.04,mat('#19998f',{roughness:.95}),0,.02,.2,64);Cyl(s,2.8,2.8,.05,mat('#F5A81C',{roughness:.95}),0,.022,.2,64);Cyl(s,2.6,2.6,.055,mat('#19998f',{roughness:.95}),0,.024,.2,64);
 const pf=P.sign(s,2.1,1.5,(g,w,h)=>{g.fillStyle='#ffe2a8';g.fillRect(0,0,w,h);g.fillStyle='#E8743B';g.beginPath();g.arc(w*.7,h*.36,52,0,7);g.fill();g.fillStyle='#0E8A63';g.beginPath();g.moveTo(0,h);g.lineTo(w*.35,h*.42);g.lineTo(w*.65,h);g.fill();g.fillStyle='#2f8fd8';g.beginPath();g.moveTo(w*.4,h);g.lineTo(w*.72,h*.56);g.lineTo(w,h);g.fill()});pf.position.set(-2.1,3.9,-4.3);Cyl(s,.05,.05,3.4,mat('#2A120E'),2.9,1.7,-3.4,10);M(s,new THREE.CylinderGeometry(.35,.7,.7,24,1,true),new THREE.MeshStandardMaterial({color:'#ffe2a0',emissive:'#ffb84a',emissiveIntensity:1,side:THREE.DoubleSide}),2.9,3.6,-3.4,0);glow(s,'#ffc46a',5,2.9,3.5,-3.2,.5);
 const key=spot(s,'#ffe2b0',7,[.8,12,4],[0,0,0],24,.6,1);spot(s,'#8f9cff',2,[-8,9,8],[0,1,0],46,1);const box=cakeBox(s,3.0,1.9);box.g.position.y=.05;const so=G(s,0,.1,0),sm=mat('#DE3526',{roughness:.65}),dm=mat('#b5231a',{roughness:.7});Box(so,.92,.2,.44,sm,0,.17,0,.06);Box(so,.92,.46,.16,sm,0,.34,-.2,.07);for(const x of[-.45,.45])Box(so,.15,.34,.46,dm,x,.25,0,.06);for(const x of[-.36,.36])for(const z of[-.14,.14])Cyl(so,.03,.02,.09,mat('#2A120E'),x,.045,z,8);
 so.rotation.y=.62;const E=[-1,1].map(k=>eye(so,k*.15,.42,-.06,.115,'#DE3526','#1c1012'));const m=fig(s,'#2f8fd8',{}),w=fig(s,'#E0457B',{skin:'#a86a42',hair:'bun',pants:'#5a2147'}),D=dust(s,16,'#ffe9c4'),c=cam(24);
 shot(t9,END,(t,u,T)=>{const e=T-ta,k=clamp(e/.95),sq=go(T,ts+.32,ts+.42,'out'),z=go(T,tb,ts,'io');box.g.rotation.z=e<0?Math.sin(T*70)*.02:0;box.lid.position.set(-3.4*k,box.h+.06+(e>0?7.4*k-4.4*k*k:0),-2.5*k);box.lid.rotation.set(-4*k,0,4*k);box.lid.visible=k<1;box.open(go(T,tb-.12,tb+.24,'bounce'));
  so.scale.set(1.25*(1+.14*sq),1.25*(1-.4*sq),1.25*(1+.1*sq));const lk=keys(T,[[tb+.2,[0,.2]],[tb+.5,[1,.5],'out'],[ts-.1,[1,.5]],[ts+.1,[0,.9],'out']]);E.forEach(q=>q.set(lk[0],lk[1],sq>.5?.55:0,0));
  const jp=go(T,ta+.2,ta+.55,'line'),hy=jp>0&&jp<1?4*jp*(1-jp)*.8:0,wk=go(T,tb+.75,ts,'line'),st=go(T,ts+.05,ts+.36,'in');m.g.position.set(mix(mix(2.0,2.5,jp),.42,wk)-.24*st,hy,mix(mix(1.5,1.9,jp),.62,wk)-.32*st);if(wk>0&&wk<1){m.face(-2.5,-1.3);m.walk(T*15,.8)}else if(wk<1){m.face(-2,-1.5);m.set({lean:mix(.35,-.2,jp),head:[.2,0,0],...shock(go(T,ta+.18,ta+.3),.1*Math.sin(T*22))})}else{const tr=go(T,ts,ts+.12);m.g.rotation.y=mix(-2.2,.62,tr);m.set({y:-.36*st+.05*Math.exp(-Math.max(0,T-ts-.36)*8)*Math.sin((T-ts)*30),lean:mix(.35,-.1,st)*tr,head:[.25*st,st>.9?.35*Math.sin((T-ts)*5):0,0],aL:[mix(-.3,.35,st),.3,.4],aR:[mix(-.3,.35,st),.3,.4],gL:[1.4*st,.25*st],gR:[1.4*st,.25*st]})}
  w.g.position.set(mix(mix(-2.1,-2.55,jp),-1.5,wk),hy,mix(mix(1.2,1.4,jp),-.5,wk));w.face(2,mix(-1.1,.9,wk));w.set({lean:mix(.35,-.15,jp),head:[.2,st>.8?.4*Math.sin(T*14):0,0],...shock(go(T,ta+.18,ta+.3)*(1-.0*st),.1*Math.sin(T*20))});D(T-ta-.02,[0,1.6,0],1.8);
  key.intensity=T<ta+.08&&T>ta?14:7.5;const j=jolt(T,ts+.34,.25,.08);return[s,look(c,[mix(.8,-1.6,z)+j[0],mix(11.4,8.2,z)+j[1],mix(22,17.4,z)],[mix(0,.05,z),mix(1.6,.62,z),0],24),1.1]});
 sfx('whoosh',ta,.8);sfx('thud',ta+.58,.5);sfx('flap',tb-.1,.5);sfx('squeak',ts+.34,.9)});
label('ये वो सोफ़ा नहीं!',ta+.3,END,{size:128,top:292});say('n4',n4,'डिब्बे में...||*कोई *और *था।',{upto:END,pg:[1.27]});

window.MARK={n1,tw,t2,n2,ty,t3,n3,tp,tg,t4,t5,tf,t6,v2,g1,g2,g3,tl,tz,t7,v3,tk,t8,v4,t9,n4,ts,END};
start(END);
