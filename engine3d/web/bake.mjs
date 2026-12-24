// Turns the shapes in forms.mjs into triangles: node engine3d/web/bake.mjs [name ...]   -> work/geo/<name>.bin. Without names it makes only what is missing or older than forms.mjs.
import{Worker,isMainThread,workerData,parentPort}from'worker_threads';import fs from'fs';import{fileURLToPath}from'url';import path from'path';
import{F}from'./forms.mjs';import{mesh}from'./sdf.mjs';
const me=fileURLToPath(import.meta.url),root=path.join(path.dirname(me),'../..'),out=path.join(root,'work/geo');
if(isMainThread){fs.mkdirSync(out,{recursive:true});const src=Math.max(...['forms.mjs','sdf.mjs'].map(f=>fs.statSync(path.join(path.dirname(me),f)).mtimeMs)),ask=process.argv.slice(2);
 const todo=Object.keys(F).filter(k=>ask.length?ask.some(a=>k.startsWith(a)):!fs.existsSync(`${out}/${k}.bin`)||fs.statSync(`${out}/${k}.bin`).mtimeMs<src);const t0=Date.now();
 await Promise.all([0,1,2,3].map(()=>new Promise((ok,no)=>{if(!todo.length)return ok();const w=new Worker(me,{workerData:1});const next=()=>{const k=todo.shift();k?w.postMessage(k):(w.terminate(),ok())};w.on('message',m=>{console.log(m);next()});w.on('error',no);next()})));
 if(ask.length)for(const f of fs.readdirSync(out)){const p=`${out}/${f}`;if(fs.statSync(p).mtimeMs<src&&process.env.KEEP)fs.utimesSync(p,new Date(),new Date())}
 console.log('baked in',((Date.now()-t0)/1000).toFixed(1),'s')}
else parentPort.on('message',k=>{const{f,bounds,h,colour}=F[k],m=mesh(f,bounds,h,colour),N=m.pos.length/3;const b=Buffer.concat([Buffer.from(Uint32Array.of(N,m.idx.length).buffer),Buffer.from(m.pos.buffer),Buffer.from(m.nor.buffer),Buffer.from(m.col.buffer),Buffer.from(m.idx.buffer)]);fs.writeFileSync(`${out}/${k}.bin`,b);parentPort.postMessage(`${k} ${N} points, ${m.idx.length/3} triangles`)});
