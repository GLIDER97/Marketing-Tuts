// Real web pages as sharp cut-outs for a reel. No screen recordings (the owner's rule).
// node parts/pages.mjs viral/<reel> [id ...]   reads viral/<reel>/pages.json, writes viral/<reel>/pages/<id>.jpg and marks.json
// One page: { "url", "width": 432 (smaller = bigger letters), "from": first text, "to": last text, "hide": [names to cover], "mark": [texts for the yellow marker], "remove": [css of pop-ups], "skip": 1 = the first text comes a second time on the page, use that one }
import fs from 'fs'; import { createRequire } from 'module';
const { chromium } = createRequire('/')('playwright');
const reel = process.argv[2], only = process.argv.slice(3), P = JSON.parse(fs.readFileSync(reel + '/pages.json')), out = reel + '/pages', mf = out + '/marks.json'; fs.mkdirSync(out, { recursive: true });
const M = fs.existsSync(mf) ? JSON.parse(fs.readFileSync(mf)) : {}, b = await chromium.launch(), S = 1080;
await Promise.all(Object.entries(P).filter(([k]) => !only.length || only.includes(k)).map(async ([k, o]) => {
  const w = o.width || 432, c = await b.newContext({ viewport: { width: w, height: 768 }, deviceScaleFactor: S / w, isMobile: true, hasTouch: true }), p = await c.newPage(), r = await p.goto(o.url, { waitUntil: 'domcontentloaded', timeout: 40000 }); if (r.status() !== 200) throw Error(k + ' answered ' + r.status());
  await p.waitForTimeout(4000); const g = await p.evaluate(({ from, to, hide = [], mark = [], remove = [], skip = 0, pad = 3 }) => {
    for (const q of remove) document.querySelectorAll(q).forEach(e => e.remove()); for (const e of document.querySelectorAll('body *')) if (/fixed|sticky/.test(getComputedStyle(e).position)) e.style.setProperty('display', 'none', 'important'); // pop-ups and ads that float over the text
    const nodes = []; const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (tw.nextNode()) { const e = tw.currentNode.parentElement, q = e.getBoundingClientRect(); if (!/SCRIPT|STYLE|NOSCRIPT/.test(e.tagName) && q.width > 2 && q.height > 2) nodes.push(tw.currentNode); }
    let all = '', at = []; for (const n of nodes) { at.push([all.length, n]); all += n.data; }
    const spot = i => { let j = at.length - 1; while (at[j][0] > i) j--; return [at[j][1], i - at[j][0]]; };
    const rects = (s, a = 0, z = 1e9) => { const res = []; let i = -1; while ((i = all.indexOf(s, i + 1)) >= 0) { const R = document.createRange(); R.setStart(...spot(i)); const e = spot(i + s.length - 1); R.setEnd(e[0], e[1] + 1); const lines = []; for (const q of R.getClientRects()) { if (q.width < 2) continue; const y = q.top + scrollY, l = lines.find(l => Math.abs(l[1] - y) < 5); if (l) { const x2 = Math.max(l[0] + l[2], q.right); l[0] = Math.min(l[0], q.left); l[2] = x2 - l[0]; } else lines.push([q.left, y, q.width, q.height]); } if (lines.length && lines[0][1] >= a && lines[0][1] < z) res.push(lines); } return res; };
    const f = rects(from)[skip]; if (!f) return { miss: from }; const y0 = f[0][1] - pad, t = rects(to, y0)[0]; if (!t) return { miss: to }; const l = t[t.length - 1], y1 = l[1] + l[3] + pad;
    for (const h of hide) { const rs = rects(h, y0, y1); if (!rs.length) return { miss: h }; for (const q of rs.flat()) { const d = document.createElement('div'); d.style.cssText = `position:absolute;z-index:99999;background:#17111c;border-radius:3px;left:${q[0] - 2}px;top:${q[1] + 1}px;width:${q[2] + 4}px;height:${q[3] - 2}px`; document.body.append(d); } }
    const marks = []; for (const m of mark) { const q = rects(m, y0, y1)[0]; if (!q) return { miss: m }; marks.push(q.map(v => [v[0], v[1] - y0, v[2], v[3]])); } return { y0, h: y1 - y0, marks };
  }, o); if (g.miss) throw Error(`${k}: text not found on the page: ${g.miss}`);
  await p.screenshot({ path: `${out}/${k}.jpg`, type: 'jpeg', quality: 92, fullPage: true, clip: { x: 0, y: g.y0, width: w, height: g.h } }); const s = S / w; M[k] = { h: Math.round(g.h * s), marks: g.marks.map(m => m.map(q => q.map(v => Math.round(v * s)))) }; console.log(k, S + 'x' + M[k].h);
})); await b.close(); fs.writeFileSync(mf, JSON.stringify(M));
