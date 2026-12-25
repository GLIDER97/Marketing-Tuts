// The photographer. Drawn new for this test: grey moustache, square glasses pushed up, green half sweater.
// Light comes from the LEFT of the picture in the close-up and from the RIGHT in the back view (same window).
import { ink, shape, flat, hatch, tube, limb, curve, trace, lerp, ease, seg, clamp, back, INK } from './ink.js';
const SKIN = '#d9835a', SKIN_D = '#a5506a', LIT = '#ffb877', NOSE = '#d96c52', HAIR = '#2a2230', GREY = '#a7a3b5';
const SHIRT = '#f3e3c3', SHIRT_D = '#a98fae', VEST = '#1f7a6c', VEST_D = '#17475f', STRAP = '#d8372f';

export function camera(c, fire) {
  // body
  shape(c, [[-222, -96], [222, -96], [222, 140], [-222, 140]], '#2c2a38', 9, { sharp: true, inside: c => {
    flat(c, [[-230, -100], [230, -100], [230, -42], [-230, -42]], '#c9c5d2', true);
    flat(c, [[60, -100], [230, -100], [230, -42], [60, -42]], '#8d86a5', true);
    hatch(c, -220, -30, 440, 165, 60, { a: .8, len: 12, lw: 3.5, color: '#4a4660', seed: 4 });
    flat(c, [[120, -42], [230, -42], [230, 145], [150, 145]], 'rgba(30,18,60,.45)', true);
  } });
  ink(c, [[-222, -42], [0, -40], [222, -42]], 6, { taper: .1 });
  shape(c, [[-78, -96], [-56, -168], [56, -168], [78, -96]], '#c9c5d2', 8, { sharp: true, inside: c => flat(c, [[14, -170], [80, -170], [90, -90], [30, -90]], '#8d86a5', true) });
  shape(c, [[-92, -250], [92, -250], [92, -172], [-92, -172]], '#3a3648', 8, { sharp: true });
  shape(c, [[-74, -236], [74, -236], [74, -186], [-74, -186]], fire > .02 ? '#ffffff' : '#e9e3f2', 5, { sharp: true, inside: c => { for (let i = -60; i < 80; i += 22) ink(c, [[i, -236], [i - 8, -186]], 3, { color: '#a79fbd', taper: 0 }); } });
  shape(c, [[-196, -122], [-138, -122], [-138, -98], [-196, -98]], '#d8372f', 6, { sharp: true });
  // lens
  const ring = (r, col, w) => shape(c, Array.from({ length: 14 }, (_, i) => [Math.cos(i / 14 * 6.283) * r, 28 + Math.sin(i / 14 * 6.283) * r]), col, w);
  ring(124, '#1c1a26', 9); ring(102, '#565069', 5); ring(84, '#15121f', 5); ring(64, '#2b3a86', 5);
  c.save(); trace(c, curve(Array.from({ length: 14 }, (_, i) => [Math.cos(i / 14 * 6.283) * 62, 28 + Math.sin(i / 14 * 6.283) * 62]), true)); c.clip();
  flat(c, [[-70, 40], [-20, 10], [40, 30], [75, 70], [40, 110], [-60, 110]], '#5a3f9c');
  flat(c, [[-46, -18], [-10, -30], [-4, 0], [-38, 18]], '#ffd6a0'); flat(c, [[18, 58], [34, 50], [38, 66], [22, 72]], '#9fd0ff'); c.restore();
}
function hand(c, side) {            // side -1: left of the picture, 1: right
  const lit = side < 0, sk = lit ? SKIN : '#b9606a';
  for (let i = 3; i >= 0; i--) {
    const y = -34 + i * 47;
    shape(c, [[side * 262, y - 25], [side * 200, y - 27], [side * 146, y - 20], [side * 134, y], [side * 146, y + 20], [side * 200, y + 25], [side * 262, y + 25]], sk, 7, { inside: c => {
      if (lit) flat(c, [[-270, y - 32], [-140, y - 30], [-140, y - 13], [-270, y - 10]], LIT); } });
    ink(c, [[side * 160, y - 9], [side * 150, y], [side * 160, y + 9]], 4);                    // nail
    ink(c, [[side * 214, y - 12], [side * 209, y + 2], [side * 214, y + 12]], 3.5);
  }
}
export function manClose(c, p) {
  // p: smile, talk, blink, raise (0 camera at chest, 1 at eye), press, tilt, brow, t
  // also: sad (0-1), hair (0-1, one hand smooths the hair), look [x, y] (where the eyes go), nocam (no camera and no hands)
  // for a cover: eye (1.3 = bigger eyes), iris (.7 = small, frightened), tear (0-1), plain (no small lines on the clothes), rough (more stubble and lines in the face)
  p = { smile: 0, talk: 0, blink: 0, brow: 0, tilt: 0, press: 0, fire: 0, ...p }; const sad = p.sad || 0, hr = p.hair || 0, [lx, ly] = p.look || [0, 0];
  const camY = lerp(585, 12, p.raise), camX = lerp(0, -6, p.raise), el = p.raise;
  // ---- body
  const br = Math.sin(p.t * 3) * 4;
  c.save(); c.translate(0, br);
  shape(c, [[-150, 380], [-300, 430], [-430, 520], [-500, 760], [-520, 1900], [520, 1900], [500, 760], [430, 520], [300, 430], [150, 380], [0, 420]], SHIRT, 10, { inside: c => {
    flat(c, [[60, 300], [600, 400], [600, 2000], [120, 2000], [170, 800]], SHIRT_D);
    hatch(c, -480, 540, 140, 500, 26, { a: 1.35, len: 60, lw: 4, seed: 11 });
  } });
  shape(c, [[-205, 402], [-330, 440], [-352, 640], [-372, 1000], [-390, 1900], [390, 1900], [372, 1000], [352, 640], [330, 440], [205, 402], [110, 560], [0, 730], [-110, 560]], VEST, 10, { inside: c => {
    flat(c, [[40, 700], [120, 520], [240, 380], [600, 400], [600, 2000], [90, 2000], [130, 950]], VEST_D);
    if (!p.plain) for (let y = 470; y < 1900; y += 54) hatch(c, -390, y, 780, 12, 34, { a: 1.2, len: 24, lw: 4, color: '#0e3440', seed: y });
    for (const x of [-250, -170, 170, 250]) ink(c, [[x, 420], [x * 1.04, 800], [x * 1.1, 1900]], 7, { color: '#e9b44a', taper: 0 });
  } });
  for (const s of [-1, 1]) ink(c, [[s * 205, 402], [s * 110, 560], [0, 730]], 22, { color: '#e9b44a', taper: .1 });
  // strap
  if (!p.nocam) for (const s of [-1, 1]) { const q = [[s * 190, 385], [s * lerp(235, 300, el), lerp(560, 330, el)], [camX + s * 218, camY - 40]]; ink(c, q, 36, { taper: 0 }); ink(c, q, 23, { taper: 0, color: s < 0 ? STRAP : '#8e2440' }); }
  c.restore();

  // ---- neck and head
  c.save(); c.translate(0, 300); c.rotate(p.tilt); c.translate(0, -300 + br * .6);
  shape(c, [[-118, 240], [-128, 380], [-150, 430], [0, 520], [150, 430], [128, 380], [118, 240]], SKIN, 9, { inside: c => { flat(c, [[-130, 330], [-40, 372], [60, 372], [200, 250], [200, 560], [20, 560], [-30, 440]], SKIN_D); } });
  shape(c, [[-150, 372], [-215, 402], [-190, 520], [-110, 560], [-20, 500], [-90, 440]], SHIRT, 8);
  shape(c, [[150, 372], [215, 402], [190, 520], [110, 560], [20, 500], [90, 440]], SHIRT_D, 8);
  // ears
  shape(c, [[-196, -34], [-244, -58], [-272, -10], [-258, 72], [-214, 112], [-190, 90]], LIT, 8); ink(c, [[-226, -26], [-250, 10], [-228, 60]], 5);
  shape(c, [[196, -34], [244, -58], [272, -10], [258, 72], [214, 112], [190, 90]], SKIN_D, 8); ink(c, [[226, -26], [250, 10], [228, 60]], 5);
  // face
  const face = [[-198, -130], [-212, 0], [-206, 120], [-186, 220], [-132, 306], [-40, 350], [40, 350], [132, 306], [186, 220], [206, 120], [212, 0], [198, -130], [120, -230], [-120, -230]];
  shape(c, face, SKIN, 10, { inside: c => {
    flat(c, [[92, -260], [70, -120], [112, -40], [60, 40], [96, 140], [120, 190], [70, 270], [20, 380], [260, 380], [260, -260]], SKIN_D);        // hard shadow
    flat(c, [[-230, -200], [-186, -150], [-190, 0], [-180, 120], [-158, 214], [-104, 300], [-60, 360], [-240, 360]], LIT);                       // window light
    flat(c, [[-172, 96], [-120, 74], [-72, 96], [-80, 142], [-130, 158], [-172, 138]], '#e8604f');
    flat(c, [[92, 98], [134, 78], [176, 100], [172, 142], [126, 158], [90, 138]], '#b03c5c');
    hatch(c, -170, 92, 92, 54, 11, { a: -.9, len: 30, lw: 3, color: '#8d2f3f', seed: 21 }); hatch(c, 96, 92, 76, 54, 9, { a: -.9, len: 30, lw: 3, color: '#5d1f48', seed: 22 });
    hatch(c, 40, 296, 130, 46, 16, { a: -.7, len: 26, lw: 3.5, seed: 24 });
    hatch(c, -150, 262, 90, 60, 14, { a: -1.2, len: 12, lw: 3, color: '#7e5a6a', seed: 25 });
  } });
  if (p.rough) { c.save(); trace(c, curve(face, true)); c.clip(); hatch(c, -176, 214, 352, 118, 120, { a: -1.1, len: 13, lw: 3.4, color: '#3b2436', seed: 31 }); hatch(c, 70, 150, 120, 150, 26, { a: -.8, len: 34, lw: 3.4, color: '#4a1c44', seed: 32 }); for (const s of [-1, 1]) for (let k = 0; k < 3; k++) ink(c, [[s * (58 + k * 6), 62 + k * 13], [s * 100, 76 + k * 13], [s * (142 - k * 8), 62 + k * 13]], 4 - k * .6, { color: '#6d2a3a' }); for (let k = 0; k < 2; k++) ink(c, [[-14 + k * 26, -64], [-10 + k * 20, -40], [-16 + k * 28, -16]], 5); c.restore(); }
  // eyes
  for (const s of [-1, 1]) {
    const x = s * 96, sq = p.smile * 9, open = 1 - p.blink; if (p.eye) { c.save(); c.translate(x, 6); c.scale(p.eye, p.eye * 1.12); c.translate(-x, -6); }
    if (open > .3) {
      shape(c, [[x - 54, 12], [x - 26, -20], [x + 14, -26], [x + 52, 6], [x + 22, 30 - sq], [x - 24, 32 - sq]], s < 0 ? '#fff6e4' : '#d9c6dd', 5, { inside: c => {
        flat(c, Array.from({ length: 10 }, (_, i) => [x + 4 + lx + 25 * (p.iris || 1) * Math.cos(i * .628), 2 + ly + 25 * (p.iris || 1) * Math.sin(i * .628)]), '#3a1d1c');
        flat(c, Array.from({ length: 8 }, (_, i) => [x - 6 + lx + 7.5 * Math.cos(i * .785), -8 + ly + 7.5 * Math.sin(i * .785)]), '#ffffff');
        if (p.tear) { flat(c, Array.from({ length: 8 }, (_, i) => [x + 13 + lx + 4.5 * Math.cos(i * .785), 10 + ly + 4.5 * Math.sin(i * .785)]), '#ffffff'); flat(c, [[x - 60, 20], [x - 20, 25], [x + 24, 23], [x + 60, 10], [x + 60, 50], [x - 60, 50]], 'rgba(170,225,255,.85)'); } } });
      ink(c, [[x - 60, 16], [x - 28, -22], [x + 14, -29], [x + 60, 10]], 13);
    } else ink(c, [[x - 58, 8], [x - 20, 24], [x + 18, 24], [x + 58, 6]], 12);
    ink(c, [[x - 40, 48], [x, 58 - sq * .5], [x + 42, 46]], 5); if (p.eye) c.restore();
    for (let k = 0; k < 3; k++) ink(c, [[s * 160, 4 + k * 14], [s * 178, -4 + k * 18], [s * 196, -8 + k * 24]], 4.5);
    const b = p.brow * -26;                                                                                    // eyebrows
    const bi = b * 1.3 - sad * 30, bo = b * .7 + sad * 18; shape(c, [[s * 40, -56 + bi], [s * 96, -98 + b], [s * 166, -72 + bo], [s * 160, -54 + bo], [s * 98, -70 + b], [s * 46, -32 + bi]], HAIR, 5);
    for (let k = 0; k < 5; k++) ink(c, [[s * (62 + k * 20), -58 + b - (k % 3) * 6], [s * (74 + k * 20), -76 + b - (k % 2) * 6]], 4, { color: GREY });
  }
  if (p.tear) { const d = lerp(70, 210, p.tear); flat(c, curve([[-140, 40], [-128, 44], [-120, 90], [-126, d], [-138, d + 4], [-136, 96]], true), 'rgba(200,236,255,.55)', true); shape(c, [[-131, d - 22], [-119, d + 2], [-122, d + 16], [-132, d + 21], [-142, d + 16], [-144, d + 2]], '#d9f1ff', 4, { inside: c => flat(c, [[-139, d + 2], [-133, d - 2], [-132, d + 9], [-138, d + 11]], '#ffffff') }); }
  ink(c, [[-90, -150 - p.brow * 12], [-20, -162 - p.brow * 12], [70, -148 - p.brow * 12]], 5); ink(c, [[-60, -178 - p.brow * 8], [0, -186 - p.brow * 8], [50, -178 - p.brow * 8]], 4);
  // smile creases, mouth
  const m = p.talk, sm = p.smile;
  ink(c, [[-62, 112], [-112, 160], [-128, 226]], 6); ink(c, [[62, 112], [112, 160], [128, 226]], 6);
  shape(c, [[-86 - sm * 14, 214 - sm * 8 + sad * 34], [0, 232], [86 + sm * 14, 214 - sm * 8 + sad * 34], [66, 252 + m * 34], [0, 266 + m * 52 - sad * 14], [-66, 252 + m * 34]], '#5a1428', 7, { inside: c => {
    flat(c, [[-110, 190], [110, 190], [90, 240 + sm * 4], [0, 254], [-90, 240 + sm * 4]], '#fff3df'); flat(c, [[-46, 282 + m * 30], [0, 262 + m * 34], [46, 282 + m * 30], [40, 340], [-40, 340]], '#e0605e'); } });
  ink(c, [[-30, 290 + m * 48], [0, 296 + m * 50], [30, 290 + m * 48]], 5);
  // moustache
  shape(c, [[0, 158], [-34, 146], [-84, 160], [-132, 196 - sm * 10 + sad * 16], [-150, 226 - sm * 16 + sad * 30], [-96, 222], [-40, 216], [0, 206], [40, 216], [96, 222], [150, 226 - sm * 16 + sad * 30], [132, 196 - sm * 10 + sad * 16], [84, 160], [34, 146]], '#37303f', 7, { inside: c => {
    for (let k = 0; k < 13; k++) for (const s of [-1, 1]) ink(c, [[s * (6 + k * 10), 156 + k * .6], [s * (14 + k * 11.5), 186], [s * (24 + k * 12), 222]], 4.5, { color: k % 3 ? GREY : '#6d667c' }); } });
  // nose
  flat(c, [[-6, -20], [14, 0], [40, 84], [52, 124], [30, 154], [-6, 160], [-42, 150], [-46, 122], [-24, 92], [-14, 30]], NOSE); flat(c, [[10, 0], [42, 84], [54, 124], [30, 156], [10, 150], [22, 110]], '#a4405c');
  flat(c, [[-30, 108], [-18, 98], [-12, 110], [-22, 122]], '#ffd3a0');
  ink(c, [[2, -14], [22, 40], [46, 92], [54, 126], [32, 154]], 8); ink(c, [[-24, 98], [-46, 120], [-42, 148], [-22, 152]], 6.5); ink(c, [[-20, 150], [2, 160], [24, 152]], 6);
  // hair, swept back
  shape(c, [[-204, 20], [-236, -90], [-232, -210], [-160, -318], [-30, -366], [110, -352], [214, -262], [240, -130], [206, 20], [194, -70], [172, -150], [110, -212], [20, -196], [-60, -222], [-140, -188], [-184, -110], [-190, -50]], HAIR, 9, { inside: c => {
    flat(c, [[-250, 40], [-250, -70], [-214, -110], [-196, -60], [-186, 30]], '#8f879f'); flat(c, [[250, 40], [250, -70], [214, -110], [200, -60], [192, 30]], '#5a5074');
    for (let k = 0; k < 26; k++) { const x = -176 + k * 14.5; ink(c, [[x, -168 - 40 * Math.sin((k + 1) / 27 * 3.1)], [x + 14 + k * .6, -270], [x * .62 + 60, -352]], 4.5 + (k % 3), { color: k % 4 === 0 ? GREY : (x < -40 ? '#8f6d78' : '#544a66') }); }
    for (let k = 0; k < 7; k++) { ink(c, [[-190 - k * 6, 20 - k * 6], [-200 - k * 5, -80], [-206 - k * 3, -176]], 4); ink(c, [[194 + k * 6, 20 - k * 6], [202 + k * 5, -80], [208 + k * 3, -176]], 4); } } });
  ink(c, [[-226, -200], [-158, -310], [-34, -356]], 11, { color: LIT });
  // glasses pushed up on the hair
  for (const s of [-1, 1]) shape(c, [[s * 26, -292], [s * 160, -276], [s * 168, -204], [s * 140, -178], [s * 44, -186], [s * 22, -214]], 'rgba(190,220,255,.35)', 0), ink(c, [[s * 26, -292], [s * 160, -276], [s * 168, -204], [s * 140, -178], [s * 44, -186], [s * 22, -214]], 13, { closed: true, color: '#120c16' });
  ink(c, [[-24, -246], [0, -258], [24, -246]], 13, { taper: 0 }); flat(c, [[-140, -262], [-112, -266], [-132, -204], [-150, -206]], '#fff', true);
  c.restore();

  // ---- arms, camera, hands (in front)
  if (p.nocam) return;
  c.save(); c.translate(0, br);
  for (const s of [-1, 1]) {
    const up = s < 0 ? hr : 0, sw = Math.sin((p.t || 0) * 13) * 16 * up, E = [s * lerp(lerp(452, 440, el), 610, up), lerp(lerp(1010, 640, el), 330, up)], H = [lerp(camX + s * 268, -262, up), lerp(camY + 50, -196 + sw, up)];
    const at = k => [lerp(E[0], H[0], k), lerp(E[1], H[1], k)], A = [s * 424, 596], col = s < 0 ? SHIRT : SHIRT_D, dk = s < 0 ? '#cbb09c' : '#7d6690';
    tube(c, at(.5), H, 50, 52, s < 0 ? SKIN : '#b9606a', 9, { cap: 1 });
    limb(c, [[A, E, 94, 92], [E, at(.62), 92, 70]], col, 9);
    flat(c, [[s * 356, 480], [s * 420, 508], [s * 470, 560], [s * 440, 640], [s * 372, 640]], col);                                                 // no line where the arm meets the shoulder
    const P = [E[0] - s * 66, E[1] - 78]; for (const [x, y, w] of [[10, -84, 6], [-2, -30, 5]]) ink(c, [[P[0] - s * 14, P[1] + 6], [(P[0] + E[0] + s * x) / 2, (P[1] + E[1] + y) / 2 + 20], [E[0] + s * x, E[1] + y]], w);     // folds at the elbow
    const q = at(.64), r = at(.56), nx = -(H[1] - E[1]), ny = H[0] - E[0], m = Math.hypot(nx, ny), f = (p, w) => [[p[0] - nx / m * w, p[1] - ny / m * w], [p[0], p[1] + 8], [p[0] + nx / m * w, p[1] + ny / m * w]];
    ink(c, f(q, 72), 9, { taper: .1 }); ink(c, f(r, 74), 5, { color: dk, taper: .1 });
  }
  c.translate(camX, camY); c.rotate(p.camRot || 0); camera(c, p.fire || 0); if (hr < .5) hand(c, -1); hand(c, 1);
  if (hr >= .5) { c.restore(); c.save(); c.translate(-262, -196 + br + Math.sin(p.t * 13) * 16); c.rotate(-.12); shape(c, [[-58, 66], [-66, 0], [-40, -56], [20, -70], [58, -40], [52, 26], [34, 70]], SKIN, 8, { inside: c => flat(c, [[-80, 80], [-80, -40], [-40, -60], [-30, 80]], LIT) }); for (let k = 0; k < 4; k++) { const y = -66 + k * 31; shape(c, [[14, y - 17], [84, y - 28], [128, y - 14], [130, y + 8], [84, y + 6], [16, y + 17]], SKIN, 7, { inside: c => flat(c, [[0, y - 34], [140, y - 34], [120, y - 12], [0, y - 6]], LIT) }); } c.restore(); return; }
  const pr = p.press * 14;                                                                                     // finger on the button
  shape(c, [[-262, -52], [-250, -104], [-206, -150 + pr], [-160, -152 + pr], [-140, -132 + pr], [-158, -112 + pr], [-196, -106 + pr], [-214, -56]], SKIN, 7); ink(c, [[-160, -146 + pr], [-148, -134 + pr], [-158, -122 + pr]], 4);
  c.restore();
}

