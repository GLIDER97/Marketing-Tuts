// Three voice options for the hero: same line, same acting
const TXT='चिंटू... ये दुकान है,|या मुफ़्त का मेला?|धंधा सीधा है...|हम टेढ़े हैं!',PL=TXT.replaceAll('|',' ');
const q=seq(.55,[['a',0],['b',.95],['c',.95]]);window.DUR=+(q.end+.9).toFixed(2);
[['a','A'],['b','B'],['c','C']].forEach(([k,n],i)=>{const t0=i?q[k]-.55:0,t9=i<2?q['bc'[i]]-.55:DUR,W=wt(k,q[k],PL),s=shot('#f07b5a',t0,t9,{hh:.8});chaiStall(s,{nosign:1});
 const h=withChai(Char(s,{...CAST.vipul,x:140,y:285,s:.95,z:4,mood:'smile'}));h.hand('R','open');h.set(0,{uR:-14,fR:12});stallFront(s,1640);steam(s,()=>{const p=handAt(h.S,-1);return[p[0],p[1]-88]},0,9,1);
 h.set(t0,{tilt:-3}).to(W[0],{eR:1.2,eL:-.3,lid:.34,tilt:3},.25).to(W[2],{uR:-34,fR:-128},.35,'back.out(1.5)').to(W[4],{by:.5,tilt:-6,uR:-44,fR:-118},.25).mood(W[5]-.1,'smirk').to(W[7],{eR:0,eL:0,by:.2,tilt:0,uR:-14,fR:20,lid:.24},.35).to(W[10]-.05,{tilt:-15,by:.8,lid:.18},.3,'back.out(2)').mood(W[10]-.05,'grin');
 say(k,q[k],h,TXT,{size:112});s.at(t0,{s:1.0}).cam(W[4]-.05,{s:1.07,y:900},.25,'power3.out').cam(W[7]-.05,{s:1.0,y:960,r:0},.35).cam(W[10]-.05,{r:-5,s:1.06},.3,'back.out(2)');
 const b=el(`<div class="abs" style="left:770px;top:290px;width:190px;height:190px;border-radius:50%;background:${BR.haldi};border:12px solid ${BR.chai};color:${BR.chai};font:800 130px/1 B;text-align:center;padding-top:28px;z-index:20">${n}</div>`,s.sc);pop(b,t0+.08,{d:.35});sfx('pop',t0+.08);if(i){flash(t0,'#fff',.2,.6);sfx('swish',t0-.05)}});
