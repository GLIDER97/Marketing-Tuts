# python3 viral/samosa/mix.py   voice + effects + music, on the same moments as main.js -> work/samosa/reel-9.mp4
import sys, json; sys.path.insert(0, 'parts'); from sound import *; from finish import finish
W = 'work/samosa'; J = json.load(open(W + '/time.json')); L = J['lines']; end = J['end']; p = lambda i, k=0: L[i]['p'][k]; a = lambda i: L[i]['a']; b = lambda i: L[i]['b']
V, F, M = Track(end), Track(end), Track(end); GAIN = {}
for k, l in L.items(): V.add(l['a'], read(f'{W}/voice/{k}.wav'), GAIN.get(k, 1))
import subprocess; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'viral/samosa/voice/laugh.mp3', '-af', 'atempo=1.05,loudnorm=I=-16:TP=-2', '-ar', '48000', '-ac', '1', W + '/laugh.wav'], check=True)   # the laugh was cut out of line 13
V.add(65.02, read(W + '/laugh.wav'), .9)
s, m = F.add, M.add
# new sounds: hot oil, a bite, a squelch, a saw, a hand plane, an elephant, a pencil, paper
def oil(d=2): t = T(d); return fade(filt(noise(d), 'high', 2600) * (.5 + .5 * np.abs(filt(noise(d), 'low', 18)) / .2).clip(0, 1.6) * .16, .2, .4)
def bite(): return put((0, fade(filt(noise(.09), 'band', [900, 6000]) * 1.0, .003, .05)), (.05, fade(filt(noise(.07), 'band', [1400, 7000]) * .8, .003, .05)), (.11, click(900, .05, 70) * .5))
def squelch(): t = T(.28); return fade(np.sin(2 * np.pi * np.cumsum(420 - 1100 * t) / SR) * .35 + filt(noise(.28), 'band', [300, 1500]) * .9 * np.exp(-12 * t), .004, .12)
def sawing(n=3, d=.13): return put(*[(i * d, fade(filt(noise(d), 'band', [900 + 700 * (i % 2), 4200 + 1200 * (i % 2)]) * .55, .02, .05)) for i in range(n)])
def shave(d=.85): t = T(d); return fade(filt(noise(d), 'band', [1200, 5200]) * (.4 + .6 * t / d) * .5, .05, .12)
def trumpet(): t = T(.75); f = 380 + 260 * np.sin(np.pi * np.minimum(1, t / .5)) + 18 * np.sin(2 * np.pi * 26 * t); ph = 2 * np.pi * np.cumsum(f) / SR; return fade(np.tanh(2.4 * (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph))) * .3 + filt(noise(.75), 'band', [700, 3000]) * .06, .03, .2)
def pencilw(d=.7): t = T(d); return fade(filt(noise(d), 'band', [1800, 6500]) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 7 * t))) * .4, .02, .08)
def rustle(d=.3): return fade(filt(noise(d), 'band', [1500, 7000]) * (.4 + .6 * np.abs(np.sin(np.linspace(0, 11, len(T(d)))))) * .4, .01, .1)
def steps(n, gap=.185, f=700): return put(*[(i * gap, click(f + 140 * (i % 2), .05, 70) * .7) for i in range(n)])
# effects
s(0, oil(4.9), .55); s(.62, bite(), 1.0); s(.85, bite(), .35); s(1.0, bite(), .3); w = 1.14; s(w + .5, whoosh(.25, 1500), .3); s(w + .42, pop(300), .4); w = p('1', 1) - .06; s(w, rustle(.35), .8); s(w + .55, whoosh(.2, 1700), .35); s(w + .85, scratch(.35, 4), .5); s(4.07, thud(55, .5), .7); s(4.09, stamp(), .35); s(4.07 + .39, clunk(), .6)
w = a('2') - .08; s(w + .1, rustle(.25), .5); s(w + .3, pop(420), .45); s(w + .36, pop(520), .4); s(6.32, whoosh(.18, 1600), .3); w = p('2', 1) - .06; s(w, whoosh(.3, 2000), .35); s(w + .1, sparkle(84), .4); s(8.32, scratch(.2, 3), .35); w = p('2', 2) - .06; s(w, whoosh(.2, 1500), .4); s(w + .2, squelch(), 1.0); s(w + .2, oil(1.0), .35)
w = a('3a') - .08; s(w, sawing(4), .35); s(w + .2, bell(84, .7), .2); w = 12.16; s(w, whoosh(.22, 900), .6); s(w + .22, thud(46, .7), 1.3); s(w + .24, clunk(), .8); s(w + .55, trumpet(), .38); w = a('3b') - .08; s(w, pop(300), .4); [s(14.0 + i * .5, tick(i % 2 == 0), .3) for i in range(3)]; w = p('3b', 1) - .06; s(w + .35, pop(420), .5); s(w + .1, rustle(.25), .4)
w = a('4') - .08; s(w, steps(9), 1.0); [s(w + i * .3, slap(), .4) for i in range(1, 5)]; s(w + 1.2, bell(64, .6), .2); w = p('4', 1) - .06; s(w, creak(.35), .6); s(w + .26, scratch(.4, 8), .5); s(w + .68, clunk(), .35); w = p('4', 2) - .06; s(w + .08, flutter(.5), .5); s(w + .5, stamp(), .6); s(w + .6, whoosh(.35, 800), .35)
w = a('5') - .08; s(w + .08, scratch(.4, 8), .5); s(w + .48, stamp(), .4); s(23.02, charge(), .25); s(23.1, shutter(), .7); s(23.1, flash(), .45); w = p('5', 1) - .06; [(s(w + d, pop(500 + 90 * i), .35), s(w + d + .52, ping(), .22)) for i, d in enumerate((.15, .75, 1.35))]; w = p('5', 2) - .06; s(w, keys(.7, 9), .4); s(w + .25, pop(480), .4)
w = a('6a') - .08; s(w, rustle(.3), .6); s(w + .1, stamp(), .45); s(w + .2, sparkle(86), .25); w = p('6a', 1) - .06; s(w, slap(), .4); s(w + .3, scratch(.3, 3), .45); w = a('6b') - .08; s(w + .12, pop(420), .35); s(w + .62, whoosh(.42, 1900), .4); s(w + 1.05, slap(), .5)
w = a('7') - .08; s(w + .05, stamp(), .4); s(w + .45, sawing(5), .8); s(w + 1.03, clunk(), .6); s(w + 1.13, sawing(3), .8); s(w + 1.5, clunk(), .7); w = p('7', 1) - .06; [(s(w + x, whoosh(.18, 1500), .4), s(w + x + .16, stamp(), .55)) for x in (.02, .72, 1.28)]; s(w + 1.75, bell(88, .8), .3)
w = a('8') - .08; s(w + .1, stamp(), .6); s(w + .1, bell(57, 1.0), .25); s(38.42, slap(), .4); s(38.62, scratch(.35, 3), .45); w = p('8', 1) - .06; s(w + .05, slap(), .5); [(s(w + x, scratch(.12, 5), .5), s(w + x + .06, clunk(), .35)) for x in (.4, .75, 1.1)]
w = a('9') - .08; s(w + .2, pop(380), .4); s(w + .9, pop(320), .3); s(42.7, slap(), .4); s(42.9, scratch(.22, 3), .45); [s(44.2 + i * .4, tick(i % 2 == 0), .5) for i in range(4)]; s(44.5, whoosh(.25, 1500), .3)
w = a('10') - .08; s(w + .35, pencilw(.7), .8); s(w + 1.12, bell(88, .7), .3); w = p('10', 1) - .06; s(w + .03, whoosh(.95, 2600), .7); s(w + .1, sparkle(86), .3); w = p('10', 2) - .06; s(w + .02, whoosh(.33, 2200), .5); s(w + .36, ping(), .6); s(w + .85, pop(520), .4)
w = a('11') - .1; s(w + .4, shave(.85), .9); s(w + 1.26, bell(91, .8), .35); s(w + 1.28, sparkle(), .45); w = p('11', 1) - .06; s(w, slap(), .4); s(w + .2, scratch(.25, 3), .4); [s(w + x, pop(460 + 60 * i), .4) for i, x in enumerate((.15, 1.6, 2.0))]
w = a('12a') - .1; s(w, oil(5.0), .4); [s(w + i * .419 + .2, slap(), .3) for i in range(4)]; w = a('12b') - .08; s(w + .1, pop(340), .3); s(59.3 + .62, fade(filt(noise(.35), 'band', [900, 3200]) * .4, .05, .12), .5); s(59.3 + 1.2, bell(91, .5), .25)
w = a('13') - .1; s(w, sparkle(84), .3); s(w + .05, rustle(.25), .4); s(62.46, whoosh(.45, 1700), .6); s(63.05, squelch(), .5); w = p('13', 1) - .06; s(w + .3, pencilw(.85), .7); s(w + 1.2, bell(84, 1.0), .3); s(65.0, bell(88, 1.2), .3); s(65.05, sparkle(88), .4)
w = a('14') - .1; s(w, rustle(.3), .5); s(w + .15, slap(), .35); s(w + .75, pop(420), .35); w = p('14', 1) - .08; s(w, creak(.5), .35); s(w + .05, oil(1.9), .4); w = p('14', 2) - .06; s(w, whoosh(.9, 2600), .7); s(w + .1, sparkle(88), .3); w = p('14', 3) - .06; [s(w + .26 + i * .524, clunk(), .3) for i in range(4)]; s(w + .5, slap(), .4); s(w + .95, slap(), .4); s(w + .1, trumpet(), .22); w = 72.95; s(w, oil(1.9), .4); s(w + .2, stamp(), .5); [s(w + .5 + i * .35, clunk(), .3) for i in range(3)]
# music: a sad and funny tune for the paper, a wooden beat for the workshop, a warm end
def bed(x, d, root, third, g=.6): m(x, soft(root - 12, d, .3), g); m(x, soft(root + third, d, .5), g * .4); m(x, soft(root + 7, d, .5), g * .35)
bt = 60 / 104
def sneak(t0, t1, root=50, gain=1):                                          # plucked, slow, a little sorry for itself
    tune = (0, 7, 3, 7, 0, 8, 3, 8, -2, 5, 2, 5, -1, 7, 2, 7)
    for i in range(int((t1 - t0) / bt * 2)):
        x = t0 + i * bt / 2; n = tune[i % 16]
        m(x, pluck(root + n, .5, .5), .34 * gain)
        if i % 4 == 0: m(x, pluck(root - 12 + (0, 0, -2, -1)[(i // 4) % 4], .7, .3), .5 * gain)
        if i % 4 == 2: m(x, click(1500, .05, 80), .25 * gain)
        if i % 8 == 6: m(x, bell(root + 24 + n, .6), .08 * gain)
bw = 60 / 112; pr = (48, 53, 45, 55)
def wood(t0, t1, gain=1):                                                    # wooden blocks and a bright string
    for i in range(int((t1 - t0) / bw * 2)):
        x = t0 + i * bw / 2; r = pr[(i // 8) % 4]; th = 3 if r == 45 else 4
        if i % 4 == 0: m(x, kick(), .46 * gain)
        m(x, click((900, 1400, 1100, 1700)[i % 4], .05, 80), .3 * gain)
        if i % 4 == 2: m(x, clap(), .16 * gain)
        m(x, pluck((r + 12, r + 12 + th, r + 19, r + 24)[(i * 3) % 4], .45, .65), .24 * gain)
        if i % 2 == 0: m(x, pluck(r - 12 if r > 47 else r, .5, .3), .42 * gain)
        if i % 8 == 0: m(x, soft(r + 12, bw * 4 + .3, .1), .18 * gain)
wood(.05, 2.2, .8); bed(2.3, 1.9, 50, 15, .7); bed(4.07, 1.0, 44, 15, .7); sneak(a('2') - .05, p('2', 1) - .15, 50); wood(p('2', 1) - .05, p('2', 2) - .1, .8); bed(p('2', 2) + .14, 1.2, 46, 15, .7); wood(a('3a') - .08, 12.3, .9); bed(12.4, 1.1, 41, 16, .8)
sneak(a('3b') - .06, a('4') - .1, 50); sneak(a('4') - .06, p('4', 1) - .1, 52, 1.1); bed(p('4', 1) - .05, 1.0, 45, 15, .7); bed(p('4', 2) - .05, 1.9, 44, 15, .8); wood(a('5') - .08, a('6b') - .1, .8); bed(a('6b') - .05, 1.6, 53, 16, .7); wood(a('7') - .08, a('8') - .1, .95); bed(a('8') - .08, .9, 45, 15, .8); wood(38.42, a('9') - .1, .85)
sneak(a('9') - .06, 42.65, 53, .8); wood(42.7, 44.15, .7); bed(44.2, 1.4, 50, 15, .7); wood(a('10') - .06, a('11') - .15, 1.0); r = a('11') + .3; bed(a('11') - .1, .6, 55, 16, .6)
for x, ch in ((r + .85, (48, 60, 64, 67, 72)),):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 2.4, .5), .32); m(x, soft(k, 1.4, .15), .18)
wood(p('11', 1) - .06, a('12a') - .2, .85); sneak(a('12a') - .1, a('13') - .2, 50, .9); wood(a('13') - .1, p('13', 1) - .1, .9)
for x, ch in ((p('13', 1) - .06, (53, 57, 60, 65)), (64.3, (55, 59, 62, 67)), (65.0, (48, 60, 64, 67, 72))):
    for j, k in enumerate(ch): m(x + j * .05, pluck(k, 1.8, .5), .3); m(x, soft(k, 1.2, .2), .18)
wood(a('14') - .1, p('14', 1) - .1, 1.0); sneak(p('14', 1) - .06, p('14', 2) - .1, 50, .9); wood(p('14', 2) - .06, end - 1.0, 1.05)
for j, k in enumerate((48, 60, 64, 67, 72, 76)): m(end - .95 + j * .04, pluck(k, 1.2, .7), .34)
finish(W, V, F, M, L, end, 'reel-9.mp4', fx=.36, music=.037)
