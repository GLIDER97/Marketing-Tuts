# python3 viral/naqli/mix.py   voice + effects + music, on the same moments as main.js -> work/naqli/reel-5.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/naqli'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); GAIN = {'8': 1.24, '12': 1.12, '13': 1.12, '4a': 1.05, '6': 1.05}
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav'), GAIN.get(k, 1))
s, m = F.add, M.add
# new sounds: many hands, a tape that runs, an old TV that jumps, a blade, soup, a cricket
def crowd(d, n=26): return fade(put(*[(rng.uniform(0, d), clap() * rng.uniform(.25, .7)) for _ in range(int(n * d))])[:int(d * SR)], .1, .15)
def tape(d, up=1): t = T(d); f = 500 + (900 * t / d if up else 900 * (1 - t / d)); ph = 2 * np.pi * np.cumsum(f + 160 * np.sin(2 * np.pi * 19 * t)) / SR; return fade(np.tanh(2 * np.sin(ph)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 27 * t))) * .07 + filt(noise(d), 'band', [900, 4200]) * .05, .02, .05)
def glitch(d=.5): t = T(d); return fade((filt(noise(d), 'band', [1400, 7000]) * .22 + np.sign(np.sin(2 * np.pi * 95 * t)) * .06) * (np.sin(2 * np.pi * 17 * t) > 0), .003, .02)
def snip(): return put((0, scratch(.16, 3) * 1.5), (.13, click(3600, .06, 70) * 1.2))
def splash(): return put((0, thud(70, .3) * .7), (0, filt(noise(.5), 'band', [500, 3200]) * env(.5, .004, 9) * .55), (.12, pop(520) * .4), (.2, pop(700) * .35), (.3, pop(600) * .25))
def cricket(): return put(*[(i * .045, click(4600, .035, 80) * .5) for i in range(6)])
def dots(d): return fade(put(*[(i * d / 34 + rng.uniform(0, .02), bell(84 + rng.integers(0, 16), .3) * .16) for i in range(34)]))
# effects
s(0, crowd(3.02), .55); s(.02, sparkle(86), .5); s(.0, whoosh(.3, 2200), .4); w = p('1', 1) - .06; s(w, clunk(), .8); s(w + .06, whoosh(.3, 900), .4); w = p('1', 2) - .04; s(w, glitch(.5), .8); s(w + .5, slap(), .5); s(w + .52, creak(.4), .25)
w = a('2a') - .1; s(w, click(1200, .06, 60), .7); s(w + .02, tape(.2), .5); [s(w + .1 + i * .16, whoosh(.2, 2600), .22) for i in range(9)]; [s(w + .42 + i * .16, pop(420 + 30 * (i % 4)), .4) for i in range(9)]; w = p('2a', 1) - .06; s(w + .06, slap(), .5); s(9.24, scratch(.45, 2), .4); w = p('2b') + 1.0; s(w + .04, whoosh(.3, 1200), .4); s(w + .35, heart(), .8); [s(w + .45 + i * .2, pop(900 + 90 * i), .2) for i in range(3)]
w = a('3') - .08; s(w + .1, whoosh(.3, 1600), .3); s(12.12, clunk(), .9); s(12.14, click(1900, .06, 60), .7); s(12.32, tape(1.32), 1.1); [s(12.5 + i * .13, pop(760 - 36 * i), .28) for i in range(8)]; w = p('3', 1) - .04; s(w, thud(58, .5), .8); [s(w + .1 + i * .28, scratch(.12, 2), .35) for i in range(6)]; s(14.36, slap(), .5)
w = a('4a') - .1; s(w, tape(.42, 0), 1.0); [s(w + .44 + i * .062, click(1500 + 40 * (i % 5), .04, 90), .32) for i in range(20)]; s(w + 1.6, ping(), .3); s(a('4b') - .06, whoosh(.25, 1200), .3); w = p('4b', 2) - .06; [s(w + i * .05, whoosh(.3, 2400 + 60 * i), .17) for i in range(20)]; s(w + .02, flutter(.6), .5); w = a('4c') - .1; s(w + .05, flutter(.4), .5); s(w + .6, slap(), .7); s(w + .62, thud(80, .3), .4); [s(b('4c') - .28 + i * .36, cricket(), .5) for i in range(2)]
w = a('5') - .08; s(w + .12, pop(600), .4); s(23.55, whoosh(.3, 2600), .5); s(24.05, whoosh(.42, 1500), .5); s(24.46, sparkle(86), .6); s(24.52, pop(520), .5); w = p('5', 1) - .08; s(w + .2, snip(), .9); s(w + .46, snip(), .9); s(w + .38, whoosh(.5, 1300), .35); s(w + .64, whoosh(.5, 1000), .35); w = p('5', 2) - .06; s(w, slap(), .5); s(w + .28, scratch(.5, 3), .45)
w = a('6') - .08; [(s(w + x, whoosh(.18, 2200), .4), s(w + x + .13, clunk(), .5)) for x in (.0, .5, .95)]; s(p('6', 1) - .04, slap(), .5); s(p('6', 1) + .32, scratch(.35, 3), .4); w = p('6', 2) - .08; s(w, whoosh(.25, 1400), .3); [s(w + .1 + i * .15, pluck((79, 81, 79, 76)[i % 4], .25, .1), .22) for i in range(4)]; s(31.84, snip(), 1.0); s(32.1, whoosh(.5, 900), .4)
w = a('7') - .08; s(w, whoosh(.3, 1800), .35); s(w + .3, sparkle(82), .3); w = a('7') + 1.2; s(w, slap(), .5); s(34.4, scratch(.3, 3), .45); s(w + .82, pop(480), .35); s(p('7', 1) - .1, whoosh(.25, 1700), .4); s(p('7', 1), scratch(.3, 3), .45)
w = a('8') - .08; s(w, pop(420), .4); s(w + 1.12, click(2400, .05, 80), .7); s(w + 1.2, click(2000, .05, 80), .6); s(w + 1.46, whoosh(.3, 2600), .4); w = a('8') + 1.75; s(w + .02, creak(.2), .3); s(w + .3, creak(.2), .3); s(p('8', 1) - .06, pop(620), .6)
w = a('9a') - .06; s(w + .1, keys(.75, 9), .5); w = a('9b') - .06; s(w, whoosh(.25, 2000), .3); s(w + .1, keys(1.0, 13), .45); s(42.5, pop(300), .45); w = p('9b', 1) - .06; s(w + .12, whoosh(.62, 1700), .55); s(w + .75, clunk(), .5); s(w + .5, sparkle(84), .35); w = p('9b', 2) - .06; s(w + .04, clunk(), .45); s(46.28, pop(620), .5); s(w + .77, pop(420), .3); s(46.98, whoosh(.45, 3600), .7); s(47.3, ping(), .5)
w = a('10') - .1; [(s(w + i * .8, whoosh(.25, 1500), .25), s(w + .42 + i * .8, slap(), .45)) for i in range(3)]; w = p('10') + 2.15; s(w, slap(), .4); s(w + .06, heart(), .7); w = p('10', 1) - .06; s(w + .03, shopbell(), 1.0); s(w + .3, whoosh(.32, 800), .5); s(w + .6, splash(), 1.0); s(b('10') + .02, bell(96, 1.2), .3)
w = a('11a') - .1; s(w + .06, creak(.45), .8); s(w + .08, clunk(), .6); s(w + .45, sparkle(80), .35); [s(w + .46 + i * .17, thud(90, .12), .4) for i in range(3)]; w = a('11b') - .06; s(w, whoosh(.25, 1800), .3); w = a('11b') + 1.22; [s(w + x, whoosh(.18, 1000), .3) for x in (.02, .3, .58)]; w = p('11b', 1) - .06; s(w + .12, pop(440), .5); s(w + .5, sparkle(84), .4); w = b('11b') - .1; s(w + .06, thud(62, .5), .6); s(w + .18, pop(300), .6); s(w + .8, thud(80, .3), .7); s(w + .92, thud(90, .15), .35)
r = p('12', 1) - .05; w = a('12') - .1; s(w, whoosh(.3, 1800), .4); s(w + .22, slap(), .5); s(r - .24, snip(), 1.1); s(r, whoosh(.6, 1200), .6); s(r + .12, sparkle(), .55); s(r + .3, scratch(.4, 3), .45); s(p('12', 1) + .75, slap(), .4); s(p('12', 2), pop(560), .5)
w = a('13') + 1.03; s(w + .15, whoosh(.5, 700), .2); s(w + 1.72, clunk(), .9); s(w + 1.74, click(1700, .06, 60), .6); w = p('13', 1) - .06; s(w + .42, dots(.95), .8); s(w + .5, whoosh(.8, 2400), .35); w = p('13', 2) - .06; s(w + .42, pop(420), .5); s(w + 1.16, slap(), .5); s(w + 1.2, sparkle(82), .5)
w = a('14') - .1; s(w, click(1200, .06, 60), .6); s(w + .06, tape(.56), .7); s(w + .62, pop(560), .5); s(w + .8, slap(), .5); [s(w + .95 + i * .449, pop(440), .3) for i in range(2)]; w = p('14', 1) - .08; s(w + .55, rip(.18), .6); s(w + .75, pop(520), .4); s(p('14', 2), whoosh(.7, 3000), .6); w = p('14', 3) - .08; s(w, slap(), .4); s(w + .52, slap(), .5); s(w + .96, slap(), .5); w = p('14', 3) + 2.2; s(w, clunk(), .5); s(end - .78, bell(96), .5)
# music: a happy TV song, the freeze, the sweets, nobody answers, the new message, dinner, the name, goodbye, and back
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
bt = 60 / 116; prog = (57, 53, 60, 55)
def groove(t0, t1, big_at, gain=1, holes=()):
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; big = x > big_at; root = prog[int(i // 8) % 4]; third = 3 if root == 57 else 4
        if any(h0 < x < h1 for h0, h1 in holes): continue
        if big or i % 4 == 0: (i % 2 == 0) and m(x, kick(), (.56 if big else .32) * gain)
        if i % 4 == 2 and big: m(x, clap(), .26 * gain)
        if i % 2 == 1: m(x, hat(), (.44 if big else .28) * gain)
        m(x, pluck((root + 12, root + 19, root + 12 + third, root + 24)[i % 4], .45, .6), (.26 if big else .22) * gain)
        if i % 2 == 0 or i % 8 == 5: m(x, pluck(root - 12, .5, .3), (.54 if big else .42) * gain)
        if i % 8 == 0: m(x, soft(root, bt * 4 + .3, .1), .26 * gain); m(x, soft(root + third + 12, bt * 4 + .3, .2), .16 * gain)
groove(0, p('1', 1) - .12, 0, .9); bed(p('1', 1) - .06, 1.6, 57, 15, .55); [m(p('1', 1) + i * .42, bell(k, 1.2), .15) for i, k in enumerate((84, 81, 77, 76))]
groove(a('2a') - .1, p('2b') + .95, 0, .95); bed(p('2b') + 1.0, 1.2, 56, 15, .6)
[m(12.36 + i * .11, pluck(84 - i, .3, .5), .24) for i in range(11)]; groove(p('3', 1) - .04, a('4a') - .2, 0, .7)
w = a('4a') - .1; [bed(w + x, 2.0, k, t3, .75) for x, k, t3 in ((.2, 57, 15), (2.0, 53, 16), (3.9, 50, 15))]; [m(w + .4 + i * .43, pluck((69, 72, 76, 81, 76, 72)[i % 6], 1.4, .4), .26) for i in range(11)]
groove(a('5') - .08, a('10') - .2, a('6') - .1, .95, ((p('5', 1) - .2, p('5', 2) - .1), (p('6', 2) - .1, p('6', 2) + 1.5), (a('8') + 1.7, p('8', 1) + .5)))
groove(a('10') - .1, p('10') + 2.1, 0, .85); bed(p('10', 1) + .5, 1.2, 56, 15, .4); w = a('11a') - .1; bed(w + .1, 2.4, 53, 16, .55); groove(a('11b') - .06, b('11b') - .15, 999, .8)
w = a('12') - .1; bed(w, 1.6, 57, 15, .6); [m(w + x, bell(n), .18) for x, n in ((.1, 81), (.5, 84), (.9, 88))]
for x, ch in ((r, (53, 60, 65, 69)), (r + 1.2, (60, 64, 67, 72, 76)), (r + 2.6, (55, 59, 62, 67))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .34); m(x, soft(k, 2.0, .15), .2)
for i in range(int((a('13') - .3 - r - 1.0) / .5)): x = r + 1.0 + i * .5; m(x, kick() if i % 2 == 0 else clap(), .42 if i % 2 == 0 else .2); m(x + .25, hat(), .35)
w = a('13') - .1; [bed(w + x, d, k, t3, .7) for x, d, k, t3 in ((0, 1.7, 57, 15), (1.55, 1.8, 53, 16), (3.1, 1.6, 50, 15))]; [m(w + i * .4, pluck((81, 79, 76, 72, 74, 76, 72, 69, 67, 64, 65)[i % 11], 1.6, .4), .24) for i in range(11)]
h = p('13', 2) - .06
for x, ch in ((h, (53, 60, 65, 69)), (h + 1.1, (60, 64, 67, 72, 76)), (a('14') - .1, (57, 60, 64, 69)), (p('14', 1) - .08, (53, 57, 60, 65)), (p('14', 2), (55, 59, 62, 67)), (p('14', 3) - .08, (57, 60, 64, 69)), (p('14', 3) + 1.1, (53, 57, 60, 69)), (end - 1.7, (55, 59, 62, 67)), (end - .95, (60, 64, 67, 72, 76, 79))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.2, .5), .32); m(x, soft(k, 1.8, .15), .19)
for i in range(int((end - 1.1 - a('14')) / (bt))): x = a('14') + i * bt; m(x, kick() if i % 2 == 0 else clap(), .4 if i % 2 == 0 else .2); m(x + bt / 2, hat(), .33)
finish(W, V, F, M, L, end, 'reel-5.mp4')
