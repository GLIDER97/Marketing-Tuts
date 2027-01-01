# python3 parts/voice.py viral/<reel> [id,id]   Records the lines of voice.json with ElevenLabs v4 through OpenRouter (the only paid step).
# No key here on purpose: the cloud environment adds it. Without ids, only lines that are not recorded yet.
# The recordings are kept in viral/<reel>/voice/, so a new container never pays for them again.
import json, sys, os, shutil, subprocess, urllib.request, urllib.error, re
from concurrent.futures import ThreadPoolExecutor
reel = sys.argv[1].rstrip('/'); V = json.load(open(reel + '/voice.json', encoding='utf-8')); out = 'work/' + os.path.basename(reel) + '/voice'; os.makedirs(out, exist_ok=True)
# reels 1 to 13 were cleaned up on 30 December 2026: their recordings are in Git, so never pay for them again
if os.path.exists(reel + '/main.js') and not os.path.isdir(reel + '/voice'):
    sys.exit(f'STOP, nothing is paid. This reel is finished and its voices are in Git. Bring them back for free:\n  git checkout 16fdf7cfc1f619f4f4b11b3036a001b0c08854e4 -- {reel}/voice {reel}/pages\n(in a new container first: git fetch origin 16fdf7cfc1f619f4f4b11b3036a001b0c08854e4)')
want = sys.argv[2].split(',') if len(sys.argv) > 2 else [l['id'] for l in V['lines'] if not os.path.exists(f"{out}/{l['id']}.wav")]
def rec(l):
    kept, raw, wav = f"{reel}/voice/{l['id']}.mp3", f"{out}/{l['id']}.mp3", f"{out}/{l['id']}.wav"
    if len(sys.argv) < 3 and os.path.exists(kept): shutil.copy(kept, raw); return cut(l, raw, wav)
    body = {'model': 'elevenlabs/eleven-v4', 'input': l['say'], 'voice': V['cast'][l['who']], 'response_format': 'mp3'}
    r = urllib.request.Request('https://openrouter.ai/api/v1/audio/speech', json.dumps(body).encode(), {'Content-Type': 'application/json'})
    try: b = urllib.request.urlopen(r, timeout=120).read()
    except urllib.error.HTTPError as e: return l['id'], f'ERROR {e.code} {e.read()[:200]}'
    os.makedirs(reel + '/voice', exist_ok=True); [open(f, 'wb').write(b) for f in (raw, kept)]; return cut(l, raw, wav)
def tight(wav, g):
    # "tight": 0.3 (for the reel or one line) = no pause inside a line is longer than this. Free, saves 1 or 2 seconds in a reel
    import wave, numpy as np
    x = np.frombuffer(wave.open(wav).readframes(10 ** 9), dtype=np.int16).astype(float) / 32768; n = 480; q = [np.sqrt((x[i:i + n] ** 2).mean()) < .0125 for i in range(0, len(x), n)]; o = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        p = x[i * n:j * n]
        if q[i] and 0 < i and j < len(q) and len(p) > g * 48000: h = int(g * 24000); a, b = p[:h].copy(), p[-h:].copy(); f = np.linspace(1, 0, 240); a[-240:] *= f; b[:240] *= f[::-1]; p = np.concatenate([a, b])
        o.append(p); i = j
    w = wave.open(wav, 'wb'); w.setparams((1, 2, 48000, 0, 'NONE', 'NONE')); w.writeframes((np.concatenate(o) * 32767).astype(np.int16).tobytes()); w.close()
def cut(l, raw, wav):
    # cut the silence at both ends, set the speed, same loudness for every line. "pitch" in voice.json (for one speaker or one line) = higher or lower voice, for things that talk
    q = l.get('pitch', V.get('pitch', {}).get(l['who'], 1))
    end = 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', f"aresample=48000,{end},areverse,{end},areverse,asetrate={round(48000 * q)},aresample=48000,atempo={l.get('speed', 1) / q:.4f},highpass=f=80,loudnorm=I=-16:TP=-2:LRA=7", '-ar', '48000', '-ac', '1', wav], check=True)
    if l.get('tight', V.get('tight', 0)): tight(wav, l.get('tight', V.get('tight')))
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout.strip()
    return l['id'], f'{float(d):.2f}s'
L = [l for l in V['lines'] if l['id'] in want]; n = sum(len(l['say']) for l in L if len(sys.argv) > 2 or not os.path.exists(f"{reel}/voice/{l['id']}.mp3")); print(n, 'letters to pay, about $%.3f' % (n * .08 / 1000))
with ThreadPoolExecutor(6) as p:
    for r in p.map(rec, L): print(*r)
