# Learns from our own reels on YouTube. Free: one run costs about 3 of the 10,000 units a day, and no search.
#   python3 tools/mynumbers.py                     public numbers of every posted reel, saved with the date in numbers/youtube.json
#   python3 tools/mynumbers.py --studio <file.csv> also watch time, from the owner's export (YouTube Studio, Analytics, Advanced mode, Export).
#                                                  (.csv or the .zip that YouTube gives). Only videos of this month count, by the column "Video publish time";
#                                                  another month: --month 2026-11. That file is private: it stays in research/ (never in Git)
# The key can only read public numbers (views, likes, comments). Watch time needs the owner's login, so it comes from the export.
import csv, glob, json, os, re, statistics as st, sys, zipfile
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import yt
ROOT = yt.ROOT; CHANNEL = '@circlebunch'; SAVE = f'{ROOT}/numbers/youtube.json'; PRIVATE = f'{ROOT}/research/studio.csv'
ENOUGH = 10     # reels with watch time that we need before anything here may be called a rule
OLD = 48        # hours after which most views of our Shorts have arrived, so younger videos are not judged

def plain(t): return re.sub(r'\s+', ' ', re.sub(r'[^\w\s\u0900-\u097f]', ' ', re.sub(r'#\S+', '', t))).strip().lower()

def reels():
    """title -> folder, first line and length of the script"""
    out = {}
    for f in glob.glob(f'{ROOT}/viral/*/caption.md'):
        d = os.path.dirname(f); t = next((l for l in open(f, encoding='utf-8') if re.search(r'#[A-Za-z]', l) and not l.startswith('#')), '')
        s = json.load(open(d + '/script.json', encoding='utf-8')) if os.path.exists(d + '/script.json') else {}
        out[plain(t)] = {'reel': os.path.basename(d), 'first': re.sub(r'\*', '', (s.get('beats') or [{}])[0].get('say', ''))}
    return out

def day_of(s):
    """the date in "Video publish time", in the ways YouTube writes it"""
    s = re.sub(r'\s+', ' ', (s or '').replace('Sept', 'Sep')).strip()
    for f in ('%b %d, %Y', '%B %d, %Y', '%d %b %Y', '%d %B %Y', '%Y-%m-%d', '%d-%b-%Y', '%b %d %Y'):
        try: return datetime.strptime(s, f)
        except ValueError: pass

def take(src):
    """copies the export to the private place. From a zip it takes the table that has a row for every video"""
    if zipfile.is_zipfile(src):
        z = zipfile.ZipFile(src); data = next((b for n in z.namelist() if n.lower().endswith('.csv') and b'publish' in (b := z.read(n)).split(b'\n')[0].lower()), None)
        if data is None: sys.exit('No table with "Video publish time" in this zip. It holds: ' + ', '.join(z.namelist()))
    else: data = open(src, 'rb').read()
    os.makedirs(os.path.dirname(PRIVATE), exist_ok=True); open(PRIVATE, 'wb').write(data)

def studio():
    """video id -> watch numbers. The names of the columns change, so they are found by their words"""
    if not os.path.exists(PRIVATE): return {}
    rows = list(csv.DictReader(open(PRIVATE, encoding='utf-8-sig'))); out = {}
    if not rows: sys.exit('The export is empty.')
    when = next((c for c in rows[0] if c and 'publish' in c.lower()), None)
    if not when: sys.exit('No column "Video publish time" in this export. Its columns: ' + ', '.join(map(str, rows[0])))
    month = sys.argv[sys.argv.index('--month') + 1] if '--month' in sys.argv else (datetime.now(timezone.utc) + timedelta(hours=5.5)).strftime('%Y-%m')
    dated = [(r, day_of(r[when])) for r in rows]; odd = [r[when] for r, d in dated if (r[when] or '').strip() and not d]
    if odd: sys.exit(f'{len(odd)} dates I cannot read, for example "{odd[0]}". Nothing was left out in silence, please fix day_of().')
    rows = [r for r, d in dated if d and d.strftime('%Y-%m') == month]; print(f'Export: {sum(1 for _, d in dated if d)} videos, {len(rows)} of them published in {month}. Only these are used.\n')
    wait = [r.get(next((c for c in r if c and 'title' in c.lower()), ''), '') for r, d in dated if not d and (r.get(next(iter(r))) or '').strip().lower() != 'total']
    if wait: print('Without a publish time, so probably uploaded but not public yet:', *('  ' + w[:60] for w in wait), '', sep='\n')
    if not rows: sys.exit('No video of this month in the file.')
    find = lambda *w: next((c for c in rows[0] if c and any(x in c.lower() for x in w)), None)
    cols = {'watched': find('percentage viewed'), 'stayed': find('stayed to watch', 'swiped'), 'seconds': find('average view duration')}; idc = find('content', 'video id') or list(rows[0])[0]
    if not cols['watched'] and not cols['stayed']: sys.exit('No watch time in this export. Its columns: ' + ', '.join(map(str, rows[0])))
    num = lambda s: None if not s or not re.search(r'\d', s) else sum(float(x) * 60 ** i for i, x in enumerate(reversed(s.split(':')))) if ':' in s else float(re.sub(r'[^\d.]', '', s))
    for r in rows: out[r[idc]] = {k: num(r.get(c)) if c else None for k, c in cols.items()}
    print('Columns used:', ', '.join(f'{k} = "{c}"' for k, c in cols.items() if c), '\n')
    return out

