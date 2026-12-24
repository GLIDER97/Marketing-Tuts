// Draws a reel frame by frame. Used by make.sh, preview.sh and cover.sh.
//   node render.js 01-name cues             voice and sound timings -> work/cues-01-name.json
//   node render.js 01-name frames           every frame -> work/01-name/
//   node render.js 01-name frames 400-525   only those frames (after a small fix)
//   node render.js 01-name sheet 1.5,7,28   small stills at those seconds -> work/sheet/
//   node render.js 01-name cover out.png    the cover from reels/01-name/cover.js
//   node render.js brand/hero.js still out.png [scale]   a single picture (brand sheets)
const fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const own = path.join(__dirname, 'node_modules/playwright');
const { chromium } = require(fs.existsSync(own) ? own : require.resolve('playwright', { paths: [path.parse(__dirname).root] }));
const [, , reel, mode, arg, arg2] = process.argv, FPS = 30, TABS = 4, MAX = 60;
process.chdir(__dirname);
let file = reel?.endsWith('.js') ? reel : `reels/${reel}/${mode == 'cover' ? 'cover' : 'scene'}.js`;
// A 3D reel has scene3d.js (and cover3d.js) instead. It is drawn with Three.js through engine3d/web/page.html.
const f3 = file.replace(/(scene|cover|3d)?\.js$/, m => m.includes('3d') ? m : m.replace('.js', '3d.js')), D3 = fs.existsSync(f3); if (D3) file = f3;
if (!fs.existsSync(file)) { console.error(`No such file: ${file}`); process.exit(1); }
const timing = `work/timing-${reel}.js`, out = `work/${reel}`, tag = f => `<script src="${f}"></script>`;
const page = path.join(__dirname, `_page-${process.pid}.html`);
if (!D3) fs.writeFileSync(page, `<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="engine/base.css"><div id="st"></div><script>window.ENV={}</script>`
  + ['node_modules/gsap/dist/gsap.min.js', 'engine/engine.js', ...(fs.existsSync(timing) ? [timing] : []), 'engine/wardrobe.js', 'engine/art.js', 'shared/cast.js', 'engine/sets.js', 'engine/comedy.js', 'engine/brand.js', 'engine/wedding.js'].map(tag).join('')
  + `<script>${fs.readFileSync(file, 'utf8')}\n</script>`);
