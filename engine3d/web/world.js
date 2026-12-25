// The 3D stage: renderer, light helpers, materials, the clock, captions, voices and effects.
import*as THREE from'three';import{RoomEnvironment}from'three/addons/environments/RoomEnvironment.js';import{RoundedBoxGeometry}from'three/addons/geometries/RoundedBoxGeometry.js';
export{THREE};
export const Q=new URLSearchParams(location.search),W=+(Q.get('w')||1080),H=+(Q.get('h')||1920),SCALE=+(Q.get('scale')||1);
export const BR={haldi:'#F5A81C',chai:'#2A120E',malai:'#FFF4DD',mirch:'#DE3526',dhaniya:'#0E8A63'};
// ---- numbers ----
export const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),mix=(a,b,t)=>a+(b-a)*t,PI=Math.PI,rad=d=>d*PI/180;
export const E={line:t=>t,io:t=>t*t*(3-2*t),out:t=>1-(1-t)**3,in:t=>t**3,back:t=>1+2.7*(t-1)**3+1.7*(t-1)**2,elastic:t=>t<=0?0:t>=1?1:1+2**(-9*t)*Math.sin((t*8-.75)*2.094),bounce:t=>{const n=7.56,d=2.75;return t<1/d?n*t*t:t<2/d?n*(t-=1.5/d)*t+.75:t<2.5/d?n*(t-=2.25/d)*t+.9375:n*(t-=2.625/d)*t+.984}};
export const go=(t,a,b,e='io')=>E[e](clamp((t-a)/((b-a)||1e-6)));                 // 0 -> 1 between seconds a and b
export const keys=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const[a,v]=k[i-1],[b,w,e='io']=k[i],u=E[e]((t-a)/(b-a));return Array.isArray(v)?v.map((q,j)=>mix(q,w[j],u)):mix(v,w,u)}return k[k.length-1][1]};
export const rnd=s=>{let i=s*7919+13;return()=>(i=(i*16807)%2147483647)/2147483647};
export const wob=(t,s=0)=>Math.sin(t*1.7+s)*.5+Math.sin(t*2.9+s*2.3)*.3+Math.sin(t*4.7+s*4.1)*.2;   // gentle life
// ---- renderer ----
export const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});
R.setPixelRatio(SCALE);R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NeutralToneMapping;R.outputColorSpace=THREE.SRGBColorSpace;
document.getElementById('st').prepend(R.domElement);R.domElement.style.cssText=`position:absolute;inset:0;width:${W}px;height:${H}px`;
const pm=new THREE.PMREMGenerator(R);export const ENVMAP=pm.fromScene(new RoomEnvironment(),.04).texture;
// ---- making things ----
export const C=h=>new THREE.Color(h);
export const mat=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.7,metalness:0,...o});
export const G=(p,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p&&p.add(g);return g};
export const M=(p,geo,m,x=0,y=0,z=0,sh=1)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.castShadow=!!(sh&1);o.receiveShadow=true;p&&p.add(o);return o};
export const Box=(p,w,h,d,m,x,y,z,r=.03,sh=1)=>M(p,r?new RoundedBoxGeometry(w,h,d,2,Math.min(r,w/2.01,h/2.01,d/2.01)):new THREE.BoxGeometry(w,h,d),m,x,y,z,sh);
export const Cyl=(p,a,b,h,m,x,y,z,n=32,sh=1)=>M(p,new THREE.CylinderGeometry(a,b,h,n),m,x,y,z,sh);
export const Ball=(p,r,m,x,y,z,n=24,sh=1)=>M(p,new THREE.SphereGeometry(r,n,Math.ceil(n*.7)),m,x,y,z,sh);
export const Tube=(p,pts,r,m,n=40,sh=1)=>M(p,new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(q=>new THREE.Vector3(...q))),n,r,10),m,0,0,0,sh);
export const canvas=(w,h,draw)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');draw(g,w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;t.redraw=f=>{g.clearRect(0,0,w,h);f(g,w,h);t.needsUpdate=true};return t};
export const text=(g,s,x,y,size,color,{font='B',align='center',weight=800,stroke,sw=0,rot=0}={})=>{g.save();g.translate(x,y);g.rotate(rot);g.font=`${font=='B'?weight:400} ${size}px ${font}`;g.textAlign=align;g.textBaseline='alphabetic';g.lineJoin='round';if(stroke){g.lineWidth=sw;g.strokeStyle=stroke;g.strokeText(s,0,0)}g.fillStyle=color;g.fillText(s,0,0);g.restore()};
const soft=canvas(256,256,(g,w)=>{const r=g.createRadialGradient(w/2,w/2,0,w/2,w/2,w/2);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,255,255,.55)');r.addColorStop(.6,'rgba(255,255,255,.12)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,w,w)});
export const glow=(p,c,s,x=0,y=0,z=0,o=1)=>{const m=new THREE.Sprite(new THREE.SpriteMaterial({map:soft,color:c,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false,toneMapped:false}));m.scale.set(s,s,1);m.position.set(x,y,z);p&&p.add(m);return m};
export const puff=(p,c,s,x=0,y=0,z=0,o=1)=>{const m=new THREE.Sprite(new THREE.SpriteMaterial({map:soft,color:c,transparent:true,opacity:o,depthWrite:false}));m.scale.set(s,s,1);m.position.set(x,y,z);p&&p.add(m);return m};
// dark patch where something touches the floor
export const pool=(p,w,d,x,y,z,o=.6)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,d),new THREE.MeshBasicMaterial({map:soft,color:0,transparent:true,opacity:o,depthWrite:false}));m.rotation.x=-PI/2;m.position.set(x,y+.012,z);m.renderOrder=1;p&&p.add(m);return m};
// a visible cone of light
const beamTex=canvas(64,256,(g,w,h)=>{const r=g.createLinearGradient(0,0,0,h);r.addColorStop(0,'rgba(255,255,255,.9)');r.addColorStop(.5,'rgba(255,255,255,.28)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,w,h)});
export const beam=(p,c,r1,r2,len,o=.3)=>{const m=new THREE.ShaderMaterial({uniforms:{c:{value:C(c)},o:{value:o},map:{value:beamTex}},transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,
 vertexShader:'varying vec2 u;varying vec3 n,v;void main(){u=uv;n=normalize(normalMatrix*normal);vec4 p=modelViewMatrix*vec4(position,1.);v=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',
 fragmentShader:'uniform vec3 c;uniform float o;uniform sampler2D map;varying vec2 u;varying vec3 n,v;void main(){float e=pow(abs(dot(normalize(n),normalize(v))),1.6);gl_FragColor=vec4(c,texture2D(map,vec2(.5,u.y)).a*e*o);}'});
 const b=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,len,40,1,true).translate(0,-len/2,0),m);b.renderOrder=5;p&&p.add(b);return b};
export const spot=(p,c,i,pos,at,ang=30,pen=.5,shadow=0,size=2048)=>{const l=new THREE.SpotLight(c,i,0,rad(ang),pen,0);l.position.set(...pos);l.target.position.set(...at);p.add(l,l.target);if(shadow){l.castShadow=true;l.shadow.mapSize.set(size,size);l.shadow.bias=-.0004;l.shadow.normalBias=.03;l.shadow.radius=5;l.shadow.camera.near=.5;l.shadow.camera.far=60}return l};
export const sun=(p,c,i,pos,at=[0,0,0],shadow=0,span=8)=>{const l=new THREE.DirectionalLight(c,i);l.position.set(...pos);l.target.position.set(...at);p.add(l,l.target);if(shadow){l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-span,right:span,top:span,bottom:-span,near:.5,far:70});l.shadow.bias=-.0004;l.shadow.normalBias=.03;l.shadow.radius=4}return l};
export const world=(bg,envI=.25,fog)=>{const s=new THREE.Scene();s.background=C(bg);s.environment=ENVMAP;s.environmentIntensity=envI;if(fog)s.fog=new THREE.Fog(fog[0],fog[1],fog[2]);return s};
// ---- sculpted shapes ----
const GEO={};export const load=names=>Promise.all(names.map(async n=>{if(GEO[n])return;const b=await(await fetch(`/work/geo/${n}.bin`)).arrayBuffer(),[N,I]=new Uint32Array(b,0,2),g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(b,8,N*3),3));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(b,8+N*12,N*3),3));g.setAttribute('color',new THREE.BufferAttribute(new Float32Array(b,8+N*24,N*3),3));g.setIndex(new THREE.BufferAttribute(new Uint32Array(b,8+N*36,I),1));g.computeBoundingSphere();GEO[n]=g}));
export const geo=n=>{if(!GEO[n])throw Error('shape not loaded: '+n);return GEO[n]};
// ---- clock, shots, voices, effects, captions ----
export const SHOTS=[],CUES=window.CUES=[],SFX=window.SFX=[],SAY={};const over=document.getElementById('over');
export const len=id=>(window.ENV?.[id]?.d)||1.5;
// part(a,b,build): a scene and its shots between seconds a and b, built only when a picture from it is asked for
const PARTS=[];const build=q=>{if(q.done)return;q.done=1;q.build()};export const part=(a,b,build)=>PARTS.push({a,b,build});window.ALL=()=>PARTS.forEach(build);
export const shot=(a,b,draw)=>SHOTS.push({a,b,draw});                                   // draw(t since the start, u 0..1, T) sets everything and returns [scene,camera]
export const sfx=(n,t,g=1)=>SFX.push([n,t,g,0]);
export const lips=id=>T=>{const c=SAY[id];if(!c)return 0;const i=(T-c.t)*30,e=window.ENV?.[id]?.e||[];if(i<0||i>=e.length)return 0;return mix(e[Math.floor(i)]||0,e[Math.ceil(i)]||0,i%1)};
// pg: the seconds inside the line at which page 2, 3... are really spoken (the pauses are in work/timing-<reel>.js)
// a spoken line, with its words springing in one by one. '*word' is a key word; '|' starts a new line, '||' a new page
export const say=(id,t,words,{top=1310,size=100,gain=1,cap=1,hot=BR.haldi,upto,pg}={})=>{SAY[id]={t};CUES.push([id,t,gain]);if(!cap)return t+len(id);
 const pages=words.split('||').map(p=>{const d=document.createElement('div');d.className='cap';d.style.cssText=`top:${top}px;font-size:${size}px`;d.innerHTML=p.split('|').map(l=>`<div>${l.trim().split(' ').map(w=>`<span${w[0]=='*'?` style="color:${hot}"`:''}>${w.replace('*','')}</span>`).join(' ')}</div>`).join('');over.append(d);return{d,sp:[...d.querySelectorAll('span')]}});
 const sp=pages.flatMap(p=>p.sp),e=window.ENV?.[id]?.e||Array(45).fill(.5),tot=e.reduce((a,v)=>a+v,0),wt=sp.map(s=>[...s.textContent].length+1.5),sum=wt.reduce((a,b)=>a+b,0);let k=0;const at=wt.map(w=>{const goal=k/sum*tot;k+=w;let c=0,i=0;while(i<e.length&&c+e[i]<goal)c+=e[i++];while(i<e.length&&e[i]<.12)i++;return Math.max(0,i/30-.05)});
 const end=upto||t+len(id)+.18;let n=0;pages.forEach(p=>{p.i=n;n+=p.sp.length});if(pg){const st=[0,...pg,e.length/30],add=q=>q.reduce((a,b)=>a+b,0);pages.forEach((p,j)=>{const i0=Math.round(st[j]*30),i1=Math.min(e.length,Math.round(st[j+1]*30)),all=add(e.slice(i0,i1)),W=wt.slice(p.i,p.i+p.sp.length),S=add(W);let k=0;W.forEach((w,q)=>{const goal=k/S*all;k+=w;let c=0,i=i0;while(i<i1&&c+e[i]<goal)c+=e[i++];while(i<i1-1&&e[i]<.12)i++;at[p.i+q]=Math.max(0,i/30-.05)})})}pages.forEach((p,j)=>{const a=j?t+at[p.i]-.02:t-.02,b=j<pages.length-1?t+at[pages[j+1].i]-.02:end;OV.push(T=>{const on=T>=a&&T<b;p.d.style.display=on?'block':'none';if(on)p.sp.forEach((s,i)=>{const q=t+at[p.i+i],u=go(T,q,q+.16,'back');s.style.opacity=T>=q?1:0;s.style.transform=`translateY(${(1-u)*26}px) scale(${mix(.8,1,u)})`})})});return t+len(id)};
