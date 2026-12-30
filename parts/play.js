// The short helpers every reel's main.js needs: times of the voice, a person, a place, a 3D point on the screen.
import { THREE, cam, L, X, H, look, paint, fig, say, back, seg, at, c, ink, shape } from '/parts/stage.js'; import { person, ring } from '/parts/people.js'; import { full } from '/parts/barber.js'; import { phone, behind, front } from '/parts/props.js';
export const P = (i, k = 0) => L[i].p[k], a = i => L[i].a, b = i => L[i].b, blink = (u, s) => u > s && u < s + .1 ? 1 : 0, tk = (t, id) => t > L[id].a && t < L[id].b - .05 ? .14 + .62 * say(t, id, 14) : 0;
let n = 0; export const place = (S0, V) => { const me = ++n; return (v, blur = 0, o = {}) => { S0.set?.(o); look(...(Array.isArray(v) ? v : V[v])); paint(blur, JSON.stringify([me, o]), S0.scene); cam.updateMatrixWorld(); }; };
export const pr = (x, y, z) => { const v = new THREE.Vector3(x, y, z).applyMatrix4(cam.matrixWorldInverse), d = -v.z, f = H / 2 / Math.tan(cam.fov * Math.PI / 360); return [540 + v.x / d * f, 960 - v.y / d * f, f / d]; };
export const who = (K, p, x, y, s, m = {}) => fig(d => person(d, K, { t: X.now, ...p }), { x, y, s, ...m });
export const pop = (u, s, x, y, k, r, fn) => { const q = back(seg(u, s, s + .22)); if (q > 0) at(x, y, k * q, r, fn); };
// Written for reel 17, for every new reel:
// hold: a phone in a hand: w = whose hand (skin key), scr(d) draws the screen
export const hold = (x, y, s, w, scr, bg = '#ffffff', r = 0) => at(x, y, s, r, d => { behind(d, w); phone(d, scr, bg); front(d, w); });
// pic: a round contact photo of a person, on a phone screen
export const pic = (d, K, p = {}, col = '#ffcf33') => { d.save(); d.beginPath(); d.arc(0, -150, 185, 0, 7); d.fillStyle = col; d.fill(); d.clip(); d.translate(0, -150); d.scale(.48, .48); person(d, K, { t: 0, ...p }); d.restore(); ink(d, ring(0, -150, 185, 26), 12, { closed: true }); };
// stand: a whole person at a point x, z of the 3D place, m = how tall in metres
export const stand = (x, z, K, p, o = {}, m = 1.75, dy = 0, r = 0) => { const [sx, sy, k] = pr(x, 0, z), s = k * m / 2100; at(sx, sy - 1756 * s + dy, s, r, d => full(d, K, { t: X.now, ...p }, o)); return [sx, sy, k]; };
// under: light from below, for fear: who(K, p, x, y, s, { glow: under })
export const under = d => { const g = d.createLinearGradient(0, 1300, 0, 300); g.addColorStop(0, 'rgba(190,225,255,.95)'); g.addColorStop(.5, 'rgba(110,120,255,.5)'); g.addColorStop(1, 'rgba(30,20,110,.5)'); return g; };
// flash: lightning, u = seconds since it struck
export const flash = u => { X.fire = u >= 0 ? .4 * Math.exp(-u * 13) : 0; };
// heads: heads behind an edge, cut off at clipY
export const heads = (list, x, y, s, clipY) => { c.save(); c.beginPath(); c.rect(-60, -60, 1200, clipY + 60); c.clip(); for (const [K, dx, dy, q, p] of list) who(K, p, x + dx, y + dy, s * q); c.restore(); };
// sparks: golden sparks around a point, top = 1: only above it
export const sparks = (u, x, y, n = 10, r0 = 230, top = 0) => { for (let i = 0; i < n; i++) { const q = seg(u, i * .03, .65 + i * .03), A = top ? 2.9 + i * 3.6 / n : i * 6.283 / n + .3, d = r0 + 260 * q; if (q > 0 && q < 1) at(x + d * Math.cos(A), y + d * 1.1 * Math.sin(A), 1.3 * Math.sin(q * 3.14), A, e => shape(e, [[0, -60], [14, -14], [60, 0], [14, 14], [0, 60], [-14, 14], [-60, 0], [-14, -14]], '#ffcf33', 8, { sharp: true, seed: 7110 + i })); } };
