// Colours, fonts and the end sign
window.SIZE=[1080,1980];
const bg=el(`<div class="sc" style="background:#fff"></div>`);
const T1=(t,y)=>el(`<div class="abs" style="left:60px;top:${y}px;font:400 64px Y;color:${BR.chai}">${t}</div>`,bg);
T1('रंग',36);
[['haldi','हल्दी','हीरो और ज़रूरी शब्द','#2A120E'],['mirch','मिर्च','ग़लती','#fff'],['dhaniya','धनिया','सही तरीक़ा, "आज ये करो"','#fff'],['malai','मलाई','कार्ड, काग़ज़','#2A120E'],['chai','चाय','लिखावट, आउटलाइन','#fff']].forEach(([k,n,u,c],i)=>{const big=i<3,x=big?60+i*324:60+(i-3)*486,w=big?312:474,y=big?136:396;
 el(`<div class="abs" style="left:${x}px;top:${y}px;width:${w}px;height:${big?248:190}px;border-radius:34px;background:${BR[k]};color:${c};padding:26px 30px;line-height:1.1"><div style="font-size:60px">${n}</div><div style="font-size:33px;font-weight:600">${u}</div><div style="position:absolute;left:30px;bottom:14px;font-size:32px;font-weight:600;opacity:.85">${BR[k]}</div></div>`,bg)});
T1('अक्षर',620);
el(`<div class="abs" style="left:60px;top:716px;width:960px;color:${BR.chai}"><div style="font:400 104px Y;line-height:1.2">सबके लिए है?</div><div style="font-size:32px;font-weight:600;opacity:.7">टाइटल और कवर: Yatra One</div></div>`,bg);
el(`<div class="abs" style="left:60px;top:916px;width:960px;height:210px;border-radius:34px;background:#8fb9a8;text-align:center;font-size:92px;line-height:1;padding-top:44px;color:#fff;-webkit-text-stroke:20px ${BR.chai};paint-order:stroke fill">पहले <span style="color:#FFC02E">ग्राहक,</span> फिर लोगो<div style="font-size:32px;font-weight:600;-webkit-text-stroke:0;color:${BR.chai};margin-top:6px">कैप्शन: Anek Devanagari, शब्द-दर-शब्द</div></div>`,bg);
el(`<div class="abs" style="left:60px;top:1160px;width:960px;height:250px;border-radius:34px;background:${BR.malai};border:8px solid ${BR.dhaniya};padding:26px 36px"><div style="position:absolute;left:36px;top:-8px;background:${BR.dhaniya};color:#fff;font-size:44px;line-height:1;padding:18px 24px 8px;border-radius:0 0 18px 18px">आज ये करो</div><div style="font:400 48px/1.45 K;color:${BR.chai};margin-top:64px">"नमस्ते दीदी, आपका सैंपल तैयार है। शाम 5 बजे भेज दूँ?"</div></div>`,bg);
T1('एंड साइन',1452);
endSign(bg,160,1620,1);
