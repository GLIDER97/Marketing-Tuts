# Sculpts Riya in 3D (smooth shapes melted together, then turned into a mesh) -> work/style-3d/riya.json + riya.bin
# .venv/bin/python style-3d/sculpt.py [part ...]    1 unit = half a head. She looks to +z, y is up, the middle of the head is 0,0,0.
import sys, os, json, numpy as np
from concurrent.futures import ProcessPoolExecutor
from skimage.measure import marching_cubes; from fast_simplification import simplify
LIGHT = os.environ.get('LIGHT', '1') == '1'; OUT = os.path.join(os.path.dirname(__file__), '..', 'work', 'style-3d', 'mesh2' if LIGHT else 'mesh'); F = np.float32
v = lambda *a: np.array(a, F)
ln = lambda p: np.sqrt((p * p).sum(-1))
def ell(p, c, r): q = (p - v(*c)) / v(*r); k = ln(q); g = ln(q / v(*r)); return k * (k - 1) / np.maximum(g, 1e-5)
def sph(p, c, r): return ln(p - v(*c)) - r
def cap(p, a, b, r0, r1=None): a, b = v(*a), v(*b); r1 = r0 if r1 is None else r1; d = b - a; h = np.clip(((p - a) @ d) / (d @ d), 0, 1); return ln(p - a - h[..., None] * d) - (r0 + (r1 - r0) * h)
def su(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * h * k / 6
def ss(a, b, k): return -su(-a, b, k)          # a without b
def si(a, b, k): return -su(-a, -b, k)         # only where both are
def step(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def sx(p): q = p.copy(); q[..., 0] = np.abs(q[..., 0]); return q
hexc = lambda h: np.array([(int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)], F)
EYE = (.335, -.01, .45); ER = .27
def skull(p):
    q = sx(p); d = ell(q, (0, .24, -.1), (.83, .84, .88)); d = su(d, ell(q, (0, -.32, .1), (.585, .66, .63)), .3); d = su(d, ell(q, (0, -.83, .4), (.17, .15, .2)), .28)
    d = su(d, sph(q, (.385, -.33, .43), .25), .22); return su(d, ell(q, (0, -.6, .5), (.27, .2, .24)), .2)
def head(p):
    q = sx(p); d = skull(p); d = su(d, cap(q, (.16, .25, .68), (.5, .27, .5), .06), .16)                       # brow bone
    d = ss(d, sph(q, (EYE[0], EYE[1] + .022, EYE[2]), ER * 1.075), .06)
    d = su(d, cap(q, (0, .06, .68), (0, -.27, .86), .042, .07), .12); d = su(d, sph(q, (0, -.295, .875), .08), .06); d = su(d, ell(q, (.08, -.325, .81), (.052, .047, .07)), .05); d = ss(d, ell(q, (.045, -.375, .855), (.026, .026, .036)), .03)
    d = ss(d, cap(q, (0, -.42, .86), (0, -.47, .86), .02), .06)
    e = ell(q, (.85, -.1, -.1), (.075, .2, .13)); e = ss(e, ell(q, (.915, -.08, -.06), (.05, .13, .075)), .05); e = su(e, sph(q, (.845, -.27, -.05), .055), .06); d = su(d, e, .06)
    return su(d, su(cap(q, (0, -.6, -.16), (0, -1.75, -.26), .29, .31), ell(q, (0, -1.95, -.25), (.8, .32, .36)), .25), .16)
B = v(0, .97, -.5); AX = v(0, .8, -.6); U1 = v(1, 0, 0); U2 = np.cross(AX, U1)
fbm = lambda s: np.sin(s) * .5 + np.sin(s * 2.3 + 1.7) * .3 + np.sin(s * 5.1 + .6) * .2
def strand(p): d = p - B; return np.arctan2(d @ U2, d @ U1)
def hair(p):
    q = sx(p); d = ell(q, (0, .25, -.13), (.905, .93, .95)); d = su(d, ell(q, (0, -.2, -.45), (.7, .6, .52)), .2)
    f = strand(p); d = d - (.03 * fbm(f * 13) + .016 * fbm(f * 31)) * step(.15, .55, ln(p - B)) - .012
    face = ell(q, (.2, -.18, .95), (.57, .88, .87)); face = su(face, ell(q, (.8, -.42, .12), (.4, .47, .42)), .12); face = np.minimum(face, q[..., 1] + .72 + .1 * np.cos(q[..., 0] * 3))
    d = ss(d, face, .06); return ss(d, skull(p) + .05, .02)
def bunco(p): d = p - (B + AX * .2); h = d @ AX; x, y = d @ U1, d @ U2; r = np.hypot(x, y); return h, x, y, r
def bun(p):
    h, x, y, r = bunco(p); a = np.arctan2(y, x)
    t1 = np.hypot(r - .27, h) - .235; s1 = np.arctan2(h, r - .27) * 2 + a * 3; t1 = t1 - .035 * fbm(s1 * 1.5) - .012 * fbm(s1 * 5)
    h2 = h - .27; t2 = np.hypot(r - .12, h2) - .22; s2 = np.arctan2(h2, r - .12) * 2 - a * 2; t2 = t2 - .035 * fbm(s2 * 1.5 + 2) - .012 * fbm(s2 * 5)
    base = np.hypot(r - .33, h + .2) - .06
    return su(su(t1, t2, .05), base, .03)
def torso(p):
    q = sx(p); d = ell(q, (0, -2.75, -.2), (.9, 1.25, .56)); d = su(d, cap(q, (0, -1.98, -.28), (.86, -2.08, -.28), .34, .31), .3); d = su(d, ell(q, (.36, -2.75, .16), (.42, .42, .32)), .28); d = su(d, ell(q, (0, -4.6, -.2), (.95, 1.7, .6)), .5)
    return su(d, cap(q, (0, -1.5, -.25), (.75, -1.98, -.28), .2, .2), .3)
def top(p):
    d = torso(p); x, y, z = p[..., 0], p[..., 1], p[..., 2]
    w = .5 + .5 * np.sin(y * 7 + np.abs(x) * 9 + np.sin(x * 5 + y * 3) * 1.2); d = d - .022 * w * step(.35, .9, np.abs(x)) * step(-1.8, -2.3, y) - .02 * np.sin(y * 6 + np.sin(x * 4) * 1.5) * step(-3.2, -3.9, y)
    hole = cap(p, (0, -1.0, -.2), (0, -1.8, -.2), .4, .35); d = ss(d, hole, .05)
    return d
def collar(p):                                                          # knitted ring around the neck
    q = p - v(0, -1.77, -.1); y = q[..., 1] + .24 * q[..., 2] - .06 * np.abs(q[..., 0]); r = np.hypot(q[..., 0] / 1.02, q[..., 2] / 1.12); a = np.arctan2(q[..., 0], q[..., 2]); return np.hypot(r - .43, y * .7) - .07 - .007 * np.cos(a * 70)
def box2(x, y, cx, cy, hx, hy, r): a = np.abs(x - cx) - hx + r; b = np.abs(y - cy) - hy + r; return np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - r
def apron(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; t = torso(p); ax = np.abs(x); top_ = -2.42
    bib = np.maximum(box2(ax, y, 0, -3.6, .6, 1.18, .1), -z - .05); skirt = np.maximum(box2(ax, y, 0, -5.2, 1.05, 1.5, .15), -(z + .35)); front = su(bib, skirt, .25)
    st = np.maximum(np.abs(ax - (.5 + .06 * (y + 2.4))) - .095, -(y - top_ + .12)); st = np.maximum(st, -(z + .5)); k = (-y - 1.75) / 2.2; bk = np.maximum(np.minimum(np.abs(x - (.54 - 1.12 * k)), np.abs(x + (.54 - 1.12 * k))) - .095, z + .1)
    d = si(np.abs(t - .05) - .035, front, .035); d = np.minimum(d, si(np.abs(t - .055) - .03, np.minimum(st, bk), .03)); pk = si(np.abs(t - .12) - .028, box2(x, y, 0, -3.35, .4, .34, .08), .04); rim = si(np.abs(t - .15) - .02, box2(x, y, 0, -3.03, .4, .035, .03), .02)
    return su(np.minimum(d, 9), np.minimum(pk, rim), .02)
# hands: wrist at 0, fingers to +y, palm to +z, thumb to +x
def hand(p, curl, spread=.1, thumb=(.42, .34, .3), pinch=False):
    d = ell(p, (.0, .3, .02), (.215, .27, .1)); d = su(d, cap(p, (0, -.22, 0), (0, .12, 0), .125, .14), .12); nails = np.full(d.shape, 9, F)
    for i in range(4):
        bx = .155 - i * .105; L = (.2, .22, .205, .165)[i]; c = curl[i]; a = np.radians(8 + 0 * i); s = spread * (1.2 - i * .85); P = v(bx, .46 - .035 * abs(i - 1.2), .0); prev = P; ang = 0; r = .062 - .006 * (i == 3)
        for j, (l, cc) in enumerate(((L, c * .9), (L * .72, c * 1.25), (L * .58, c * .8))):
            ang += cc; dr = v(np.sin(s) * np.cos(ang), np.cos(ang) * np.cos(s), np.sin(ang)); nx = prev + dr * l; d = su(d, cap(p, prev, nx, r - j * .005, r - .005 - j * .005), .045 if j == 0 else .02); prev = nx
        n = v(0, -np.sin(ang), np.cos(ang)); nails = np.minimum(nails, ell(p, tuple(prev - n * .042 + dr * .012), (.04, .055, .05)))
    t0, t1, t2 = v(.13, .1, .05), v(.27, .26, .12), v(*thumb); d = su(d, cap(p, t0, t1, .09, .068), .09); d = su(d, cap(p, t1, t2, .068, .055), .03); nails = np.minimum(nails, sph(p, tuple(t2 + v(.03, .02, -.03)), .042)); return d, nails
HANDS = {'rest': dict(curl=(.3, .33, .36, .42), spread=.1, thumb=(.33, .42, .24)), 'grip': dict(curl=(.62, .85, 1.0, 1.1), spread=.03, thumb=(.16, .4, .3)), 'open': dict(curl=(.1, .13, .16, .22), spread=.22, thumb=(.44, .4, .12))}
body = lambda p: np.minimum(np.minimum(torso(p), head(p)), np.minimum(hair(p), bun(p)))
def skin(p, n):
    q = sx(p); c = np.tile(hexc('#cf8a63'), (len(p), 1)); mix = lambda c, h, w: c + (hexc(h) - c) * np.clip(w, 0, 1)[:, None]
    g = lambda cc, r: np.exp(-((q - v(*cc)) ** 2).sum(-1) / (r * r)); c = mix(c, '#dd6350', g((.44, -.34, .62), .2) * .45); c = mix(c, '#d9644a', g((0, -.3, .95), .13) * .5); c = mix(c, '#d0604a', g((.88, -.1, -.05), .2) * .45); c = mix(c, '#e8a472', g((0, .45, .75), .32) * .5)
    return mix(c, '#b0584e', g((.335, .1, .66), .15) * .25)
def const(h): return lambda p, n: np.tile(hexc(h), (len(p), 1))
def handcol(k):
    def f(p, n): c = np.tile(hexc('#cf8a63'), (len(p), 1)); w = step(.004, -.006, hand(p, **HANDS[k])[1])[:, None]; return c + (hexc('#a3173a') - c) * w
    return f
PARTS = {  # name: (shape, box, size of the grid, colour, shape that makes the soft shadow in the corners)
 'head': (head, (-1.0, 1.0, -2.0, 1.15, -1.05, 1.1), .015, skin, lambda p: np.minimum(head(p), np.minimum(hair(p), top(p)))),
 'hair': (hair, (-1.05, 1.05, -.85, 1.3, -1.25, .95), .0165, const('#2c1a26'), lambda p: np.minimum(hair(p), bun(p))),
 'bun': (bun, (-.65, .65, .55, 1.95, -1.45, .0), .015, const('#2c1a26'), lambda p: np.minimum(hair(p), bun(p))),
 'top': (top, (-1.4, 1.4, -5.9, -1.4, -1.0, .75), .026, const('#eda028'), lambda p: np.minimum(np.minimum(top(p), collar(p)), np.minimum(apron(p), head(p)))),
 'collar': (collar, (-.65, .65, -2.1, -1.35, -.7, .7), .0125, const('#d98a1c'), lambda p: np.minimum(np.minimum(collar(p), top(p)), head(p))),
 'apron': (apron, (-1.3, 1.3, -5.9, -1.45, -1.05, .95), .021, const('#3c3570'), lambda p: np.minimum(apron(p), top(p)))}
for k in HANDS: PARTS['hand_' + k] = (lambda p, k=k: hand(p, **HANDS[k])[0], (-.45, .6, -.35, 1.15, -.35, .75), .012, handcol(k), None)
KEEP = {'head': .3, 'hair': 1, 'bun': 1, 'coll': .3, 'hand': .3}  # part of the triangles that stays
def build(name):
    f, b, h, col, occ = PARTS[name]; occ = occ or f; ax = [np.arange(b[i], b[i + 1], h, F) for i in (0, 2, 4)]; X, Y = np.meshgrid(ax[1], ax[2], indexing='ij')
    vol = np.stack([f(np.stack([np.full_like(X, x), X, Y], -1)) for x in ax[0]]); V, T, _, _ = marching_cubes(vol, 0); V = (V * h + v(b[0], b[2], b[4])).astype(F)
    def grad(p, e=.006): return np.stack([f(p + v(*(e * (i == j) for j in range(3)))) - f(p - v(*(e * (i == j) for j in range(3)))) for i in range(3)], -1) / (2 * e)
    for _ in range(2): g = grad(V); V = V - np.clip(f(V), -h, h)[:, None] * g / np.maximum((g * g).sum(-1, keepdims=True), .2)
    if LIGHT and KEEP.get(name[:4], .15) < 1:  # fewer triangles where the shape is flat: every triangle smaller than a pixel costs drawing time and nobody sees it
        V, T = simplify(V, T, 1 - KEEP.get(name[:4], .15)); g = grad(V); V = (V - np.clip(f(V), -h, h)[:, None] * g / np.maximum((g * g).sum(-1, keepdims=True), .2)).astype(F)
    n = grad(V); n /= np.maximum(ln(n), 1e-6)[:, None]; a = np.ones(len(V), F)
    for d, w in ((.03, .5), (.08, .4), (.18, .32), (.36, .2)): a -= w * np.clip(d - occ(V + n * d), 0, d) / d
    a = np.clip(a, .12, 1); c = col(V, n); c = c * a[:, None] ** (v(.75, 1.05, 1.1) if name[:4] in ('head', 'hand') else v(1, 1, 1))
    fl = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T[:, ::-1] if (fl * n[T[:, 0]]).sum() < 0 else T
    os.makedirs(OUT, exist_ok=True); np.savez(f'{OUT}/{name}.npz', p=V, n=n, c=c.astype(F), i=T.astype(np.uint32)); return name, len(V), len(T)
if __name__ == '__main__':
    want = sys.argv[1:] or list(PARTS)
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(build, want): print(*r, flush=True)
    # front of the face as a height map, so lips and eyebrows can lie on it
    gx, gy = np.linspace(-.75, .75, 76, dtype=F), np.linspace(-1.1, .8, 96, dtype=F); X, Y = np.meshgrid(gx, gy); z = np.full_like(X, 1.2)
    for _ in range(60): q = np.stack([X, Y, z], -1); z -= np.clip(np.minimum(skull(q), head(q)), -.05, .05) * .8
    J, blob, off = {'parts': {}, 'eye': EYE, 'er': ER, 'B': B.tolist(), 'AX': AX.tolist(), 'U2': U2.tolist()}, [], 0
    for k in PARTS:
        D = np.load(f'{OUT}/{k}.npz'); J['parts'][k] = {}
        for a in 'pnci': b = D[a].tobytes(); J['parts'][k][a] = [off, D[a].size]; blob.append(b); off += len(b)
    J['face'] = [off, z.size]; blob.append(z.astype(F).tobytes()); open(f'{OUT}/riya.bin', 'wb').write(b''.join(blob)); json.dump(J, open(f'{OUT}/riya.json', 'w')); print(round(off / 1e6, 1), 'MB')
