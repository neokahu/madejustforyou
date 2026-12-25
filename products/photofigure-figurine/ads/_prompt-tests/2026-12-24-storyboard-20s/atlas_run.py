#!/usr/bin/env python3
"""Owner prompt test on Atlas Cloud: same prompt word for word, storyboard as the reference, 20 s, 16:9.
Runs the models in parallel, saves out-<name>.mp4 here and prints time and charge per model.
Run by the owner with `!` (outside the pipeline, owner 2026-12-24: "run as exactly written. no through any pipelie").
"""
import json, os, threading, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.atlascloud.ai/api/v1"
REF = "https://atlas-img.oss-accelerate-overseas.aliyuncs.com/images/e2812f1b-e764-41d2-8184-90bd5f165431.png"
PROMPT = open(os.path.join(HERE, "prompt.txt")).read().strip()
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

JOBS = {
    "kling40": {"model": "kwaivgi/kling-v4.0/reference-to-video", "reference_images": [REF],
                "duration": 20, "aspect_ratio": "16:9", "resolution": "1080p"},
    "kling40flash": {"model": "kwaivgi/kling-v4.0-flash/reference-to-video", "reference_images": [REF],
                     "duration": 20, "aspect_ratio": "16:9", "resolution": "720p"},
    "wan30prime": {"model": "alibaba/wan-3.0-prime/reference-to-video", "refers": [{"url": REF, "type": "image"}],
                   "duration": 20, "ratio": "16:9", "resolution": "1080p"},
}


def key():
    for ln in open(os.path.expanduser("~/.global-keys.env")):
        if ln.startswith("ATLASCLOUD_API_KEY="):
            return ln.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("ATLASCLOUD_API_KEY missing in ~/.global-keys.env")


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": "Bearer " + KEY, "Content-Type": "application/json",
                                          "User-Agent": UA})  # Cloudflare refuses Python's default agent (error 1010)
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return {"error": "HTTP %d: %s" % (e.code, e.read().decode()[:500])}


def run(name, job, results):
    t0 = time.time()
    r = call("POST", "/model/generateVideo", dict(job, prompt=PROMPT))
    pid = (r.get("data") or {}).get("id")
    if not pid:
        results[name] = {"status": "refused", "detail": r}
        return
    print("[%s] submitted %s" % (name, pid), flush=True)
    while time.time() - t0 < 40 * 60:
        time.sleep(10)
        d = call("GET", "/model/prediction/%s" % pid).get("data") or {}
        st = d.get("status")
        if st in ("completed", "succeeded"):
            out = os.path.join(HERE, "out-%s.mp4" % name)
            dl = urllib.request.Request((d.get("outputs") or [""])[0], headers={"User-Agent": UA})
            with urllib.request.urlopen(dl, timeout=300) as src, open(out, "wb") as f:
                f.write(src.read())
            results[name] = {"status": "completed", "id": pid, "seconds": round(time.time() - t0),
                             "charge": d.get("charged_usd") or d.get("cost") or d.get("price") or d.get("charge_status"),
                             "out": out}
            print("[%s] done in %d s" % (name, time.time() - t0), flush=True)
            return
        if st in ("failed", "cancelled", "canceled"):
            results[name] = {"status": st, "id": pid, "error": d.get("error"), "seconds": round(time.time() - t0)}
            print("[%s] %s: %s" % (name, st, d.get("error")), flush=True)
            return
    results[name] = {"status": "timeout", "id": pid}


KEY = key()
results = {}
threads = [threading.Thread(target=run, args=(n, j, results)) for n, j in JOBS.items()]
for t in threads:
    t.start()
for t in threads:
    t.join()
json.dump(results, open(os.path.join(HERE, "atlas-results.json"), "w"), indent=1)
print(json.dumps(results, indent=1))
