// node render.mjs 10,40        -> only these frames, as pictures
// node render.mjs              -> the whole shot, ../work/look-test/test-shot.mp4
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { createRequire } from 'node:module';
const { chromium } = createRequire('/')('playwright'), here = import.meta.dirname, out = path.join(here, '../work/look-test'); fs.mkdirSync(out + '/f', { recursive: true });
const type = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const p = path.join(here, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(here) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': type[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0, '127.0.0.1');
await new Promise(r => srv.once('listening', r)); const url = `http://127.0.0.1:${srv.address().port}/index.html`;
const list = process.argv[2] ? process.argv[2].split(',').map(Number) : Array.from({ length: 160 }, (_, i) => i), todo = [...list], t0 = Date.now();
await Promise.all(Array.from({ length: Math.min(4, list.length) }, async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('pageerror', e => console.log('error', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 300)));
  await p.goto(url); await p.waitForFunction('window.ready', null, { timeout: 60000 });
  while (todo.length) { const f = todo.shift(), d = await p.evaluate(f => window.shot(f), f); fs.writeFileSync(`${out}/f/${String(f).padStart(4, '0')}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
  await b.close();
})); srv.close(); console.log(list.length, 'frames', ((Date.now() - t0) / 1000).toFixed(0) + 's');
if (!process.argv[2]) execFileSync('ffmpeg', ['-y', '-v', 'error', '-framerate', '30', '-i', out + '/f/%04d.jpg', '-c:v', 'libx264', '-crf', '19', '-maxrate', '14M', '-bufsize', '20M', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', out + '/test-shot.mp4']);
