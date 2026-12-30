# python3 viral/ghanti/mix.py   voice + effects + music, on the same moments as main.js -> work/ghanti/reel-17.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from tunes import *; from finish import finish
W = 'work/ghanti'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end)
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav') * {'1': 1.12, '15': 1.12}.get(k, 1))
s = F.add; B = Band(M, 100)
def boing(f=240): t = T(.35); return np.sin(2 * np.pi * np.cumsum(f * (1 + .4 * np.sin(2 * np.pi * 11 * t) * np.exp(-6 * t))) / SR) * np.exp(-9 * t) * .5
def ringg(d=.9): t = T(d); return fade((np.sin(2 * np.pi * 1180 * t) + .7 * np.sin(2 * np.pi * 1480 * t)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 21 * t))) * .16, .01, .08)
def paper_(d=.3): return flutter(d) * .9
def slide(up=1, d=.5): t = T(d); f = 300 + 700 * (t / d if up else 1 - t / d); return fade(np.sin(2 * np.pi * np.cumsum(f) / SR) * .12, .03, .1)
def wind(d): return fade(filt(noise(d) if 'noise' in globals() else np.random.randn(int(d * SR)) * .3, 'low', 420) * .5, .3, .5)
def dead(): t = T(.5); return fade(np.sign(np.sin(2 * np.pi * 440 * t)) * .05 * (np.sin(2 * np.pi * 4 * t) > 0), .01, .05)
def munch(): return put(*[(i * .13, click(900 - 90 * i, .06, 30)) for i in range(3)])
def boom(): t = T(.9); return fade(np.random.randn(len(t)) * np.exp(-5 * t) * .16, .005, .3)
def crowd_(d): t = T(d); return fade(filt(np.random.randn(len(t)), 'band', [500, 2400]) * .1 * (1 + .4 * np.sin(2 * np.pi * 3.1 * t)), .15, .5)
def heart(): return put((0, thud(52, .25)), (.16, thud(46, .3) * .8))
def engine(d): t = T(d); return fade(filt(np.sign(np.sin(2 * np.pi * (46 + 8 * t / d) * t)) * .12 + np.random.randn(len(t)) * .02, 'low', 380), .2, .6)
def buzz(d): t = T(d); return fade(np.sin(2 * np.pi * np.cumsum(190 + 30 * np.sin(2 * np.pi * 2.3 * t)) / SR) * .05 * (.6 + .4 * np.sin(2 * np.pi * 5 * t)), .1, .1)
def ding(): return put((0, bell(88, 1.0) * .7), (.32, bell(84, 1.3) * .7))
def slam(): return put((0, thud(62, .4) * 1.1), (0, clap() * .9), (.02, clunk() * .4))
def thunder(d=1.3): t = T(d); return fade(filt(np.random.randn(len(t)), 'low', 260) * np.exp(-2.6 * t) * 1.1 + filt(np.random.randn(len(t)), 'band', [900, 5000]) * np.exp(-16 * t) * .4, .003, .3)
def chain(): return put(*[(i * .045, bell(98 + (i * 5) % 7, .25) * .3) for i in range(7)])
def step(): return click(500, .05, 60) * .6
w = .02; s(w, ding(), .3); s(.7, whoosh(.2, 1800), .18); w = p('1', 1) - .06; s(w + .3, sparkle(90), .2); w = p('1', 2) - .06; [s(w + q, whoosh(.4, 1500), .16) for q in (.05, .38, .7)]; [s(w + q, thud(60, .3), .35) for q in (.55, .88, 1.2)]
w = a('2') - .1; s(w + .05, slide(1, .25), .25); s(w + 1.2, ding(), .32); s(w + 1.28, slide(0, .2), .25); w = p('2', 1) - .06; s(w + .5, ding(), .35); s(w + .1, stamp(), .25); w = p('2', 1) + 1.12; [s(w + .1 + i * .13, slam(), .5 + .02 * i) for i in range(10)]
w = a('3') - .1; s(w, buzz(.9), .8); s(w, whoosh(.25, 1500), .3); w = p('3', 1) - .06; s(w + .1, boing(260), .25); w = p('3', 1) + 1.32; [s(w + i * .45, pop(440 + 60 * i), .3) for i in range(3)]; s(w + .3, sparkle(84), .3)
w = a('4') - .1; s(w + .1, creak(.4), .3); w = a('4b') - .06; s(w, thunder(1.1), .75); s(w + .95, thunder(1.2), .7); w = p('4b', 1) - .06; s(w, pop(300), .4); s(w + .1, flutter(.4), .45)
w = a('5') - .08; s(w + .02, slam(), .8); s(w + .1, chain(), .5); w = p('5', 1) - .06; s(w + .2, slide(0, .4), .35); s(w + .62, thud(58, .5), .9); s(w + .66, flutter(.5), .45)
w = a('6') - .1; [s(w + .1 + i * .34, pop(420 + 90 * i), .35) for i in range(4)]; s(w + 1.14, sparkle(86), .35); w = p('6', 1) - .06; s(w, rip(.28), .5); s(w + .15, boing(200), .2); w = p('6', 2) - .06; s(w, rip(.28), .5); s(w + .15, thud(46, .8), .8); s(w + .15, paper_(.3), .4)
w = a('7') - .08; s(w + .05, bell(79, .8), .25); s(w + .1, stamp(), .2); w = p('7', 1) - .06; s(w + .1, paper_(.6), .4); [s(w + .7 + i * .18, paper_(.14), .4) for i in range(4)]; w = p('7', 2) - .06; [s(w + i * .44, heart(), 1.0) for i in range(3)]
w = a('8') - .08; s(w + .45, scratch(.5, 3), .4); s(w + 1.0, slap(), .4); w = a('8b') + .92; s(w + .04, whoosh(.25, 1500), .25); s(w + .25, sparkle(86), .35)
w = a('9') - .08; s(w + .3, pop(360), .3); w = p('9', 1) - .06; s(w + .12, stamp(), .25); s(w + .75, scratch(.2, 2), .5); w = p('9', 2) - .06; [s(w + .06 + i * .08, tick(i % 2), .6) for i in range(11)]; s(w + .58, stamp(), .4); s(w + .62, bell(84, .8), .2)
w = a('10') - .1; s(w + .4, sparkle(84), .45); w = p('10', 1) - .06; s(w, thunder(1.1), .7); [s(w + .12 + i * .09, step(), .7) for i in range(9)]; [s(w + .95 + i * .06, slam(), .32) for i in range(10)]; w = p('10', 2) - .06; [s(w + .06 + i * .08, creak(.2), .16) for i in range(8)]; [s(w + .2 + i * .12, pop(480 + 50 * i), .25) for i in range(4)]; s(w + .1, sparkle(82), .3); w = p('10', 2) + 1.18; s(w + .13, rip(.35), .8)
w = a('11') - .1; s(w + .45, ding(), .4); w = a('11') + 1.02; [s(w + i * .3, bell(84 + 2 * i, .4), .22) for i in range(4)]; [s(w + .1 + i * .3, pop(500), .2) for i in range(4)]; w = a('11b') + 1.46; s(w + .32, chain(), .7); s(w + .75, creak(.4), .35); s(w + 1.1, sparkle(86), .35)
w = a('12') - .1; s(w + .1, stamp(), .35); s(w + .3, bell(91, .5), .2); w = p('12', 1) - .06; s(w + .08, slap(), .35); s(w + .06, stamp(), .3); w = p('12', 2) - .06; [s(w + q, scratch(.14, 3), .45) for q in (.03, .2, .38)]; s(w + 1.07, stamp(), .5)
w = a('13') - .1; s(w + .1, scratch(.16, 2), .5); s(w + .3, pop(520), .4); w = a('13') + .72; s(w, ringg(.4), .28); s(w + .55, ringg(.4), .2); w = p('13b', 1) - .06; [s(w + i * .06, pop(420 + 50 * i), .25) for i in range(4)]; w = p('13b', 1) + 1.5; s(w + .3, sparkle(82), .2); w = p('13b', 2) - .06; s(w, sparkle(88), .5); [s(w + .1 + i * .11, clap(), .2) for i in range(9)]
w = a('14') - .1; s(w + .1, scratch(.45, 4), .45); s(w + .55, pop(480), .35); w = p('14', 1) - .06; s(w, thunder(1.1), .55); w = p('14', 2) - .06; s(w + .05, whoosh(.35, 1700), .4); s(w + .42, slap(), .4)
w = a('15') - .1; s(w + .12, creak(.4), .2); s(w + .5, whoosh(.75, 900), .22); w = p('15', 1) - .06; s(w + .1, wind(1.5), .15); s(w + .22, stamp(), .2); w = p('15', 2) - .06; s(w, ringg(.28), .15); s(w + .3, dead(), .4); s(w + .3, clunk(), .3)
w = a('16') - .08; [s(w + i * .05, creak(.18), .12) for i in range(8)]; [s(w + .1 + i * .22, step(), .7) for i in range(8)]; s(w + .77, stamp(), .25); s(w + 1.07, stamp(), .25); s(w, crowd_(1.7), .5); w = a('16') + 1.76; s(w + .8, ding(), .5); s(w + .82, clunk(), .4); s(w + .85, sparkle(84), .45)
# music: sneaking while they hide, wood band when it goes well, almost nothing in the hospital
WD = dict(kind='wood', roots=(48, 53, 55, 48)); PT = dict(kind='wood', roots=(50, 55, 57, 50)); G = (0, 3, 7, 3, 0, 5, 3, 7, -2, 3, 2, 5, 0, 3, 7, 10)
B.sneak(.3, p('2', 1) - .1, 50, .8, G); B.drive(p('2', 1) - .06, a('3') - .15, g=.95, **WD); B.sneak(a('3') - .06, a('4') - .15, 53, .9, G); B.drive(a('4') - .06, a('4b') - .1, g=.8, **WD); B.bed(a('4b') - .06, 2.2, 41, g=1.0); B.sneak(a('5') - .06, a('6') - .15, 46, .9, G)
B.drive(a('6') - .06, p('6', 1) - .1, g=.9, **PT); B.sneak(p('6', 1) - .06, p('6', 2) - .1, 48, .8, G); B.bed(p('6', 2) - .06, 1.0, 41, g=.95); B.bed(a('7') - .06, 1.9, 50, g=.7); B.bed(p('7', 1) - .06, 1.7, 46, g=.7); B.bed(a('8') - .06, 2.4, 48, 16, g=.75); B.bed(a('8b') - .06, 1.8, 53, 16, g=.8)
B.bed(a('9') - .06, 1.3, 50, 16, g=.7); B.drive(p('9', 1) - .06, a('10') - .2, g=.75, **PT); B.ring(a('10') + .3, (55, 60, 64, 67), 1.1); B.bed(p('10', 1) - .06, 2.1, 41, g=.95); B.drive(p('10', 2) - .06, a('11b') - .15, g=.95, **PT); B.bed(a('11b') - .06, 1.6, 55, 16, g=.6); B.ring(a('11b') + 1.8, (55, 62, 67, 71), 1.1)
B.drive(a('12') - .06, a('13') - .15, g=.9, **WD); B.sneak(a('13') - .06, a('13b') - .1, 53, .8, G); B.drive(a('13b') - .06, p('13b', 2) - .1, g=.75, **PT); B.song(p('13b', 2) - .04, ((72, .5), (76, .5), (79, 1), (84, 1.5)), .1); B.drive(p('13b', 2) + .1, a('14') - .15, g=.9, **PT)
B.drive(a('14') - .06, a('15') - .2, g=.75, **WD); B.sneak(a('15') - .06, a('16') - .15, 45, .75, G); B.drive(a('16') - .06, end - 1.0, g=.95, **PT); B.song(a('16') - .06, ((74, 1), (78, 1), (81, 1), (78, .5), (76, .5), (74, 1)), .08); B.last(end)
finish(W, V, F, M, L, end, 'reel-17.mp4', fx=.36, music=.037)
