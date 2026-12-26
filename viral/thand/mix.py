# python3 viral/thand/mix.py   voice + effects + music, on the same moments as main.js -> work/thand/reel-4.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/thand'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); GAIN = {'2': 1.1, '3b': 1.4, '8a': 1.32, '8b': 1.06, '12': 1.12}
def phone_line(x): return filt(x, 'band', [380, 3400], 2) * 1.35 + x * .22        # the caller's voice comes out of a phone
def ring(n=1): return put(*[(k * .62 + i * .055, bell((88, 92, 95, 92)[i % 4], .5) * .32) for k in range(n) for i in range(8)])
def drip(): return put((0, pop(760) * .8), (.05, pop(1150) * .4))
def wind(d): t = T(d); return fade(filt(noise(d), 'band', [260, 900]) * (.5 + .5 * np.sin(2 * np.pi * .27 * t + 1)) * .16, .4, .5)
for k, l in L.items(): x = read(f'{W}/voice/{k}.wav'); V.add(l['a'], phone_line(x) if k in ('1d', '11c') else x, GAIN.get(k, 1))
s, m = F.add, M.add
# effects
s(0, wind(3.1), .8); s(.02, ring(1), .9); [s(.02 + i * .62, buzz(.5), .8) for i in range(4)]; s(.66, ring(2), .42); s(1.22, whoosh(.3, 2000), .5); w = a('1b') - .1; s(w, slap(), .4); s(w + .04, pop(520), .4)
w = a('1c') - .1; s(w, whoosh(.25, 2600), .4); [s(w + .25 + i * .7, drip(), .5) for i in range(4)]; [s(w + i * .42, flutter(.3), .35) for i in range(6)]; s(a('1d') - .3, whoosh(.3, 1700), .4); w = b('1d'); s(w, thud(50, .7), .9); s(w + .05, whoosh(.4, 700), .4)
w = a('2') - .1; s(w + .02, whoosh(.35, 1500), .5); s(w + .5, whoosh(.6, 900), .3); w = p('2', 1) - .06; [(s(w + i * .21, pop(420 + 26 * i), .42), s(w + i * .21, buzz(.12), .5)) for i in range(8)]; w = p('2', 1) + 1.75; s(w, wind(1.4), .8); s(w + .1, creak(.6), .3)
w = a('3a') - .1; s(w + .02, flutter(.35), .7); s(w + .3, thud(46, .5), .4); w = p('3a', 1) - 1.17; s(w, tick(True), .5); s(w + .1, charge(.4), .4); s(15.93, whoosh(.3, 2600), .5); s(16.3, whoosh(.6, 1500), .5); s(16.94, sparkle(86), .6); s(17.0, pop(520), .5); s(17.36, pop(600), .4); s(a('3b') - .08, whoosh(.3, 1300), .4); s(b('3b') - .2, heart(), .7)
w = a('4') - .1; [s(w + .06 * i + .14, bell(84 + 2 * i, .8), .4) for i in range(5)]; q = p('4', 1); s(q + .02, whoosh(.5, 2400), .5); s(q + .5, clap(), .6); s(q + .14, whoosh(.5, 1800), .5); s(q + .62, clap(), .6); w = q + .72; s(w, slap(), .5); s(w + .3, scratch(.6, 3), .5); s(w + .56, pop(500), .4); w = p('4', 2) - .06; s(w + .02, thud(48, .8), .8); [s(w + .3 + i * .33, drip(), .5) for i in range(4)]
w = a('5') - .1; s(w + .3, whoosh(.25, 2200), .4); s(w + .52, clunk(), .5); [s(w + .75 + i * .2, flutter(.3), .5) for i in range(4)]; s(w + .95, pop(560), .45); w = a('5') + 1.68; s(w, whoosh(.3, 2600), .5); s(w + .26, slap(), .8); w = p('5', 1) - .06; s(w, thud(60, .5), .4); [s(w + .2 + i * .36, drip(), .4) for i in range(4)]; w = p('5', 2) - .08; s(w + .02, whoosh(.25, 1500), .4); s(w + .1, buzz(.4), .5); s(w + .12, slap(), .5); s(w + .7, clunk(), .5)
w = a('6') - .1; s(w + .25, whoosh(.8, 1400), .6); s(w + .3, wind(1.4), .8); s(w + .7, slap(), .5); s(w + .8, bell(91, 1.0), .3); w = p('6', 1) - .06; s(w + .3, pop(360), .4); s(w + 1.85 + .12, whoosh(.4, 2000), .6); [s(w + 1.95 + i * .13, click(320, .05, 40), .5) for i in range(4)]; s(w + 2.35, thud(46, .9), .8)
w = a('7') - .1; [s(w + i * .12, slap(), .5) for i in range(10)]; w = p('7', 1) - .06; [s(w + .12 + i * .24, scratch(.2, 3), .8) for i in range(3)]; w = p('7', 2) - .06; [s(w + .1 + i * .07, whoosh(.22, 2600), .25) for i in range(10)]; s(w + .95, pop(320), .5); s(w + .3, charge(.7), .4); w = p('7', 3) - .06; [s(w + .16 + i * .075, pop(400 + 40 * i), .42) for i in range(10)]; s(w + .95, sparkle(84), .45); w = p('7', 4) - .06; s(w, slap(), .5); s(w + .35, scratch(.4, 3), .5); s(w + .76, pop(520), .4)
w = a('8a') - .1; s(w + .1, slap(), .5); s(w + .22, whoosh(.35, 2600), .6); s(w + .62, pop(620), .6); s(a('8b') + .02, ping(), .35); s(43.32, pop(480), .35); s(44.42, pop(540), .35); w = p('8b', 1) - .06; s(w, whoosh(.25, 1900), .35); [s(w + .2 + i * .16, slap(), .5) for i in range(3)]; s(p('8b', 2), pop(500), .4); s(p('8b', 3) + .02, pop(640), .5); s(p('8b', 2) + .84, slap(), .4); s(b('8b') + .12, whoosh(.3, 3600), .6)
w = a('9') - .1; [s(w + .33 + i * .13, click(900 - 50 * i, .06, 60), .7) for i in range(10)]; s(w + 1.7, thud(44, .9), .6); s(w + .82, pop(420), .3); w = p('9', 1) - .06; s(w + .1, whoosh(.3, 1500), .4); s(w + .28, clunk(), .5); s(w + .3, bell(88, 1.2), .4); s(p('9', 2) - .06, ping(), .7); w = b('9') + .02; s(w + .05, flutter(.4), 1.0); s(w + .06, whoosh(.4, 2600), .7); s(w + .2, buzz(.6), 1.0); s(w + .5, whoosh(.4, 4200), .9)
r = p('10', 1) - .05; w = a('10') - .1; s(w + .24, slap(), .5); s(r - .04, whoosh(.42, 4200), .9); s(r + .16, sparkle(), .55); s(r + .4, scratch(.4, 3), .5); s(p('10', 2) + .02, slap(), .6); s(p('10', 2) + .04, pop(560), .5); s(p('10', 2) + .52, slap(), .5)
w = a('11a') - .1; [s(w + .1 + i * .22, tick(i % 2 == 0), .5) for i in range(5)]; w = a('11a') + 1.18; s(w, ring(1), .55); s(w, buzz(.8), .7); s(w + .5, pop(520), .3); s(a('11b') - .08, slap(), .4); s(p('11b', 1) - .06, whoosh(.28, 2400), .6); s(p('11b', 1) + .12, slap(), .4); w = b('11b') + .5; s(w, whoosh(.5, 800), .35); [s(b('11b') + .3 + i * .42, drip(), .65) for i in range(2)]; w = b('11c') + .02; s(w + .04, drip(), .9); s(w + .3, drip(), .9)
w = a('12') - .1; s(w + .55, heart(), .7); s(p('12', 1) - .06, sparkle(88), .5); w = p('12', 1) + 1.05; s(w + .02, whoosh(.4, 1800), .5); s(b('12') - .02, ring(1), .7); s(w + .05, buzz(1.6), .6)
w = a('13') - .12; s(w + .12, slap(), .6); s(w + .14, pop(520), .5); [s(w + .45 + i * .449, pop(440), .35) for i in range(3)]; w = p('13', 1) - .06; s(w + .1, creak(.5), .3); s(p('13', 2) - .05, ring(1), .5); s(p('13', 2) - .05, buzz(.9), .6); w = p('13', 3) - .06; s(w, whoosh(.4, 2200), .5); s(w + .25, slap(), .5); s(w + .75, slap(), .5); s(w + 1.96, slap(), .6); s(w + 1.98, pop(620), .5); s(end - .74, bell(96), .5)
# music: cold and empty, the phone tells, the night, the trail, the message, the name, the call that was a customer
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
bt = 60 / 112; base = (55, 55, 62, 58)
for i in range(int((a('1d') - .1) / (bt / 2))):
    x = i * bt / 2; m(x, pluck(base[(i // 2) % 4] - 12, .4, .3), .5 if i % 2 == 0 else .2); i % 4 == 2 and m(x, clap(), .16); i % 2 == 1 and m(x, hat(), .3)
bed(b('1d') + .02, 2.6, 55, 15, .85); w = a('2') - .1; [m(w + i * .52, bell(k, 1.6), .2) for i, k in enumerate((79, 82, 86, 84, 82, 79, 77, 75, 74, 70))]; [bed(w + x, 1.9, k, 15, .6) for x, k in ((0, 55), (1.75, 51), (3.5, 48))]
w = a('3a') - .1; [bed(w + x, 2.3, k, t3, .8) for x, k, t3 in ((0, 55, 15), (2.1, 51, 16), (4.2, 50, 16))]; [m(w + i * .43, pluck((67, 70, 74, 79, 74, 70)[i % 6], 1.4, .4), .28) for i in range(14)]
t0 = a('4') - .1; bt = 60 / 116; prog = (55, 51, 58, 53); t1 = a('10') - .15; mid = a('7') - .1; q0 = p('9', 0) + .1; q1 = p('9', 1) + .2
def groove(t0, t1, big_at, gain=1, holes=()):
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; big = x > big_at; root = prog[int(i // 8) % 4]; third = 3 if root == 55 else 4
        if any(h0 < x < h1 for h0, h1 in holes): continue
        if big or i % 4 == 0: (i % 2 == 0) and m(x, kick(), (.58 if big else .32) * gain)
        if i % 4 == 2 and big: m(x, clap(), .26 * gain)
        if i % 2 == 1: m(x, hat(), (.46 if big else .28) * gain)
        m(x, pluck((root + 12, root + 19, root + 12 + third, root + 24)[i % 4], .5, .6), (.26 if big else .22) * gain)
        if i % 2 == 0 or i % 8 == 5: m(x, pluck(root - 12, .5, .3), (.55 if big else .42) * gain)
        if i % 8 == 0: m(x, soft(root, bt * 4 + .3, .1), .26 * gain); m(x, soft(root + third + 12, bt * 4 + .3, .2), .16 * gain)
groove(t0, t1, mid, 1, ((p('6', 1) + 1.9, a('7') - .2), (q0 + .9, q1))); bed(q0 + .8, 1.6, 51, 16, .5); groove(a('10') + .05, a('11a') - .2, 0, 1, ((r - .5, r - .02),))
w = a('11a') - .1; groove(w, b('11b') - .3, 999, .8); bed(b('11b') + .1, 3.2, 50, 16, .35)
w = a('12') - .1; bed(w, 2.0, 55, 15, .7); [m(w + x, bell(n), .18) for x, n in ((.1, 79), (.55, 82), (1.0, 86))]
h0 = p('12', 1) - .05
for x, ch in ((h0, (51, 58, 63, 67)), (h0 + 1.05, (58, 62, 65, 70, 74)), (h0 + 2.9, (53, 57, 60, 65)), (h0 + 4.6, (55, 58, 62, 67)), (h0 + 6.4, (51, 55, 58, 63)), (h0 + 8.1, (53, 57, 60, 69)), (h0 + 9.6, (51, 58, 63, 67)), (end - 1.0, (58, 62, 65, 70, 74, 77))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .34); m(x, soft(k, 2.0, .15), .2)
for i in range(int((end - 1.1 - h0 - 1.05) / .5)): x = h0 + 1.05 + i * .5; m(x, kick() if i % 2 == 0 else clap(), .42 if i % 2 == 0 else .2); m(x + .25, hat(), .35)
finish(W, V, F, M, L, end, 'reel-4.mp4')
