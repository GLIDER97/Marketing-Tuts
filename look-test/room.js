// The photo studio, in real 3D: flat colours, hard light from the windows, wobbly ink lines on every edge.
import * as THREE from 'three';
import { LineSegments2 } from 'three/addons/lines/LineSegments2.js';
import { LineSegmentsGeometry } from 'three/addons/lines/LineSegmentsGeometry.js';
import { LineMaterial } from 'three/addons/lines/LineMaterial.js';
import { rnd, ink, shape, flat, hatch, INK, S } from './ink.js';
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const sheet = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d')); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
export const blots = (c, w, h, n, col, s, r = 60) => { for (let i = 0; i < n; i++) { const x = rnd(s + i) * w, y = rnd(s * 2 + i) * h, q = r * (.4 + rnd(s * 3 + i)); flat(c, [[x - q, y], [x - q * .3, y - q * .5], [x + q, y - q * .1], [x + q * .4, y + q * .5]], col); } };
const lineMat = w => new LineMaterial({ color: 0x17111c, linewidth: w, resolution: new THREE.Vector2(1080, 1920) });
export const LM = { thin: lineMat(3), mid: lineMat(4.5), fat: lineMat(6.5) };

export function edges(geo, w = 'mid', angle = 25, wob = .005) {
  const e = new THREE.EdgesGeometry(geo, angle).attributes.position.array, out = [];
  for (let i = 0; i < e.length; i += 6) {
    const a = V(e[i], e[i + 1], e[i + 2]), b = V(e[i + 3], e[i + 4], e[i + 5]), L = a.distanceTo(b), n = Math.max(1, Math.min(9, Math.round(L / .22)));
    const at = k => { const p = a.clone().lerp(b, k / n); if (k && k < n) for (const j of ['x', 'y', 'z']) p[j] += (rnd(i * 3.3 + k * 7.1 + j.charCodeAt(0)) - .5) * 2 * wob; return p; };
    for (let k = 0; k < n; k++) { const p = at(k), q = at(k + 1); out.push(p.x, p.y, p.z, q.x, q.y, q.z); }
  }
  const g = new LineSegmentsGeometry(); g.setPositions(out); return new LineSegments2(g, LM[w]);
}

// ink-lined 3D building blocks for any place
export const kit = scene => {
  const mat = (col, o = {}) => new THREE.MeshLambertMaterial({ color: col, ...o });
  const add = (geo, m, x, y, z, o = {}) => {
    const g = new THREE.Group(), me = new THREE.Mesh(geo, m); me.castShadow = o.cast ?? true; me.receiveShadow = true; g.add(me);
    if (o.line !== null) g.add(edges(geo, o.line || 'mid', o.angle));
    if (o.hull) { const h = new THREE.Mesh(geo, new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: {}, vertexShader: `void main(){vec4 p=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*normal);p.xyz+=n*${o.hull.toFixed(4)}*(-p.z);gl_Position=projectionMatrix*p;}`, fragmentShader: 'void main(){gl_FragColor=vec4(.013,.008,.017,1.);}' })); g.add(h); }
    g.position.set(x, y, z); if (o.rot) g.rotation.set(...o.rot); (o.to || scene).add(g); return g;
  };
  const box = (w, h, d, col, x, y, z, o) => add(new THREE.BoxGeometry(w, h, d), typeof col === 'string' ? mat(col) : col, x, y, z, o);
  const rod = (r, h, col, x, y, z, o) => add(new THREE.CylinderGeometry(r, r, h, 10), mat(col), x, y, z, { line: null, hull: .0018, ...o });
  return { mat, add, box, rod };
};

