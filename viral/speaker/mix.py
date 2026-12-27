# python3 viral/speaker/mix.py   voice + effects + music, on the same moments as main.js -> work/speaker/reel-15.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from tunes import *; from finish import finish
W = 'work/speaker'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end)
for k, l in L.items(): V.add(l['a'], room(read(f'{W}/voice/{k}.wav'), .92, .1) if k != '3' else read(f'{W}/voice/{k}.wav'))
s = F.add; B = Band(M, 120)
def wick(): t = T(.42); f = 900 + 1500 * np.abs(np.sin(2 * np.pi * 3.2 * t)); return fade((np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 + filt(noise(.42), 'band', [1200, 5200]) * .5) * np.exp(-3 * t), .004, .08)
def zip_(): return put(*[(i * .025, click(1800 + 40 * i, .02, 200) * .4) for i in range(18)])
def crowd(d=1.4): return fade(filt(noise(d), 'band', [420, 2300]) * (.6 + .3 * np.sin(2 * np.pi * 5 * T(d))) * .4, .3, .5)
def door_(): return put((0, creak(.5) * .7), (.5, thud(100, .2) * .5))
def snore(): t = T(1.0); return fade(filt(noise(1.0), 'band', [90, 420]) * (.5 + .5 * np.sin(2 * np.pi * 26 * t)) * np.sin(np.pi * t) * .7, .1, .2)
def bass_(): t = T(.7); return np.sin(2 * np.pi * np.cumsum(90 * np.exp(-3 * t) + 38) / SR) * np.exp(-3.5 * t) * .9
def swipe(up=1): q = np.sin(2 * np.pi * np.cumsum(260 + 500 * T(.5)) / SR) * .14; return fade(q if up else q[::-1], .03, .1)
s(.95, stamp(), .4); s(1.75, pop(300), .35); w = p('1', 1) - .06; s(w + .15, zip_(), .6); s(w + .95, stamp(), .4)
w = a('2') - .08; s(w, bass_(), .7); w = p('2', 1) - .06; s(w, crowd(.5), .1); w = p('2', 2) - .06; s(w, pop(500), .3); w = p('2', 3) - .06; s(w + .25, swipe(0), .8)
s(a('3') - .36, wick(), 1.0); [s(a('3') + .84 + i * .26, pop(420 - 90 * i), .4 - .1 * i) for i in range(3)]
w = a('4') - .08; s(w, stamp(), .4); s(w + .1, put(*[(i * .07, bell(70 + (i * 5) % 17, .25)) for i in range(6)]), .25); w = p('4', 1) - .06; [s(w + i * .06, pop(260 + 60 * i), .3) for i in range(7)]; s(w + .3, stamp(), .35); w = p('4', 2) - .06; [s(w + i * .045, pop(600 - 40 * i), .28) for i in range(9)]; s(w + .3, stamp(), .35)
w = p('4', 3) - .06; s(w + .05, whoosh(.5, 900), .4); s(w + .5, put(*[(i * .07, click(2600, .02, 200) * .5) for i in range(7)]), .4); s(w + 1.0, stamp(), .3)
w = a('5') - .08; s(w + .1, crowd(1.0), .1); w = p('5', 1) - .06; s(w + .1, bell(88, .7), .35); s(w + .3, bell(93, .7), .3)
w = a('6') - .1; s(w + .1, keys(.7, 9), .4); s(w + 1.0, pop(480), .35); w = p('6', 1) - .06; [s(w + .1 + i * .12, pop(300 + 80 * i), .4) for i in range(4)]; [s(p('6', 2 + i) - .06, wick(), .3) for i in range(4)]
s(a('7') - .08, bass_(), .5); w = p('7', 1) - .06; s(w, pop(220), .5); s(w + .3, stamp(), .35); s(w + 1.45, swipe(), .7); s(w + 1.5, stamp(), .3); w = p('7', 2) - .06; s(w, slap(), .4); s(w + .1, scratch(.4, 4), .4)
w = a('8') - .08; s(w, slap(), .4); s(w + .1, scratch(.3, 3), .4); w = p('8', 1) - .06; s(w + .2, stamp(), .4); [s(w + i * .14, click(700, .04, 120), .5) for i in range(7)]; s(36.4, slap(), .4); s(36.5, scratch(.3, 3), .4)
w = a('9') - .08; s(w, bass_(), .7); s(w + .05, sparkle(), .45); w = p('9', 1) - .06; s(w + .1, stamp(), .3); s(w + .6, whoosh(.7, 800), .25)
w = a('10') - .08; [s(w + i * .1, pop(420 + 50 * i), .35) for i in range(4)]; [s(w + .85 + i * .28, clunk(), .45) for i in range(4)]; w = p('10', 1) - .06; s(w + .1, keys(.75, 14), .5); s(w + .95, bell(84, .7), .35)
w = a('11') - .08; s(w + .1, stamp(), .35); s(w + .45, door_(), .7); s(p('11', 1) - .06, crowd(1.0), .16); s(p('11', 2) - .06, crowd(1.7), .26); s(p('11', 2), sparkle(), .35)
w = a('12') - .1; s(w + .85, bass_(), 1.0); s(w + 1.0, whoosh(.45, 1500), .5); s(w + 1.3, sparkle(), .4); s(52.1, stamp(), .3); w = p('12', 2) - .06; s(w, slap(), .4); s(w + .15, scratch(.25, 3), .4); s(w + .1, pop(460), .35); s(w + .4, pop(520), .35)
w = a('13') - .1; [s(w + i * .63, thud(120, .1), .35) for i in range(4)]; w = p('13', 2) - .06; s(w + .35, thud(70, .4), .5); s(p('13', 2) + 1.0, snore(), .35); s(60.55, snore(), .5)
w = a('14') - .1; s(w + .3, flutter(.5), .5); w = p('14', 1) - .06; s(w, swipe(0), .5); w = p('14', 2) - .06; s(w + .3, whoosh(.55, 2300), .6); w = p('14', 3) - .08; s(w + .6, slap(), .4); s(w + 1.1, slap(), .4); s(68.0, bass_(), .6); s(68.1, stamp(), .4); s(68.6, sparkle(84), .3)
# music: a club that dies in the middle, whispers, then comes back full of people
K = dict(kind='club', roots=(45, 45, 48, 43)); G = (0, 7, 3, 10, 0, 7, 5, 3, -5, 2, -2, 3, 0, 3, 7, 12)
B.drive(.05, p('2', 2) - .1, g=.95, **K); B.drive(p('2', 2) - .06, a('3') - .4, g=.6, up=0, **K)
B.sneak(a('4') - .06, a('5') - .1, 45, .8, G); B.sneak(a('5') - .06, a('6') - .15, 48, .8, G); B.drive(a('6') - .1, a('7') - .1, g=.7, up=0, **K); B.drive(a('7') - .06, a('9') - .1, g=.85, **K); B.drive(a('9') - .06, a('10') - .1, g=1.05, **K); B.song(a('9') - .06, ((69, .5), (72, .5), (76, .5), (81, 1.5)), .09)
B.sneak(a('10') - .06, p('10', 1) - .1, 45, .7, G); B.drive(p('10', 1) - .06, a('11') - .1, g=.75, up=0, **K); B.bed(a('11') - .06, 1.8, 45, 15, .8); B.drive(p('11', 1) - .06, a('12') - .15, g=1.1, **K); B.bed(a('12') - .1, .9, 52, 16); B.ring(a('12') + .85, (45, 57, 60, 64, 69), 1.2); B.drive(a('12') + 1.4, a('13') - .15, g=.85, **K)
B.song(a('13') - .1, ((72, 1.5), (76, .5), (79, 1), (76, 1), (74, 1.5), (72, .5), (69, 2), (72, 1), (69, 2)), .11); B.bed(a('13') - .1, 5.8, 48, 16, .6)
B.sneak(a('14') - .1, p('14', 2) - .1, 45, .6, G); B.drive(p('14', 2) - .06, end - 1.0, g=.95, **K); B.last(end)
finish(W, V, F, M, L, end, 'reel-15.mp4', fx=.36, music=.037)
