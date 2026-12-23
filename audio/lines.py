# Records a reel's spoken lines. Reads reels/<reel>/lines.json:
#   {"a1": {"who": "chintu", "say": "[over-excited] सबके लिए है!"}}
#   optional per line: "speed" 1.05, "pause" .3 (longest pause kept, seconds), "cut" .5 (skip the start, seconds),
#   "skip" [[3.4,4.0]] (a laugh or breath at these seconds of the trimmed line: captions ignore it),
#   "pitch" 1.1, "fx" "phone|trailer|stadium|big", "voice" (instead of the character's usual voice)
# Recording costs money, so only lines without a file are recorded:
#   python audio/lines.py 01-name --cost   what the missing lines will cost, records nothing
#   python audio/lines.py 01-name          records the missing lines
#   python audio/lines.py 01-name a3 a4    records those lines again
import sys,os,json
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
PRICE=.08/1000  # dollars per character, ElevenLabs v4 on OpenRouter (checked December 2026)
reel,*ids=sys.argv[1:]; dry='--cost' in ids; ids=[i for i in ids if i!='--cost']
L=json.load(open(f'reels/{reel}/lines.json')); VO=json.load(open('shared/voices.json')); V=f'reels/{reel}/voices'; os.makedirs(V,exist_ok=True)
todo=ids or [k for k in L if not os.path.exists(f'{V}/{k}.flac')]
words=sum(len([w for w in __import__('re').sub(r'\[[^]]*\]','',x['say']).split() if any(c.isalnum() for c in w)]) for x in L.values())
print(f'{len(L)} lines, {words} spoken words. To record: {len(todo)} lines, {sum(len(L[k]["say"]) for k in todo)} characters, about ${sum(len(L[k]["say"]) for k in todo)*PRICE:.3f}')
if dry: raise SystemExit
from voice import tts
def rec(k):
    v=L[k].get('voice') or VO.get(L[k]['who'])
    if not v: return k,'no voice chosen for '+L[k]['who']
    for _ in range(3):
        if tts('elevenlabs/eleven-v4',v,L[k]['say'],f'{V}/{k}.flac'): return k,None
    return k,'failed'
with ThreadPoolExecutor(3) as p: bad=[(k,e) for k,e in p.map(rec,todo) if e]
if bad: print('NOT RECORDED',bad); raise SystemExit(1)
