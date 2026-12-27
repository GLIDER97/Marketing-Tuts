# python3 viral/suitcase/mix.py   voice + effects + music, on the same moments as main.js -> work/suitcase/reel-8.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/suitcase'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); GAIN = {'1': 1.2, '2': 1.1, '3b': 1.45, '5a': 1.2, '10': 1.1, '11': 1.45, '12': 1.12}
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav'), GAIN.get(k, 1))
s, m = F.add, M.add
# new sounds: a snore, small wheels, a lock, the sea, a jeep, a scanner
def snore(): t = T(1.0); f = 74 + 16 * np.sin(np.pi * t); ph = 2 * np.pi * np.cumsum(f) / SR; return fade(np.tanh(2.2 * np.sin(ph)) * (.55 + .45 * np.sin(2 * np.pi * 21 * t)) * np.sin(np.pi * t) ** 1.4 * .3 + filt(noise(1.0), 'band', [500, 1800]) * np.sin(np.pi * t) ** 2 * .05, .05, .2)
def wheels(d=1.0): t = T(d); return fade(filt(noise(d), 'band', [700, 3200]) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 15 * t))) * .3, .05, .15)
def lock(): return put((0, click(2900, .05, 90) * .9), (.05, click(1500, .08, 60) * .9), (.06, bell(98, .25) * .12))
def sea(d=2.5): t = T(d); return fade(filt(noise(d), 'band', [300, 3800]) * (.35 + .65 * np.sin(np.pi * t / d) ** 2) * .28, .3, .5)
def jeep(d=1.7): t = T(d); return fade(np.tanh(2 * np.sin(2 * np.pi * 58 * t + 2 * np.sin(2 * np.pi * 9 * t))) * .16 + filt(noise(d), 'low', 500) * .12, .1, .2)
def horn(): t = T(.22); h = sum(np.sin(2 * np.pi * f * t) for f in (392, 494, 988)); one = fade(np.tanh(h) * .22, .01, .03); return put((0, one), (.3, one))
def scanner(d=1.0): t = T(d); return fade(np.sin(2 * np.pi * (420 * t + 260 * t * t / d)) * .12 + filt(noise(d), 'band', [2000, 5000]) * .05, .05, .1)
def steps(n, gap=.2, f=700): return put(*[(i * gap, click(f + 140 * (i % 2), .05, 70) * .7) for i in range(n)])
def chomp(): return put((0, clunk() * 1.0), (.0, rip(.14) * .9), (.05, thud(90, .2)))
def rain(d=.3): return fade(filt(noise(d), 'high', 2500) * .3, .02, .06)
# effects
s(.02, buzz(.35), .8); s(.04, ping(), .6); s(.62, buzz(.3), .6); s(1.2, buzz(.25), .45); s(1.5, snore(), .35); w = p('1', 1) - .06; s(w + .38, lock(), 1.0); s(w + .5, lock(), .6); s(w + .62, lock(), .8); s(w + .4, creak(.4), .3); s(w + 1.1, pop(520), .3); s(w + 1.55, pop(620), .3)
w = a('2') - .08; s(w + .02, whoosh(.45, 2400), .6); s(w + .3, sea(2.4), .8); s(w + .44, pop(460), .5); w = p('2', 1) - .06; s(w + .15, stamp(), .5)
w = a('3a') - .08; [(s(w + .35 * i, clunk(), .45), s(w + .35 * i + .1, wheels(.2), .4)) for i in range(3)]; w = 9.28; s(w, whoosh(.2, 1800), .4); s(w + .1, stamp(), .4); [s(w + .3 * i, clunk(), .28) for i in range(1, 5)]; w = a('3b') - .1; s(w, snore(), .55); s(w + .55, creak(.4), .6); s(w + .93, thud(60, .5), 1.1); s(w + .94, clunk(), .8); s(w + 1.2, snore(), .5)
w = a('4') - .1; s(w + .05, wheels(.3), .4); s(w + .38, clunk(), .5); s(w + .4, sparkle(84), .25); w = p('4', 1) - .06; [(s(w + i * .29, shutter(), .4), s(w + i * .29, rain(.27), (0, .5, .25)[i % 3])) for i in range(6)]; w = p('4', 2) - .06; s(w, shopbell(), .35); s(w + .1, steps(8, .2), .4); s(w + .1, wheels(1.4), .3)
w = a('5a') - .1; s(w + .1, slap(), .35); s(w + .36, pop(560), .5); s(w + .5, keys(.5, 7), .4); s(p('5a', 1) - .05, whoosh(.25, 1600), .4); w = a('5b') - .1; s(w, ping(), .4); s(w + .2, whoosh(.3, 1400), .4); [s(w + .3 + i * .1, steps(2, .05, 500), .18) for i in range(9)]; s(22.2, thud(52, .5), .6); s(22.24, pop(300), .4)
w = a('6a') - .08; s(w + .12, wheels(.7), .7); s(w + .82, clunk(), .35); s(24.57, keys(.7, 9), .5); s(24.72, pop(480), .4); w = a('6b') - .08; s(w + 1.02, whoosh(.25, 1500), .35)
w = a('7') - .08; s(w + .25, pop(420), .6); s(w + .3, slap(), .4); s(29.75, slap(), .5); s(30.05, scratch(.35, 3), .45); w = p('7', 1) - .06; [(s(w + x, whoosh(.22, 1800), .4), s(w + x + .2, bell(84 + 4 * i, .6), .2), s(w + x + .2, clunk(), .35)) for i, x in enumerate((0, .72, 1.6))]
w = a('8') - .08; s(w + .1, bell(84, .5), .2); w = p('8', 1) - .06; s(w, slap(), .4); s(w + .05, scratch(.25, 6), .4); s(w + .14, clunk(), .4); s(w + .47, scratch(.25, 6), .4); w = p('8', 2); s(w + .12, clunk(), .4); s(w, scratch(.45, 6), .4); s(w + .5, scratch(.35, 6), .4)
w = 38.12; s(w, whoosh(.28, 1700), .5); s(w + .05, creak(.35), .5); s(w + .5, chomp(), 1.1); [s(w + .68 + i * .06, pop(520 + 70 * (i * 3 % 5)), .2) for i in range(5)]; s(w + .62, stamp(), .5)
w = a('9') - .08; s(w + .3, whoosh(.5, 1700), .4); s(w + .78, lock(), .8); s(w + .82, bell(88, .7), .25); w = 40.62; s(w, slap(), .4); [s(w + x, pop(480 + 70 * i), .4) for i, x in enumerate((.12, .42, .77))]; s(w + .95, tick(), .8); s(w + 1.15, tick(False), .8); w = p('9', 1) - .06; s(w + .25, whoosh(1.0, 2600), .5); s(w + .3, sparkle(86), .3)
w = a('10') - .06; s(w + .06, scratch(.24, 20), .6); s(w + .32, bell(64, 2.0), .7); s(w + .32, stamp(), .7); w = p('10', 1) - .06; s(w, shopbell(), .45); s(w, steps(11, .1, 600), .8); s(w + 1.15, slap(), .6); s(w + .05, stamp(), .3); s(45.95, slap(), .5); s(46.2, scratch(.35, 3), .45); s(46.75, stamp(), .55)
w = a('11') - .08; s(w + .02, buzz(.3), .5); s(w + .04, ping(), .45); s(w + .5, lock(), .8); w = p('11', 1) - .06; s(w + .02, whoosh(.35, 2400), .5); s(w + .2, sea(1.6), .7); s(w + .32, stamp(), .4); w = p('11', 2) - .06; s(w + .1, whoosh(.9, 2800), .6); [s(w + .35 * i, clunk(), .22) for i in range(1, 5)]; s(w + .9, snore(), .3); w = p('11', 3) - .06; s(w, bell(76, .9), .35); s(w + .25, bell(76, .9), .25); s(w + .1, pop(480), .4)
w = a('12') - .08; s(w + .25, scanner(1.05), .9); s(w + 1.32, bell(91, .5), .4); s(w + 1.42, bell(96, .8), .4); s(w + 1.4, sparkle(), .5); w = p('12', 1) - .1; s(w, slap(), .4); s(w + .2, scratch(.25, 3), .4); s(w + .4, pop(480), .4); s(w + .65, pop(560), .4)
w = a('13') - .1; [s(w + i * .1, pop(420 + 26 * i), .24) for i in range(13)]; s(w + 1.32, stamp(), .5); w = 60.55; s(w + .32, lock(), .8); s(w + .65, pop(420), .3); s(w + 1.0, pop(560), .4); w = p('13', 1) - .06; s(w + .05, whoosh(.3, 1500), .35); s(w + .6, rip(.14), .6); s(w + .62, pop(700), .5); w = 62.95; s(w, shopbell(), .4); s(w + .15, wheels(1.7), .7); s(w + .5, sparkle(84), .45)
w = a('14') - .1; s(w, jeep(1.75), .8); s(w + .15, horn(), .5); s(w + .12, slap(), .4); s(w + .65, pop(420), .3); w = p('14', 1) - .08; [s(w + x, buzz(.35), .5) for x in (.05, .75, 1.45)]; s(w + .4, snore(), .25); w = p('14', 2) - .06; s(w, whoosh(.95, 2600), .7); s(w + .1, sparkle(88), .3); w = p('14', 3) - .08; s(w, sea(3.6), .7); s(w + .52, slap(), .4); s(w + .97, slap(), .4); w = p('14', 3) + 2.2; s(w + .1, whoosh(.25, 2200), .5); s(w + .35, lock(), .7); s(w + .77, stamp(), .7); s(w + .8, sparkle(86), .4)
# music: a small waltz for the night, a happy strum for Goa, a clear beat for the steps
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
q3 = 60 / 132
def waltz(t0, t1, root=57, gain=1):                                          # like a music box in a dark shop
    tune = (0, 7, 12, 15, 12, 7, 5, 8, 12, 17, 12, 8, 7, 11, 14, 19, 14, 11)
    for i in range(int((t1 - t0) / q3)):
        x = t0 + i * q3; h = (0, 5, 7)[(i // 6) % 3]
        if i % 3 == 0: m(x, pluck(root - 12 + h, 1.0, .3), .5 * gain)
        else: [m(x, soft(root + h + n, .4, .02), .09 * gain) for n in ((3, 7) if h != 7 else (4, 7))]
        m(x, bell(root + 12 + tune[i % 18], .9), .16 * gain)
bt = 60 / 116; prog = (48, 53, 55, 48)
def uke(t0, t1, gain=1, drum=1):                                             # strummed small guitar, sun and holidays
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; r = prog[(i // 8) % 4]; k = i % 8
        if k in (0, 3, 4, 6, 7): [m(x + j * .012, pluck(r + n, .32, .75), (.2 if k in (0, 4) else .13) * gain) for j, n in enumerate((12, 16, 19, 24))]
        if k in (0, 4): m(x, pluck(r - 12 if k == 0 else r - 5, .5, .3), .5 * gain); m(x, kick(), .3 * gain * drum)
        if k in (2, 6): m(x, clap(), .16 * gain * drum)
        if i % 2: m(x, hat(), .25 * gain * drum)
def groove(t0, t1, gain=1):
    pr = (45, 53, 48, 55)
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; r = pr[int(i // 8) % 4]; third = 3 if r == 45 else 4
        if i % 4 == 0: m(x, kick(), .5 * gain)
        if i % 4 == 2: m(x, clap(), .22 * gain)
        if i % 2: m(x, hat(), .38 * gain)
        m(x, pluck((r + 12, r + 19, r + 24, r + 12 + third)[i % 4], .45, .6), .24 * gain)
        if i % 2 == 0: m(x, pluck(r - 12 if r > 47 else r, .5, .3), .45 * gain)
        if i % 8 == 0: m(x, soft(r + 12, bt * 4 + .3, .1), .2 * gain)
waltz(.1, a('2') - .1, 57, 1); uke(a('2') + .2, a('3a') - .1, 1); waltz(a('3a') - .05, a('4') - .2, 57, .8); uke(a('4') - .1, p('4', 2) - .1, .85); bed(p('4', 2) - .06, 1.7, 53, 16, .7); uke(a('5a') - .1, a('5b') - .15, .85); bed(a('5b') - .1, 2.2, 50, 15, .8)
groove(a('6a') - .08, a('6b') - .1, .8); bed(a('6b') - .08, 2.4, 53, 16, .6); groove(a('7') - .08, a('8') - .1, .9); groove(a('8') - .08, 38.1, .8); groove(38.62, p('9', 1) - .1, .95); waltz(p('9', 1) - .06, a('10') - .1, 57, .9)
bed(a('10') + .3, 1.0, 48, 16, .6); groove(p('10', 1) - .06, 45.9, 1.0); bed(45.95, 2.0, 50, 15, .8); waltz(a('11') - .08, p('11', 1) - .1, 57, 1); uke(p('11', 1) - .06, p('11', 2) - .1, .9); waltz(p('11', 2) - .06, p('11', 3) - .1, 57, .9); uke(p('11', 3) - .06, a('12') - .1, .9)
w = a('12') - .08; bed(w, 1.3, 55, 16, .6); r = w + 1.4
for x, ch in ((r, (53, 60, 65, 69)), (r + 1.1, (48, 60, 64, 67, 72))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .32); m(x, soft(k, 2.0, .15), .18)
uke(p('12', 1) + .2, 60.4, .8); bed(60.55, 1.4, 50, 15, .7)
for x, ch in ((p('13', 1) - .06, (53, 57, 60, 65)), (p('13', 1) + .95, (55, 59, 62, 67))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 1.8, .5), .28); m(x, soft(k, 1.4, .2), .18)
uke(62.95, p('14', 1) - .1, 1.1); waltz(p('14', 1) - .06, p('14', 2) - .1, 57, .8); uke(p('14', 2) - .06, end - 1.0, 1.0)
for j, k in enumerate((60, 64, 67, 72, 76, 79)): m(end - .95 + j * .04, pluck(k, 1.2, .7), .34)
finish(W, V, F, M, L, end, 'reel-8.mp4', fx=.36, music=.037)
