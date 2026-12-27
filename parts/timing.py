# python3 parts/timing.py viral/<reel>   Puts the voice lines one after the other and gives every caption its time -> work/<reel>/time.json
# In voice.json: "cap" = the words on screen, "/" ends a caption, "|" = a pause in the voice. "gap" = silence before the line.
import json, sys, os, subprocess, re
reel = sys.argv[1].rstrip('/'); W = 'work/' + os.path.basename(reel); V = json.load(open(reel + '/voice.json', encoding='utf-8')); t = 0; L = {}; caps = []; plain = lambda s: re.sub(r'[\s/|.,।?“”…]', '', s)
for l in V['lines']:
    f = f"{W}/voice/{l['id']}.wav"; ph = l['cap'].split('|'); t += l.get('gap', .15)
    if os.path.exists(f):
        o = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'silencedetect=n=-32dB:d=0.1', '-f', 'null', '-'], capture_output=True, text=True).stderr
        h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', o).groups(); d = int(h) * 3600 + int(m) * 60 + float(s)
        si = [(float(a), float(b)) for a, b in zip(re.findall(r'silence_start: ([\d.]+)', o), re.findall(r'silence_end: ([\d.]+)', o)) if float(a) > .15 and float(b) < d - .1]
    else: d = len(plain(l['cap'])) / 12.5 + .25 * (len(ph) - 1); si = []; print(l['id'], 'NOT RECORDED YET, planned length')
    n = [len(plain(p)) for p in ph]; tot = sum(n); cut = [0]
    for k in range(1, len(ph)):                                        # the real pause that is closest to where the pause should be
        want = d * sum(n[:k]) / tot; c = [x for x in si if x[1] > cut[-1] + .2 and abs(x[1] - want) < 1.1]
        cut.append(min(c, key=lambda x: abs(x[1] - want))[1] if c else want)
    if 'at' in l: cut = l['at'][:]                                       # "at" = the phrase times by hand, when the real pause was not found
    cut.append(d); L[l['id']] = {'a': round(t, 3), 'b': round(t + d, 3), 'p': [round(t + x, 3) for x in cut[:-1]], 'rec': os.path.exists(f)}
    for k, p in enumerate(ph):
        cs = [c.strip() for c in p.split('/')]; w = [len(plain(c)) for c in cs]; x = cut[k]
        for c, q in zip(cs, w): y = x + (cut[k + 1] - cut[k]) * q / sum(w); caps.append([round(t + x, 3), round(t + y, 3), c]); x = y
    t += d
for i in range(len(caps) - 1):                                          # no flicker: hold a caption until the next one, up to 0.4 s
    if 0 < caps[i + 1][0] - caps[i][1] < .4: caps[i][1] = caps[i + 1][0]
end = t + V.get('tail', 1); json.dump({'end': round(end, 3), 'lines': L, 'caps': caps}, open(W + '/time.json', 'w'), ensure_ascii=False, indent=0)
print('whole reel', round(end, 2), 's'); [print(k, v['a'], v['b'], v['p']) for k, v in L.items()]
