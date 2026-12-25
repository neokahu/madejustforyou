#!/usr/bin/env python3
"""Music bed for the laughing-man PhotoFigure ad on BOTSD Seed Audio 1.5 (Omni mode, 1 P per 15 s), 2 takes.
Flow from the BOTSD web app: POST /api/web/seed-audio/quote -> /create (with expectedCost), poll
/api/web/seed-audio/history, download /api/web/seed-audio/file/<id>/0. Run by the owner with `!`.
Saves music/seed-<n>.<ext> and music/seed-results.json.
"""
import json, os, sys, time, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/.claude/skills/botsd/scripts"))
sys.argv = [sys.argv[0]]
B = importlib.import_module("botsd")
OUT = os.path.join(HERE, "music")
TEXT = ("Instrumental music only, no voice, no singing, no speech. A light, playful, feel-good tune for a funny gift "
        "video: bouncy ukulele and pizzicato strings, soft hand claps, a cheerful whistled melody, warm and happy, "
        "about 110 BPM. Starts light, builds a little joy in the middle, and ends on a bright, clean final chord.")
SECONDS = 15


def body(cost=None):
    b = {"mode": "omni", "text": TEXT,
         "targetLanguage": "en", "expectedCost": cost, "voice": "", "omniVoice": "", "outputSeconds": SECONDS}
    return {k: v for k, v in b.items() if v is not None or k == "expectedCost"}


os.makedirs(OUT, exist_ok=True)
results = []
for n in (1, 2):
    q = B.req("POST", "/api/web/seed-audio/quote", body(None))
    cost = q.get("cost")
    print("quote", n, json.dumps(q)[:200], flush=True)
    c = B.req("POST", "/api/web/seed-audio/create", body(cost))
    job = c.get("job") or c
    jid = job.get("id")
    print("created", n, jid, "cost", cost, flush=True)
    t0 = time.time()
    while jid and time.time() - t0 < 600:
        time.sleep(8)
        h = B.req("GET", "/api/web/seed-audio/history")
        items = h.get("jobs") or h.get("items") or h.get("history") or (h if isinstance(h, list) else [])
        j = next((x for x in items if x.get("id") == jid), {})
        if j.get("completed") or j.get("status") in ("completed", "done", "success"):
            data = B.req("GET", "/api/web/seed-audio/file/%s/0?download=1" % jid, timeout=600, raw=True)
            path = os.path.join(OUT, "seed-%d.mp3" % n)
            if isinstance(data, (bytes, bytearray)):
                open(path, "wb").write(data)
            results.append({"n": n, "id": jid, "cost": cost, "status": "completed", "out": path, "job": j})
            break
        if j.get("failed") or j.get("status") in ("failed", "error"):
            results.append({"n": n, "id": jid, "status": "failed", "job": j})
            break
    else:
        results.append({"n": n, "id": jid, "status": "timeout or refused", "create": c})
json.dump(results, open(os.path.join(OUT, "seed-results.json"), "w"), indent=1, default=str)
print(json.dumps(results, indent=1, default=str)[:3000])
