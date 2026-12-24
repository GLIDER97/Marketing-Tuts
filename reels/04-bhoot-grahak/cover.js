// Cover of reel 4. Title and faces stay inside y 240-1680, the part Instagram shows on the profile grid
window.DUR=1;
const s=shot('#0d1333',0,1,{hh:0});
svg(s,`<defs><radialGradient id="cg" cx=".5" cy=".5" r=".6"><stop stop-color="#3E63C9"/><stop offset=".6" stop-color="#1B2766"/><stop offset="1" stop-color="#0B1033"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#cg)"/>`,0,0,1080,1920,null,0);
rays(s,'#9fd4ff',.1,-100,0,1);
const r=Char(s,{...CAST.gRahul,x:190,y:590,s:1.02,z:3,mood:'smile'});spook(r,1);r.set(0,{op:.95,uL:132,fL:30,uR:-132,fR:-30,lid:.3,by:.8,tilt:5,br:.001});
const c=Char(s,{...CAST.chintu,badge:'',x:-95,y:930,s:.88,z:5,mood:'scream'});c.set(0,{by:1.6,ba:1,lid:0,lx:.7,ly:-.5,tilt:-5,uL:150,fL:62,uR:-20,fR:20,br:.001});
el(`<div class="abs" style="left:0;right:0;top:276px;text-align:center;z-index:20;font:400 222px/1 Y;color:${BR.haldi};-webkit-text-stroke:30px ${BR.chai};paint-order:stroke fill;white-space:nowrap;transform:rotate(-3deg)">भूत ग्राहक</div>`,s);
el(`<div class="abs" style="left:556px;top:1392px;background:#D9FDD3;color:${BR.chai};font-size:78px;line-height:1.1;padding:34px 44px 18px;border-radius:46px;border-top-left-radius:8px;border:8px solid ${BR.chai};z-index:21;transform:rotate(4deg);text-align:center">सोच के<br>बताता हूँ...</div>`,s);