// Back view, on a 760 x 1400 sheet, feet at y 1360. d: 0 camera at the eye, 1 arms hanging down
export function manBack(c, d, t) {
  const dr = d * 16, L = (a, b) => a.map((v, i) => lerp(v, b[i], d)), sw = Math.sin(t * 5) * 14 * d;
  const RIM = '#ffb066';
  c.save(); c.translate(380, 0);
  const arm = (s, front) => {
    const S0 = [s * 158, 392 + dr], E = L([s * 256, 520], [s * 196, 610 + dr]), H = L([s * 84, 196], [s * 190, 800 + dr]);
    if (front !== (d > .45)) return;
    limb(c, [[S0, E, 54, 44], [E, H, 44, 31]], s > 0 ? SHIRT : SHIRT_D, 7, { mid: 1 }); ink(c, [[E[0] - 30, E[1] - 8], [E[0], E[1] + 8], [E[0] + 28, E[1] - 4]], 5);
    if (d > .45) {
      shape(c, [[H[0] - 30, H[1] - 6], [H[0] + 30, H[1] - 6], [H[0] + 34, H[1] + 50], [H[0] + 8, H[1] + 84], [H[0] - 26, H[1] + 62]], s > 0 ? SKIN : SKIN_D, 7);
      if (s > 0) { const X = H[0] + 6 + sw, Y = H[1] + 176; ink(c, [[H[0] - 8, H[1] + 50], [X - 46, Y - 40]], 12, { taper: 0 }); ink(c, [[H[0] + 10, H[1] + 50], [X + 46, Y - 40]], 12, { taper: 0 });
        ink(c, [[H[0] - 8, H[1] + 50], [X - 46, Y - 40]], 6, { taper: 0, color: STRAP }); ink(c, [[H[0] + 10, H[1] + 50], [X + 46, Y - 40]], 6, { taper: 0, color: STRAP });
        shape(c, [[X - 62, Y - 44], [X + 62, Y - 44], [X + 62, Y + 36], [X - 62, Y + 36]], '#2c2a38', 8, { sharp: true }); flat(c, [[X + 30, Y - 40], [X + 58, Y - 40], [X + 58, Y + 32], [X + 30, Y + 32]], '#6d5a78', true); }
    }
  };
  arm(-1, false); arm(1, false);
  // legs, shoes
  for (const s of [-1, 1]) {
    shape(c, [[s * 30, 1322], [s * 40, 1366], [s * 100, 1372], [s * 132, 1352], [s * 112, 1316]], '#241a24', 8);
    shape(c, [[s * 4, 800], [s * 138, 790], [s * 134, 1060], [s * 118, 1330], [s * 28, 1330], [s * 16, 1060]], '#4a3a66', 9, { inside: c => { if (s > 0) flat(c, [[104, 780], [150, 780], [150, 1340], [92, 1340], [100, 1060]], '#d08a5a'); hatch(c, s > 0 ? 10 : -140, 820, 120, 480, 14, { a: 1.4, len: 60, lw: 4.5, seed: 60 + s }); } });
  }
  // body
  shape(c, [[-60, 306 + dr], [-150, 336 + dr], [-192, 410 + dr], [-176, 600], [-150, 850], [0, 868], [150, 850], [176, 600], [192, 410 + dr], [150, 336 + dr], [60, 306 + dr]], VEST_D, 9, { inside: c => {
    flat(c, [[70, 280], [220, 300], [220, 900], [96, 900], [112, 620], [84, 440]], VEST); flat(c, [[164, 330], [220, 330], [220, 900], [138, 900], [156, 640]], RIM);
    for (let y = 400; y < 860; y += 44) hatch(c, -190, y, 380, 10, 20, { a: 1.2, len: 20, lw: 4, color: '#0d2f42', seed: y });
    ink(c, [[-190, 806], [0, 822], [190, 806]], 22, { color: '#e9b44a', taper: 0 }); } });
  // neck, head
  const hy = dr * 1.8 + d * 8; c.translate(0, hy); c.rotate(-.02 - d * .05);
  shape(c, [[-46, 250], [-52, 326], [0, 342], [52, 326], [46, 250]], SKIN_D, 8);
  shape(c, [[-66, 306], [0, 328], [66, 306], [70, 338], [0, 362], [-70, 338]], SHIRT, 7);
  shape(c, [[-84, 160], [-112, 156], [-114, 204], [-86, 222]], SKIN_D, 7); shape(c, [[84, 160], [112, 156], [114, 204], [86, 222]], LIT, 7);
  shape(c, [[-92, 180], [-98, 110], [-60, 48], [0, 34], [60, 48], [98, 110], [92, 180], [70, 256], [0, 280], [-70, 256]], HAIR, 9, { inside: c => {
    flat(c, [[-100, 200], [-60, 236], [60, 236], [100, 190], [100, 300], [-100, 300]], '#7a7090'); for (let k = 0; k < 13; k++) ink(c, [[-72 + k * 12, 66 + Math.abs(k - 6) * 6], [-78 + k * 13, 160], [-60 + k * 10, 262]], 5, { color: k > 8 ? '#c98f7a' : k % 3 ? '#4d4462' : GREY });
    flat(c, [[78, 60], [110, 100], [104, 200], [80, 250], [84, 160]], RIM); } });
  c.restore(); c.save(); c.translate(380, 0); arm(-1, true); arm(1, true); c.restore();
}