export function buildRoom() {
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#2a2350');
  const { mat, add, box, rod } = kit(scene);

  // floor: old cement tiles
  const floorT = sheet(1536, 3072, c => { const n = 6, s = 256; for (let i = 0; i < n; i++) for (let j = 0; j < n * 2; j++) {
    const a = (i + j) % 2, x = i * s, y = j * s; c.fillStyle = a ? '#c8573f' : '#f0cfa0'; c.fillRect(x, y, s, s);
    c.save(); c.beginPath(); c.rect(x, y, s, s); c.clip(); blots(c, 0, 0, 0, '', 1); for (let k = 0; k < 3; k++) { const u = x + rnd(i * 9 + j * 5 + k) * s, v = y + rnd(i * 4 + j * 11 + k) * s; flat(c, [[u - 50, v], [u, v - 24], [u + 60, v + 4], [u + 10, v + 26]], a ? 'rgba(150,50,50,.35)' : 'rgba(210,150,110,.35)'); }
    if (!a) shape(c, [[x + 128, y + 60], [x + 196, y + 128], [x + 128, y + 196], [x + 60, y + 128]], '#4a7f86', 5, { sharp: true, seed: i * 20 + j }); c.restore();
    ink(c, [[x, y], [x + s, y]], 6, { taper: 0, seed: i + j * 7 }); ink(c, [[x, y], [x, y + s]], 6, { taper: 0, seed: i * 3 + j }); } });
  const F = new THREE.Mesh(new THREE.PlaneGeometry(4.8, 9.6), new THREE.MeshLambertMaterial({ map: floorT })); F.rotation.x = -Math.PI / 2; F.position.set(0, 0, 1); F.receiveShadow = true; scene.add(F);

  // walls: cream above, green below, old plaster
  const wall = (seed, len) => sheet(2048, 768, c => { c.fillStyle = '#f2d9b0'; c.fillRect(0, 0, 2048, 768); blots(c, 2048, 430, 26, 'rgba(225,180,140,.5)', seed, 90); blots(c, 2048, 430, 8, 'rgba(255,240,210,.6)', seed + 50, 70);
    c.fillStyle = '#2f8a7f'; c.fillRect(0, 480, 2048, 288); for (let i = 0; i < 14; i++) { const x = rnd(seed + i) * 2048; flat(c, [[x, 500], [x + 60, 520], [x + 40, 760], [x - 20, 740]], 'rgba(20,90,95,.35)'); }
    c.fillStyle = '#c8573f'; c.fillRect(0, 462, 2048, 20); ink(c, [[0, 461], [900, 464], [2048, 461]], 7, { taper: 0, seed }); ink(c, [[0, 483], [1100, 481], [2048, 484]], 6, { taper: 0, seed: seed + 1 });
    for (let i = 0; i < 9; i++) { const x = rnd(seed * 5 + i) * 1960, y = 30 + rnd(seed * 7 + i) * 360; ink(c, [[x, y], [x + 24, y + 20], [x + 20, y + 52], [x + 50, y + 84]], 4, { seed: seed * 9 + i }); } });
  const plane = (w, h, t, x, y, z, ry) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshLambertMaterial({ map: t })); m.position.set(x, y, z); m.rotation.y = ry; m.receiveShadow = true; scene.add(m); return m; };
  plane(9.6, 3.2, wall(3), -2.4, 1.6, 1, Math.PI / 2); plane(4.8, 3.2, wall(8), 0, 1.6, -3.8, 0);
  const rear = new THREE.Group(); scene.add(rear); const ws = new THREE.Shape([[-2.4, 0], [2.4, 0], [2.4, 3.2], [-2.4, 3.2]].map(p => new THREE.Vector2(...p))); ws.holes.push(new THREE.Path([[-.44, 0], [-.44, 2.03], [.54, 2.03], [.54, 0]].map(p => new THREE.Vector2(...p))));
  const wg = new THREE.ShapeGeometry(ws), wu = wg.attributes.uv; for (let i = 0; i < wu.count; i++) wu.setXY(i, (wu.getX(i) + 2.4) / 4.8, wu.getY(i) / 3.2);
  const rw = new THREE.Mesh(wg, new THREE.MeshLambertMaterial({ map: wall(5) })); rw.position.set(0, 0, 5.2); rw.rotation.y = Math.PI; rw.receiveShadow = true; rear.add(rw);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(4.8, 9.6), mat('#8a6f9c')); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 3.2, 1); scene.add(ceil);
  for (let z = -3; z < 5.5; z += 1.4) box(4.8, .14, .16, '#7a4a4a', 0, 3.12, z, { cast: false });
  // right wall with three real windows, so the light patches are real
  const wins = [-1.5, .75, 3], ww = 1.05, y0 = 1.15, y1 = 2.55, wt = wall(12);
  const wm = new THREE.MeshLambertMaterial({ map: wt }), W = (z0, z1, a, b) => { const g = new THREE.BoxGeometry(.18, b - a, z1 - z0), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, (uv.getX(i) * (z1 - z0) + z0 + 3.8) / 9.6, (uv.getY(i) * (b - a) + a) / 3.2); const m = new THREE.Mesh(g, wm); m.position.set(2.49, (a + b) / 2, (z0 + z1) / 2); m.castShadow = m.receiveShadow = true; scene.add(m); };
  W(-3.8, 5.8, 0, y0); W(-3.8, 5.8, y1, 3.3); let pz = -3.8; for (const z of wins) { W(pz, z - ww / 2, y0, y1); pz = z + ww / 2; } W(pz, 5.8, y0, y1);
  const glow = new THREE.MeshBasicMaterial({ color: '#ffe0a8' }), sun = V(-.80, -.58, -.12).normalize();
  const beamM = new THREE.MeshBasicMaterial({ color: '#ffb060', transparent: true, opacity: .12, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide });
  const beams = new THREE.Group(); scene.add(beams);
  for (const z of wins) {
    const g = new THREE.Mesh(new THREE.PlaneGeometry(ww, y1 - y0), glow); g.rotation.y = -Math.PI / 2; g.position.set(2.75, (y0 + y1) / 2, z); scene.add(g);
    box(.22, .07, ww + .12, '#8c4f3c', 2.44, y0, z); box(.22, .07, ww + .12, '#8c4f3c', 2.44, y1, z); for (const s of [-1, 0, 1]) box(s ? .22 : .06, y1 - y0, .06, '#8c4f3c', s ? 2.44 : 2.49, (y0 + y1) / 2, z + s * ww / 2); box(.06, .05, ww, '#8c4f3c', 2.49, 2.0, z);
    const q = [[y0, z - ww / 2], [y1, z - ww / 2], [y1, z + ww / 2], [y0, z + ww / 2]].map(([y, zz]) => V(2.38, y, zz)), e = q.map(p => p.clone().addScaledVector(sun, p.y / -sun.y)), P = [];
    for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; for (const v of [q[i], q[j], e[j], q[i], e[j], e[i]]) P.push(v.x, v.y, v.z); }
    const bg = new THREE.BufferGeometry(); bg.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); beams.add(new THREE.Mesh(bg, beamM));
  }

  // painted backdrop of an old studio: evening sky, mountains, lake, palm
  const drop = sheet(1024, 1400, c => {
    const sky = ['#3f4f9e', '#7a62ac', '#d9738f', '#f59a72', '#ffcf86']; sky.forEach((k, i) => { flat(c, [[-20, i * 118 - 30], [300, i * 118 - 48], [700, i * 118 - 18], [1044, i * 118 - 40], [1044, 800], [-20, 800]], k); });
    flat(c, Array.from({ length: 14 }, (_, i) => [700 + 78 * Math.cos(i * .449), 470 + 78 * Math.sin(i * .449)]), '#fff0b8');
    shape(c, [[-60, 640], [120, 420], [210, 500], [340, 330], [500, 560], [640, 470], [820, 610], [960, 510], [1100, 660], [1100, 820], [-60, 820]], '#5a5aa6', 7, { inside: c => { flat(c, [[340, 320], [410, 430], [350, 410], [300, 440], [270, 400]], '#ffe9d6'); flat(c, [[120, 410], [160, 470], [110, 460], [80, 480]], '#ffe9d6'); hatch(c, 330, 420, 260, 220, 40, { a: 1.0, len: 60, lw: 4, color: '#38357c', seed: 5 }); hatch(c, 820, 560, 200, 140, 22, { a: 1.0, len: 50, lw: 4, color: '#38357c', seed: 6 }); } });
    c.fillStyle = '#3f8fa8'; c.fillRect(0, 730, 1024, 260); for (let i = 0; i < 26; i++) { const y = 742 + i * 9, x = 700 + (rnd(i) - .5) * 180; ink(c, [[x - 60 - i * 2, y], [x, y + 3], [x + 60 + i * 2, y]], 6, { color: i % 2 ? '#ffd59a' : '#7cc4cf', seed: i }); }
    ink(c, [[0, 730], [500, 734], [1024, 729]], 7, { taper: 0, seed: 2 });
    shape(c, [[-40, 960], [200, 910], [480, 960], [800, 920], [1070, 965], [1070, 1420], [-40, 1420]], '#3c8a5a', 8, { inside: c => { hatch(c, 0, 960, 1024, 440, 90, { a: 1.4, len: 36, lw: 5, color: '#1f5a4c', seed: 7 }); flat(c, [[430, 940], [560, 940], [780, 1420], [260, 1420]], '#e8b577'); } });
    ink(c, [[150, 1010], [170, 800], [140, 600], [190, 430]], 34, { taper: .3, color: '#6b3b34' }); ink(c, [[150, 1010], [170, 800], [140, 600], [190, 430]], 8);
    for (let i = 0; i < 9; i++) { const a = -3.4 + i * .52, x = 190 + 210 * Math.cos(a), y = 430 + 130 * Math.sin(a) + 60; shape(c, [[190, 430], [(190 + x) / 2, (430 + y) / 2 - 56], [x, y], [(190 + x) / 2, (430 + y) / 2 - 8]], i % 2 ? '#2f7d54' : '#3f9a62', 6); }
    for (let i = 0; i < 6; i++) flat(c, [[i * 190 + 20, -10], [i * 190 + 46, -10], [i * 190 + 30, 1410], [i * 190 + 6, 1410]], 'rgba(40,20,80,.10)', true); });
  const dg = new THREE.PlaneGeometry(2.5, 2.75, 40, 30), dp = dg.attributes.position; for (let i = 0; i < dp.count; i++) dp.setZ(i, .035 * Math.sin(dp.getX(i) * 7) + .18 * Math.pow(Math.max(0, -.95 - dp.getY(i)), 1.5)); dg.computeVertexNormals();
  const D = new THREE.Mesh(dg, new THREE.MeshLambertMaterial({ map: drop, side: THREE.DoubleSide })); D.position.set(0, 1.385, -3.3); D.receiveShadow = D.castShadow = true; scene.add(D);
  const dl = []; for (const s of [-1, 1]) for (let i = 0; i < 20; i++) { const f = y => [s * 1.25, y + 1.385, -3.3 + .035 * Math.sin(s * 1.25 * 7) + .18 * Math.pow(Math.max(0, -.95 - y), 1.5) + .006]; dl.push(...f(-1.375 + i * .1375), ...f(-1.375 + (i + 1) * .1375)); } const dgL = new LineSegmentsGeometry(); dgL.setPositions(dl); scene.add(new LineSegments2(dgL, LM.fat));
  rod(.035, 2.9, '#e9b44a', 0, 2.78, -3.3, { rot: [0, 0, Math.PI / 2] }); for (const s of [-1, 1]) { rod(.03, 2.85, '#3a3648', s * 1.42, 1.42, -3.3); }

  // the empty stool
  const st = new THREE.Group(); st.position.set(0, 0, -2.1); scene.add(st);
  add(new THREE.CylinderGeometry(.235, .225, .12, 28), [mat('#b3263a'), mat('#ff6a4d'), mat('#b3263a')], 0, .67, 0, { to: st, hull: .0026, angle: 40 }); add(new THREE.CylinderGeometry(.2, .2, .05, 28), mat('#8c4f3c'), 0, .585, 0, { to: st, hull: .0026, angle: 40 });
  for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) rod(.024, .6, '#a8623f', a * .155, .29, b * .155, { to: st, hull: .0026, rot: [b * .1, 0, -a * .1] });
  for (const s of [-1, 1]) { rod(.014, .33, '#a8623f', 0, .24, s * .165, { to: st, hull: .0022, rot: [0, 0, Math.PI / 2] }); rod(.014, .33, '#a8623f', s * .165, .24, 0, { to: st, hull: .0022, rot: [Math.PI / 2, 0, 0] }); }

  // umbrella lights
  const bulbs = [];
  for (const s of [-1, 1]) {
    const u = new THREE.Group(); u.position.set(s * 1.12, 0, -1.75); scene.add(u); rod(.018, 1.75, '#3a3648', 0, .95, 0, { to: u, hull: .0022 });
    for (let k = 0; k < 3; k++) { const a = k * 2.094 + .5; rod(.013, .52, '#3a3648', Math.cos(a) * .17, .19, Math.sin(a) * .17, { to: u, hull: .002, rot: [Math.sin(a) * -.75, 0, Math.cos(a) * .75] }); }
    const h = new THREE.Group(); h.position.set(0, 1.86, 0); h.rotation.set(-.2, -s * .75, 0); u.add(h);
    const cg = new THREE.ConeGeometry(.5, .26, 8, 1, true); add(cg, new THREE.MeshLambertMaterial({ color: '#fff4e0', side: THREE.DoubleSide, emissive: '#55406a', emissiveIntensity: .5 }), 0, 0, .1, { to: h, rot: [Math.PI / 2 + Math.PI, 0, 0], angle: 5, line: 'mid' });
    box(.13, .13, .22, '#3a3648', 0, 0, -.16, { to: h }); const b = new THREE.Mesh(new THREE.SphereGeometry(.06, 12, 10), new THREE.MeshBasicMaterial({ color: '#ffe7b0' })); b.position.z = -.02; h.add(b); bulbs.push(b);
  }

  // portraits on the walls (made-up faces)
  const face = i => sheet(256, 320, c => { const bg = ['#3f7f9e', '#c8573f', '#e9b44a', '#5a5aa6', '#3c8a5a', '#a5506a'][i % 6], sk = ['#c97f56', '#a8623f', '#e0a070'][i % 3], cl = ['#f3e3c3', '#d8372f', '#1f7a6c', '#e9b44a'][i % 4];
    c.fillStyle = bg; c.fillRect(0, 0, 256, 320); shape(c, [[20, 340], [40, 250], [128, 215], [216, 250], [236, 340]], cl, 7, { seed: i }); if (i % 2) shape(c, [[60, 130], [80, 50], [128, 34], [176, 50], [196, 130], [200, 230], [56, 230]], '#2a2230', 6, { seed: i + 9 });
    shape(c, [[78, 130], [86, 74], [128, 58], [170, 74], [178, 130], [160, 190], [128, 208], [96, 190]], sk, 6, { seed: i + 3 }); shape(c, [[76, 120], [84, 62], [128, 40], [176, 62], [182, 120], [160, 84], [104, 88]], '#2a2230', 5, { seed: i + 5 });
    for (const s of [-1, 1]) { ink(c, [[128 + s * 34, 128], [128 + s * 22, 122], [128 + s * 12, 128]], 6, { seed: i + s }); } ink(c, [[104, 164], [128, 178], [152, 164]], 6, { seed: i + 2 }); });
  const frame = (i, w, h, x, y, z, ry, to = scene) => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.set(0, ry, (rnd(i * 7) - .5) * .07); to.add(g); box(w + .09, h + .09, .05, ['#e9b44a', '#6b3b34', '#2a2230'][i % 3], 0, 0, 0, { to: g }); const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshLambertMaterial({ map: face(i) })); m.position.z = .031; m.receiveShadow = true; g.add(m); g.add(Object.assign(edges(new THREE.PlaneGeometry(w, h), 'thin'), {})); g.children.at(-1).position.z = .034; };
  let n = 0; for (const [z, y, w] of [[-2.7, 2.0, .5], [-1.85, 2.15, .42], [-1.85, 1.5, .36], [-1.05, 1.95, .5], [-.1, 2.2, .4], [-.1, 1.62, .34], [.8, 1.98, .52], [1.8, 2.15, .42], [1.8, 1.5, .36], [2.7, 1.95, .5]]) frame(n++, w, w * 1.25, -2.36, y, z, Math.PI / 2);
  for (const [x, y, w] of [[-1.7, 2.1, .5], [-.95, 2.3, .4], [-.95, 1.65, .4], [.1, 2.35, .42], [.85, 2.0, .55], [1.7, 2.2, .45]]) frame(n++, w, w * 1.25, x, y, 5.16, Math.PI, rear);
  const door = new THREE.Group(); door.position.set(.45, 0, 5.16); rear.add(door); box(1, 2.1, .06, '#8c4f3c', -.5, 1.0, 0, { to: door });
  const out = new THREE.Mesh(new THREE.PlaneGeometry(1.6, 2.4), new THREE.MeshBasicMaterial({ color: '#ffe9bd' })); out.position.set(-.05, 1.1, 5.5); out.rotation.y = Math.PI; out.visible = false; rear.add(out); box(1.3, .06, .3, '#8c4f3c', 1.55, 1.35, 5.0, { to: rear });
  box(1.15, .8, .5, '#a8623f', -1.75, .4, 3.0, {}); box(.4, .3, .3, '#3a3648', -1.95, .95, 3.0, {}); box(.3, .2, .24, '#e9b44a', -1.5, .9, 3.05, {});

  // ceiling fan
  const fan = new THREE.Group(); fan.position.set(0, 2.62, .1); scene.add(fan); rod(.02, .5, '#3a3648', 0, 2.86, .1); add(new THREE.CylinderGeometry(.13, .11, .13, 18), mat('#e8dcc8'), 0, 0, 0, { to: fan, hull: .002, angle: 40 });
  for (let k = 0; k < 3; k++) { const b = new THREE.Group(); b.rotation.y = k * 2.094; fan.add(b); box(.72, .02, .15, '#e8dcc8', .5, 0, 0, { to: b, rot: [.16, 0, 0] }); }

  // light: warm hard sun, blue-violet everywhere else
  const amb = new THREE.HemisphereLight('#7f86ff', '#6a3c88', 1.75); scene.add(amb);
  const sl = new THREE.DirectionalLight('#ffb469', 5.2); sl.position.copy(V(0, .6, .6).addScaledVector(sun, -9)); sl.target.position.set(0, .6, .6); scene.add(sl, sl.target);
  sl.castShadow = true; sl.shadow.mapSize.set(4096, 4096); Object.assign(sl.shadow.camera, { left: -6, right: 6, top: 5, bottom: -5, near: 1, far: 18 }); sl.shadow.bias = -.0006; sl.shadow.normalBias = .02;
  const flash = new THREE.SpotLight('#eef2ff', 0, 12, .75, .35, 1.1); flash.position.set(.22, 1.72, 1.0); flash.target.position.set(0, 1.0, -3); flash.castShadow = true; flash.shadow.mapSize.set(2048, 2048); flash.shadow.bias = -.001; scene.add(flash, flash.target);

  // sheet for the photographer seen from behind
  const mc = document.createElement('canvas'); mc.width = 760; mc.height = 1400; const mt = new THREE.CanvasTexture(mc); mt.colorSpace = THREE.SRGBColorSpace; mt.anisotropy = 8;
  const man = new THREE.Mesh(new THREE.PlaneGeometry(.98, 1.805), new THREE.MeshBasicMaterial({ map: mt, transparent: true, alphaTest: .4 })); man.position.set(0, .85, .75); scene.add(man);
  const sh = new THREE.Mesh(man.geometry, new THREE.MeshBasicMaterial({ map: mt, alphaTest: .4, colorWrite: false, depthWrite: false })); sh.castShadow = true; sh.rotation.y = 1.25; man.add(sh);
  return { scene, man, mc, mt, rear, fan, flash, amb, sl, beams, stool: st, door, out, mat, box, rod, add, glow };
}
