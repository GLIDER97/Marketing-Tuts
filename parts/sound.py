# Sounds and music made here with numbers, free. Used by viral/<reel>/mix.py
import numpy as np, subprocess, wave
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; rng = np.random.default_rng(7)
def T(d): return np.arange(int(d * SR)) / SR
def noise(d): return rng.standard_normal(int(d * SR))
def filt(x, kind, f, o=2): return sosfilt(butter(o, f, kind, fs=SR, output='sos'), x)
def env(d, a=.003, r=8): t = T(d); return np.minimum(t / a, 1) * np.exp(-t * r)
def fade(x, a=.005, b=.02): n, m = int(a * SR), int(b * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, d=1.6, bright=.5):                                   # a string, plucked
    f = hz(m); n = int(SR / f); b = rng.uniform(-1, 1, n); b = np.convolve(b, np.ones(3) / 3, 'same') if bright < .6 else b; N = int(d * SR); y = np.zeros(N + n); y[:n] = b
    k = .5 * (.9965 if bright >= .5 else .992)
    for i in range(n, N + n, n): e = min(n, N + n - i); prev = y[i - n:i]; y[i:i + e] = (k * (prev + np.roll(prev, 1)))[:e]
    return fade(y[:N] * .6, .001, .08)
def soft(m, d=2.5, a=.4):                                         # a warm held note
    t = T(d); f = hz(m); x = sum(np.sin(2 * np.pi * f * h * (1 + e) * t) / h ** 1.7 for h in (1, 2, 3, 4) for e in (-.0015, .0015)); n = np.minimum(np.minimum(t / a, 1), np.minimum((d - t) / .5, 1)); return x * n * .16
def bell(m, d=1.8): t = T(d); f = hz(m); return sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * (2.2 + 2 * i)) / (i + 1.3) for i, r in enumerate((1, 2.76, 5.4, 8.9))) * .4
def kick(): t = T(.28); return np.sin(2 * np.pi * (46 * t + 26 * (1 - np.exp(-t * 32)) / 8)) * np.exp(-t * 13)
def hat(): return filt(noise(.05), 'high', 7500) * env(.05, .001, 70) * .35
def clap(): x = filt(noise(.16), 'band', [900, 4200]) * env(.16, .001, 26); y = np.zeros(int(.19 * SR)); y[:len(x)] += x; y[int(.011 * SR):int(.011 * SR) + len(x)] += x * .7; return y * .5
def whoosh(d=.45, hi=3000):
    x, out, k = noise(d), np.zeros(int(d * SR)), 24; c = np.linspace(0, 1, k); w = np.arange(len(x)) / len(x)
    for i in range(k): g = np.exp(-((w - c[i]) * k / 1.3) ** 2); f = 220 + hi * np.sin(np.pi * c[i]) ** 1.5; out += filt(x, 'band', [f * .6, f * 1.5]) * g
    return fade(out * np.sin(np.pi * w) ** 1.4 * .9, .01, .03)
