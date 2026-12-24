// A small sculpting tool. Shapes are distance functions f(x,y,z) (negative inside) that melt into each other like clay; mesh() turns one into triangles.
export const clamp=(v,a=0,b=1)=>v<a?a:v>b?b:v,mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,v)=>{const t=clamp((v-a)/(b-a));return t*t*(3-2*t)};
export const ell=(c,r)=>{const[a,b,d]=c,[p,q,s]=r,m=Math.min(p,q,s);return(x,y,z)=>{const X=(x-a)/p,Y=(y-b)/q,Z=(z-d)/s,k=Math.sqrt(X*X+Y*Y+Z*Z),l=Math.sqrt(X*X/p/p+Y*Y/q/q+Z*Z/s/s);return l<1e-6?-m:k*(k-1)/l}};
export const ball=(c,r)=>(x,y,z)=>Math.hypot(x-c[0],y-c[1],z-c[2])-r;
export const cap=(a,b,r,r2=r)=>{const X=b[0]-a[0],Y=b[1]-a[1],Z=b[2]-a[2],L=X*X+Y*Y+Z*Z||1e-9;return(x,y,z)=>{const p=x-a[0],q=y-a[1],s=z-a[2],h=clamp((p*X+q*Y+s*Z)/L);return Math.hypot(p-X*h,q-Y*h,s-Z*h)-(r+(r2-r)*h)}};
export const box=(c,s,r=0)=>(x,y,z)=>{const X=Math.abs(x-c[0])-s[0]+r,Y=Math.abs(y-c[1])-s[1]+r,Z=Math.abs(z-c[2])-s[2]+r;return Math.hypot(Math.max(X,0),Math.max(Y,0),Math.max(Z,0))+Math.min(Math.max(X,Y,Z),0)-r};
export const ring=(c,R,r,ry=1)=>(x,y,z)=>{const X=x-c[0],Y=(y-c[1])/ry,Z=z-c[2];return Math.hypot(Math.hypot(X,Z)-R,Y*ry)-r};   // lies flat, like a collar
export const sm=(a,b,k)=>{const h=Math.max(k-Math.abs(a-b),0)/k;return Math.min(a,b)-h*h*k/4},sx=(a,b,k)=>-sm(-a,-b,k);
export const join=(k,...f)=>(x,y,z)=>{let d=f[0](x,y,z);for(let i=1;i<f.length;i++)d=sm(d,f[i](x,y,z),k);return d};
export const cut=(k,f,g)=>(x,y,z)=>sx(f(x,y,z),-g(x,y,z),k);
export const both=f=>(x,y,z)=>f(Math.abs(x),y,z);
export const curve=(p,r,n=6)=>{const P=t=>[0,1,2].map(i=>(1-t)*(1-t)*p[0][i]+2*t*(1-t)*p[1][i]+t*t*p[2][i]),R=t=>r.length>2?(1-t)*(1-t)*r[0]+2*t*(1-t)*r[1]+t*t*r[2]:mix(r[0],r[1],t);const s=[];for(let i=0;i<n;i++)s.push(cap(P(i/n),P((i+1)/n),R(i/n),R((i+1)/n)));return(x,y,z)=>{let d=1e9;for(const f of s){const e=f(x,y,z);if(e<d)d=e}return d}};
export const turn=(f,ax,a,o=[0,0,0])=>{const c=Math.cos(a),s=Math.sin(a);return(x,y,z)=>{x-=o[0];y-=o[1];z-=o[2];let X=x,Y=y,Z=z;if(ax=='x'){Y=c*y+s*z;Z=-s*y+c*z}else if(ax=='y'){X=c*x-s*z;Z=s*x+c*z}else{X=c*x+s*y;Y=-s*x+c*y}return f(X+o[0],Y+o[1],Z+o[2])}};
export const hex=h=>{const n=parseInt(h.slice(1),16);return[n>>16&255,n>>8&255,n&255].map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4})};
export const blend=(a,b,t)=>[mix(a[0],b[0],t),mix(a[1],b[1],t),mix(a[2],b[2],t)];
// surface nets: f, box [min,max], cell size, colour(x,y,z) in linear light -> {pos,nor,col,idx}
export function mesh(f,[lo,hi],h,colour){
 const n=[0,1,2].map(i=>Math.ceil((hi[i]-lo[i])/h)+2),[nx,ny,nz]=n,G=new Float32Array(nx*ny*nz).fill(9),at=(i,j,k)=>i+nx*(j+ny*k),B=6,rad=h*B*.9;
 for(let K=0;K<nz;K+=B)for(let J=0;J<ny;J+=B)for(let I=0;I<nx;I+=B){const m=f(lo[0]+(I+B/2-.5)*h,lo[1]+(J+B/2-.5)*h,lo[2]+(K+B/2-.5)*h),far=Math.abs(m)>rad*2.2;
  for(let k=K;k<Math.min(K+B,nz);k++)for(let j=J;j<Math.min(J+B,ny);j++)for(let i=I;i<Math.min(I+B,nx);i++)G[at(i,j,k)]=far?m:f(lo[0]+i*h,lo[1]+j*h,lo[2]+k*h)}
 const id=new Int32Array(nx*ny*nz).fill(-1),pos=[],idx=[];const E=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];
 for(let k=0;k<nz-1;k++)for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){const v=[];let s=0;for(let c=0;c<8;c++){const d=G[at(i+(c&1),j+(c>>1&1),k+(c>>2))];v.push(d);if(d<0)s++}if(!s||s==8)continue;
  let X=0,Y=0,Z=0,m=0;for(const[a,b]of E)if(v[a]<0!=v[b]<0){const t=v[a]/(v[a]-v[b]);X+=mix(a&1,b&1,t);Y+=mix(a>>1&1,b>>1&1,t);Z+=mix(a>>2,b>>2,t);m++}
  id[at(i,j,k)]=pos.length/3;pos.push(lo[0]+(i+X/m)*h,lo[1]+(j+Y/m)*h,lo[2]+(k+Z/m)*h)}
 for(let k=1;k<nz-1;k++)for(let j=1;j<ny-1;j++)for(let i=1;i<nx-1;i++){const a=G[at(i,j,k)]<0;const q=(b,p,r,s,t)=>{if(a==b)return;const Q=[p,r,s,t];if(Q.some(v=>v<0))return;a?idx.push(p,r,s,p,s,t):idx.push(p,s,r,p,t,s)};
  q(G[at(i+1,j,k)]<0,id[at(i,j-1,k-1)],id[at(i,j,k-1)],id[at(i,j,k)],id[at(i,j-1,k)]);
  q(G[at(i,j+1,k)]<0,id[at(i-1,j,k-1)],id[at(i-1,j,k)],id[at(i,j,k)],id[at(i,j,k-1)]);
  q(G[at(i,j,k+1)]<0,id[at(i-1,j-1,k)],id[at(i,j-1,k)],id[at(i,j,k)],id[at(i-1,j,k)])}
 const N=pos.length/3,nor=new Float32Array(N*3),col=new Float32Array(N*3),e=h*.5;
 for(let i=0;i<N;i++){let x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2];for(let p=0;;p++){let a=f(x+e,y,z)-f(x-e,y,z),b=f(x,y+e,z)-f(x,y-e,z),c=f(x,y,z+e)-f(x,y,z-e),l=Math.hypot(a,b,c)||1e-9;
   if(p<2){const s=clamp(f(x,y,z)*2*e/l*1,-h*.4,h*.4);x-=a/l*s;y-=b/l*s;z-=c/l*s;continue}
   nor[i*3]=a/l;nor[i*3+1]=b/l;nor[i*3+2]=c/l;break}
  pos[i*3]=x;pos[i*3+1]=y;pos[i*3+2]=z;const c=colour?colour(x,y,z,nor[i*3],nor[i*3+1],nor[i*3+2]):[1,1,1];col[i*3]=c[0];col[i*3+1]=c[1];col[i*3+2]=c[2]}
 return{pos:Float32Array.from(pos),nor,col,idx:Uint32Array.from(idx)}}
