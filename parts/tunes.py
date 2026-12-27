# Music for every reel, made with numbers (free). Band(M, beats per minute) plays on the music track of mix.py. New from reel 11.
from sound import *
def dha(): t = T(.4); f = 78 + 46 * np.exp(-t * 16); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 1.0 + np.pad(click(700, .03, 120) * .4, (0, len(t) - int(.03 * SR)))
def tin(f=420): t = T(.22); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.52 * t)) * np.exp(-t * 26) * .5
def reed(m, d=.5, a=.04): t = T(d); f = hz(m) * (1 + .006 * np.sin(2 * np.pi * 5.5 * t)); ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(ph * h) * g for h, g in ((1, .5), (2, .5), (3, .42), (4, .3), (5, .22), (7, .1))); n = np.minimum(np.minimum(t / a, 1), np.minimum((d - t) / .08, 1)); return np.tanh(x * 1.2) * n * .3
def bass(m, d=.4, w=0): t = T(d); f = hz(m); x = np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) + w * .3 * np.sign(np.sin(2 * np.pi * f * t)); return np.tanh(x * 1.4) * np.minimum(np.minimum(t / .008, 1), np.minimum((d - t) / .05, 1)) * .5
def stab(m, d=.25): t = T(d); return sum(np.sign(np.sin(2 * np.pi * hz(m) * k * t)) for k in (.997, 1.003)) * np.exp(-t * 9) * np.minimum(t / .004, 1) * .22
class Band:
    def __init__(s, M, bpm=108): s.m = M.add; s.bt = 60 / bpm
    def bed(s, x, d, root, third=15, g=.6): s.m(x, soft(root - 12, d, .3), g); s.m(x, soft(root + third, d, .5), g * .4); s.m(x, soft(root + 7, d, .5), g * .35)
    # soft plucked line, for telling, for feeling sorry, for sneaking
    def sneak(s, t0, t1, root=50, g=1, tune=(0, 7, 3, 7, 0, 8, 3, 8, -2, 5, 2, 5, -1, 7, 2, 7), top=1):
        for i in range(int((t1 - t0) / s.bt * 2)):
            x = t0 + i * s.bt / 2; n = tune[i % len(tune)]; s.m(x, pluck(root + n, .5, .5), .34 * g)
            if i % 4 == 0: s.m(x, pluck(root - 12 + (0, 0, -2, -1)[(i // 4) % 4], .7, .3), .5 * g)
            if i % 4 == 2: s.m(x, click(1500, .05, 80), .25 * g)
            if top and i % 8 == 6: s.m(x, bell(root + 24 + n, .6), .08 * g)
    # the beat. kind: 'dhol' (wedding), 'wood', 'club', 'clap'
    def drive(s, t0, t1, roots=(48, 53, 45, 55), g=1, kind='wood', up=12):
        for i in range(int((t1 - t0) / s.bt * 2)):
            x = t0 + i * s.bt / 2; r = roots[(i // 8) % len(roots)]; th = 3 if r in (45, 50, 52, 57) else 4
            if kind == 'dhol':
                if i % 8 in (0, 3, 6): s.m(x, dha(), .6 * g)
                if i % 2 == 1 or i % 8 == 4: s.m(x, tin(420 if i % 4 else 520), .3 * g)
                if i % 8 == 7: s.m(x + s.bt / 4, tin(520), .22 * g)
            elif kind == 'club':
                if i % 2 == 0: s.m(x, kick(), .8 * g)
                else: s.m(x, hat(), .5 * g); s.m(x, bass(r - 12, s.bt * .42, 1), .5 * g)
                if i % 4 == 2: s.m(x, clap(), .3 * g)
            else:
                if i % 4 == 0: s.m(x, kick(), .46 * g)
                s.m(x, click((900, 1400, 1100, 1700)[i % 4], .05, 80) if kind == 'wood' else hat(), .3 * g)
                if i % 4 == 2: s.m(x, clap(), .18 * g)
            n = (r + up, r + up + th, r + up + 7, r + up + 12)[(i * 3) % 4]
            s.m(x, stab(n) if kind == 'club' else pluck(n, .45, .65), (.16 if kind == 'club' else .24) * g)
            if i % 2 == 0: s.m(x, pluck(r - 12 if r > 47 else r, .5, .3), .42 * g)
            if i % 8 == 0: s.m(x, soft(r + 12, s.bt * 4 + .3, .1), .18 * g)
    # a small melody of a reed, (note, length in beats)
    def song(s, t0, notes, g=.12):
        x = t0
        for n, l in notes:
            if n: s.m(x, reed(n, l * s.bt * .95), g)
            x += l * s.bt
    def ring(s, x, ch, d=1.8, g=.3):
        for j, k in enumerate(ch): s.m(x + j * .05, pluck(k, d, .5), g); s.m(x, soft(k, min(1.4, d), .15), g * .6)
    def last(s, end, ch=(48, 60, 64, 67, 72, 76)):
        for j, k in enumerate(ch): s.m(end - .95 + j * .04, pluck(k, 1.2, .7), .34)
