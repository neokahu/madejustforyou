#!/usr/bin/env python3
"""Music bed for the PhotoFigure grandma ad: Google Lyria 3.5 on Atlas Cloud ($0.11 a track), 2 takes (seeds).
Same style the owner picked for MJ4U ads (felt piano + soft cello, no drums or vocals), timed to this cut:
story 0-21.3 s, photo shot 20.7-24.4 s, end card 24.3-27.8 s. Run by the owner with `!` (the guard blocks agents).
Saves music/lyria-<seed>.mp3 and music/lyria-results.json.
"""
import json, os, threading, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "music")
API = "https://api.atlascloud.ai/api/v1"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
PROMPT = ("A 30-second instrumental for an emotional family gift video. No vocals, no drums, no percussion. "
          "Warm felt piano with a soft cello, slow tempo about 68 BPM, tender and slightly bittersweet, intimate, "
          "like a quiet living room at Christmas. "
          "[0:00 - 0:20] very quiet and sparse felt piano, simple melody, lots of space. "
          "[0:20 - 0:24] the soft cello enters, a gentle warm lift, hopeful. "
          "[0:24 - 0:30] warm resolution on a major chord, then a soft natural fade to silence by 0:30.")
SEEDS = [1225, 2512]


def key():
    for ln in open(os.path.expanduser("~/.global-keys.env")):
        if ln.startswith("ATLASCLOUD_API_KEY="):
            return ln.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("ATLASCLOUD_API_KEY missing")


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json",
                                          "User-Agent": UA})
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return {"error": "HTTP %d: %s" % (e.code, e.read().decode()[:400])}


def run(seed, results):
    t0 = time.time()
    r = call("POST", "/model/generateAudio", {"model": "google/lyria-3.5/text-to-music", "prompt": PROMPT,
                                             "output_format": "mp3", "seed": seed})
    pid = (r.get("data") or {}).get("id")
    if not pid:
        results[seed] = {"status": "refused", "detail": r}
        return
    while time.time() - t0 < 15 * 60:
        time.sleep(8)
        d = call("GET", "/model/prediction/%s" % pid).get("data") or {}
        if d.get("status") in ("completed", "succeeded"):
            out = os.path.join(OUT, "lyria-%d.mp3" % seed)
            req = urllib.request.Request((d.get("outputs") or [""])[0], headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as s, open(out, "wb") as f:
                f.write(s.read())
            results[seed] = {"status": "completed", "id": pid, "seconds": round(time.time() - t0), "out": out,
                             "charge": d.get("charged_usd") or d.get("cost") or 0.11}
            return
        if d.get("status") in ("failed", "cancelled", "canceled"):
            results[seed] = {"status": d.get("status"), "id": pid, "error": d.get("error")}
            return
    results[seed] = {"status": "timeout", "id": pid}


KEY = key()
os.makedirs(OUT, exist_ok=True)
results = {}
ts = [threading.Thread(target=run, args=(s, results)) for s in SEEDS]
[t.start() for t in ts]
[t.join() for t in ts]
json.dump(results, open(os.path.join(OUT, "lyria-results.json"), "w"), indent=1)
print(json.dumps(results, indent=1))
