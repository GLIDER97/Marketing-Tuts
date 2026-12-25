# Collects real YouTube Shorts (India, Hindi, last 180 days) for many search words, so topics can be judged by facts.
#   python3 tools/topics.py collect "<words>" "<words>" ...   saves research/shorts.json (one search each, free limit 100 a day; words already saved are skipped)
#   python3 tools/topics.py list "<regex on title>" [min views]   prints saved Shorts, most viewed first. READ the titles: YouTube mixes in unrelated videos
#   python3 tools/topics.py normal <id> <id> ...               views against the channel's own normal Short (middle value)
import json, os, re, statistics, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt

DAYS, FILE = 180, os.path.join(yt.REFS, 'shorts.json')
api = yt.api()
start = datetime.now(timezone.utc) - timedelta(days=DAYS)

def load(): return json.load(open(FILE)) if os.path.exists(FILE) else {'words': {}, 'videos': {}}
def save(d): os.makedirs(yt.REFS, exist_ok=True); json.dump(d, open(FILE, 'w'), ensure_ascii=False)

def search(q):
    r = api.search().list(part='id', q=q, type='video', order='relevance', publishedAfter=start.strftime('%Y-%m-%dT%H:%M:%SZ'),
                          maxResults=50, regionCode='IN', relevanceLanguage='hi', videoDuration='short').execute()
    return q, [i['id']['videoId'] for i in r.get('items', [])]

def collect(words):
    d = load(); new = [w for w in words if w not in d['words']]
    with ThreadPoolExecutor(6) as ex: d['words'].update(dict(ex.map(search, new)))
    ids = [i for w in new for i in d['words'][w] if i not in d['videos']]
    for v in yt.videos_info(api, list(dict.fromkeys(ids))):
        v['description'] = v['description'][:300]; v['tags'] = v['tags'][:12]
        if v['duration'] <= 180: d['videos'][v['id']] = v
    save(d); print(len(new), 'searches,', len(d['videos']), 'Shorts saved')

def show(rx, least=0):
    d = load(); by = {}
    for w, ids in d['words'].items():
        for i in ids: by.setdefault(i, []).append(w)
    for v in sorted(d['videos'].values(), key=lambda v: -v['views']):
        if v['views'] >= least and re.search(rx, v['title'], re.I):
            print(f"{v['views']:>9,} {v['duration']:>3}s {v['published'][2:10]} {v['id']} {v['channel'][:18]:18} {v['title'][:95]}")

def normal(i):
    v = load()['videos'].get(i) or yt.videos_info(api, [i])[0]
    ch = api.channels().list(part='contentDetails,statistics', id=v['channelId']).execute()['items'][0]
    r = api.playlistItems().list(part='contentDetails', playlistId=ch['contentDetails']['relatedPlaylists']['uploads'], maxResults=50).execute()
    ids = [x['contentDetails']['videoId'] for x in r['items'] if x['contentDetails'].get('videoPublishedAt', '') >= start.strftime('%Y-%m-%d')]
    s = [x['views'] for x in yt.videos_info(api, ids) if x['duration'] <= 180]
    med = statistics.median(s) if s else 0
    return (f"{v['views']:>9,} views | normal {med:>9,.0f} ({len(s)} Shorts) | " + (f"{v['views'] / med:>6.1f}x" if med and len(s) >= 8 else 'too few')
            + f" | {int(ch['statistics'].get('subscriberCount', 0)):>9,} subs | {v['channel'][:20]:20} | {v['title'][:80]} | https://youtube.com/shorts/{i}")

if __name__ == "__main__":
    __import__("signal").signal(__import__("signal").SIGPIPE, __import__("signal").SIG_DFL)
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == 'collect': collect(rest)
    if cmd == 'list': show(rest[0], int(rest[1]) if len(rest) > 1 else 0)
    if cmd == 'normal':
        with ThreadPoolExecutor(6) as ex: print('\n'.join(ex.map(normal, rest)))
