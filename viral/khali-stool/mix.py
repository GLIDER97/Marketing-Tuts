# python3 viral/khali-stool/mix.py   voice + effects + music -> work/khali-stool/sound.wav, then the finished reel if the picture is there
import sys, json, os, subprocess, re; sys.path.insert(0, 'parts'); from sound import *
W = 'work/khali-stool'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]
V, F, M = Track(end), Track(end), Track(end)
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav'), {'1a': 1.05, '4b': 1.1, '5d': 1.1, '5b': 1.3, '7': 1.14, '8': 1.08, '10': 1.2}.get(k, 1))
# effects, on the same moments as main.js
FL = 1.83; s = F.add
s(1.0, whoosh(.4), .5); s(1.05, charge()); s(FL, flash(), .9); [s(2.35 + i * .5, tick(i % 2 == 0), .5) for i in range(5)]; s(3.4, whoosh(.5, 1800), .45); s(L['2']['a'], whoosh(.55, 1600), .4)
w = p('2', 2) - .02; s(w + .14, click(1800, .06, 70), .8); s(w + .72, whoosh(.55), .7); w = p('2', 3) - .05; s(w + .3, shutter(), .7); s(w + .8, shutter(), .7)
w = L['3']['a'] - .12; s(w + .35, scratch(1.85)); w = p('3', 1) - .08; s(w, whoosh(.45, 1500), .5); s(w + .3, thud(), .75)
w = L['4a']['a'] - .06; s(w + .2, creak()); s(w + .42, shopbell(), .8); s(w + .8, whoosh(.45), .5); w = p('4a', 1) - .06; s(w + .1, whoosh(.25, 4000), .5); [s(w + .35 + i * .24, scratch(.16, 5), .5) for i in range(4)]
s(p('4a', 2) + .62, whoosh(.3), .35); s(18.85 + .16, click(700, .08, 45), 1.0); t = T(.75); s(L['4b']['b'] + .28, np.sin(2 * np.pi * np.cumsum(300 - 170 * t / .75) / SR) * np.sin(np.pi * t / .75) * .13)
s(p('5b') + .8, whoosh(.4, 1500), .35); s(p('5c') + 1.12, whoosh(.4, 1500), .35); s(26.92, whoosh(.5, 3600), .8); s(27.22, thud(48, .9), .9); s(27.62, heart(), .8)
w = L['6']['a'] - .1; s(w, click(1100, .08, 50), .9); s(w + 1.0, whoosh(.4, 1500), .35); s(p('6') + 1.35, pop(), .5); s(w + 2.4, whoosh(.4), .6); s(p('6', 1) + .05, keys(2.4, 22), .75)
a = L['7']['p']; o = [L['7']['a'] + 1.0, a[2] + .16, a[3] + .24]; s(L['7']['a'] + .6, whoosh(.45), .8); s(a[2] - .2, whoosh(.4), .8); s(a[3] - .14, whoosh(.4), .8); [s(x, clunk(), 1) for x in o]; [s(x, pop(520), .5) for x in (o[0] + .35, o[1] + .1, o[2] + .1)]; s(a[1], whoosh(.35, 1600), .4)
s(L['8']['a'] - .06, pop(360), .5); s(L['8']['a'] + .44, pop(480), .45); r = p('9', 1) - .05; s(r - .08, whoosh(.42, 4200), .9); s(r + .14, sparkle(), .55); s(r + .38, scratch(.45, 3), .6); s(p('9', 2), pop(420), .5); s(p('9', 2) + .75, pop(500), .5)
r = L['10']['a'] + 1.3; s(r - .06, rip(), 1.0); s(r + .1, whoosh(.5, 2000), .5); s(r + .36, sparkle(88), .4); q = p('10', 2); s(q - .3, whoosh(.55, 3800), .95); s(q + .1, whoosh(.35), .4); s(L['10']['b'] - .5, whoosh(.6, 1500), .4); s(L['10']['b'] - .55, charge(.75)); s(L['10']['b'] + .28, flash(), 1.0)
# music: lonely, then hope, then low, then moving forward, then home
m = M.add
for i, n in enumerate((69, 73, 76, 81, 76, 73)): m(.05 + i * .28, pluck(n, .8, .7), .22)
lonely = [(57, 64, 72, 71), (53, 60, 69, 67), (50, 57, 65, 64), (52, 59, 68, 67)]; b = .86; t0 = 4.55
for k in range(3):
    ch = lonely[k]; x = t0 + k * 4 * b; m(x, soft(ch[0] - 12, 3.8), .5); m(x, soft(ch[1], 3.8, .8), .22)
    for j, n in enumerate((ch[0], ch[2], ch[1], ch[3])):
        if x + j * b < 13.6: m(x + j * b, pluck(n, 2.2, .3), .34)
