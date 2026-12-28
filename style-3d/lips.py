# the mouth follows the real voice: loudness = how far it opens, dark sound = round lips. 60 values a second -> work/style-3d/lips.json
import json, numpy as np, wave, os
W = 'work/sheesha/'; T = json.load(open(W + 'time.json'))['lines']; out = {}
for k in ('1a', '1b', '1c'):
    w = wave.open(f'{W}voice/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; sr = w.getframerate(); n = sr // 60; N = len(x) // n; e, r = [], []
    for i in range(N): s = x[max(0, i * n - n):i * n + 2 * n] * 1; f = np.abs(np.fft.rfft(s * np.hanning(len(s)))); q = np.fft.rfftfreq(len(s), 1 / sr); m = (q > 250) & (q < 3500); e.append(np.sqrt((s * s).mean())); r.append((f[m] * q[m]).sum() / (f[m].sum() + 1e-6))
    e = np.array(e) / np.percentile(e, 95); e = np.convolve(np.clip(e, 0, 1.1), [.25, .5, .25], 'same'); r = np.convolve(r, np.ones(5) / 5, 'same'); out[k] = {'a': T[k]['a'], 'b': T[k]['b'], 'open': np.round(np.clip(e - .08, 0, 1), 3).tolist(), 'round': np.round(np.clip((950 - r) / 450, 0, 1), 3).tolist()}
os.makedirs('work/style-3d', exist_ok=True); json.dump(out, open('work/style-3d/lips.json', 'w'))
