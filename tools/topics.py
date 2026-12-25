# Checks the topics in topics.md against real YouTube Shorts: India, Hindi, last 180 days.
# python3 tools/topics.py            -> research/topics.json and a table on screen
# Cost: one search per line below (free limit: 100 searches a day) and about 5 units per channel (10,000 a day).
import json, os, statistics, sys
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt

DAYS, KEEP, MIN_VIEWS = 180, 6, 5000   # window, videos per topic that get the channel check, smallest video worth a look
TOPICS = {
    '1 bad reviews are leads': ['google reviews se client kaise dhunde', 'google maps se client kaise laye'],
    '2 hiring posts are leads': ['freelancing client kaise dhunde linkedin', 'freelancing first client hindi'],
    '3 angry customer practice': ['customer bole mehnga hai kya bole', 'sales objection handling hindi'],
    '4 shops with no website': ['website banane ke client kaise laye', 'local business lead generation hindi'],
    '5 who already pays for ads': ['meta ad library hindi', 'facebook ad library se client'],
    '6 know the client before the call': ['client meeting tips hindi', 'chatgpt sales call hindi'],
    '7 proposal in 10 minutes': ['proposal kaise banaye ai', 'client ko quotation kaise bheje'],
    '8 old chats are leads': ['whatsapp follow up message customer hindi', 'whatsapp business se sale kaise badhaye'],
    '9 sell 50, not 1': ['bulk order kaise milega', 'corporate gifting order kaise le'],
    '10 one free claude skill': ['claude ai hindi business', 'claude skills hindi'],
    'extra: ai for leads': ['ai se lead generation hindi', 'ai tools for sales hindi'],
}

def median_of(api, channel, cache={}):
    """Middle value of the channel's own Shorts in the window, and how many there were."""
    if channel in cache: return cache[channel]
    ch = api.channels().list(part='contentDetails', id=channel).execute().get('items', [])
    if not ch: return cache.setdefault(channel, (0, 0))
    r = api.playlistItems().list(part='contentDetails', playlistId=ch[0]['contentDetails']['relatedPlaylists']['uploads'], maxResults=50).execute()
    since = (datetime.now(timezone.utc) - timedelta(days=DAYS)).strftime('%Y-%m-%d')
    ids = [i['contentDetails']['videoId'] for i in r.get('items', []) if i['contentDetails'].get('videoPublishedAt', '') >= since]
    v = [x['views'] for x in yt.videos_info(api, ids) if x['duration'] <= 180] if ids else []
    return cache.setdefault(channel, (statistics.median(v) if v else 0, len(v)))

def main():
    api, out = yt.api(), {}
    after = (datetime.now(timezone.utc) - timedelta(days=DAYS)).strftime('%Y-%m-%dT%H:%M:%SZ')
    for topic, words in TOPICS.items():
        ids = []
        for q in words:
            r = api.search().list(part='id', q=q, type='video', order='relevance', publishedAfter=after, maxResults=50,
                                  regionCode='IN', relevanceLanguage='hi', videoDuration='short').execute()
            ids += [i['id']['videoId'] for i in r.get('items', [])]
        vs = [v for v in yt.videos_info(api, list(dict.fromkeys(ids))) if v['duration'] <= 180]
        views = sorted(v['views'] for v in vs)
        top = sorted((v for v in vs if v['views'] >= MIN_VIEWS), key=lambda v: -v['views'])[:KEEP]
        for v in top:
            med, n = median_of(api, v['channelId'])
            v['channel_median'], v['channel_shorts'] = med, n
            v['times_normal'] = round(v['views'] / med, 1) if med and n >= 8 else None   # too few Shorts: no score
        out[topic] = {'found': len(vs), 'middle_views': statistics.median(views) if views else 0,
                      'over_100k': sum(x >= 100000 for x in views), 'top': top}
        o = out[topic]
        print(f"\n## {topic}: {o['found']} Shorts, middle {o['middle_views']:,.0f} views, {o['over_100k']} above 100,000")
        for v in top:
            print(f"  {v['views']:>10,}  {str(v['times_normal'] or '?'):>6}x  {v['duration']:>3}s  {v['published'][:10]}  {v['channel'][:22]:22}  {v['title'][:70]}  {v['url']}")
    os.makedirs(yt.REFS, exist_ok=True)
    json.dump(out, open(os.path.join(yt.REFS, 'topics.json'), 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__': main()