for i in range(22):                                              # the door opens: hope
    x = 14.35 + i * .25
    if x < 19.75: m(x, pluck((69, 73, 76, 81, 73, 76, 81, 85)[i % 8] + (2 if 8 <= i < 16 else 0), .7, .7), .26 + .008 * i)
for x, n in ((14.35, 45), (16.35, 47), (18.35, 45)): m(x, soft(n, 1.7, .1), .5)
for x, n in ((20.5, 45), (23.4, 41)): m(x, soft(n, 3.3, .7), .75); m(x, soft(n + 15, 3.3, 1.0), .22)
for x, n in ((21.3, 72), (22.6, 71), (24.2, 69), (25.6, 65)): m(x, pluck(n, 2.0, .3), .28)
bt = 60 / 116; t0 = L['6']['a'] - .1; t1 = L['10']['a'] - .15; prog = (57, 53, 60, 55); n = int((t1 - t0) / bt * 2)
for i in range(n):
    x = t0 + i * bt / 2; big = x > o[0]; bar = int(i // 8) % 4; root = prog[bar]; third = 3 if root == 57 else 4
    if x > L['9']['a'] - .3 and x < p('9', 1) - .06: continue   # silence before the name
    if i % 2 == 0: m(x, kick(), .62 if big else .42)
    if i % 4 == 2 and big: m(x, clap(), .3)
    if i % 2 == 1: m(x, hat(), .5 if big else .3)
    m(x, pluck((root + 12, root + 19, root + 12 + third, root + 24)[i % 4], .55, .7), .26 if big else .18)
    if i % 2 == 0 or i % 8 == 5: m(x, pluck(root - 12, .5, .3), .55)
    if i % 8 == 0: m(x, soft(root, bt * 4 + .3, .1), .3 if big else .16); m(x, soft(root + third + 12, bt * 4 + .3, .2), .16)
for x, c in ((t1 + .15, (53, 57, 60, 64)), (p('10', 1), (55, 59, 62, 67)), (q, (57, 60, 64, 69)), (L['10']['b'] + .28, (48, 60, 64, 67, 72, 76))):
    for j, k in enumerate(c): m(x + j * .05, pluck(k, 2.4, .5), .34); m(x, soft(k, 2.3, .15), .22)
N = int(end * SR); v, f, mu = V.x[:N], F.x[:N], M.x[:N]; f = room(f, .7, .14); mu = duck(room(mu, 1.4, .2), v, .82); f = duck(f, v, .62)
f *= .30 / max(.01, np.abs(f).max()) * 1.6; mu *= .043 / np.sqrt((mu ** 2).mean()); x = v + f + mu; n = int(.25 * SR); x[-n:] *= np.linspace(1, 0, n); peak = np.abs(x).max(); x /= max(1, peak * 1.02); write(W + '/raw.wav', x); write(W + '/v.wav', v / max(1, peak * 1.02)); write(W + '/rest.wav', (f + mu) / max(1, peak * 1.02))
o1 = subprocess.run(['ffmpeg', '-hide_banner', '-i', W + '/raw.wav', '-af', 'alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; d = json.loads(o1[o1.rindex('{'):])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', W + '/raw.wav', '-af', f"alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}", '-ar', '48000', W + '/sound.wav'], check=True)
print('sound', d['input_i'], '->', -14, 'LUFS')
# is every line clear? voice against everything else, where people hear words (300-4000 Hz)
bp = lambda y: filt(y, 'band', [300, 4000]); vb, rb = bp(v), bp(f + mu)
for k, l in L.items():
    i, j = int(l['a'] * SR), int(l['b'] * SR); r = 10 * np.log10((vb[i:j] ** 2).mean() / (rb[i:j] ** 2).mean()); print(k, f'{r:.0f} dB', '' if r >= 11 else 'TOO LOW')
if os.path.exists(W + '/picture.mp4'): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', W + '/picture.mp4', '-i', W + '/sound.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(end), '-movflags', '+faststart', W + '/reel-1.mp4'], check=True); print('reel-1.mp4')
