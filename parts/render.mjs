// node parts/render.mjs viral/<reel> check [a-b]  -> one sheet with small pictures, 5 for every second (or only seconds a to b)
// node parts/render.mjs viral/<reel> 10,40        -> only these pictures, full size
// node parts/render.mjs viral/<reel>              -> the finished picture track, only once. Everything goes to work/<reel>/
// node parts/render.mjs viral/<reel> part 30-48   -> draws only these seconds again (in steps of 6 seconds) and joins them with the rest
// node parts/render.mjs viral/<reel> cover [en]   -> work/<reel>/cover.jpg, words in Hindi (cover-en.jpg = in English), drawn by window.cover() in main.js
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { spawn, execFileSync } from 'node:child_process'; import { createRequire } from 'node:module'; import { once } from 'node:events';
const { chromium } = createRequire('/')('playwright'), root = path.join(import.meta.dirname, '..'), reel = process.argv[2].replace(/\/$/, ''), out = path.join(root, 'work', path.basename(reel)), t0 = Date.now(), arg = process.argv[3], check = arg === 'check', part = arg === 'part', film = !arg || part, STEP = 180;
fs.rmSync(out + '/f', { recursive: true, force: true }); fs.mkdirSync(out + '/f', { recursive: true });
const type = { '.js': 'text/javascript', '.html': 'text/html', '.woff2': 'font/woff2', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!p.startsWith(root) || !fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': type[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0, '127.0.0.1');
await once(srv, 'listening');
const open = async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('pageerror', e => console.log('error', e.message)); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 400))); await p.goto(`http://127.0.0.1:${srv.address().port}/${reel}/index.html`); await p.waitForFunction('window.ready', null, { timeout: 90000 }); return [b, p]; };
if (arg === 'cover') { const [b, p] = await open(); const l = process.argv[4] || 'hi'; fs.writeFileSync(out + (l === 'hi' ? '/cover.jpg' : `/cover-${l}.jpg`), Buffer.from((await p.evaluate(l => window.cover(l), l)).split(',')[1], 'base64')); await b.close(); srv.close(); process.exit(); }
const tabs = await Promise.all([0, 1, 2, 3].map(open)), N = await tabs[0][1].evaluate('window.frames_'), [a, z] = (process.argv[4] || '0-999').split('-').map(Number);
const list = check ? Array.from({ length: Math.ceil(N / 6) }, (_, i) => i * 6).filter(f => f >= a * 30 && f < z * 30) : part ? Array.from({ length: N }, (_, i) => i).filter(f => f >= Math.floor(a * 30 / STEP) * STEP && f < Math.ceil(z * 30 / STEP) * STEP) : arg ? arg.split(',').map(Number) : Array.from({ length: N }, (_, i) => i), done = new Map(); let next = 0, sent = 0;
// the film is made of pieces of 6 seconds, so a change needs only its own piece
const dir = out + '/pieces', enc = {}, ends = [], file = k => `${dir}/${String(k).padStart(2, '0')}.mp4`; if (film) { if (!part) fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); }
const piece = k => enc[k] ??= (() => { const v = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-crf', '20', '-maxrate', '10M', '-bufsize', '14M', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-video_track_timescale', '15360', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', file(k)], { stdio: ['pipe', 'inherit', 'inherit'] }); ends.push(once(v, 'close')); return v; })();
await Promise.all(tabs.map(async ([b, p]) => {
  while (next < list.length) { const i = next++, f = list[i], jpg = Buffer.from((await p.evaluate(([f, c]) => window.shot(f, c), [f, check])).split(',')[1], 'base64');
    if (!film) fs.writeFileSync(`${out}/f/${String(f).padStart(4, '0')}.jpg`, jpg); else { done.set(i, jpg); while (done.has(sent)) { const g = list[sent], k = Math.floor(g / STEP), d = done.get(sent); done.delete(sent++); piece(k).stdin.write(d); if (g % STEP === STEP - 1 || sent === list.length) piece(k).stdin.end(); } } }
  await b.close();
})); srv.close();
if (film) { for (const e of ends) if ((await e)[0]) throw Error('ffmpeg failed'); const all = Array.from({ length: Math.ceil(N / STEP) }, (_, k) => file(k)); fs.writeFileSync(dir + '/list.txt', all.map(f => `file '${f}'`).join('\n')); execFileSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', dir + '/list.txt', '-c', 'copy', out + '/picture.mp4']); }
if (check) execFileSync('montage', [...list.map(f => `${out}/f/${String(f).padStart(4, '0')}.jpg`), '-tile', '10x', '-geometry', '198x352+2+2', out + '/check.jpg']);
console.log(list.length, 'pictures', ((Date.now() - t0) / 1000).toFixed(1) + 's');