def click(f=2600, d=.05, r=90): return (filt(noise(d), 'band', [f * .5, f * 1.6]) * env(d, .0005, r)) * 1.6
def put(*xs): d = max(int(a * SR) + len(x) for a, x in xs); y = np.zeros(d); [y.__setitem__(slice(int(a * SR), int(a * SR) + len(x)), y[int(a * SR):int(a * SR) + len(x)] + x) for a, x in xs]; return y
def shutter(): return put((0, click(3200, .04, 110)), (.012, click(900, .07, 60) * .9), (.075, click(2400, .05, 90) * .8), (.09, click(600, .08, 50) * .6))
def flash(): t = T(.7); return put((0, shutter() * 1.1), (.0, filt(noise(.5), 'low', 1800) * env(.5, .001, 14) * .9), (.05, np.sin(2 * np.pi * (5200 * t - 1500 * t * t)) * env(.7, .02, 5) * .05))
def charge(d=.75): t = T(d); return fade(np.sin(2 * np.pi * (1500 * t + 2600 * t * t / d)) * (t / d) ** 2 * .10)
def creak(d=.55): t = T(d); f = 120 + 90 * np.sin(2 * np.pi * 1.3 * t) + 60 * t; ph = np.cumsum(f) / SR; saw = (ph % 1 < .08).astype(float); return fade(filt(saw - saw.mean(), 'band', [500, 2600]) * np.sin(np.pi * t / d) * 1.1)
def shopbell(): return put((0, bell(96, 1.2) * .5), (.13, bell(93, 1.2) * .35), (.27, bell(96, 1.4) * .4), (.42, bell(93, 1.2) * .2))
def scratch(d, rate=9): t = T(d); return fade(filt(noise(d), 'band', [2500, 6500]) * np.abs(np.sin(np.pi * rate * t + np.sin(t * 7))) ** 1.5 * .35)
def keys(d, n): return put(*[(i * d / n + rng.uniform(0, .04), click(rng.uniform(1500, 2600), .05, 85) * rng.uniform(.35, .7)) for i in range(n)])
def clunk(): t = T(.5); return put((0, click(1400, .06, 60)), (.0, np.sin(2 * np.pi * 88 * t) * env(.5, .002, 13) * .9), (.05, filt(noise(.3), 'band', [2500, 6000]) * env(.3, .01, 12) * .12))
def thud(f=55, d=.7): t = T(d); return np.sin(2 * np.pi * (f * t + 6 * (1 - np.exp(-t * 20)) / 8)) * env(d, .004, 6)
def heart(): return put((0, thud(52, .35)), (.2, thud(46, .4) * .7))
def rip(d=.28): t = T(d); return fade(filt(noise(d), 'band', [1200, 7000]) * (.4 + .6 * (rng.random(len(t)) > .6)) * np.linspace(.3, 1, len(t)) * .7)
def pop(f=420): t = T(.13); return np.sin(2 * np.pi * (f * t + 900 * t * t)) * env(.13, .002, 28) * .7
def sparkle(b=84): return put(*[(i * .06, bell(b + n, 1.2) * .3) for i, n in enumerate((0, 4, 7, 12, 16))])
def tick(hi=True): return click(3600 if hi else 2700, .03, 160) * .5
class Track:
    def __init__(s, d): s.x = np.zeros(int(d * SR) + SR)
    def add(s, at, x, g=1): i = max(0, int(at * SR)); e = min(len(s.x), i + len(x)); s.x[i:e] += x[:e - i] * g
