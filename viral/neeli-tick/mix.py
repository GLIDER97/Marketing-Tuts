# python3 viral/neeli-tick/mix.py   voice + effects + music, on the same moments as main.js -> work/neeli-tick/reel-6.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/neeli-tick'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); GAIN = {'1b': 1.1, '3c': 1.05, '13b': 1.2, '12': 1.08, '5b': 1.06, '7a': 1.22, '13a': 1.3}
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav'), GAIN.get(k, 1))
s, m = F.add, M.add
# new sounds: a lamp that goes out, a string that gets tight, small shoes, running feet, a tape measure that snaps back, a switch
def out(i=0): return put((0, click(2600 + 130 * (i % 6), .04, 110) * .7), (.02, filt(noise(.12), 'high', 4200) * env(.12, .001, 40) * .18))
def tight(d=.9): t = T(d); f = 150 + 420 * (t / d) ** 2; ph = 2 * np.pi * np.cumsum(f) / SR; return fade(np.sin(ph + 1.5 * np.sin(ph * 2)) * (t / d) * .16, .02, .03)
def steps(n, gap=.13, f=900): return put(*[(i * gap, click(f + 160 * (i % 2), .04, 80) * .5) for i in range(n)])
def run(d): return put(*[(i * .092, thud(92 + 12 * (i % 2), .1) * .55) for i in range(int(d / .092))])
def snap(): t = T(.32); return put((0, fade(filt(noise(.3), 'band', [1800, 6500]) * np.linspace(.2, 1, int(.3 * SR)) * .28)), (.3, clunk() * 1.1), (.31, click(3000, .06, 70)))
def hum(d): t = T(d); return fade(np.sin(2 * np.pi * 55 * t) * .12 + np.sin(2 * np.pi * 110 * t) * .05, .1, .1)
# effects
s(0, hum(3.0), .5); s(0, creak(.5), .35); s(1.2, creak(.5), .3); [s(.06 + i * .05, out(i), .42) for i in range(38)]; w = 1.62; s(w, whoosh(.25, 1500), .45); s(w + .06, heart(), .8); s(w + .72, heart(), .7); w = p('1a', 1) - .08; s(w + .32, clunk(), .8); s(w + .47, click(1800, .06, 60), .8)
w = a('1b') - .06; s(w, whoosh(.35, 2600), .5); s(w + .3, pop(620), .5); s(w + .38, pop(760), .5); s(w + .93, whoosh(.24, 1500), .4)
w = a('2') - .06; s(w + .08, whoosh(.4, 1900), .35); s(w + .44, pop(520), .5); s(w + .54, pop(640), .5); s(6.92, ping(), .6); s(6.92, sparkle(86), .35); w = p('2', 1) - .06; [s(w + .15 + i * .1, pop(700 + 50 * i), .25) for i in range(7)]; s(8.76, stamp(), .7)
w = a('3a') - .06; s(w + .05, flutter(.3), .5); [(s(w + .3 + i * .4, slap(), .5), s(w + .32 + i * .4, pop(420 + 60 * i), .35)) for i in range(4)]; w = p('3a', 1) - .06; s(w, clunk(), .7); s(w + .03, click(1500, .06, 60), .7); s(12.2, whoosh(.22, 1100), .3); w = a('3b') + .98; s(w, run(1.05), .8); s(w, whoosh(.5, 1800), .35); s(w + .5, whoosh(.5, 2000), .35); w = a('3c') - .06; s(w, slap(), .8); s(w, thud(60, .5), .8)
w = a('4') - .06; s(w + .1, scratch(1.3, 5), .35); s(w + .1, steps(11, .13), .35); s(w + 1.5, slap(), .4); w = p('4', 1) - .06; s(w + .26, whoosh(.5, 1700), .5); s(w + .86, pop(420), .6); s(w + .95, sparkle(86), .5); s(w + 1.02, pop(520), .4)
w = a('5a') - .06; s(w + .04, sparkle(80), .55); s(w, whoosh(.5, 1200), .35); w = a('5b') - .06; s(w, slap(), .5); s(w + .5, scratch(.55, 3), .45); w = p('5b', 1) - .06; s(w, steps(9, .14, 1100), .5); s(w + .1, tight(1.0), .4)
w = a('6a') - .08; [(s(w + .06 + i * .13, creak(.3), .4), s(w + .1 + i * .13, clunk(), .35)) for i in range(12)]; s(w, whoosh(1.2, 900), .25); w = a('6a') + 1.72; s(w, thud(70, .4), .5); [s(w + .1 + i * .32, tick(i % 2 == 0), .5) for i in range(5)]; w = a('6b') - .06; [s(w + i * .16, tick(i % 2 == 0), .5) for i in range(14)]; s(w + .5, slap(), .4)
w = a('7a') - .08; s(w + .15, tight(1.15), .7); [s(w + .3 + i * .06, pluck(52 + i, .3, .6), .25) for i in range(12)]; s(w + 1.25, thud(56, .6), .6); [s(w + 1.5 + i * .5, heart(), .7) for i in range(2)]; s(33.02, whoosh(.5, 1300), .7); s(33.42, clunk(), .5); s(33.44, sparkle(78), .3); w = a('7b') - .06; s(w, thud(52, .8), .9); s(w + .05, pop(300), .4)
w = a('8') - .06; s(w, stamp(), .7); s(w + .18, keys(.8, 8), .55); s(36.56, steps(4, .1, 1000), .5); s(36.98, slap(), 1.0); s(36.98, thud(66, .4), .7); s(37.0, whoosh(.5, 2400), .5); [s(37.3 + i * .09, pop(760 - 60 * i), .28) for i in range(5)]; w = p('8', 1) + 1.02; s(w, slap(), .5); s(w + .24, scratch(.3, 3), .45); w = p('8', 2) - .06; s(w + .22, thud(80, .3), .4); s(w + .5, sparkle(76), .2)
w = a('9') - .06; s(w + .06, pop(480), .4); s(w + .15, keys(.9, 10), .3); s(p('9', 2) - .04, pop(540), .45); s(p('9', 2) + .9, stamp(), .6); s(p('9', 3) - .04, pop(600), .45); s(p('9', 3) + .75, stamp(), .6); s(p('9', 4) - .04, pop(660), .45); s(p('9', 4) + .5, stamp(), .6); s(47.76, whoosh(.45, 3200), .6); s(48.1, ping(), .35)
w = a('10') - .06; s(w, stamp(), .7); s(49.4, steps(5, .1, 1000), .5); s(49.98, slap(), .9); s(50.04, whoosh(.5, 900), .5); s(50.62, thud(60, .5), .8); s(50.66, clunk(), .6); w = p('10', 2) - .06; s(w, whoosh(.35, 1300), .5); s(w + .3, thud(74, .4), .6); s(w + .5, stamp(), .5); s(w + .76, pop(560), .5); s(w + 1.4, slap(), .5); s(w + 1.55, scratch(.35, 3), .45)
w = a('11') - .1; s(w, buzz(.45), .8); s(w + .12, ping(), .6); s(w + .14, pop(520), .4); w = p('11', 1) - .08; s(w, slap(), .4); s(w + .72, whoosh(.35, 1700), .5); s(w + 1.05, pop(380), .35); w = p('11', 1) + 2.0; s(w, clunk(), .5); s(w + .04, fade(filt(noise(.3), 'band', [1200, 5000]) * .12), .8); s(w + .3, pop(700), .3); w = b('11') - .18; s(w, thud(54, .6), .8); s(w + .05, whoosh(.25, 1400), .4)
r = 59.0; w = a('12') - .06; s(w, slap(), .5); s(r, rip(.3), .8); s(r + .05, whoosh(.45, 1500), .5); s(r + .3, sparkle(), .7); w = p('12', 2) - .08; s(w, whoosh(.28, 1700), .4); s(w + .26, slap(), .4); s(w + .5, pop(480), .4); s(w + .4, scratch(.25, 3), .4); s(p('12', 3), pop(560), .5)
w = a('13a') - .1; [s(w + .1 + i * .034, bell(76 + (i * 5) % 17, .35), .07) for i in range(38)]; w = a('13a') + 1.62; s(w + .3, sparkle(84), .4); w = a('13b') - .08; s(w + .04, whoosh(.28, 1100), .35); s(67.46, snap(), 1.0); w = a('13b') + 1.52; s(w, slap(), .6); s(w + .56, stamp(), 1.0)
w = a('14') - .08; s(w + .1, slap(), .4); s(w + .26, pop(440), .5); [s(w + .45 + i * .449, pop(420), .3) for i in range(3)]; w = p('14', 1) - .08; s(w + .1, ping(), .4); s(w + 1.18, whoosh(.3, 900), .35); s(w + 1.4, creak(.4), .2); w = p('14', 2) - .08; s(w + .05, whoosh(.8, 2600), .6); s(w + .1, sparkle(88), .3); w = p('14', 3) - .08; s(w, sparkle(80), .4); s(w + .64, slap(), .5); s(w + 1.17, slap(), .5); w = p('14', 3) + 2.2; s(w, buzz(.4), .8); s(w + .1, slap(), .4); s(w + .45, pop(620), .5); s(w + .78, whoosh(.25, 900), .3); s(w + 1.0, thud(90, .2), .6); s(w + 1.08, thud(84, .2), .6); s(end - .7, bell(96), .4)
# music: a dark detective walk, the witnesses, the corridor, who did it, the message, the family, the name, all lights on
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
bt = 60 / 108; walk = (0, 3, 5, 6, 7, 6, 5, 3)
def sneak(t0, t1, root=50, gain=1, drum=1, holes=()):                       # a plucked bass that walks on tiptoe, finger snaps on 2 and 4
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2
        if any(h0 < x < h1 for h0, h1 in holes): continue
        if i % 2 == 0: m(x, pluck(root - 12 + walk[(i // 2) % 8], .55, .4), .52 * gain); m(x, kick(), .3 * gain * drum) if i % 4 == 0 else None
        if i % 4 == 2: m(x, clap(), .2 * gain * drum); m(x, click(2400, .05, 80), .12 * gain)
        if i % 2 == 1: m(x, hat(), .24 * gain * drum)
        if i % 8 in (3, 6): m(x, pluck(root + 12 + (3, 7, 10, 6)[(i // 8) % 4], .5, .6), .22 * gain)
        if i % 16 == 0: m(x, soft(root, bt * 8, .4), .2 * gain); m(x, soft(root + 3 + 12, bt * 8, .5), .11 * gain)
prog = (57, 53, 60, 55)
def groove(t0, t1, gain=1):
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; root = prog[int(i // 8) % 4]; third = 3 if root == 57 else 4
        if i % 4 == 0: m(x, kick(), .5 * gain)
        if i % 4 == 2: m(x, clap(), .24 * gain)
        if i % 2 == 1: m(x, hat(), .4 * gain)
        m(x, pluck((root + 12, root + 19, root + 12 + third, root + 24)[i % 4], .45, .6), .24 * gain)
        if i % 2 == 0: m(x, pluck(root - 12, .5, .3), .5 * gain)
        if i % 8 == 0: m(x, soft(root, bt * 4 + .3, .1), .24 * gain); m(x, soft(root + third + 12, bt * 4 + .3, .2), .15 * gain)
sneak(0, 2.98, 50, 1.05); bed(3.0, 1.0, 50, 15, .5); sneak(a('1b') - .06, a('3a') - .1, 50, 1); groove(a('3a') - .06, p('3a', 1) - .1, .85); sneak(p('3a', 1) - .06, a('3c') - .1, 50, .8, .5)
sneak(a('4') - .06, a('5a') - .1, 50, 1); bed(a('5a') - .06, 1.1, 53, 16, .6); sneak(a('5b') - .06, a('6a') - .1, 53, .85); w = a('6a') - .08; [bed(w + x, 2.0, k, t3, .7) for x, k, t3 in ((0, 50, 15), (1.75, 46, 16), (3.3, 45, 16))]; [m(w + .2 + i * .44, pluck((74, 77, 81, 80, 77, 74)[i % 6], 1.4, .4), .22) for i in range(12)]
w = a('7a') - .08; bed(w, 1.6, 50, 15, .8); bed(w + 1.5, 1.7, 49, 15, .8); [m(w + 1.5 + i * .13, pluck(74 + (i % 2), .2, .5), .16) for i in range(11)]
groove(a('8') - .06, a('9') - .1, .95); w = a('9') - .06
for i, (k, t3) in enumerate(((57, 15), (53, 16), (60, 16), (55, 16))): bed(w + i * 1.95, 2.3, k, t3, .55); [m(w + i * 1.95 + j * .49, pluck(k + n, 1.3, .5), .24) for j, n in enumerate((12, 19, 24, 19))]
groove(a('10') - .06, a('11') - .2, 1); groove(p('11', 1) - .08, b('11') - .2, .8); bed(b('11') - .18, .8, 56, 15, .5)
w = a('12') - .06; bed(w, .9, 57, 15, .6); [m(w + x, bell(n), .18) for x, n in ((.1, 81), (.4, 84), (.65, 88))]
for x, ch in ((r + .1, (53, 60, 65, 69)), (r + 1.4, (60, 64, 67, 72, 76)), (r + 2.9, (55, 59, 62, 67))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .34); m(x, soft(k, 2.0, .15), .2)
for i in range(7): x = r + 1.2 + i * bt; m(x, kick() if i % 2 == 0 else clap(), .42 if i % 2 == 0 else .2); m(x + bt / 2, hat(), .35)
for x, ch in ((a('13a') - .1, (57, 60, 64, 69)), (a('13a') + 1.6, (53, 57, 60, 65)), (a('13b') - .08, (55, 59, 62, 67)), (a('13b') + 1.52, (60, 64, 67, 72, 76))):
    for j, k in enumerate(ch): m(x + j * .06, pluck(k, 2.4, .5), .2); m(x, soft(k, 2.2, .2), .13)
groove(a('14') - .08, end - 1.0, .95)
for j, k in enumerate((60, 64, 67, 72, 76, 79)): m(end - .95 + j * .05, pluck(k, 1.2, .5), .32)
finish(W, V, F, M, L, end, 'reel-6.mp4')
