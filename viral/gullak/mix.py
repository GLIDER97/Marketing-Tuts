# python3 viral/gullak/mix.py   voice + effects + music, on the same moments as main.js -> work/gullak/reel-13.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from tunes import *; from finish import finish
W = 'work/gullak'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end)
CLAY = {'1', '2', '3', '4', '5', '6a', '7a', '8', '9', '10', '11a', '12', '13', '14'}
for k, l in L.items(): V.add(l['a'], room(read(f'{W}/voice/{k}.wav'), .9, .1) if k in CLAY else read(f'{W}/voice/{k}.wav'))     # the money box has a small echo
s = F.add; B = Band(M, 104)
def growl(d=.9): t = T(d); f = 74 + 26 * np.sin(2 * np.pi * 2.2 * t) + 10 * np.sin(2 * np.pi * 9 * t); return fade(np.tanh(2.4 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 21 * t)) * .4, .08, .25)
def clink(): return put((0, bell(98, .4) * .7), (.012, click(3200, .04, 120)), (.13, bell(95, .3) * .4), (.22, bell(98, .2) * .22))
def ting(): return put((0, bell(88, .9) * .6), (.12, bell(95, 1.1) * .6))
def crunch(): return fade(filt(noise(.16), 'band', [900, 4200]) * .9 * (1 + np.sign(np.sin(2 * np.pi * 55 * T(.16)))) * .5, .004, .08)
def tock(): return click(1100, .05, 70)
def flour(): return fade(filt(noise(.6), 'band', [500, 3000]) * .4, .01, .5)
s(.3, creak(.5), .2); w = p('1', 1) - .06; s(w, growl(1.0), .55); s(w + .1, stamp(), .3); [s(w + .2 + i * .12, tock(), .25) for i in range(5)]; s(3.36, whoosh(.3, 500), .35); s(3.7, flutter(.6), .25)
w = a('2') - .08; s(w + .3, scratch(1.4, 9), .35); s(w + 1.75, sparkle(80), .25); w = p('2', 1) - .06; s(w, buzz(), .4); s(w + .22, clunk(), .5); s(w + .3, sparkle(), .3); [s(w + .5 + i * .34, shutter(), .3) for i in range(4)]; w = p('2', 2) - .06; s(w + .35, stamp(), .3); [s(w + .55 * i, crunch(), .3) for i in (1, 2)]
w = a('3') - .08; s(w + .2, keys(1.6, 14), .35); w = p('3', 1) - .06; s(w + .05, keys(.55, 9), .5); [s(w + .85 + i * .1, tock(), .3) for i in range(12)]; w = p('3', 3) - .06; x = w
while x < w + 1.75: s(x, tick(int(x * 10) % 2 == 0), .35); x += .24 - .1 * (x - w) / 1.75
s(w + 1.72, stamp(), .4)
w = a('4') - .08; s(w + .25, clink(), .7); s(w + .5, clink(), .4); s(w + .9, flutter(.35), .4); w = p('4', 1) - .06; s(w + .3, whoosh(.5, 1300), .5); s(w + .9, ting(), .3); s(w + .75, pop(480), .35)
w = a('5') - .08; s(w, slap(), .4); s(w + .5, scratch(.5, 4), .4); w = p('5', 1) - .06; [s(w + .2 + i * .16, slap(), .4) for i in range(3)]; w = p('5', 2) - .06; [s(w + .2 + i * .24, slap(), .4) for i in range(2)]; w = p('5', 3) - .06; s(w + .38, clunk(), .6); s(w + .7, fade(filt(noise(.7), 'low', 500) * .8, .25, .3), .4)
w = a('6a') - .08; s(w, fade(filt(noise(1.9), 'band', [300, 1400]) * .22, .3, .5), .07); w = a('6b') - .06; s(w + .05, pop(500), .35)
w = a('7a') - .08; s(w + .35, clunk(), .8); s(w + .37, slap(), .5); s(w + .55, pop(300), .4); w = a('8') - .08; s(w, slap(), .4); s(w + .2, scratch(.4, 4), .4); w = p('8', 1) - .06; [s(w + q, pop(460 + 60 * i), .4) for i, q in enumerate((0, .1, .78))]; s(w + 1.85, ting(), .3); s(41.45, slap(), .4); s(41.6, scratch(.3, 3), .4)
w = a('9') - .08; s(w + .2, whoosh(.4, 1300), .5); s(w + .75, clink(), .5); s(w + 1.0, bell(86, .8), .25); w = p('9', 1) - .06; s(w, slap(), .4); s(w + .15, scratch(.4, 4), .4)
w = a('10') - .1; [s(w + .1 + i * .62, heart(), .6) for i in range(3)]; w = p('10', 1) - .06; s(w + .28, clunk(), 1.0); s(w + .3, ting(), .35); s(49.36, whoosh(.8, 2400), .7)
w = a('11a') - .08; s(w + .25, ting(), .6); s(w + .25, buzz(), .3); s(w + .35, stamp(), .3); w = a('11b') - .06; s(w + .14, slap(), .9); s(w + .16, flour(), .7); w = 53.6; s(w + .05, creak(.3), .5); s(w + .35, thud(50, .5), 1.0); s(w + .4, stamp(), .4)
w = a('12') - .1; s(w + .1, creak(.4), .3); s(w + .55, whoosh(.55, 1500), .6); s(w + 1.1, sparkle(), .5); s(57.72, stamp(), .4); s(58.0, stamp(), .4); w = p('12', 2) - .06; s(w, slap(), .4); s(w + .15, scratch(.2, 3), .35); s(w + .1, pop(460), .35); s(w + .35, pop(520), .35)
w = a('13') - .1; s(w, ting(), .6); s(w + .1, stamp(), .4); s(w + .2, sparkle(84), .4); w = p('13', 1) - .06; s(w + .9, creak(.25), .3); w = p('13', 2) - .06; s(w + .9, growl(.9), .5)
w = a('14') - .1; s(w + .5, whoosh(.3, 1800), .3); s(w + .93, clink(), .8); [s(w + 1.2 + i * .3, crunch(), .25) for i in range(2)]; w = p('14', 1) - .06; s(w, creak(.4), .3); w = p('14', 2) - .06; s(w + .3, whoosh(.55, 2300), .6); w = p('14', 3) - .08; s(w + .4, slap(), .4); s(w + .9, slap(), .4); s(73.62, stamp(), .4); [s(73.75 + i * .33, crunch(), .2) for i in range(3)]
# music: a shy waltz of a small bell, then a warm walk
K = dict(kind='clap', roots=(48, 55, 45, 53)); D = (0, 4, 7, 4, 0, 7, 4, 7, -3, 0, 4, 0, -5, -1, 2, 7)
B.sneak(.05, 3.3, 48, .8, D); B.bed(3.36, 1.2, 45, g=.9); B.drive(a('2') - .06, p('2', 2) - .1, g=.8, **K); B.bed(p('2', 2) - .06, 1.6, 45, g=.8); B.sneak(a('3') - .06, p('3', 3) - .1, 45, .8); B.sneak(p('3', 3) - .06, a('4') - .15, 45, 1.0, (0, 12, 3, 12, 7, 12, 3, 12))
B.sneak(a('4') - .06, p('4', 1) - .1, 48, .8, D); B.drive(p('4', 1) - .06, a('6a') - .1, g=.8, **K); B.bed(a('6a') - .06, 1.9, 53, 16, .35); B.song(a('6a') - .06, ((77, 1), (81, 1), (84, 1.2)), .025); B.sneak(a('6b') - .06, a('7a') - .1, 53, .8, D); B.sneak(a('7a') - .06, a('8') - .1, 45, .9); B.drive(a('8') - .06, a('10') - .15, g=.85, **K)
B.bed(a('10') - .1, 1.8, 45, g=.8); B.ring(49.36, (55, 59, 62, 67, 71), 1.0, .3); B.sneak(a('11a') - .06, a('11b') - .1, 48, .7, D); B.drive(a('11b') - .06, 53.95, g=.9, **K); B.bed(54.1, .9, 45, g=.7); B.bed(a('12') - .1, .7, 55, 16); B.ring(a('12') + 1.0, (48, 60, 64, 67, 72), 2.0); B.drive(57.7, a('13') - .15, g=.85, **K)
B.drive(a('13') - .1, p('13', 1) - .1, g=1.05, **K); B.song(a('13') - .1, ((72, .5), (76, .5), (79, 1), (76, .5)), .1); B.sneak(p('13', 1) - .06, p('13', 2) - .1, 48, .8, D); B.bed(p('13', 2) - .06, 1.8, 45, g=.8)
B.drive(a('14') - .1, end - 1.0, g=.95, **K); B.song(p('14', 3) - .06, ((72, 1), (76, 1), (79, 1), (76, .5), (74, .5), (72, 1)), .08); B.last(end)
finish(W, V, F, M, L, end, 'reel-13.mp4', fx=.36, music=.037)
