# python3 viral/ek-badlav/mix.py   voice + effects + music, on the same moments as main.js -> work/ek-badlav/reel-2.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/ek-badlav'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); [V.add(l['a'], read(f'{W}/voice/{k}.wav'), {'1a': 1.3, '1c': 1.3, '5a': 1.1, '6a': 1.12, '6b': 1.05, '6c': 1.3, '7': 1.08, '9': 1.12}.get(k, 1)) for k, l in L.items()]; s, m = F.add, M.add
# effects
s(.28, buzz(.86), .75); s(.5, whoosh(.25, 1500), .3); s(1.28, whoosh(.4, 1500), .4); w = a('1b') - .08; s(w, ping(), .8); s(w + .5, pop(520), .5); s(w + 1.45, whoosh(.35, 1500), .35)
w = a('1c') - .08; s(w + .12, slap(), .9); s(w + .8, whoosh(.55, 2600), .9); s(w + 1.2, thud(48, .9), .9)
f1 = p('2', 1) - .42; s(f1 - .75, charge(.75)); s(f1, flash(), .9); w = p('2', 1) - .06; s(w, whoosh(.3, 2600), .5); s(w + .42, scratch(.18, 5), .6); w = p('2', 2) - .06; s(w + .3, sparkle(), .5); s(w + 1.45, whoosh(.35), .5); s(w + 1.8, sparkle(88), .35)
for x, g in ((a('3') - .08, 1), (p('3', 1) - .05, 1.05), (p('3', 2) - .05, 1.1)): s(x + .05, slap(), g); s(x, whoosh(.2, 3600), .4)
s(a('3') + .74, whoosh(.35, 1500), .35); s(p('3', 2) + .4, thud(50, .6), .6)
w = a('4') - .08; s(w + .1, creak()); s(w + .32, shopbell(), .85); s(w + .72, whoosh(.4), .5); w = a('4') + 1.42; [s(w + .2 + i * .2, click(420, .06, 60), .45) for i in range(3)]; s(w + .66, creak(.4), .8); s(w + 1.08, thud(58, .6), 1.0); s(w + 1.08, clunk(), .5)
w = p('4', 1) - .08; s(w + .05, pop(380), .5); s(w + .55, sparkle(90), .3); s(w + 1.05, whoosh(.35), .5); w = p('4', 2) - .08; s(w + .1, scratch(.18, 4), .9); s(w + .2, whoosh(.24, 4200), .6); s(w + .44, stamp(), 1.3); s(w + .95, heart(), .6)
w = a('5a') - .1; s(w + .55, rip(.3), .8); s(w + .6, whoosh(.45, 1800), .4); s(a('5b') + .9, whoosh(.35, 1500), .35); w = a('5c') - .06; [s(w + .04 + i * .1, pop(420 + i * 70), .45) for i in range(4)]; s(w + .5, scratch(.25, 2), .8); s(w + .72, pop(360), .4)
w = p('5c', 1) - .06; [s(w + .1 + i * .17, whoosh(.38, 2400), .4) for i in range(4)]; s(w + .8, keys(1.2, 12), .55); s(w + 1.0, pop(480), .45); w = a('6a') - .08; s(w, whoosh(.35, 2200), .5); [s(w + .55 + i * .24, slap(), .8) or s(w + .56 + i * .24, pop(430 + 60 * i), .6) for i in range(4)]
for i, x in enumerate(L['6b']['p']): s(x - .06, whoosh(.2, 3600), .4); s(x + .08, slap(), .85); s(x + .09, pop(460 + 70 * i), .55); s(x + .24, scratch(.3, 3), .45)
w = a('6c') - .08; s(w + .52, slap(), .9); s(w + .53, pop(700), .45); s(w + .85, whoosh(.35, 1500), .2); w = min(p('6c', 1), b('6c') - 1) - .1; s(w, whoosh(.35, 1800), .35); s(w + .32, scratch(.35, 3), .35); s(w + .5, thud(50, .8), .7); s(w + .95, pop(520), .6)
w = a('7') - .1; [s(w + .3 + i * .2, stamp(), .85) for i in range(4)]; s(w + 1.44, slap(), .5); w = p('7', 1) - .06; s(w, whoosh(.3), .5); s(w + .3, scratch(.4, 3), .55); s(w + 1.0, whoosh(.35), .5); s(w + 1.25, keys(1.5, 20), .6); s(w + 1.7, pop(480), .4)
r = p('8', 1) - .05; s(a('8') - .1, whoosh(.4), .5); s(r - .08, whoosh(.42, 4200), .9); s(r + .14, sparkle(), .55); s(r + .38, scratch(.4, 3), .6); s(r + .6, slap(), .8); s(r + .62, pop(560), .6); s(p('8', 2), pop(420), .5); s(p('8', 2) + .6, pop(500), .5)
w = a('9') - .1; [s(w + .32 + rng.uniform(0, .85), flutter(rng.uniform(.25, .5)), .8) for i in range(22)]; s(w + .3, whoosh(.9, 2200), .7); w = p('9', 1) - .1; s(w, whoosh(.3), .4); s(w + .5, whoosh(.45, 2600), .7); s(w + .82, sparkle(88), .5)
w = b('9') - 1.15; s(w + .1, buzz(.5), .8); s(w + .62, whoosh(.25, 2000), .5); s(w + .84, slap(), 1.0); f2 = b('9') + .42; s(b('9') - .02, whoosh(.35), .4); s(f2 - .6, charge(.6)); s(f2, flash(), 1.0)
# music: a dark night, a funny little walk for the customer, the loss, then moving forward, then home
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
bed(0, 3.6, 57, 15, .7); bed(3.4, 3.9, 53, 16, .7)
for i, (x, n) in enumerate(((.05, 69), (1.2, 76), (2.0, 72), (3.5, 71), (4.4, 65), (5.75, 69))): m(x, pluck(n, 2.2, .3), .34)
for i in range(24): x = 4.9 + i * .09; m(x, tick(i % 2 == 0), .1)
t0 = a('2') - .1; bt = 60 / 126; walk = (57, 64, 60, 64, 55, 62, 59, 62, 53, 60, 57, 60, 52, 59, 56, 59)
n = int((a('4') - .1 - t0) / (bt / 2))
for i in range(n):                                               # plucked and light, one step up at every new colour
    x = t0 + i * bt / 2; up = (x > p('3', 1) - .1) + (x > p('3', 2) - .1); k = walk[i % 16] + 12 + up * 2; m(x, pluck(k, .32, .5), .42 if i % 2 == 0 else .3)
    if i % 2 == 0: m(x, pluck(walk[(i // 8 * 4) % 16] - 12 + up * 2, .4, .3), .5)
    if i % 4 == 2: m(x, hat(), .35)
    if x > a('3') and i % 4 == 0: m(x, kick(), .4)
w = a('4') - .08; bed(w, 3.1, 57, 15, .85); bed(w + 2.92, 1.95, 53, 16, .85); bed(w + 4.75, 1.9, 52, 16, .95); [m(w + x, pluck(k, 2.2, .3), .34) for x, k in ((.3, 76), (.8, 81), (1.5, 79), (2.2, 72), (2.6, 71), (3.1, 69), (3.9, 65), (4.8, 64), (5.5, 56))]
t0 = a('5a') - .1; bt = 60 / 116; prog = (57, 53, 60, 55); t1 = a('9') - .15; big0 = a('6a') - .08
for i in range(int((t1 - t0) / bt * 2)):
    x = t0 + i * bt / 2; big = x > big0; root = prog[int(i // 8) % 4]; third = 3 if root == 57 else 4
    if a('8') - .3 < x < r - .02: continue                     # silence before the name
    if big or i % 4 == 0: (i % 2 == 0) and m(x, kick(), .62 if big else .36)
    if i % 4 == 2 and big: m(x, clap(), .3)
    if i % 2 == 1: m(x, hat(), .5 if big else .28)
    m(x, pluck((root + 12, root + 19, root + 12 + third, root + 24)[i % 4], .55, .7), .26 if big else .2)
    if i % 2 == 0 or i % 8 == 5: m(x, pluck(root - 12, .5, .3), .55 if big else .4)
    if i % 8 == 0: m(x, soft(root, bt * 4 + .3, .1), .3 if big else .16); m(x, soft(root + third + 12, bt * 4 + .3, .2), .16)
for x, ch in ((t1 + .1, (53, 57, 60, 64)), (t1 + 1.1, (55, 59, 62, 67)), (p('9', 1) + .42, (57, 60, 64, 72)), (b('9') - 1.1, (55, 59, 62, 71)), (f2, (48, 60, 64, 67, 72, 76))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .34); m(x, soft(k, 2.2, .15), .22)
finish(W, V, F, M, L, end, 'reel-2.mp4')
