# python3 viral/sheesha/mix.py   voice + effects + music, on the same moments as main.js -> work/sheesha/reel-3.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/sheesha'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); GAIN = {'1b': 1.05, '1c': 1.18, '6a': 1.22, '8a': 1.08, '9a': 1.46, '9b': 1.22, '10b': 1.08, '12': 1.22, '13': 1.08}
def glassy(x):                                                   # the voice out of the mirror: two short echoes, a little thin
    y = np.zeros(len(x) + int(.5 * SR)); y[:len(x)] += x; h = filt(x, 'band', [500, 5000])
    for d, g in ((.045, .34), (.11, .2), (.19, .11)): i = int(d * SR); y[i:i + len(x)] += h * g
    return y
for k, l in L.items(): x = read(f'{W}/voice/{k}.wav'); V.add(l['a'], glassy(x) if k == '1c' else x, GAIN.get(k, 1))
s, m = F.add, M.add
# effects
s(1.24, whoosh(.34, 1500), .4); w = a('1b') - .1; s(w + .3, tick(True), .4); s(w + .75, flutter(.4), .8); s(w + 1.12, thud(52, .5), .5); w = a('1c') - .1; s(w + .1, whoosh(.28, 2600), .7); s(w + .34, bell(88), .22); s(6.35, whoosh(.24, 2200), .5); s(6.5, heart(), .8)
d3 = lambda i: a('2') - .1 + i * .82; [(s(d3(i), whoosh(.18, 3600), .4), s(d3(i) + .06, slap(), .5), s(d3(i) + .4, click(420, .06, 60), .3)) for i in range(3)]
w = p('2', 1) - .08; [s(w + .1 + i * .085, tick(i % 2 == 0), .3) for i in range(24)]; s(w + 1.35, whoosh(.32, 1500), .4)
w = a('3') - .1; s(w + .05, pop(420), .4); s(w + .86, slap(), .8); s(w + .87, pop(300), .4); w = p('3', 1) - .08; s(w + .1, whoosh(.3), .45); s(w + .45, scratch(.25, 3), .9); s(w + .95, scratch(.5, 5), .7); s(w + 1.6, whoosh(.25, 2200), .35)
w = p('3', 2) - .08; s(w + .08, creak(.35), .7); s(w + .44, thud(46, 1), 1.3); s(w + .45, clunk(), .8); s(w + .62, whoosh(.32, 1500), .4)
w = a('4a') - .1; [s(w + .15 + i * .3, click(300, .05, 40), .45) for i in range(4)]; w = a('4a') + 1.42; s(w + .02, whoosh(.6, 2600), .6); s(w + .7, pop(640), .6); s(w + .72, ping(), .5); s(w + .55, slap(), .3); s(a('4b') + .1, keys(1.0, 11), .45); s(a('4b') + 1.32, whoosh(.32, 1500), .35)
w = a('5') - .1; s(w, slap(), .7); s(w + 1.0, rip(.38), 1.1); s(w + 1.35, whoosh(.25, 3200), .4); s(w + 1.6, pop(460), .6); s(w + 1.85, pop(560), .6); w = p('5', 1) - .08; s(w + .05, clunk(), .4); s(w + .2, flutter(.9), .7); w = p('5', 2) - .08; s(w + .05, whoosh(.25, 3000), .4); s(w + .3, pop(500), .45); s(w + .5, pop(600), .45)
w = a('6a') - .1; s(w + .02, whoosh(.28, 3200), .4); s(w + .2, whoosh(.3, 2200), .45); [s(w + .5 + i * .17, tick(i % 2 == 0), .35) for i in range(5)]; s(w + .85, scratch(.4, 2), .35); s(w + 1.35, whoosh(.32, 2600), .6); s(w + 1.62, pop(620), .8)
w = a('6b') - .08; s(w, slap(), .5); s(w + .4, scratch(.4, 2), .4); s(p('6b', 1) + .2, scratch(.4, 2), .4); s(w + 2.2, slap(), .55); s(w + 2.22, pop(560), .5)
w = a('7') - .1; s(w + .25, whoosh(.28, 2000), .6); s(w + .6, tick(True), .4); s(w + 1.0, bell(96), .45); w = p('7', 1) - .08; [s(w + .02 + i * .06, slap(), .5) for i in range(3)]; s(w + .42, whoosh(.45, 2400), .55); s(w + .84, pop(520), .6); s(p('7', 2) + .2, whoosh(.25, 2000), .4); s(p('7', 2) + .26, pop(420), .5); w = p('7', 3) - .08; s(w + .05, whoosh(.3, 3000), .55); s(w + .34, slap(), .8); s(w + .62, scratch(.3, 2), .35)
w = a('8a') - .1; s(w + .1, keys(1.0, 14), .6); w = a('8b') - .08; s(w + .2, charge(.7), .5); s(w + .3, sparkle(80), .5); s(w + .9, pop(300), .4)
w = p('8b', 1) - .08; [(s(w + i * .165, pop(420 + 40 * i), .5), s(w + i * .165, tick(i % 2 == 0), .35)) for i in range(10)]; s(w + 1.6, sparkle(88), .4)
w = a('9a') - .1; s(w + .28, creak(.45), .45); s(w + .4, shopbell(), .5); s(w + 1.05, whoosh(.35, 1800), .45); s(w + 1.4, tick(True), .5); s(w + 1.62, whoosh(.32, 2400), .5); s(a('9b') - .06, whoosh(.26, 2400), .5); s(b('9b') + .02, thud(50, .7), .7); s(b('9b') + .55, heart(), .8)
w = p('10a', 1) - .75; s(w + .02, whoosh(.25, 1500), .3); w = a('10b') - .08; s(w + .05, whoosh(.25, 2000), .5); s(w + .28, flutter(.35), .8); w = p('10b', 1) - .06; s(w + .02, whoosh(.3, 1400), .45); s(w + .3, heart(), .7); w = p('10b', 2) - .06; s(w + .25, whoosh(.3, 2800), .5); s(w + .54, slap(), .7); s(w + .9, sparkle(84), .4); w = b('10b') + .06; s(w + .02, slap(), .5); s(w + .06, scratch(.34, 4), .8); s(w + .56, scratch(.14, 2), .7); s(w + .7, bell(91), .5)
r = p('11', 1) - .05; w = a('11') - .1; s(w - .1, whoosh(.35), .5); s(w + .24, slap(), .5); s(r - .04, whoosh(.42, 4200), .9); s(r + .16, sparkle(), .55); s(r + .4, scratch(.4, 3), .5); s(p('11', 2) + .02, slap(), .6); s(p('11', 2) + .04, pop(560), .5); s(p('11', 2) + .52, slap(), .5)
k0 = p('12', 1) - 1.25; s(k0, whoosh(.9, 2000), .3); s(k0 + .2, sparkle(76), .5); s(p('12', 1) - .06, thud(46, .9), .7); w = p('12', 2) - .08; [s(w + .2 + i * .062, click(700 + 40 * i, .05, 60), .4) for i in range(12)]; s(w + .28, flutter(.35), .6); s(w + .98, sparkle(88), .6)
w = a('13') - .12; s(w + .12, slap(), .7); s(w + .14, pop(520), .5); [s(w + .45 + i * .449, pop(440), .35) for i in range(3)]; w = p('13', 1) - .06; s(w + .06, creak(.4), .4); s(w + .45, whoosh(1.2, 3000), .8); s(p('13', 3) + .2, slap(), .6); s(p('13', 3) + .7, slap(), .6); w = p('13', 3) + 1.95; s(w + .06, slap(), .7); s(w + .08, pop(620), .5); s(end - .75, bell(96), .5)
# music: a music box at the mirror, the shaky days, night, the lesson, he comes back, the name, home
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
bed(0, 4.9, 57, 15, .7); bed(4.85, 2.1, 53, 16, .9)
for x, n in ((.05, 81), (.45, 84), (.85, 88), (1.3, 86), (1.9, 84), (2.5, 83), (3.0, 81), (3.6, 76), (4.2, 77)): m(x, bell(n), .16); m(x, pluck(n - 12, 1.6, .4), .22)
t0 = a('2') - .1; bt = 60 / 118; walk = (57, 64, 60, 64, 53, 60, 57, 60, 50, 57, 53, 57, 52, 59, 56, 59); t1 = p('3', 2) - .1
for i in range(int((t1 - t0) / (bt / 2))):
    x = t0 + i * bt / 2; m(x, pluck(walk[i % 16] + 12, .32, .5), .4 if i % 2 == 0 else .28)
    if i % 2 == 0: m(x, pluck(walk[(i // 8 * 4) % 16] - 12, .4, .3), .5)
    if i % 4 == 2: m(x, hat(), .32)
w = p('3', 2) - .08; bed(w + .4, 1.0, 52, 16, .9); w = a('4a') - .1; bed(w, 3.1, 57, 15, .85); bed(w + 3.0, 3.0, 53, 16, .85); [m(w + x, pluck(k, 2.2, .3), .32) for x, k in ((.3, 76), (.9, 81), (1.6, 79), (2.3, 72), (3.1, 69), (3.8, 65), (4.6, 64), (5.3, 68))]
t0 = a('5') - .1; bt = 60 / 114; prog = (57, 53, 60, 55); r0 = a('9b') - .06; r1 = a('10b') - .08; t1 = a('12') - .15; big0 = a('7') - .1
for i in range(int((t1 - t0) / bt * 2)):
    x = t0 + i * bt / 2; big = x > big0; root = prog[int(i // 8) % 4]; third = 3 if root == 57 else 4
    if r0 < x < r1 or a('11') - .3 < x < r - .02: continue       # silence: his "महंगा है", and before the name
    if big or i % 4 == 0: (i % 2 == 0) and m(x, kick(), .6 if big else .34)
    if i % 4 == 2 and big: m(x, clap(), .28)
    if i % 2 == 1: m(x, hat(), .48 if big else .28)
    m(x, pluck((root + 12, root + 19, root + 12 + third, root + 24)[i % 4], .55, .7), .26 if big else .2)
    if i % 2 == 0 or i % 8 == 5: m(x, pluck(root - 12, .5, .3), .55 if big else .4)
    if i % 8 == 0: m(x, soft(root, bt * 4 + .3, .1), .3 if big else .16); m(x, soft(root + third + 12, bt * 4 + .3, .2), .16)
bed(r0 + .1, r1 - r0, 52, 16, .5); [m(r0 + .9 + i * .56, pluck(64 + i, .5, .3), .25) for i in range(4)]
w = a('12') - .1; bed(w, 3.3, 57, 15, .7); bed(p('12', 1) - .06, 1.3, 53, 16, .8); [m(w + x, bell(n), .16) for x, n in ((.1, 81), (.55, 84), (1.0, 88), (1.5, 86), (2.1, 84), (2.7, 83))]
h0 = p('12', 2) + .75
for x, ch in ((p('12', 2) - .05, (55, 59, 62, 67)), (h0, (48, 60, 64, 67, 72)), (h0 + 1.9, (53, 57, 60, 65)), (h0 + 3.7, (55, 59, 62, 67)), (h0 + 5.4, (57, 60, 64, 69)), (h0 + 6.9, (55, 59, 62, 71)), (end - 1.0, (48, 60, 64, 67, 72, 76))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .34); m(x, soft(k, 2.1, .15), .2)
for i in range(int((end - 1.1 - h0) / .5)): x = h0 + i * .5; m(x, kick() if i % 2 == 0 else clap(), .42 if i % 2 == 0 else .2); m(x + .25, hat(), .35)
finish(W, V, F, M, L, end, 'reel-3.mp4')
