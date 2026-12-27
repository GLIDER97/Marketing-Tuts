# python3 viral/naala/mix.py   voice + effects + music, on the same moments as main.js -> work/naala/reel-7.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/naala'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); GAIN = {'3': 1.26, '8': 1.12, '9': 1.05, '10c': 1.2, '11a': 1.12, '11b': 1.2}
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav'), GAIN.get(k, 1))
s, m = F.add, M.add
# new sounds: water, a buffalo, scissors, a map that turns, tyres, a razor, rattling gold pins
def splash(k=1): return put((0, thud(62, .35) * .8), (0, filt(noise(.9 * k), 'band', [450, 3000]) * env(.9 * k, .004, 6) * .6), (.12, pop(520) * .4), (.22, pop(700) * .35), (.34, pop(600) * .25), (.5, pop(820) * .2))
def drip(): return put((0, pop(760) * .8), (.05, pop(1150) * .4))
def moo(d=.9): t = T(d); f = 118 + 34 * np.sin(np.pi * t / d) - 16 * (t / d); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(ph * k) / k for k in range(1, 9)); return fade(filt(x, 'band', [140, 900]) * np.sin(np.pi * t / d) ** .6 * .3, .06, .12)
def snip(): return put((0, scratch(.12, 3) * 1.2), (.1, click(3600, .06, 70) * 1.1))
def cricket(): return put(*[(i * .045, click(4600, .035, 80) * .5) for i in range(6)])
def steps(n, gap=.26, f=700): return put(*[(i * gap, click(f + 140 * (i % 2), .05, 70) * .6) for i in range(n)])
def tyres(d=.7): t = T(d); f = 880 + 120 * np.sin(2 * np.pi * 7 * t) - 240 * t / d; ph = 2 * np.pi * np.cumsum(f) / SR; return fade(np.tanh(1.5 * np.sin(ph) + .6 * np.sin(2.02 * ph)) * .11 + filt(noise(d), 'band', [1500, 5000]) * .07, .03, .15)
def shave(d=.75): t = T(d); return fade(filt(noise(d), 'band', [2200, 7500]) * (.55 + .45 * np.sin(2 * np.pi * 31 * t)) * .34, .02, .06)
def pins(): return put(*[(i * .03 + rng.uniform(0, .012), bell(92 + (i * 5) % 14, .3) * .16) for i in range(16)])
def gps(): return put((0, bell(84, .5) * .5), (.11, bell(91, .7) * .45))
# effects
s(.06, gps(), .55); s(.1, steps(6, .25), .6); w = 1.5; s(w + .25, creak(.3), .3); s(2.36, pop(700), .5); s(2.36, buzz(.2), .35); w = 2.92; s(w - .06, whoosh(.25, 1400), .5); s(w + .19, splash(), 1.0); s(4.02, gps(), .6); s(4.44, drip(), .5); s(4.9, moo(.75), .5)
w = a('2') - .08; s(w, pop(420), .5); s(w + .08, ping(), .3); w = p('2', 1) - .06; s(w + .06, whoosh(.3, 1200), .3); [s(w + .42 + i * .17, drip(), .4 - .02 * i) for i in range(9)]; s(w + 1.05, moo(.55), .4)
w = a('3') - .08; s(w + .1, whoosh(1.3, 1500), .35); [s(w + .27 + i * .0925, pop(480 + 22 * i), .13) for i in range(20)]; w = p('3', 1) - .45; s(w, creak(.6), .5); s(w + .45, stamp(), .55); s(w + .5, creak(.4), .35)
w = a('4') - .08; [s(w + .1 + i * .349, snip(), .5) for i in range(7)]; w = p('4', 1) - .06; s(w + .06, whoosh(.45, 2400), .6); s(w + .52, splash(.8), 1.0); s(w + .53, thud(48, .5), .6); s(w + 1.0, slap(), .5); s(w + 1.55, moo(.6), .4)
w = a('5') - .08; s(w + .22, creak(.6), .55); s(w + .25, whoosh(.8, 1500), .4); s(w + .9, gps(), .3); w = p('5', 1) - .06; [(s(w + x, shutter(), .5), s(w + x + .05, slap(), .3)) for x in (.55, 1.35, 1.75, 2.15)]
w = a('6a') - .08; [s(w + .2 + i * .14, whoosh(.45, 2000 + 200 * i), .28) for i in range(4)]; [s(w + .75 + i * .14, pop(520 + 60 * i), .3) for i in range(4)]; s(w + 1.3, clunk(), .4); s(w + 1.45, pop(480), .4); s(27.42, buzz(.12), .4); s(27.56, buzz(.12), .4); s(27.7, buzz(.16), .45); s(28.04, scratch(.2, 3), .5)
s(28.62, clunk(), .5); s(28.8, creak(.25), .3); s(29.0, splash(.5), .5); s(29.05, pop(300), .8); s(29.3, sparkle(80), .4); w = p('7', 1) - .06; s(w + .03, slap(), .4); s(w + .1, pop(520), .3); w = p('7', 2) - .04; s(w, slap(), .4); s(w + .3, click(2400, .05, 90), .8); w = p('7', 3) - .06; s(w + .1, whoosh(.6, 2200), .5); s(w + .65, thud(66, .4), .8); s(w + .66, gps(), .4); s(w + .8, slap(), .3); s(w + .95, sparkle(84), .4)
w = a('8') - .08; s(w, whoosh(.9, 1500), .4); s(w + .2, clunk(), .4); s(w + 1.02, slap(), .35); s(w + 1.12, scratch(.3, 3), .4); s(w + 1.42, stamp(), .4); w = p('8', 1) - .06; [(s(w + .14 + i * .28, clunk(), .5), s(w + .16 + i * .28, bell(84 + 3 * i, .5), .15)) for i in range(3)]; w = p('8', 2) - .06; s(w + .04, buzz(.25), .35); s(w + .95, whoosh(.3, 2200), .5); s(w + 1.25, clunk(), .5); s(w + 1.3, sparkle(86), .45); s(w + 1.6, pop(900), .4)
w = a('9') - .08; s(w + .1, clunk(), .5); [s(w + .72 + i * .2, slap(), .4) for i in range(3)]; w = p('9', 1) - .06; [(s(w + .1 + i * .2, slap(), .3), s(w + .3 + i * .2, pop(560 + 70 * i), .4)) for i in range(3)]; w = p('9', 2) - .06; [s(w + .08 + i * .36, cricket(), .55) for i in range(3)]; s(w + .95, whoosh(.3, 1700), .55); s(w + 1.22, creak(.2), .4); s(w + 1.3, pop(500), .45)
w = a('10a') - .08; s(w, thud(60, .4), .5); s(w + .62, whoosh(.3, 1800), .5); s(w + .75, pins(), .9); s(w + 1.9, pins(), .5); w = a('10c') - .06; s(w + .1, tyres(.8), .5); s(w + .1, whoosh(.9, 1800), .3); w = p('10c', 1) - .06; s(w, slap(), .5); s(w + .35, scratch(.3, 3), .45); s(w + .95, stamp(), .55)
w = a('11a') - .1; [s(w + .1 + i * .31, put((0, click(1900, .09, 40) * .5), (.02, filt(noise(.09), 'high', 3500) * env(.09, .003, 30) * .5)), .4) for i in range(6)]; s(w + .8, whoosh(.4, 1700), .3); s(w + .85, pop(480), .4); w = a('11b') - .06; s(w + .25, gps(), .4); s(w + 1.05, sparkle(82), .3); w = p('11b', 1) - .06; s(w + .06, flutter(.4), .9); s(w + .1, whoosh(.4, 2200), .5); s(w + .4, sparkle(86), .4)
w = a('12') - .06; s(w, slap(), .3); s(59.78, click(2800, .05, 60), .7); s(59.8, shave(.75), 1.0); s(60.56, sparkle(), .7); s(60.56, bell(88, 1.5), .3); w = p('12', 2) - .1; s(w, whoosh(.28, 1700), .4); s(w + .26, slap(), .4); s(w + .4, scratch(.25, 3), .4); s(w + .55, pop(480), .4); s(w + .85, pop(560), .4)
w = a('13') - .1; s(w + .1, whoosh(2.4, 900), .3); [s(w + .3 + i * .45, drip(), .35) for i in range(5)]; w = p('13', 1) - .1; s(w + .95, flash(), .35); s(w + .95, thud(50, .7), .8); [s(w + 1.0 + i * .035, pop(420 + 30 * (i * 5 % 12)), .14) for i in range(12)]; s(w + 1.35, whoosh(.3, 1300), .4); s(w + 1.6, moo(.8), .75)
w = a('14') - .1; s(w + .1, slap(), .4); s(w + .15, creak(.3), .3); [s(w + .48 + i * .483, pop(400), .3) for i in range(3)]; w = p('14', 1) - .08; [s(w + .05 + i * .75, splash(.6), .2) for i in range(3)]; s(w + .15, creak(.6), .3); w = p('14', 2) - .06; s(w + .03, whoosh(.9, 2600), .6); s(w + .1, sparkle(88), .3); w = p('14', 3) - .08; s(w, shopbell(), .4); s(w + .1, steps(8, .25), .4); s(w + .56, slap(), .45); s(w + 1.01, slap(), .45); w = p('14', 3) + 2.25; [s(w + .1 + i * .349, snip(), .45) for i in range(4)]; s(w + .06, slap(), .4); s(end - .75, moo(.65), .6)
# music: a calm map walk with a bouncing bass, the drain, the new way, the three turns, the arrival, the name, the turn of the story
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
bt = 60 / 112; oom = (0, 7, 0, 7, 5, 12, 7, 7)
def stroll(t0, t1, root=48, gain=1, drum=1):                                # tuba and plucked chords, like somebody who walks and does not look
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; q = (i // 2) % 8
        if i % 2 == 0: m(x, pluck(root - 12 + oom[q], .5, .25), .6 * gain)
        else: [m(x, pluck(root + 12 + n, .28, .55), .14 * gain) for n in ((0, 4, 9) if q in (4, 5) else (4, 7, 12))]; m(x, hat(), .28 * gain * drum)
        if i % 4 == 0: m(x, kick(), .34 * gain * drum)
        if i % 4 == 2: m(x, clap(), .16 * gain * drum)
        if i % 16 in (6, 9, 11, 14): m(x, bell(root + 36 + {6: 7, 9: 9, 11: 7, 14: 4}[i % 16], .5), .08 * gain)
prog = (48, 55, 57, 53)
def groove(t0, t1, gain=1):
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; root = prog[int(i // 8) % 4] + (12 if prog[int(i // 8) % 4] < 50 else 0); third = 3 if root == 57 else 4
        if i % 4 == 0: m(x, kick(), .5 * gain)
        if i % 4 == 2: m(x, clap(), .24 * gain)
        if i % 2 == 1: m(x, hat(), .4 * gain)
        m(x, pluck((root + 12, root + 19, root + 12 + third, root + 24)[i % 4], .45, .6), .24 * gain)
        if i % 2 == 0: m(x, pluck(root - 12, .5, .3), .5 * gain)
        if i % 8 == 0: m(x, soft(root, bt * 4 + .3, .1), .24 * gain); m(x, soft(root + third + 12, bt * 4 + .3, .2), .15 * gain)
stroll(0, 2.9, 48, 1.05); stroll(a('2') - .08, p('3', 1) - .5, 48, 1); bed(p('3', 1) - .45, 1.0, 50, 15, .6); stroll(a('4') - .08, p('4', 1) - .1, 45, .7, .4); bed(p('4', 1) - .06, 2.2, 50, 15, .6)
groove(a('5') - .08, a('6b') - .15, .85); bed(a('6b') - .1, 1.9, 53, 16, .6); groove(28.6, a('9') - .1, .95); stroll(a('9') - .08, p('9', 2) - .1, 48, .95); groove(p('9', 2) + .9, a('10a') - .1, .8)
w = a('10a') - .08; bed(w, 1.5, 46, 15, .7); bed(w + 1.4, 1.6, 45, 15, .7); [m(w + i * .27, pluck(58 + (0, 3, 6, 3)[i % 4], .5, .5), .24) for i in range(11)]; groove(a('10c') - .06, a('11a') - .1, .95); stroll(a('11a') - .1, a('11b') - .1, 48, .7, .5)
for x, ch in ((a('11b') - .06, (53, 57, 60, 65)), (a('11b') + 1.1, (55, 59, 62, 67)), (p('11b', 1) - .06, (48, 55, 60, 64, 67, 72))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .3); m(x, soft(k, 2.2, .2), .18)
w = a('12') - .06; bed(w, 1.05, 55, 16, .6); [m(w + x, bell(n), .16) for x, n in ((.1, 79), (.4, 83), (.7, 86))]; r = 60.56
for x, ch in ((r, (53, 60, 65, 69)), (r + 1.2, (60, 64, 67, 72, 76))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .34); m(x, soft(k, 2.0, .15), .2)
for i in range(4): x = r + 1.2 + i * bt; m(x, kick() if i % 2 == 0 else clap(), .42 if i % 2 == 0 else .2); m(x + bt / 2, hat(), .35)
for x, ch in ((a('13') - .1, (57, 60, 64, 69)), (a('13') + 1.3, (53, 57, 60, 65)), (p('13', 1) + .85, (48, 55, 60, 64, 67, 72))):
    for j, k in enumerate(ch): m(x + j * .06, pluck(k, 2.4, .5), .22); m(x, soft(k, 2.2, .2), .14)
groove(a('14') - .1, end - 1.0, .95)
for j, k in enumerate((60, 64, 67, 72, 76, 79)): m(end - .95 + j * .05, pluck(k, 1.2, .5), .32)
finish(W, V, F, M, L, end, 'reel-7.mp4')
