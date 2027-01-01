# Finds YouTube channels that grew fast with few videos, so we can study them. Same free limit as yt.py (80 searches a day).
#   python3 tools/rise.py collect <region> <lang> <days> "<words>" ...   one search each, saves channels in research/rise.json
#   python3 tools/rise.py list [max videos] [min subscribers]             few videos, many subscribers
#   python3 tools/rise.py study <channel id or @name> ...                  every upload in order: date, length, views, share of all views
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt

FILE = os.path.join(yt.REFS, 'rise.json')
api = yt.api()
def load(): return json.load(open(FILE)) if os.path.exists(FILE) else {'words': {}, 'channels': {}, 'hits': {}}
def save(d): os.makedirs(yt.REFS, exist_ok=True); json.dump(d, open(FILE, 'w'), ensure_ascii=False)

def channels(ids):
    out = []
    for i in range(0, len(ids), 50):
        r = api.channels().list(part='snippet,statistics,contentDetails', id=','.join(ids[i:i + 50]), maxResults=50).execute()
        for c in r.get('items', []):
            s, n = c['statistics'], c['snippet']
            out.append({'id': c['id'], 'name': n['title'], 'handle': n.get('customUrl', ''), 'born': n['publishedAt'][:10], 'country': n.get('country', ''),
                        'about': n.get('description', '')[:400], 'subs': int(s.get('subscriberCount', 0) or 0), 'views': int(s.get('viewCount', 0)),
                        'videos': int(s.get('videoCount', 0)), 'uploads': c['contentDetails']['relatedPlaylists']['uploads']})
    return out

def collect(region, lang, days, words):
    d = load(); after = (datetime.now(timezone.utc) - timedelta(days=int(days))).strftime('%Y-%m-%dT%H:%M:%SZ')
    def one(w):
        r = api.search().list(part='snippet', q=w, type='video', order='viewCount', publishedAfter=after, maxResults=50,
                              regionCode=region, relevanceLanguage=lang, videoDuration='short').execute()
        return w, [(i['snippet']['channelId'], i['id']['videoId'], i['snippet']['title']) for i in r.get('items', [])]
    new = [w for w in words if f'{region}|{days}|{w}' not in d['words']]
    with ThreadPoolExecutor(6) as ex: res = list(ex.map(one, new))
    ids = []
    for w, hits in res:
        d['words'][f'{region}|{days}|{w}'] = len(hits)
        for c, v, t in hits: d['hits'].setdefault(c, {})[v] = t; ids.append(c)
    for c in channels([i for i in dict.fromkeys(ids) if i not in d['channels']]): d['channels'][c['id']] = c
    save(d); print(len(new), 'searches,', len(d['channels']), 'channels saved')

def show(maxv=40, mins=10000):
    d = load()
    for c in sorted(d['channels'].values(), key=lambda c: -c['subs'] / max(c['videos'], 1)):
        if 0 < c['videos'] <= maxv and c['subs'] >= mins:
            t = ' | '.join(list(d['hits'].get(c['id'], {}).values())[:2])
            print(f"{c['subs']:>9,} subs {c['videos']:>3} videos {c['views']:>12,} views born {c['born']} {c['country']:2} {c['id']} {c['name'][:22]:22} {t[:110]}")

def uploads(c, most=200):
    ids, tok = [], None
    while len(ids) < most:
        r = api.playlistItems().list(part='contentDetails', playlistId=c['uploads'], maxResults=50, pageToken=tok).execute()
        ids += [x['contentDetails']['videoId'] for x in r['items']]; tok = r.get('nextPageToken')
        if not tok: break
    return sorted(yt.videos_info(api, ids), key=lambda v: v['published'])

def study(a):
    c = channels([a])[0] if a.startswith('UC') else channels([yt.resolve_channel(api, a)['id']])[0]
    vs = uploads(c); tot = sum(v['views'] for v in vs) or 1
    json.dump({'channel': c, 'videos': vs}, open(os.path.join(yt.REFS, 'rise-' + c['id'] + '.json'), 'w'), ensure_ascii=False, indent=1)
    print(f"\n## {c['name']} {c['handle']} {c['id']} | {c['subs']:,} subs | {c['videos']} videos (found {len(vs)}) | channel views {c['views']:,} | born {c['born']} | {c['country']}\n{c['about'][:200]!r}")
    for v in vs: print(f"  {v['published'][:16]} {v['duration']:>4}s {v['views']:>12,} {100 * v['views'] / tot:>3.0f}% likes {100 * v['likes'] / max(v['views'], 1):.1f}% com {v['comments']:>6,} {v['id']} {v['title'][:90]}")

if __name__ == '__main__':
    cmd, a = sys.argv[1], sys.argv[2:]
    if cmd == 'collect': collect(a[0], a[1], a[2], a[3:])
    if cmd == 'list': show(*(int(x) for x in a))
    if cmd == 'study': [study(x) for x in a]
