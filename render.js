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
const file = reel?.endsWith('.js') ? reel : `reels/${reel}/${mode == 'cover' ? 'cover' : 'scene'}.js`;
if (!fs.existsSync(file)) { console.error(`No such file: ${file}`); process.exit(1); }
const timing = `work/timing-${reel}.js`, out = `work/${reel}`, tag = f => `<script src="${f}"></script>`;
const page = path.join(__dirname, `_page-${process.pid}.html`);
fs.writeFileSync(page, `<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="engine/base.css"><div id="st"></div><script>window.ENV={}</script>`
  + ['node_modules/gsap/dist/gsap.min.js', 'engine/engine.js', ...(fs.existsSync(timing) ? [timing] : []), 'engine/wardrobe.js', 'engine/art.js', 'shared/cast.js', 'engine/sets.js', 'engine/comedy.js', 'engine/brand.js', 'engine/wedding.js'].map(tag).join('')
  + `<script>${fs.readFileSync(file, 'utf8')}\n</script>`);
let bad = 0;
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const open = async (scale = 1) => {
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: scale });
    p.on('pageerror', e => { bad++; console.error('ERROR', e.message); });
    p.on('requestfailed', r => { bad++; console.error('MISSING', r.url()); });
    await p.goto(pathToFileURL(page).href);
    await p.evaluate(() => document.fonts.ready.then(() => Promise.all([...document.images].map(i => i.decode().catch(() => {})))));
    await p.evaluate(() => { seek(0); seek(window.DUR || 15); seek(0); });
    return p;
  };
  // Some characters follow moving things one drawn frame behind, so always arrive from just before; a straight jump draws them in the wrong place.
  const shoot = async (p, t, f, o) => { await p.evaluate(([a, b]) => { seek(a); seek(b); }, [Math.max(0, t - TABS / FPS), t]); await p.screenshot({ path: f, ...o }); };
  if (mode == 'still' || mode == 'cover') {
    const p = await open(Number(arg2) || 1), [w, h] = await p.evaluate(() => window.SIZE || [1080, 1920]);
    await p.setViewportSize({ width: w, height: h }); await p.addStyleTag({ content: `html,body,#st{width:${w}px;height:${h}px}` });
    await shoot(p, await p.evaluate(() => window.AT || 0), arg);
  } else if (mode == 'cues') {
    const p = await open(.1), q = await p.evaluate(() => ({ dur: DUR, cues: CUES, sfx: SFX }));
    if (q.dur > MAX) { bad++; console.error(`TOO LONG: ${q.dur} s. Reels must never be over ${MAX} s.`); }
    fs.mkdirSync('work', { recursive: true }); fs.writeFileSync(`work/cues-${reel}.json`, JSON.stringify(q));
  } else if (mode == 'sheet') {
    fs.rmSync('work/sheet', { recursive: true, force: true }); fs.mkdirSync('work/sheet', { recursive: true });
    const p = await open(.32), at = arg.split(',').map(Number);
    for (let i = 0; i < at.length; i++) await shoot(p, at[i], `work/sheet/${String(i).padStart(3, '0')}.png`);
  } else if (mode == 'frames') {
    let list;
    if (arg) list = arg.split(',').flatMap(r => { const [a, z = a] = r.split('-').map(Number); return Array.from({ length: z - a + 1 }, (_, i) => a + i); });
    else { const p = await open(.1), dur = await p.evaluate(() => window.DUR); await p.close(); list = Array.from({ length: Math.round(dur * FPS) }, (_, i) => i); fs.rmSync(out, { recursive: true, force: true }); }
    fs.mkdirSync(out, { recursive: true });
    await Promise.all(Array.from({ length: Math.min(TABS, list.length) }, async (_, w) => {
      const p = await open();
      for (let i = w; i < list.length; i += TABS) await shoot(p, list[i] / FPS, `${out}/${String(list[i]).padStart(4, '0')}.jpg`, { type: 'jpeg', quality: 95 });
    }));
  } else { bad++; console.error('Say cues, frames, sheet, cover or still.'); }
  await b.close(); fs.rmSync(page, { force: true }); process.exit(bad ? 1 : 0);
})();
