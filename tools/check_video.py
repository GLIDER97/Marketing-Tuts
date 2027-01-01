#!/usr/bin/env python3
"""python3 tools/check_video.py <reel>     for example: python3 tools/check_video.py ghanti
The last check before a reel is sent, about 15 seconds: size, length, loudness, black or frozen pictures, cover, texts and the rules.
It cannot hear if a word is spoken wrong and cannot see if a picture is good: look at the check sheet and at work/<reel>/all.jpg."""
import glob, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
r = os.path.basename(sys.argv[1].rstrip('/')); W = f'work/{r}'; V = (glob.glob(W + '/reel-*.mp4') or [''])[0]; bad = []
if not V: sys.exit(f'no {W}/reel-*.mp4, run mix.py after the film is drawn')
run = lambda *a: (lambda o: o.stdout + o.stderr)(subprocess.run(a, capture_output=True, text=True)); ff = lambda *a: run('ffmpeg', '-hide_banner', '-nostats', '-i', V, *a)
def say(ok, what): print('ok  ' if ok else 'FIX ', what); ok or bad.append(what)
with ThreadPoolExecutor(4) as p:
    loud = p.submit(ff, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'); pics = p.submit(ff, '-an', '-vf', 'scale=270:-1,blackdetect=d=0.08:pix_th=0.06,freezedetect=n=0.0005:d=1', '-f', 'null', '-')
    p.submit(run, 'ffmpeg', '-y', '-v', 'error', '-i', V, '-vf', 'fps=2,scale=160:-1,tile=16x10', '-frames:v', '1', W + '/all.jpg'); rules = p.submit(run, sys.executable, 'tools/check_rules.py', r)
    d = run('ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,duration', '-of', 'default=nw=1', V); loud, pics, rules = loud.result(), pics.result(), rules.result()
w, h = [int(re.search(k + r'=(\d+)', d).group(1)) for k in ('width', 'height')]; T = [float(x) for x in re.findall(r'duration=([\d.]+)', d)]
say((w, h) == (1080, 1920), f'size {w}x{h}'); say(max(T) <= 120, f'length {max(T):.1f} seconds (120 at most)'); say(len(T) == 2 and abs(T[0] - T[1]) < .2, 'picture and sound have the same length')
i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', loud)[-1]); say(-15.5 < i < -12.5, f'loudness {i} LUFS (about -14)')
g = re.findall(r'black_start:([\d.]+)', pics); say(not g, f'black pictures at {g}' if g else 'no black pictures'); g = re.findall(r'freeze_start: ([\d.]+)', pics); say(not g, f'picture stands still at {g}' if g else 'the picture never stands still')
c = W + '/cover.jpg'
if not os.path.exists(c): say(False, 'the cover is missing: node parts/render.mjs viral/%s cover' % r)
else: z = run('identify', '-format', '%wx%h', c).strip(); say(z == '1080x1920' and os.path.getsize(c) < 2e6, f'cover {z}, {os.path.getsize(c) / 1e6:.1f} MB')
t = f'viral/{r}/caption.md'; say(os.path.exists(t) and not re.search('[<>]', open(t, encoding='utf-8').read()), 'texts are there, without the two signs YouTube refuses')
say('no rule broken' in rules, 'rules (tools/check_rules.py)'); print(rules.strip()); print(f'\n{len(bad)} to fix' if bad else '\nready to send:', '' if bad else V); sys.exit(bool(bad))
