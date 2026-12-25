#!/usr/bin/env python3
"""Music bed for the laughing-man PhotoFigure ad on BOTSD Seed Audio 1.5 (Omni mode, 1 P per 15 s), 2 takes.
The seed-audio endpoints need a web session (the account API key gets 401 "Vui long dang nhap"), so this logs in with
BOTSDPRO_USERNAME / BOTSDPRO_PASSWORD (research/reference/botsd-api.md, "old way") and sends clientToken only, no
Bearer header (BOTSD refuses two auth methods). Flow from the web app: quote -> create(expectedCost) -> poll history
-> download file/<id>/0. Run by the owner with `!`. Saves music/seed-<n>.mp3 and music/seed-results.json.
"""
import json, os, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "music")
BASE = "https://botsd.pro"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
TEXT = ("Instrumental music only, no voice, no singing, no speech. A light, playful, feel-good tune for a funny gift "
        "video: bouncy ukulele and pizzicato strings, soft hand claps, a cheerful whistled melody, warm and happy, "
        "about 110 BPM, a 10-second loopable groove that starts and ends on the same beat.")
SECONDS = 10   # Omni output is fixed at 10 s (web app constant omniOutputSeconds = 10); 15 failed + refunded


def env(name):
    for ln in open(os.path.expanduser("~/.global-keys.env")):
        if ln.startswith(name + "="):
            return ln.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit(name + " missing")


def call(method, path, body=None, raw=False):
    req = urllib.request.Request(BASE + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            data = r.read()
    except urllib.error.HTTPError as e:
        return {"error": "HTTP %d: %s" % (e.code, e.read().decode("utf-8", "replace")[:300])}
    return data if raw else json.loads(data)


login = call("POST", "/api/web/account/login", {"username": env("BOTSDPRO_USERNAME"), "password": env("BOTSDPRO_PASSWORD")})
TOKEN = login.get("clientToken") or (login.get("data") or {}).get("clientToken")
if not TOKEN:
    raise SystemExit("login failed: %s" % json.dumps(login)[:300])
q_tok = "?clientToken=" + urllib.parse.quote(TOKEN)


def body(cost):
    return {"clientToken": TOKEN, "mode": "omni", "text": TEXT, "targetLanguage": "en", "expectedCost": cost,
            "voice": "", "omniVoice": "", "outputSeconds": SECONDS}


os.makedirs(OUT, exist_ok=True)
results = []
for n in (1, 2):
    q = call("POST", "/api/web/seed-audio/quote", body(None))
    if "error" in q:
        results.append({"n": n, "status": "refused at quote (no charge)", "detail": q})
        break
    c = call("POST", "/api/web/seed-audio/create", body(q.get("cost")))
    job = c.get("job") or c
    jid = job.get("id")
    print("take", n, "cost", q.get("cost"), "P, job", jid, c.get("error", ""), flush=True)
    if not jid:
        results.append({"n": n, "status": "refused at create", "detail": c})
        continue
    t0, rec = time.time(), {"n": n, "id": jid, "cost_p": q.get("cost"), "status": "timeout"}
    while time.time() - t0 < 600:
        time.sleep(8)
        h = call("GET", "/api/web/seed-audio/history" + q_tok)
        items = h.get("jobs") or h.get("items") or h.get("history") or [] if isinstance(h, dict) else h
        j = next((x for x in items if isinstance(x, dict) and x.get("id") == jid), {})
        if j.get("failed") or j.get("status") in ("failed", "error"):
            rec.update(status="failed", job=j)
            break
        if j.get("completed") or j.get("status") in ("completed", "done", "success"):
            data = call("GET", "/api/web/seed-audio/file/%s/0%s&download=1" % (jid, q_tok), raw=True)
            path = os.path.join(OUT, "seed-%d.mp3" % n)
            if isinstance(data, (bytes, bytearray)):
                open(path, "wb").write(data)
            rec.update(status="completed", out=path, seconds=round(time.time() - t0))
            break
    results.append(rec)
json.dump(results, open(os.path.join(OUT, "seed-results.json"), "w"), indent=1, default=str)
print(json.dumps(results, indent=1, default=str)[:2500])
