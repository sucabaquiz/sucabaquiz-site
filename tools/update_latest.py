"""Fetch the channel's newest long videos (no Shorts) from the YouTube feed and write tools/latest.json.
Runs daily in GitHub Actions. Keeps the old list if the feed can't be read."""
import json, os, re, sys, html, urllib.request
CHANNEL = "UCBZilysPmWTcQINRmstrWAA"            # SucabaQuiz
FEED = "https://www.youtube.com/feeds/videos.xml?playlist_id=UULF" + CHANNEL[2:]   # UULF = long videos only
N = 6
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "latest.json")

def short_title(t):
    t = html.unescape(t)
    t = t.split(" | ")[0]
    t = re.sub(r"[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]", "", t)
    t = re.sub(r"\s+", " ", t).strip(" -–/")
    return t

try:
    req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (site updater)"})
    xml = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
except Exception as e:
    print("feed not reachable, keeping old list:", e); sys.exit(0)
items = re.findall(r"<yt:videoId>([\w-]{11})</yt:videoId>.*?<title>([^<]+)</title>", xml, re.S)
vids = [{"id": v, "title": short_title(t)} for v, t in items[:N]]
if len(vids) < 3:
    print("too few videos in feed, keeping old list"); sys.exit(0)
old = json.load(open(OUT)) if os.path.exists(OUT) else None
if old == vids:
    print("no change"); sys.exit(0)
json.dump(vids, open(OUT, "w"), ensure_ascii=False, indent=1)
print("updated:", [v["title"] for v in vids])