let bad = 0;
(async () => {
  if (D3) require('child_process').execFileSync('node', ['engine3d/web/bake.mjs'], { stdio: 'inherit' });
  // 3D is drawn on the processor, one browser at a time per picture, so every tab gets a browser of its own
  const launch = () => chromium.launch({ args: D3 ? ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] : ['--allow-file-access-from-files'] }), all = [await launch()]; let used = 0;
  const TYPE = { js: 'text/javascript', mjs: 'text/javascript', html: 'text/html', css: 'text/css', bin: 'application/octet-stream', json: 'application/json', woff2: 'font/woff2', woff: 'font/woff' };
  const web = D3 && require('http').createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]), f = u == '/' ? 'engine3d/web/page.html' : u == '/__scene__' ? file : u == '/__timing__' ? timing : u.slice(1), ok = !u.includes('..') && fs.existsSync(f); if (!ok && u != '/__timing__') { if (u != '/favicon.ico') { bad++; console.error('MISSING', u); } s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': TYPE[u.startsWith('/__') ? 'js' : f.split('.').pop()] || 'application/octet-stream' }); s.end(ok ? fs.readFileSync(f) : ''); });
  if (web) await new Promise(k => web.listen(0, '127.0.0.1', k));
  const open = async (scale = 1) => {
    const size = D3 && (fs.readFileSync(file, 'utf8').match(/window\.SIZE=\[(\d+),(\d+)\]/)?.slice(1).map(Number)) || [1080, 1920];
    const b = D3 && used++ ? all[all.push(await launch()) - 1] : all[0], p = await b.newPage({ viewport: { width: size[0], height: size[1] }, deviceScaleFactor: scale }); p.setDefaultTimeout(180000);
    p.on('pageerror', e => { bad++; console.error('ERROR', e.message); });
    p.on('requestfailed', r => { bad++; console.error('MISSING', r.url()); });
    if (D3) { p.on('console', m => m.type() == 'error' && console.error('PAGE', m.text())); await p.goto(`http://127.0.0.1:${web.address().port}/?scale=${scale}&w=${size[0]}&h=${size[1]}`); await p.waitForFunction(() => window.READY || window.FAILED); const e = await p.evaluate(() => window.FAILED); if (e) { console.error(e); process.exit(1); } return p; }
    await p.goto(pathToFileURL(page).href);
    await p.evaluate(() => document.fonts.ready.then(() => Promise.all([...document.images].map(i => i.decode().catch(() => {})))));
    await p.evaluate(() => { seek(0); seek(window.DUR || 15); seek(0); });
    return p;
  };
  // Some characters follow moving things one drawn frame behind, so always arrive from just before; a straight jump draws them in the wrong place.
  const shoot = async (p, t, f, o) => { await p.evaluate(([a, b, d]) => { if (!d) seek(a); seek(b); }, [Math.max(0, t - TABS / FPS), t, D3]); await p.screenshot({ path: f, ...o }); };
  if (mode == 'still' || mode == 'cover') {
    const p = await open(Number(arg2) || 1), [w, h] = await p.evaluate(() => window.SIZE || [1080, 1920]);
    await p.setViewportSize({ width: w, height: h }); await p.addStyleTag({ content: `html,body,#st{width:${w}px;height:${h}px}` });
    await shoot(p, await p.evaluate(() => window.AT || 0), arg);
  } else if (mode == 'cues') {
    const p = await open(.1), q = await p.evaluate(() => { window.ALL?.(); return { dur: DUR, cues: CUES, sfx: SFX }; });
    if (q.dur > MAX) { bad++; console.error(`TOO LONG: ${q.dur} s. Reels must never be over ${MAX} s.`); }
    fs.mkdirSync('work', { recursive: true }); fs.writeFileSync(`work/cues-${reel}.json`, JSON.stringify(q));
  } else if (mode == 'sheet') {
    fs.rmSync('work/sheet', { recursive: true, force: true }); fs.mkdirSync('work/sheet', { recursive: true });
    const at = arg.split(',').map(Number);
    await Promise.all(Array.from({ length: Math.min(TABS, at.length) }, async (_, w) => { const p = await open(.32), n = Math.min(TABS, at.length); for (let i = Math.floor(w * at.length / n); i < Math.floor((w + 1) * at.length / n); i++) await shoot(p, at[i], `work/sheet/${String(i).padStart(3, '0')}.png`); }));
  } else if (mode == 'frames') {
    let list;
    if (arg) list = arg.split(',').flatMap(r => { const [a, z = a] = r.split('-').map(Number); return Array.from({ length: z - a + 1 }, (_, i) => a + i); });
    else { const p = await open(.1), dur = await p.evaluate(() => window.DUR); await p.close(); list = Array.from({ length: Math.round(dur * FPS) }, (_, i) => i); fs.rmSync(out, { recursive: true, force: true }); }
    fs.mkdirSync(out, { recursive: true }); let next = 0;
    await Promise.all(Array.from({ length: Math.min(TABS, list.length) }, async (_, w) => {
      const p = await open();
      const n = Math.min(TABS, list.length); if (D3) { for (;;) { const k = next++; const part = list.slice(k * 24, k * 24 + 24); if (!part.length) return; for (const i of part) await shoot(p, i / FPS, `${out}/${String(i).padStart(4, '0')}.jpg`, { type: 'jpeg', quality: 95 }); } }
      for (let i = w; i < list.length; i += TABS) await shoot(p, list[i] / FPS, `${out}/${String(list[i]).padStart(4, '0')}.jpg`, { type: 'jpeg', quality: 95 });
    }));
  } else { bad++; console.error('Say cues, frames, sheet, cover or still.'); }
  await Promise.all(all.map(b => b.close())); web && web.close(); fs.rmSync(page, { force: true }); process.exit(bad ? 1 : 0);
})();
