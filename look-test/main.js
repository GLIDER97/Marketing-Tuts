import * as THREE from 'three';
import { buildRoom } from './room.js';
import { manClose, manBack } from './man.js';
import { S, resetInk, rnd, lerp, ease, seg, clamp, back } from './ink.js';
const W = 1080, H = 1920, FPS = 30; export const FRAMES = 160;
const out = document.getElementById('c'), c = out.getContext('2d');
const gl = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); gl.setSize(W, H); gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFShadowMap;
gl.shadowMap.autoUpdate = false; let shadowKey = '', small = false;      // shadows are drawn again only when something in them moved
const R = buildRoom(), cam = new THREE.PerspectiveCamera(45, W / H, .05, 40);
const T1 = 60 / FPS, T2 = 105 / FPS, FL = 55 / FPS;                    // cuts, and the moment of the flash
const grain = (() => { const g = document.createElement('canvas'); g.width = g.height = 512; const x = g.getContext('2d'), d = x.createImageData(512, 512); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (Math.random() - .5) * 110; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return g; })();
const look = (p, q, fov) => { cam.position.set(...p); cam.fov = fov; cam.updateProjectionMatrix(); cam.lookAt(...q); };
const paint = (blur, key) => { if (small !== !!blur) { small = !!blur; gl.setPixelRatio(small ? .5 : 1); } if (key !== shadowKey) { gl.shadowMap.needsUpdate = true; shadowKey = key; } gl.render(R.scene, cam); c.filter = blur ? `blur(${blur}px)` : 'none'; const m = blur * 2.2; c.drawImage(gl.domElement, -m, -m * W / H * 1.78, W + 2 * m, H + 2 * m * 1.78); c.filter = 'none'; };
function dust(t, n, box, amp, s) { c.globalCompositeOperation = 'screen'; for (let i = 0; i < n; i++) { const x = box[0] + box[2] * ((rnd(i + s) + t * .03 * (rnd(i * 3 + s) - .3)) % 1), y = box[1] + box[3] * ((rnd(i * 5 + s) - t * .035 * rnd(i * 7 + s) + 1) % 1), r = amp * (.4 + rnd(i * 9 + s)); c.fillStyle = `rgba(255,190,120,${.12 + .3 * rnd(i * 11 + s)})`; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } c.globalCompositeOperation = 'source-over'; }
function caption(txt, age) { const k = lerp(.9, 1, ease((age + .034) / .1)); c.save(); c.translate(W / 2, 1505); c.scale(k, k); c.font = '800 104px "Baloo 2"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.strokeStyle = '#17111c'; c.lineWidth = 22; c.strokeText(txt, 0, 5); c.fillStyle = '#ffcf33'; c.fillText(txt, 0, 0); c.restore(); }
const CAPS = [[0, 1.86, '“थोड़ा मुस्कुराइए…”'], [2.12, 2.75, 'पर सामने'], [2.75, 3.5, 'कोई नहीं है।'], [3.72, 5.34, 'तीन महीने से।']];

export function draw(f) {
  const t = f / FPS; S.boil = Math.floor(f / 4) % 5; resetInk(); c.globalAlpha = 1;
  const fire = t < FL ? 0 : Math.exp(-(t - FL) * 7);
  R.fan.rotation.y = t * 5; R.flash.intensity = 0; R.beams.visible = true; R.amb.intensity = 1.75;
  if (t < T1) {                                                        // 1: close-up, hold, fast push-in, flash
    const push = ease(seg(t, .95, 1.42)), z = lerp(-.75, -.3, push) + t * .012;
    R.rear.visible = true; R.man.visible = false; look([.05, 1.55, z], [0, 1.62, 5], 46); paint(lerp(9, 13, push), 'room');
    c.globalCompositeOperation = 'screen'; let g = c.createLinearGradient(0, 200, 700, 1200); g.addColorStop(0, 'rgba(255,170,90,.42)'); g.addColorStop(1, 'rgba(255,150,80,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(0, 150); c.lineTo(0, 700); c.lineTo(1080, 1700); c.lineTo(1080, 1050); c.fill(); c.globalCompositeOperation = 'source-over';
    const raise = back(seg(t, 1.0, 1.4)), tl = t < .95 ? Math.max(0, Math.sin(t * 17)) * .9 : 0, sc = .93 * (1.55 / (.8 - z)), nod = Math.sin(t * 5.5) * .018;
    c.save(); c.translate(540, lerp(715, 850, push)); c.scale(sc, sc);
    manClose(c, { t, smile: .55 + .45 * ease(seg(t, .1, .45)), talk: tl, blink: (t > .62 && t < .74) ? 1 : 0, brow: ease(seg(t, .05, .3)) * (1 - .5 * raise), tilt: -.045 + nod - .02 * raise, raise, camRot: lerp(-.05, .015, raise) + Math.sin(t * 5) * .006, press: seg(t, 1.72, 1.8), fire });
    c.restore(); dust(t, 30, [0, 250, 760, 1100], 3.2, 3);
  } else if (t < T2) {                                                 // 2: what he sees
    const u = t - T1, push = ease(seg(u, .72, 1.05));
    R.rear.visible = false; R.man.visible = false; R.flash.intensity = 42 * Math.exp(-u * 4.2); look([0, 1.45, lerp(2.7, 1.35, push) - u * .04], [0, lerp(.86, .52, push), -2.6], 42); paint(0, 'flash'); dust(t, 36, [200, 500, 800, 900], 2.8, 9);
  } else {                                                             // 3: alone in the long room
    const u = t - T2, pull = ease(seg(u, .12, .62)), d = ease(seg(u, .35, .95)), x = R.mc.getContext('2d');
    x.clearRect(0, 0, 760, 1400); manBack(x, d, u); R.mt.needsUpdate = true; R.man.visible = true; R.man.position.x = -.52; R.rear.visible = false;
    look([lerp(.12, .42, pull), lerp(1.5, 1.72, pull), lerp(3.2, 6.3, pull) + u * .03], [lerp(-.95, -.04, pull), lerp(1.2, .98, pull), -1.4], 46); paint(0, f); dust(t, 50, [300, 600, 780, 800], 2.4, 5);
  }
  let g = c.createRadialGradient(540, 900, 520, 540, 940, 1250); g.addColorStop(0, 'rgba(20,10,50,0)'); g.addColorStop(1, 'rgba(16,8,44,.62)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  if (fire > .015) { c.globalCompositeOperation = 'screen'; g = c.createRadialGradient(540, 620, 0, 540, 620, 1500); const a = t < T1 ? Math.min(1, fire * 1.35) : fire * 1.5; g.addColorStop(0, `rgba(255,255,255,${Math.min(1, a)})`); g.addColorStop(1, `rgba(225,232,255,${Math.min(1, a * .85)})`); c.fillStyle = g; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'source-over'; }
  c.globalCompositeOperation = 'soft-light'; c.globalAlpha = .15; const gx = Math.floor(rnd(f) * 200), gy = Math.floor(rnd(f + 9) * 200); for (let x = -gx; x < W; x += 512) for (let y = -gy; y < H; y += 512) c.drawImage(grain, x, y); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  for (const [a, b, s] of CAPS) if (t >= a && t < b) caption(s, t - a);
}
await document.fonts.load('800 100px "Baloo 2"', 'थोड़ा “”…'); const mini = document.createElement('canvas'); mini.width = 360; mini.height = 640;
window.shot = (f, check) => { draw(f); if (!check) return out.toDataURL('image/jpeg', .95); const m = mini.getContext('2d'); m.drawImage(out, 0, 0, 360, 640); m.fillStyle = '#fff'; m.font = '22px sans-serif'; m.fillText((f / FPS).toFixed(1) + 's', 8, 26); return mini.toDataURL('image/jpeg', .9); }; window.frames_ = FRAMES; window.ready = true;
