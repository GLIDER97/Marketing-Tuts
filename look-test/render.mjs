// node render.mjs check   -> one sheet with small pictures, 5 for every second (look at this first, a few seconds)
// node render.mjs 10,40   -> only these pictures, full size
// node render.mjs         -> the finished video. Only once, when the check sheet is right.
// All of it goes to ../work/look-test/
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn, execFileSync } from 'node:child_process'; import { createRequire } from 'node:module'; import { once } from 'node:events';
const { chromium } = createRequire('/')('playwright'), here = import.meta.dirname, out = path.join(here, '../work/look-test'), t0 = Date.now(), arg = process.argv[2], check = arg === 'check';
fs.rmSync(out + '/f', { recursive: true, force: true }); fs.mkdirSync(out + '/f', { recursive: true });
const type = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const p = path.join(here, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(here) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': type[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0, '127.0.0.1');
await once(srv, 'listening');
const open = async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('pageerror', e => console.log('error', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 300))); await p.goto(`http://127.0.0.1:${srv.address().port}/index.html`); await p.waitForFunction('window.ready', null, { timeout: 60000 }); return [b, p]; };
const tabs = await Promise.all([0, 1, 2, 3].map(open)), N = await tabs[0][1].evaluate('window.frames_');
const list = check ? Array.from({ length: Math.ceil(N / 6) }, (_, i) => i * 6) : arg ? arg.split(',').map(Number) : Array.from({ length: N }, (_, i) => i), done = new Map(); let next = 0, sent = 0;
const video = !arg && spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-crf', '19', '-maxrate', '14M', '-bufsize', '20M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', out + '/test-shot.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
const end = video && once(video, 'close');
await Promise.all(tabs.map(async ([b, p]) => {
  while (next < list.length) { const i = next++, f = list[i], jpg = Buffer.from((await p.evaluate(([f, c]) => window.shot(f, c), [f, check])).split(',')[1], 'base64');
    fs.writeFileSync(`${out}/f/${String(f).padStart(4, '0')}.jpg`, jpg); if (video) { done.set(i, jpg); while (done.has(sent)) { video.stdin.write(done.get(sent)); done.delete(sent++); } } }
  await b.close();
})); srv.close();
if (video) { video.stdin.end(); if ((await end)[0]) throw Error('ffmpeg failed'); }
if (check) execFileSync('montage', [...list.map(f => `${out}/f/${String(f).padStart(4, '0')}.jpg`), '-tile', '9x', '-geometry', '222x395+2+2', out + '/check.jpg']);
console.log(list.length, 'pictures', ((Date.now() - t0) / 1000).toFixed(1) + 's');
