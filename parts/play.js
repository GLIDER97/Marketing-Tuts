// The short helpers every reel's main.js needs: times of the voice, a person, a place, a 3D point on the screen.
import { THREE, cam, L, X, H, look, paint, fig, say, back, seg, at } from '/parts/stage.js'; import { person } from '/parts/people.js';
export const P = (i, k = 0) => L[i].p[k], a = i => L[i].a, b = i => L[i].b, blink = (u, s) => u > s && u < s + .1 ? 1 : 0, tk = (t, id) => t > L[id].a && t < L[id].b - .05 ? .14 + .62 * say(t, id, 14) : 0;
let n = 0; export const place = (S0, V) => { const me = ++n; return (v, blur = 0, o = {}) => { S0.set?.(o); look(...(Array.isArray(v) ? v : V[v])); paint(blur, JSON.stringify([me, o]), S0.scene); cam.updateMatrixWorld(); }; };
export const pr = (x, y, z) => { const v = new THREE.Vector3(x, y, z).applyMatrix4(cam.matrixWorldInverse), d = -v.z, f = H / 2 / Math.tan(cam.fov * Math.PI / 360); return [540 + v.x / d * f, 960 - v.y / d * f, f / d]; };
export const who = (K, p, x, y, s, m = {}) => fig(d => person(d, K, { t: X.now, ...p }), { x, y, s, ...m });
export const pop = (u, s, x, y, k, r, fn) => { const q = back(seg(u, s, s + .22)); if (q > 0) at(x, y, k * q, r, fn); };
