# .venv/bin/python style-3d/mix.py   voice + effects + music in stereo -> work/style-3d/test-3d.mp4. Every sound sits where the thing is in the picture (left, right, near, far).
import sys, json, os, subprocess, numpy as np; sys.path.insert(0, 'parts'); from sound import *
from scipy.signal import fftconvolve
W = 'work/style-3d'; L = json.load(open('work/sheesha/time.json'))['lines']; END = 7.0; TB, TC, TD, TE = 2.49, 4.02, 5.0, 5.92; LAND = TE + .42; N = int(END * SR)
class St:                                                       # stereo track: pan -1 left .. 1 right, far 0 near .. 1 far away (softer, more room)
    def __init__(s): s.x = np.zeros((N + 3 * SR, 2)); s.w = np.zeros((N + 3 * SR, 2))
    def add(s, at, x, g=1, pan=0, far=.15, to=None):
        i = max(0, int(at * SR)); n = len(x); p = np.linspace(pan, pan if to is None else to, n); a = (p + 1) * np.pi / 4; y = np.stack([x * np.cos(a), x * np.sin(a)], 1) * g * 1.3; e = min(len(s.x), i + n); s.x[i:e] += y[:e - i] * (1 - .4 * far); s.w[i:e] += y[:e - i] * far
def hall(x, d=.9):                                              # a small room with soft walls, different left and right
    out = []
    for c in (0, 1): h = noise(d) * np.exp(-T(d) * 7) ; h = filt(h, 'band', [220, 5600]); h /= np.sqrt((h ** 2).sum()); out.append(fftconvolve(x[:, c], h)[:len(x)])
    return np.stack(out, 1)
def sweep(d, a, b, sharp=2.2):                                  # air when the camera flies: the sound climbs and falls with the move
    n = int(d * SR); x = noise(d); u = np.linspace(0, 1, n); out = np.zeros(n); K = 24
    for k in range(K): f = a * (b / a) ** (k / (K - 1)); w = np.maximum(0, 1 - np.abs(u * (K - 1) - k)); out += filt(x, 'band', [f * .7, min(f * 1.5, 20000)]) * w
    return out * np.sin(np.pi * u) ** sharp
