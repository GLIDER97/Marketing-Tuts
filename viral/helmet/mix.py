# python3 viral/helmet/mix.py   voice + effects + music, on the same moments as main.js -> work/helmet/reel-19.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from tunes import *; from finish import finish
W = 'work/helmet'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end)
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav') * {'11': 1.12, '18': 1.12, '21b': 1.4}.get(k, 1))
s = F.add; B = Band(M, 104)
def bonk(): t = T(.5); return put((0, thud(70, .45) * 1.3), (0, click(950, .08, 45) * 1.1), (0, np.sin(2 * np.pi * 410 * t) * np.exp(-t * 20) * .5), (.004, bell(76, .5) * .22))      # the hammer on the strong helmet
def shatter(): return put((0, thud(58, .8) * 1.3), (0, filt(noise(.5), 'high', 1800) * env(.5, .001, 9) * 1.0), (0, clap() * 1.4), (.02, rip(.3) * .8), *[(.12 + .9 * rng.random() ** 1.4, click(rng.uniform(1800, 5200), .05, 80) * rng.uniform(.25, .8)) for _ in range(34)])
def deep(): t = T(.22); return put((0, np.sin(2 * np.pi * 210 * t) * np.exp(-t * 26) * .9), (0, click(700, .05, 70) * .7))           # knocking on a good helmet
def hollow(): t = T(.16); return put((0, np.sin(2 * np.pi * 560 * t) * np.exp(-t * 34) * .8), (0, click(1700, .04, 90) * .8))       # knocking on a thin one
def rattle(d): t = T(d); return fade(filt(noise(d), 'band', [300, 3200]) * (.35 + .65 * (np.sin(2 * np.pi * 26 * t) > 0)) * .5, .02, .03)
def whistle(): t = T(.5); return fade(np.sin(2 * np.pi * np.cumsum(2350 + 130 * np.sign(np.sin(2 * np.pi * 27 * t))) / SR) * .16 * ((t < .17) | (t > .24)), .01, .05)
def water(d): return fade(filt(noise(d), 'band', [700, 3600]) * .22, .05, .1)
s(.2, bonk(), 1.0); s(1.34, bonk(), .95); w = p('1', 1) - .06; s(w + .25, stamp(), .25); s(w + .3, sparkle(88), .35); w = a('1') + 2.82; s(w + .28, bonk(), .7); s(w + .74, bonk(), 1.0)
w = a('2') - .1; s(w + .05, whoosh(.3, 1600), .2); w = p('2b', 1) - .06; s(w + .02, whoosh(.2, 1900), .25); w = p('2b', 2) - .06; s(w + .1, crowd_(1.2), .4)
w = a('3') - .1; s(w + .74, pop(480), .4); s(w + .8, ding(), .35); w = p('3', 1) - .06; s(w + .1, creak(.3), .15); w = p('3', 2) - .06; s(w + .05, stamp(), .35)
w = a('4') - .1; s(w + .93, clunk(), .5); w = p('4', 1) - .06; s(w + .78, bell(91, .6), .3)
w = a('5') - .1; [s(w + .1 + i * .2, step(), .6) for i in range(3)]; s(w + 1.12, slam(), .9); s(w + 1.18, chain(), .6); w = a('5b') - .06; s(w + .4, scratch(.4, 4), .45); w = p('5b', 1) - .06; s(w + .1, rattle(.76), .6); s(w + .86, slam(), .8); s(w + .92, chain(), .7)
w = a('6') - .1; [s(w + .25 + i * .11, pop(360 + 34 * i), .28) for i in range(10)]; w = p('6', 1) - .06; s(w + .3, slide(1, 1.2), .22); s(a('7') - .74, bonk(), 1.1)
w = a('7') - .46; s(w + .95, scratch(.25, 3), .45); s(w + 1.32, sparkle(86), .4); w = p('7', 1) - .06; [s(w + .06 + i * .075 + .03 * rng.random(), clap(), .22 + .1 * rng.random()) for i in range(18)]; s(w, crowd_(1.5), .4); w = p('7', 2) - .06; [s(w + .08 + i * .11, step(), .55) for i in range(14)]; s(w + .9, slide(0, .5), .3)
w = a('8') - .1; s(w + 1.18, clunk(), .6); s(w + 1.2, pop(300), .3); s(w + 1.4, scratch(.12, 2), .5); s(w + 1.53, scratch(.12, 2), .5); w = p('8', 1) - .06; [(s(w + .1 + i * .2, tin(300 - 24 * i), .6), s(w + .1 + i * .2, tick(0), .6)) for i in range(6)]; s(w + 1.3, thud(50, .5), .5)
w = a('9') - .1; [s(w + .2 + 1.65 * (i / 24) ** .9, tick(i % 2), .5) for i in range(24)]; s(w + 1.86, ding(), .45); s(p('9', 2) + .13, slam(), .9); s(p('9', 2) + .2, slide(0, .6), .3)
w = a('10') - .1; s(w + 1.0, sparkle(80), .2); w = p('10', 1) - .06; s(w + .95, bonk(), .8); w = p('10', 2) - .06; [s(w + q, hollow(), .75) for q in (.45, .8, 1.15)]
w = a('11') - .1; [s(w + .32 + i * .24, scratch(.17, 3), .32) for i in range(11)]; w = p('11', 1) - .1; s(w + .1, creak(.6), .3); s(w, wind(1.6), .14)
w = a('12') - .1; s(w + .5, slide(1, .8), .28); w = p('12', 1) - .06; [s(w + .12 + i * .1, step(), .7) for i in range(4)]; s(w + .2, whoosh(.25, 1700), .25); w = a('12b') - .06; s(w + .5, whoosh(.3, 1500), .3); s(w + 1.12, pop(520), .35); w = a('12b') + 2.3; s(w + .1, boing(230), .3)
w = a('13') - .1; s(w + 1.44, clunk(), .8); w = p('13', 1) - .1; s(w + .55, charge(a('14') - 1.5 - w - .55), .9); [s(w + .2 + i * .42, heart(), .9) for i in range(2)]
# the proof: nothing but this for one and a half seconds
y = shatter(); V.add(a('14') - 1.4, np.tanh(4.5 * y / np.abs(y).max()) * .8);   # as loud as the voice, so it is not in the effects
w = a('14') - .74; [s(w + q, scratch(.16, 2), .35) for q in (.05, .16, .28)]; s(w + .55, click(2600, .05, 70), .5); s(a('14') + .3, click(2100, .05, 70), .3); w = p('14', 1) - .06; s(w + .2, put((0, click(2400, .05, 60)), (.03, rip(.08))), .7); s(w + .52, hollow(), .4)
w = a('15') - .1; s(w, wind(1.2), .12); w = p('15', 1) + 1.24; s(w + .5, slap(), .3); s(w + .2, heart(), .9); s(w + .9, heart(), .8)
w = a('16') - .1; [s(w + .55 + i * .13, hollow(), .25) for i in range(7)]; w = p('16', 1) - .06; [s(w + q + i * .1, (hollow if i != 1 else deep)(), .45) for i in range(3) for q in (.16, .5, .84)]
w = a('17') - .1; [(s(w + q + .05, whoosh(.2, 1900), .2), s(w + q + .3, clunk(), .45), s(w + q + .3, pop(420 + 60 * i), .3)) for i, q in enumerate((.3, .68, 1.06, 1.44))]; w = a('17') + 1.72; s(w + .4, chain(), .5); s(w + .5, clunk(), .4); w = p('17', 1) - .06; [s(w + .05 + i * .05, tick(i % 2), .5) for i in range(20)]; [s(w + .1 + i * .2, paper_(.16), .5) for i in range(5)]; s(w + 1.05, ding(), .5)
w = p('17', 2) - .06; [s(w + .1 + i * .06, tick(i % 2), .4) for i in range(14)]; s(w + .95, slam(), .6); s(w + 1.0, sparkle(84), .6)
w = a('18') - .1; [s(w + .2 + i * .2, step(), 1.0) for i in range(3)]; s(w + 1.1, rattle(.45), .25); w = a('18b') - .06; s(w + .3, clunk(), .35)
w = a('19') + .96; [s(w + .05 + i * .09, clap(), .16) for i in range(13)]; w = p('19', 1) - .06; [s(w + .03 * i + .06, pop(400 + 50 * i), .3) for i in range(4)]; s(w + .52, stamp(), .3); [s(w + q, hollow(), .25) for q in (1.0, 1.2)]
w = a('20') - .1; [s(w + q, pop(440 - 50 * i), .35) for i, q in enumerate((.07, .32, .57))]; [(s(w + 1.0 + i * .1, scratch(.1, 2), .5)) for i in range(4)]; w = p('20', 1) - .06; s(w + .04, pop(460), .35); w = p('20', 1) + .62; s(w, water(.6), .8); w = p('20', 1) + 1.26; s(w + .05, sparkle(86), .4)
w = a('21') - .1; [s(w + q + .22, slap(), .5) for q in (.35, .6, .85)]; s(w + 1.14, ding(), .5); w = p('21b', 1) + .1; s(w, whoosh(.2, 1700), .2); s(w + .57, pop(460), .3); w = a('21b') + 2.3; s(w + .1, scratch(.5, 6), .5); s(w + .68, stamp(), .4)
w = a('22') - .1; s(w + 1.4, whistle(), .4); w = p('22', 1) - .1; s(w, engine(1.1), .35); w = p('22', 2) - .06; [s(w + q, deep(), .9) for q in (.4, .72, 1.04)]; s(w + 1.35, sparkle(84), .4)
w = a('23') - .1; [s(w + .1 + i * .12, step(), .4) for i in range(12)]; s(w + .92, ding(), .4); s(w + 1.42, ding(), .4); w = a('23') + 2.28; s(w + .5, bonk(), .9); s(w + .56, sparkle(86), .5); s(w + .78, pop(520), .35)
# music: a street band; it goes quiet before the blow and comes back when everybody knocks
WD = dict(kind='wood', roots=(48, 53, 55, 48)); PT = dict(kind='wood', roots=(50, 55, 57, 50)); G = (0, 3, 7, 3, 0, 5, 3, 7, -2, 3, 2, 5, 0, 3, 7, 10)
B.drive(.25, a('2') - .15, g=.95, **WD); B.sneak(a('2') - .06, a('3') - .15, 50, .85, G); B.drive(a('3') - .06, a('5') - .15, g=.85, **PT); B.bed(a('5') - .06, 1.6, 43, g=1.0); B.sneak(a('5b') - .06, a('6') - .15, 46, .9, G)
B.drive(a('6') - .06, a('7') - .8, g=.9, **WD); B.sneak(a('7') - .3, p('7', 1) - .1, 52, .7, G); B.drive(p('7', 1) - .06, a('8') - .2, g=.85, **PT); B.sneak(a('8') - .06, a('9') - .15, 48, .9, G); B.drive(a('9') - .06, p('9', 2) - .25, g=.7, **WD); B.bed(p('9', 2) + .1, 1.1, 41, g=.9)
B.sneak(a('10') - .06, a('11') - .15, 53, .85, G); B.bed(a('11') - .06, 2.8, 45, g=.95); B.bed(p('11', 1) - .06, 1.4, 41, g=.95); B.bed(a('12') - .06, 1.9, 43, g=.8); B.sneak(p('12', 1) - .06, a('13') - .15, 55, .8, G); B.sneak(a('13') - .06, p('13', 1) + .2, 53, .8, G)
B.bed(p('15', 1) - .06, 2.6, 48, 16, g=.8); B.sneak(a('16') - .06, p('16', 1) - .1, 50, .9, G); B.drive(p('16', 1) - .06, a('17') - .1, g=.8, **WD); B.drive(a('17') - .06, p('17', 2) - .1, g=1.0, **PT); B.song(a('17') - .06, ((74, 1), (78, 1), (81, 1), (78, .5), (76, .5), (74, 1)), .08); B.ring(p('17', 2) + .9, (55, 60, 64, 67), 1.1)
B.bed(a('18') - .06, 1.7, 46, g=.8); B.sneak(a('18b') - .06, a('19') - .2, 48, .7, G); B.bed(a('19') - .06, 2.2, 53, 16, g=.75); B.bed(p('19', 1) - .06, 1.8, 55, 16, g=.85); B.drive(a('20') - .06, a('21') - .15, g=.9, **WD); B.bed(a('21') - .06, 1.6, 50, 16, g=.7); B.bed(a('21b') - .06, 2.2, 53, 16, g=.55); B.ring(a('21b') + 2.4, (55, 62, 67, 71), 1.0)
B.bed(a('22') - .06, 2.5, 46, g=.75); B.song(p('22', 1) - .06, ((72, .5), (76, .5), (79, 1), (84, 1.5)), .1); B.bed(p('22', 1) - .06, 3.0, 53, 16, g=.85); B.drive(a('23') - .06, end - 1.0, g=.95, **PT); B.last(end)
finish(W, V, F, M, L, end, 'reel-19.mp4', fx=.33, music=.037)
