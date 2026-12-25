// The cover of a reel, in the style the owner chose (big words at the top, the head in front of them, low golden sun, glowing edges, a rich blurred place).
// cover(c, { bg(c), figure(d), small, big, tone, y, side, font }) paints 1080x1920. Everything important stays between y 240 and 1680 (Instagram grid).
import { rnd, lerp, clamp } from '/look-test/ink.js';
const W = 1080, H = 1920, mk = () => { const k = document.createElement('canvas'); k.width = W; k.height = H; return [k, k.getContext('2d')]; };
const grad = (c, x0, y0, x1, y1, st) => { const g = c.createLinearGradient(x0, y0, x1, y1); st.forEach(([o, v]) => g.addColorStop(o, v)); return g; }, rad = (c, x, y, r, st) => { const g = c.createRadialGradient(x, y, 0, x, y, r); st.forEach(([o, v]) => g.addColorStop(o, v)); return g; };
export const TONES = { cream: ['#fffaf0', '#f8e6c4'], red: ['#a81f2a', '#6d1020'], gold: ['#ffd968', '#d9952c'], navy: ['#2c3566', '#171d42'] };
export function cover(c, { bg, figure, small = '', big = '', tone = 'cream', y = 262, side = 1, font = '"Jost"', sunY = 700, dusk = .62, size = 330, sizeS = 104, narrow = .7 }) {
  const X = v => side > 0 ? v : W - v, full = (fill, mode = 'source-over', a = 1) => { c.globalCompositeOperation = mode; c.globalAlpha = a; c.fillStyle = fill; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'source-over'; c.globalAlpha = 1; };
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; bg(c); c.setTransform(1, 0, 0, 1, 0, 0); c.filter = 'none';
  // the place: blue dusk on one side, low sun on the other
  full(grad(c, X(0), 0, X(W), 500, [[0, `rgba(38,34,96,${dusk + .2})`], [.55, `rgba(88,52,120,${dusk})`], [1, `rgba(255,170,110,${dusk * .5})`]]), 'multiply'); full(grad(c, 0, 0, 0, H, [[0, 'rgba(26,24,74,.72)'], [.33, 'rgba(40,30,90,.35)'], [.6, 'rgba(0,0,0,0)']]), 'multiply');
  full(rad(c, X(1000), sunY, 900, [[0, 'rgba(255,196,110,.95)'], [.25, 'rgba(255,150,70,.6)'], [1, 'rgba(255,110,60,0)']]), 'screen');
  c.save(); c.globalCompositeOperation = 'screen'; c.filter = 'blur(16px)'; for (const [a, b, o] of [[60, 190, .34], [250, 330, .26], [400, 600, .3], [690, 750, .2]]) { c.fillStyle = grad(c, X(1080), 0, X(0), 0, [[0, `rgba(255,190,110,${o})`], [1, 'rgba(255,150,90,0)']]); c.beginPath(); c.moveTo(X(1140), a); c.lineTo(X(1140), b); c.lineTo(X(-60), b + 820); c.lineTo(X(-60), a + 760); c.fill(); } c.restore();
  full(rad(c, 540, 880, 1250, [[0, 'rgba(255,255,255,1)'], [.62, 'rgba(240,226,240,1)'], [1, 'rgba(96,72,140,1)']]), 'multiply');
  // the figure on its own sheet, then light on it
  const [F, f] = mk(), [T, t] = mk(); figure(f); f.setTransform(1, 0, 0, 1, 0, 0);
  const on = (fill, mode, a = 1) => { t.globalCompositeOperation = 'source-over'; t.clearRect(0, 0, W, H); t.drawImage(F, 0, 0); t.globalCompositeOperation = 'source-in'; t.fillStyle = fill; t.fillRect(0, 0, W, H); f.globalCompositeOperation = mode; f.globalAlpha = a; f.drawImage(T, 0, 0); f.globalAlpha = 1; f.globalCompositeOperation = 'source-over'; };
  const edge = (dx, dy, blur, color, a, mode = 'screen') => { t.globalCompositeOperation = 'source-over'; t.filter = 'none'; t.clearRect(0, 0, W, H); t.drawImage(F, 0, 0); t.globalCompositeOperation = 'source-in'; t.fillStyle = color; t.fillRect(0, 0, W, H); t.globalCompositeOperation = 'destination-out'; t.filter = `blur(${blur}px)`; t.drawImage(F, -dx * side, dy); t.drawImage(F, -dx * side, dy); t.filter = 'none'; f.globalCompositeOperation = mode; f.globalAlpha = a; f.drawImage(T, 0, 0); f.globalAlpha = 1; f.globalCompositeOperation = 'source-over'; };
  on(grad(f, X(80), 0, X(1000), 260, [[0, 'rgba(84,62,150,.95)'], [.45, 'rgba(176,124,170,.75)'], [.8, 'rgba(255,236,214,.4)'], [1, 'rgba(255,255,255,0)']]), 'multiply');
  on(rad(f, X(860), 760, 900, [[0, 'rgba(255,176,84,.85)'], [.6, 'rgba(255,120,80,.35)'], [1, 'rgba(80,40,140,.25)']]), 'soft-light');
  on(grad(f, 0, 1150, 0, H, [[0, 'rgba(255,255,255,0)'], [1, 'rgba(34,22,74,.85)']]), 'multiply');
  edge(46, 26, 20, '#ff9a3d', .95); edge(20, 12, 5, '#ffc05a', 1); edge(9, 6, 1.5, '#fff0b8', 1, 'source-over'); edge(-9, 5, 6, '#6f7dff', .45);
  // glow behind the figure, then the words, then the figure in front of them
  const glow = (r, color, a) => { t.globalCompositeOperation = 'source-over'; t.clearRect(0, 0, W, H); t.drawImage(F, 0, 0); t.globalCompositeOperation = 'source-in'; t.fillStyle = color; t.fillRect(0, 0, W, H); c.save(); c.globalCompositeOperation = 'screen'; c.globalAlpha = a; c.filter = `blur(${r}px)`; c.drawImage(T, 0, 0); c.restore(); };
  glow(70, '#ff8a3c', .7); glow(18, '#ffb25a', .55);
  const [B, b] = mk(), write = (s, yy, size) => { if (!s) return 0; b.font = `800 ${size}px ${font}`; b.textAlign = 'center'; b.textBaseline = 'alphabetic'; b.letterSpacing = `${-size * .012}px`; const w = b.measureText(s).width * narrow, k = Math.min(1, 984 / w), m = b.measureText(s), h = m.actualBoundingBoxAscent * k; b.save(); b.translate(W / 2, yy + h); b.scale(k * narrow, k); b.fillText(s, 0, 0); b.restore(); return h; };
  const h1 = write(small, y, sizeS), gap = small ? 26 : 0, h2 = write(big, y + h1 + gap, size), [c0, c1] = TONES[tone]; b.globalCompositeOperation = 'source-in'; b.fillStyle = grad(b, 0, y, 0, y + h1 + gap + h2, [[0, c0], [1, c1]]); b.fillRect(0, 0, W, H);
  b.globalCompositeOperation = 'source-atop'; b.fillStyle = rad(b, X(1010), y + h1 + h2, 520, [[0, 'rgba(255,190,96,.7)'], [1, 'rgba(255,190,96,0)']]); b.fillRect(0, 0, W, H);
  b.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 5200; i++) { const r = .6 + 1.7 * rnd(i * 3.1) ** 3; b.fillStyle = `rgba(0,0,0,${.25 + .6 * rnd(i * 7)})`; b.fillRect(rnd(i) * W, y - 20 + rnd(i * 1.7 + 4) * (h1 + h2 + 60), r * 1.6, r); }
  c.save(); c.shadowColor = tone === 'cream' || tone === 'gold' ? 'rgba(24,10,50,.65)' : 'rgba(255,220,170,.55)'; c.shadowBlur = 26; c.shadowOffsetY = 6; c.drawImage(B, 0, 0); c.restore();
  c.save(); c.shadowColor = 'rgba(20,8,44,.55)'; c.shadowBlur = 30; c.drawImage(F, 0, 0); c.restore(); c.drawImage(F, 0, 0);
  // air in front: haze from the sun, dust, darker corners, paper grain
  full(rad(c, X(1060), sunY + 60, 620, [[0, 'rgba(255,190,110,.3)'], [1, 'rgba(255,140,80,0)']]), 'screen'); c.globalCompositeOperation = 'screen';
  for (let i = 0; i < 70; i++) { const x = X(W - W * rnd(i * 2.3) ** 1.5), yy = 380 + 1300 * rnd(i * 5.1), r = 1.5 + 6 * rnd(i * 9.7) ** 4; c.fillStyle = `rgba(255,214,140,${.2 + .5 * rnd(i * 4)})`; c.filter = r > 4 ? 'blur(2px)' : 'none'; c.beginPath(); c.arc(x, yy, r, 0, 7); c.fill(); } c.filter = 'none'; c.globalCompositeOperation = 'source-over';
  { const [G, g] = mk(); g.filter = 'contrast(1.13) saturate(1.14)'; g.drawImage(c.canvas, 0, 0); c.drawImage(G, 0, 0); }
  const N = document.createElement('canvas'); N.width = N.height = 540; const n = N.getContext('2d'), d = n.createImageData(540, 540); let q = 7; for (let i = 0; i < d.data.length; i += 4) { q = (q * 16807) % 2147483647; const v = 128 + (q / 2147483647 - .5) * 170; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } n.putImageData(d, 0, 0); c.globalCompositeOperation = 'soft-light'; c.globalAlpha = .2; for (let x = 0; x < W; x += 540) for (let yy = 0; yy < H; yy += 540) c.drawImage(N, x, yy); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
}