def shimmer(d=1.4, base=79): t = T(d); return sum(np.sin(2 * np.pi * hz(base + m) * t * (1 + .004 * np.sin(2 * np.pi * (3 + i) * t)) + i) * np.exp(-t * (1.6 + .4 * i)) * np.minimum(t / .02, 1) for i, m in enumerate((0, 7, 11, 14, 19))) * .13      # glass that becomes water
def sub(f0=92, f1=34, d=.9): t = T(d); f = f1 + (f0 - f1) * np.exp(-t * 7); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, .004, 3.6)
def rev(x): return x[::-1].copy()
def cloth(d=.3, r=16): t = T(d); return fade(filt(noise(d), 'band', [500, 3600]) * np.sin(np.pi * t / d) ** 1.4 * (.55 + .45 * np.sin(2 * np.pi * r * t)) * .5)
def zap(d=.08): t = T(d); return fade(np.tanh(4 * np.sin(2 * np.pi * 100 * t)) * filt(noise(d), 'high', 2500) * .4 + np.sign(np.sin(2 * np.pi * 118 * t)) * .1, .001, .01)
def wood(f=900): t = T(.12); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.7 * t)) * env(.12, .0006, 48) * .6
def glint(m=100): return bell(m, .5) * .6
F, M = St(), St(); s, m = F.add, M.add
# 1 the lights go on one after another, from the middle of the frame to both sides, then a warm hum
for i in range(9): s(.0 + i * .036, click(1500 + 130 * i, .04, 95), .5, -.09 * i, .3); s(.0 + i * .036, click(1560 + 130 * i, .04, 95), .5, .09 * i, .3)
s(0, sub(70, 50, .5), .5); t = T(END); hum = (np.sin(2 * np.pi * 100 * t) + .4 * np.sin(2 * np.pi * 200 * t) + .15 * np.sin(2 * np.pi * 300 * t)) * .011 + filt(noise(END), 'band', [150, 900]) * .012; g = np.ones(N); g[int((TB + .24) * SR):int((TB + .62) * SR)] = .4; g[int((TC - .32) * SR):int((TC + .08) * SR)] = 0; s(0, hum * g, 1, 0, .4)
s(1.18, sweep(.44, 400, 3800), 1.15, .7, .1, -.6); s(1.44, sparkle(86), .42, .45, .3); s(1.3, cloth(.24), .6, -.5); s(1.5, thud(58, .4), .55)
# 2 the reflection stops copying: glass creaks, bulbs flicker, sleeves, the eyebrow has its own small note
for i in range(4): s(TB + .24 + i * .1, zap(.045 + .02 * (i % 2)), .7, -.6 + .4 * i, .3)
s(TB + .14, cloth(.2), .35, .6); s(TB + .52, cloth(.22), .35, .7); s(TB + .3, shimmer(.9, 70), .35, -.1, .7); s(TB + .6, cloth(.36, 11), 1.1, -.1); s(TB + .84, thud(74, .22), .7, -.1); s(TB + .68, sweep(.32, 300, 1900), .8, -.5, .1, .1); s(TB + .9, pluck(76, .5), .5, .2); s(TB + .97, pluck(81, .6), .5, .2)
# 3 breath in, silence, then she comes out of the glass
r = rev(shimmer(1.0, 72)) * np.linspace(0, 1, SR) ** 2; s(TC - .98, r[:int(.92 * SR)], 1.0, 0, .4); s(TC + .06, sweep(.36, 260, 5200, 1.4), 2.3, 0, .1); s(TC + .12, sub(120, 36, .6), 1.4); s(TC + .13, shimmer(1.7, 76), .5, .1, .6)
for i in range(7): s(TC + .2 + i * .07 + .02 * (i % 2), np.sin(2 * np.pi * (520 + 160 * i) * T(.07) * (1 + 3 * T(.07))) * env(.07, .003, 40), .3, (-1) ** i * .6, .5)
s(TC + .02, cloth(.2), .7)
# 4 the shock: a slap of strings, the brush leaves her hand and turns
hit = put((0, thud(48, .9) * 1.2), (0, clap() * .6), (0, sum(pluck(n, 1.2, .7) for n in (50, 56, 62, 68)) * .32)); s(TD + .08, hit, 1.0); s(TD + .04, sweep(.34, 500, 4200), 1.4, .5, .1, -.4); s(TD + .1, cloth(.2), .8)
for i in range(8): s(TD + .16 + i * .135 + .004 * i * i, sweep(.1, 900, 2400, 1), .75 - .04 * i, .4 + .05 * i, .2)
s(TD + .34, heart(), 1.0); s(TE + .02, heart(), .7)
# 5 the camera flies around, the brush lands in the powder, a cloud, a last look
s(TE + .28, sweep(.5, 350, 2600), 1.2, -.6, .1, .6); s(LAND, wood(1150), .9, .45); s(LAND, filt(noise(.5), 'low', 900) * env(.5, .004, 9), 1.5, .4); s(LAND + .02, thud(66, .35), .8, .4)
for i, (d, k) in enumerate(((.12, .6), (.2, .45), (.26, .32), (.3, .22))): s(LAND + d, wood(1400 + 220 * i), k, .5 + .06 * i, .3)
s(LAND + .06, filt(noise(.7), 'high', 4500) * env(.7, .08, 5), .16, .4, .5); s(6.62, glint(98), .5, .35, .5)
# music: small, sneaking, stops before the reflection speaks
B = .3; line = [45, None, 52, 57, None, 52, 56, None]
for i in range(int((TC - .4) / B)): n = line[i % 8]; m(i * B, pluck(n, .7, .35), .42, -.25, .3) if n else None; m(i * B, hat(), .12 if i % 2 else .2, .4, .2)
for i, n in enumerate((69, 72, 76, 72, 68, 71, 76, 71)): m(.3 + i * .45, pluck(n, .5, .6), .2, .35, .5) if .3 + i * .45 < TC - .5 else None
m(TB, soft(45, 1.5, .3), .16, 0, .5); m(TB, soft(51, 1.5, .5), .13, 0, .5)
for i in range(3): m(TE + .5 + i * .16, pluck((57, 56, 45)[i], .9, .4), .5, -.1, .3)
# voice in the middle, the one from the mirror is wide and glassy, then suddenly close
v = np.zeros((len(F.x), 2))
for k in ('1a', '1b', '1c'):
    x = read(f'work/sheesha/voice/{k}.wav'); i = int(L[k]['a'] * SR); n = len(x)
    if k == '1c': h = filt(x, 'band', [700, 6000]); v[i:i + n] += (x * 1.36)[:, None]; [v.__setitem__((slice(i + int(d * SR), i + int(d * SR) + n), c), v[i + int(d * SR):i + int(d * SR) + n, c] + h * q) for d, c, q in ((.021, 0, .34), (.034, 1, .34), (.09, 0, .2), (.12, 1, .2), (.2, 0, .1), (.23, 1, .1))]
    else: v[i:i + n] += (x * (1.0 if k == '1a' else 1.05))[:, None]
fx, mu = F.x + hall(F.w) * 1.1, M.x + hall(M.w, 1.2); e = np.convolve(np.abs(v).max(1), np.ones(4800) / 4800, 'same'); d = np.clip(e / (np.percentile(e[e > 1e-3], 60)), 0, 1)[:, None]; low = 1 - .87 * d; mu *= 1 - .72 * d
vn, fn = v[:N], (fx * .44 * low + mu * .34)[:N]; db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
for k in ('1a', '1b', '1c'): a, b = int(L[k]['a'] * SR), int(L[k]['b'] * SR); print(k, 'voice above the rest: %.1f dB' % (db(vn[a:b]) - db(fn[a:b])))
x = vn + fn; x[-int(.12 * SR):] *= np.linspace(1, 0, int(.12 * SR))[:, None]; x = np.tanh(x / np.abs(x).max() * 1.5) * .8; write(W + '/raw.wav', x)
q = subprocess.run(['ffmpeg', '-i', W + '/raw.wav', '-af', 'loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; q = json.loads(q[q.rindex('{'):])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', W + '/raw.wav', '-af', f"loudnorm=I=-14:TP=-1.2:LRA=11:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']},aresample=48000", W + '/sound.wav'], check=True)
if os.path.exists(W + '/picture.mp4'): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', W + '/picture.mp4', '-i', W + '/sound.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(END), '-movflags', '+faststart', W + '/test-3d.mp4'], check=True); print('test-3d.mp4')