def room(x, d=1.1, mix=.22): h = noise(d) * np.exp(-T(d) * 5.5); h = filt(h, 'band', [250, 5200]); h /= np.sqrt((h ** 2).sum()); return x + mix * fftconvolve(x, h)[:len(x)]
def read(f): w = wave.open(f); return np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
def write(f, x): w = wave.open(f, 'w'); w.setnchannels(1 if x.ndim == 1 else 2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def duck(m, v, amount=.62):                                       # music goes down while somebody speaks
    e = np.abs(v); k = int(.02 * SR); e = np.convolve(e, np.ones(k) / k, 'same')[::480]; g = np.zeros(len(e)); y = 0
    for i, a in enumerate(e): a = min(1, a / .035); y += (a - y) * (.35 if a > y else .035); g[i] = y
    return m * (1 - amount * np.interp(np.arange(len(m)), np.arange(len(g)) * 480, g))
def buzz(d=.8): t = T(d); return fade(np.tanh(3 * np.sin(2 * np.pi * 172 * t)) * (np.sin(2 * np.pi * 23 * t) > -.3) * .16 + filt(noise(d), 'band', [300, 1400]) * .05, .02, .05)   # a phone on a table
def ping(): return put((0, bell(88, .7) * .5), (.09, bell(95, .9) * .45))                     # a message
def slap(): return put((0, click(1500, .06, 60) * 1.1), (0, filt(noise(.12), 'low', 900) * env(.12, .001, 30) * .8))        # a photo or a paper lands
def stamp(): return put((0, thud(64, .4) * 1.1), (0, clap() * 1.2), (.0, click(700, .09, 40)))
def flutter(d=.35): t = T(d); return fade(filt(noise(d), 'band', [900, 5200]) * np.abs(np.sin(2 * np.pi * 17 * t)) ** 2 * (1 - t / d) * .35)
# Written for reels 16 to 18, for every new reel: spring, old telephone, paper, up or down, wind, bite, firework, many people, truck, doorbell, door shuts, thunder, door chain, one step
def boing(f=240): t = T(.35); return np.sin(2 * np.pi * np.cumsum(f * (1 + .4 * np.sin(2 * np.pi * 11 * t) * np.exp(-6 * t))) / SR) * np.exp(-9 * t) * .5
def ringg(d=.9): t = T(d); return fade((np.sin(2 * np.pi * 1180 * t) + .7 * np.sin(2 * np.pi * 1480 * t)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 21 * t))) * .16, .01, .08)
def paper_(d=.3): return flutter(d) * .9
def slide(up=1, d=.5): t = T(d); f = 300 + 700 * (t / d if up else 1 - t / d); return fade(np.sin(2 * np.pi * np.cumsum(f) / SR) * .12, .03, .1)
def wind(d): return fade(filt(noise(d), 'low', 420) * .5, .3, .5)
def munch(): return put(*[(i * .13, click(900 - 90 * i, .06, 30)) for i in range(3)])
def boom(): t = T(.9); return fade(np.random.randn(len(t)) * np.exp(-5 * t) * .16, .005, .3)
def crowd_(d): t = T(d); return fade(filt(np.random.randn(len(t)), 'band', [500, 2400]) * .1 * (1 + .4 * np.sin(2 * np.pi * 3.1 * t)), .15, .5)
def engine(d): t = T(d); return fade(filt(np.sign(np.sin(2 * np.pi * (46 + 8 * t / d) * t)) * .12 + np.random.randn(len(t)) * .02, 'low', 380), .2, .6)
def ding(): return put((0, bell(88, 1.0) * .7), (.32, bell(84, 1.3) * .7))
def slam(): return put((0, thud(62, .4) * 1.1), (0, clap() * .9), (.02, clunk() * .4))
def thunder(d=1.3): t = T(d); return fade(filt(np.random.randn(len(t)), 'low', 260) * np.exp(-2.6 * t) * 1.1 + filt(np.random.randn(len(t)), 'band', [900, 5000]) * np.exp(-16 * t) * .4, .003, .3)
def chain(): return put(*[(i * .045, bell(98 + (i * 5) % 7, .25) * .3) for i in range(7)])
def step(): return click(500, .05, 60) * .6
# from reel 19
def bonk(): t = T(.5); return put((0, thud(70, .45) * 1.3), (0, click(950, .08, 45) * 1.1), (0, np.sin(2 * np.pi * 410 * t) * np.exp(-t * 20) * .5), (.004, bell(76, .5) * .22))      # the hammer on the strong helmet
def shatter(): return put((0, thud(58, .8) * 1.3), (0, filt(noise(.5), 'high', 1800) * env(.5, .001, 9) * 1.0), (0, clap() * 1.4), (.02, rip(.3) * .8), *[(.12 + .9 * rng.random() ** 1.4, click(rng.uniform(1800, 5200), .05, 80) * rng.uniform(.25, .8)) for _ in range(34)])  # something hard breaks into pieces
def deep(): t = T(.22); return put((0, np.sin(2 * np.pi * 210 * t) * np.exp(-t * 26) * .9), (0, click(700, .05, 70) * .7))           # knocking on a good helmet
def hollow(): t = T(.16); return put((0, np.sin(2 * np.pi * 560 * t) * np.exp(-t * 34) * .8), (0, click(1700, .04, 90) * .8))       # knocking on a thin one
def rattle(d): t = T(d); return fade(filt(noise(d), 'band', [300, 3200]) * (.35 + .65 * (np.sin(2 * np.pi * 26 * t) > 0)) * .5, .02, .03)  # a shutter that goes up or down
def whistle(): t = T(.5); return fade(np.sin(2 * np.pi * np.cumsum(2350 + 130 * np.sign(np.sin(2 * np.pi * 27 * t))) / SR) * .16 * ((t < .17) | (t > .24)), .01, .05)  # a police whistle
def water(d): return fade(filt(noise(d), 'band', [700, 3600]) * .22, .05, .1)  # a tap that runs