export const OV=[];                                                                       // things on top of the picture, called with the time
export const html=(s,f=()=>{})=>{const t=document.createElement('template');t.innerHTML=s.trim();const n=t.content.firstChild;over.append(n);OV.push(T=>f(n,T));return n};
export const cam=(fov=30)=>{const c=new THREE.PerspectiveCamera(fov,W/H,.1,200);return c};
export const look=(c,p,a,fov,roll=0)=>{c.position.set(...p);c.up.set(Math.sin(roll),Math.cos(roll),0);c.lookAt(...a);if(fov&&c.fov!=fov){c.fov=fov}c.updateProjectionMatrix();return c};
export const jolt=(t,a,d=.35,s=.12)=>t<a||t>a+d?[0,0]:[Math.sin((t-a)*70)*s*(1-(t-a)/d),Math.cos((t-a)*83)*s*(1-(t-a)/d)];
let grain;const grainSeeds=[];
export const start=dur=>{window.DUR=dur;const g=document.getElementById('grain'),x=g.getContext('2d'),r=rnd(5);for(let k=0;k<6;k++){const im=x.createImageData(g.width,g.height);for(let i=0;i<im.data.length;i+=4){const v=r()*255;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}grainSeeds.push(im)}
 window.seek=T=>{T=clamp(T,0,dur-.001);for(const q of PARTS)if(T>=q.a&&T<q.b)build(q);const s=SHOTS.find(s=>T>=s.a&&T<s.b)||SHOTS[SHOTS.length-1],r=s.draw(T-s.a,(T-s.a)/(s.b-s.a),T);R.toneMappingExposure=r[2]||1;R.render(r[0],r[1]);document.getElementById('vig').style.opacity=r[3]??1;for(const f of OV)f(T);x.putImageData(grainSeeds[Math.floor(T*15)%6],0,0)};
 window.READY=1};
