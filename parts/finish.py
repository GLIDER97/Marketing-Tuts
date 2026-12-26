# The last step of every viral/<reel>/mix.py: voice V, effects F, music M (sound.Track) -> loudness -14 LUFS, check of every line, and the finished reel.
from sound import *; import json, os
def finish(W, V, F, M, L, end, name, fx=.48, music=.043):
    N = int(end * SR); v, f, mu = V.x[:N], F.x[:N], M.x[:N]; f = room(f, .7, .14); mu = duck(room(mu, 1.4, .2), v, .82); f = duck(f, v, .62)
    f *= fx / max(.01, np.abs(f).max()); mu *= music / np.sqrt((mu ** 2).mean()); x = v + f + mu; n = int(.25 * SR); x[-n:] *= np.linspace(1, 0, n); peak = max(1, np.abs(x).max() * 1.02); write(W + '/raw.wav', x / peak)
    lim = 'alimiter=limit=0.7:level=false,loudnorm=I=-14:TP=-1.5:LRA=11'; o = subprocess.run(['ffmpeg', '-hide_banner', '-i', W + '/raw.wav', '-af', lim + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; d = json.loads(o[o.rindex('{'):])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', W + '/raw.wav', '-af', f"{lim}:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}", '-ar', '48000', W + '/sound.wav'], check=True); print('sound', d['input_i'], '->', -14, 'LUFS')
    bp = lambda y: filt(y, 'band', [300, 4000]); vb, rb = bp(v), bp(f + mu); low = 0                    # is every line clear, where people hear words
    for k, l in L.items(): i, j = int(l['a'] * SR), int(l['b'] * SR); r = 10 * np.log10((vb[i:j] ** 2).mean() / (rb[i:j] ** 2).mean()); low += r < 11; print(k, f'{r:.0f} dB', '' if r >= 11 else 'TOO LOW', end=' | ')
    print('\nall lines clear' if not low else f'\n{low} LINES TOO LOW')
    if os.path.exists(W + '/picture.mp4'): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', W + '/picture.mp4', '-i', W + '/sound.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(end), '-movflags', '+faststart', f'{W}/{name}'], check=True); print(name)
