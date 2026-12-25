// Cover of case 3. Title inside the middle 1080x1440.
import{THREE,world,cam,look,shot,start,spot,G,M,mat,Box,html,rad,PI}from'world';import*as P from'props';import{realCake,cakeBox}from'/reels/g03-photo-wala-cake/cake.js';
const s=world('#0f1c2a',.22),f=M(s,new THREE.PlaneGeometry(40,40),mat('#7a4a2c',{roughness:.7}),0,0,0);f.rotation.x=-PI/2;Box(s,24,12,.4,mat('#fff',{map:P.plaster('#1d6b78',.13,3,1),roughness:.95}),0,6,-4,0);
const b=cakeBox(s,1.9,.8),k=realCake(s,1);b.open(0);k.g.position.y=.62;b.lid.position.set(.95,2.55,-.75);b.lid.rotation.set(-.5,0,-.55);k.set({x:.5,y:.1,m:'o',brow:1.2,up:1});spot(s,'#ffe2b0',9,[-2,10,7],[0,1,0],24,.6,1);spot(s,'#ff5a3a',5,[6,5,-2],[0,1.4,0],40,.8);spot(s,'#6f94ff',4,[-7,6,3],[0,1,0],40,1);const c=cam(24);
shot(0,1,()=>[s,look(c,[-.5,4.6,11.0],[.12,1.72,0],24,rad(-2)),1.12]);
html(`<div><div style="position:absolute;left:0;right:0;top:268px;text-align:center;font-family:Y;font-size:196px;line-height:1.08;color:#F5A81C;-webkit-text-stroke:32px #2A120E;paint-order:stroke fill;transform:rotate(-2.5deg)">डिब्बे में<br>कोई और!</div><div style="position:absolute;left:50%;top:1500px;transform:translateX(-50%) rotate(-2.5deg);font-family:B;font-weight:800;font-size:92px;line-height:1;color:#FFF4DD;background:#DE3526;border:9px solid #2A120E;border-radius:22px;padding:36px 50px 12px;white-space:nowrap">ये वो केक नहीं!</div></div>`);
start(1);
