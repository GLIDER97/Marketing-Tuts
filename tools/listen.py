#!/usr/bin/env python3
"""python3 tools/listen.py <file.mp4> [<file.mp4> ...]     Reads the words of a video and measures its telling. About $0.07 for each video (OpenRouter, tell the owner first).
Saves research/listen/<name>.json and asks only once for the same file, so a second run is free. Only for learning, never for using their words or sound.
What the listening model can and cannot do was tested on our own reel 17 on 1 January 2027, where every sound is known:
  GOOD  the exact words, their times, whisper, anger, sadness, and the effects it names in the full sound (all 4 were real).
  BAD   it heard 1 human in 3 AI voices, and 4 effects of more than 90. In a file without any sound in the sides it invented 36 effects and 7 pieces of music.
So never ask it for a number of voices or effects, or if a voice is AI. Speed, pauses, shots and light are measured here, not asked."""
import base64, json, os, re, subprocess, sys, urllib.request
import numpy as np
MODEL = 'google/gemini-4-argon'
ASK = '''You are a voice director. Listen to this Hindi short video. Write only what you really hear, no praise, no guess about the pictures. One JSON object:
{"transcript":[{"s":start_second,"e":end_second,"who":"narrator, or the person who is quoted","text":"exact words in Devanagari, numbers as words","delivery":"speed, volume, feeling, stressed word, at most 10 words"}],
"effects":[{"s":second,"what":"effect you are sure about","on_word":"word it falls on"}],"music":"where the feeling of the music changes, with seconds","end":"what is heard in the last 5 seconds"}'''
run = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', *a], capture_output=True, check=True).stdout
def ask(f):
    mp3 = base64.b64encode(run('-i', f, '-vn', '-ac', '2', '-b:a', '128k', '-f', 'mp3', '-')).decode()
    body = {'model': MODEL, 'max_tokens': 30000, 'usage': {'include': True}, 'reasoning': {'effort': 'low'}, 'response_format': {'type': 'json_object'},
            'messages': [{'role': 'user', 'content': [{'type': 'text', 'text': ASK}, {'type': 'input_audio', 'input_audio': {'data': mp3, 'format': 'mp3'}}]}]}
    r = json.load(urllib.request.urlopen(urllib.request.Request('https://openrouter.ai/api/v1/chat/completions', json.dumps(body).encode(), {'Content-Type': 'application/json'}), timeout=280))
    print('paid $%.3f' % r['usage'].get('cost', 0)); return json.loads(r['choices'][0]['message']['content'])
def shots(f):   # a new picture = the frames 0.6 s before and after do not look alike. Also finds soft changes, where ffmpeg's scene test finds nothing
    w, h = 36, 64; a = np.frombuffer(run('-i', f, '-vf', f'fps=5,scale={w}:{h}', '-pix_fmt', 'gray', '-f', 'rawvideo', '-'), np.uint8).reshape(-1, h * w) / 255.
    z = (a - a.mean(1, keepdims=True)) / (a.std(1, keepdims=True) + 1e-6); d = np.array([1 - (z[i - 3] * z[i + 3]).mean() if 3 <= i < len(z) - 3 else 0 for i in range(len(z))]); cut = []
    for i in np.argsort(-d):
        if d[i] < .3: break
        if all(abs(i - c) > 6 for c in cut): cut.append(i)
    return sorted(c / 5 for c in cut), a.mean()
def pauses(f):  # silence of 0.2 s or more where a voice would be
    from scipy.signal import butter, sosfilt
    x = np.frombuffer(run('-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'), np.float32); y = sosfilt(butter(4, [250, 3500], 'band', fs=16000, output='sos'), x)
    v = 20 * np.log10(np.sqrt((y[:len(y) // 320 * 320].reshape(-1, 320) ** 2).mean(1)) + 1e-6); q = v < np.percentile(v, 80) - 14; o = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        if q[i] and j - i >= 10: o.append((round(i * .02, 1), round((j - i) * .02, 2)))
        i = j
    return o, len(x) / 16000
for f in sys.argv[1:]:
    n = re.sub(r'\.\w+$', '', os.path.basename(f)); p = f'research/listen/{n}.json'; os.makedirs('research/listen', exist_ok=True); print('\n#', n)
    if not os.path.exists(p): json.dump(ask(f), open(p, 'w'), ensure_ascii=False, indent=1)
    J = json.load(open(p)); T = J['transcript']; c, light = shots(f); P, d = pauses(f)
    for t in T: print(f"{t['s']:6.1f}  {t['who'][:12]:12}  {t['text']}   [{t['delivery']}]")
    S = [len(s.split()) for t in T for s in re.split('[।?!]', t['text']) if s.strip()]; W = sum(S)
    print('effects:', ' ; '.join(f"{e['s']} {e['what']} on {e.get('on_word', '')}" for e in J.get('effects', []))); print('music:', J.get('music')); print('end:', J.get('end'))
    print(f"{d:.0f} s, {W} words = {W / d * 60:.0f} a minute | sentence: middle {np.median(S):.0f} words, longest {max(S)} | first sentence {S[0]} words | people speak in {sum(t['who'] != 'narrator' for t in T)} of {len(T)} lines")
    print(f"pauses of 0.2 s and more: {len(P)}, the longest {sorted(P, key=lambda r: -r[1])[:4]} | pictures {len(c) + 1}, a new one every {d / (len(c) + 1):.1f} s, first at {[float(x) for x in c[:3]]} | light {light:.2f}")
