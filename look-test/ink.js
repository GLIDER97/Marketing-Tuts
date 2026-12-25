// Hand-drawn ink on a 2D canvas: wobbly lines with changing width, flat fills, hatching.
export const rnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const noise = (x, s) => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return (rnd(i + s * 57) * (1 - u) + rnd(i + 1 + s * 57) * u) * 2 - 1; };
export const lerp = (a, b, t) => a + (b - a) * t;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ease = t => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const back = t => { t = clamp(t); const c = 1.4; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };

export const S = { boil: 0 };                       // changes every few frames, so the lines feel alive
let uid = 0; export const resetInk = () => { uid = 0; };

export function curve(p, closed = false, n = 9) {
  const out = [], L = p.length, at = i => closed ? p[(i + L) % L] : p[clamp(i, 0, L - 1)];
  for (let i = 0; i < (closed ? L : L - 1); i++) {
    const a = at(i - 1), b = at(i), c = at(i + 1), d = at(i + 2);
    for (let k = 0; k < n; k++) {
      const t = k / n, t2 = t * t, t3 = t2 * t;
      out.push([0, 1].map(j => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t2 + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t3)));
    }
  }
  if (!closed) out.push(p[L - 1]);
  return out;
}
export function trace(c, q) { c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath(); }

// one ink line: thin at both ends (taper), thicker and thinner on the way
export function ink(c, p, w = 6, o = {}) {
  const id = o.seed ?? ++uid, sd = id * 3.7 + S.boil * 11.3, q = o.raw ? p : curve(p, o.closed);
  if (o.closed) q.push(q[0], q[1]);
  const l = [], r = [], N = q.length, tp = o.closed ? 0 : (o.taper ?? .85); let len = 0;
  for (let i = 0; i < N; i++) {
    const a = q[Math.max(0, i - 1)], b = q[Math.min(N - 1, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], m = Math.hypot(dx, dy) || 1;
    if (i) len += Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]);
    const u = i / (N - 1), e = 1 - tp * Math.pow(Math.abs(u * 2 - 1), 3);
    const h = w * .5 * e * (1 + .32 * noise(len / 46, sd)), k = .9 * noise(len / 30, sd + 5);
    const nx = -dy / m, ny = dx / m;
    l.push([q[i][0] + nx * (h + k), q[i][1] + ny * (h + k)]); r.push([q[i][0] - nx * (h - k), q[i][1] - ny * (h - k)]);
  }
  c.fillStyle = o.color || INK; trace(c, l.concat(r.reverse())); c.fill();
}
export const INK = '#17111c';
export function shape(c, p, fill, w = 6, o = {}) {
  const q = o.sharp ? p.concat([p[0]]) : curve(p, true);
  if (fill) { c.fillStyle = fill; trace(c, q); c.fill(); }
  if (o.inside) { c.save(); trace(c, q); c.clip(); o.inside(c); c.restore(); }
  if (w) ink(c, o.sharp ? q : p, w, { closed: !o.sharp, raw: o.sharp, taper: 0, ...o, inside: 0 });
}
export function flat(c, p, fill, sharp) { c.fillStyle = fill; trace(c, sharp ? p : curve(p, true)); c.fill(); }
// short pen strokes inside a box; use inside a clip
export function hatch(c, x, y, w, h, n, { a = -.9, len = 30, lw = 3, color = INK, seed = 1, curl = 0 } = {}) {
  for (let i = 0; i < n; i++) {
    const px = x + w * rnd(seed * 91 + i * 3.1), py = y + h * rnd(seed * 47 + i * 7.7), L = len * (.6 + .8 * rnd(seed + i)), A = a + .35 * (rnd(seed * 3 + i * 1.7) - .5);
    const dx = Math.cos(A) * L / 2, dy = Math.sin(A) * L / 2;
    ink(c, [[px - dx, py - dy], [px + curl * dy, py - curl * dx], [px + dx, py + dy]], lw, { color, seed: seed * 100 + i });
  }
}
// several tubes joined into one limb: first all the ink outlines, then all the fills, so no line at the joint
export function limb(c, parts, fill, w = 8, o = {}) { for (const [A, B, a, b] of parts) tube(c, A, B, a, b, fill, w * 2, { cap: .8, ...o }); for (const [A, B, a, b] of parts) tube(c, A, B, a, b, fill, 0, { cap: .8, ...o }); }
export function tube(c, A, B, wa, wb, fill, w = 6, o = {}) {
  const dx = B[0] - A[0], dy = B[1] - A[1], m = Math.hypot(dx, dy) || 1, nx = -dy / m, ny = dx / m, ux = dx / m, uy = dy / m, mid = o.mid ?? 1.04, M = (wa + wb) / 2 * mid;
  shape(c, [[A[0] + nx * wa, A[1] + ny * wa], [A[0] + dx * .5 + nx * M, A[1] + dy * .5 + ny * M], [B[0] + nx * wb, B[1] + ny * wb], [B[0] + ux * wb * (o.cap ?? .5), B[1] + uy * wb * (o.cap ?? .5)],
    [B[0] - nx * wb, B[1] - ny * wb], [A[0] + dx * .5 - nx * M, A[1] + dy * .5 - ny * M], [A[0] - nx * wa, A[1] - ny * wa], [A[0] - ux * wa * .5, A[1] - uy * wa * .5]], fill, w, o);
}