def main():
    if '--studio' in sys.argv: take(sys.argv[sys.argv.index('--studio') + 1])
    y = yt.api(); ch = yt.resolve_channel(y, CHANNEL); ids, tok = [], None
    while True:
        r = y.playlistItems().list(part='contentDetails', playlistId=ch['contentDetails']['relatedPlaylists']['uploads'], maxResults=50, pageToken=tok).execute(); ids += [i['contentDetails']['videoId'] for i in r['items']]; tok = r.get('nextPageToken')
        if not tok: break
    now, R, W = datetime.now(timezone.utc), reels(), studio(); V = yt.videos_info(y, ids); age = lambda v: (now - datetime.fromisoformat(v['published'].replace('Z', '+00:00'))).total_seconds() / 3600
    ours = sorted((v | R[plain(v['title'])] | {'age': age(v)} for v in V if plain(v['title']) in R), key=lambda v: v['published']); mine = {v['id'] for v in ours}
    others = [v for v in V if v['id'] not in mine and v['duration'] <= 180 and OLD < age(v) < 24 * 30 and v['views'] >= 100]; normal = st.median(v['views'] for v in others) if others else 0
    H = json.load(open(SAVE)) if os.path.exists(SAVE) else {}; day = now.strftime('%Y-%m-%d')
    for v in ours: H.setdefault(v['reel'], {'id': v['id'], 'posted': v['published'], 'seconds': v['duration'], 'days': {}})['days'][day] = [v['views'], v['likes'], v['comments']]
    os.makedirs(os.path.dirname(SAVE), exist_ok=True); json.dump(H, open(SAVE, 'w'), indent=1, ensure_ascii=False)
    print(f"{len(ours)} of our {len(R)} reels are on the channel. A normal other Short there: {normal:,.0f} views\n"); print(f"{'reel':14}{'posted (India)':16}{'age':>5}{'length':>8}{'views':>7}{'normal':>8}{'likes/1000':>12}{'stayed':>8}{'watched':>9}{'seconds':>9}")
    for v in ours:
        w = W.get(v['id'], {}); pc = lambda k: f"{w[k]:.0f}%" if w.get(k) is not None else '-'; young = v['age'] < OLD
        print(f"{v['reel']:14}{(now - timedelta(hours=v['age']) + timedelta(hours=5.5)).strftime('%d %b %H:%M'):16}{v['age']:4.0f}h{v['duration']:7}s{v['views']:7,}{'new' if young else f'{v['views'] / normal:.1f}x' if normal else '-':>8}{1000 * v['likes'] / v['views'] if v['views'] >= 100 else 0:12.0f}{pc('stayed'):>8}{pc('watched'):>9}{w.get('seconds') or 0:8.0f}s   {v['first'][:46]}")
    rest = sorted((v for v in V if v['id'] in W and v['id'] not in mine), key=lambda v: v['published'])
    big = [v for v in rest if v['views'] >= 200 and v['duration'] <= 180]
    for n_, k in (('stayed', 'stayed'), ('watched', 'watched'), ('seconds', 'seconds')):
        a, b = [W[v['id']][k] for v in ours if v['id'] in W and v['views'] >= 200 and W[v['id']][k] is not None], [W[v['id']][k] for v in big if W[v['id']][k] is not None]
        if a and b: print(f'middle value of {n_}: our reels {st.median(a):.0f} ({len(a)}), other Shorts {st.median(b):.0f} ({len(b)}), both with 200 views or more')
    if rest: print('\nOther videos of this month:')
    for v in rest: w = W[v['id']]; print(f"{v['published'][:10]}{v['duration']:6}s{v['views']:7,} views   stayed {w['stayed'] if w['stayed'] is not None else '-'}   watched {w['watched'] if w['watched'] is not None else '-'}   {v['title'][:50]}")
    n = sum(1 for v in ours if W.get(v['id'], {}).get('watched') is not None); missing = sorted(set(r['reel'] for r in R.values()) - {v['reel'] for v in ours}); print('\nNot found on the channel:', ', '.join(missing))
    print(f'\nReels with watch time: {n} of {ENOUGH}. ' + ('Enough to compare openings and lengths.' if n >= ENOUGH else 'Too few for a rule. Only look, do not conclude.'))

if __name__ == '__main__': main()
