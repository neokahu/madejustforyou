#!/usr/local/bin/python3
"""Run one PlenxAI video job (REST API, not MCP), download it and log it in the media cost ledger.

  /usr/local/bin/python3 scripts/plenx_run.py <job.json> <dest.mp4> [--label NAME] [--notes TEXT] [--resume TASK_ID] [--purpose first-frames|stills|clips]

job.json: {"prompt": ..., "model": "minimax-h3", "server": "enhance", "duration": 5, "resolution": "720p",
           "aspect_ratio": "9:16", "generate_audio": false,
           "input_image": "@file:<repo path>", "reference_images": ["@file:...", ...]}
"@file:" images are uploaded with /media-upload/direct (re-encoded to JPEG q92 to stay small) and replaced by URLs.
Key: PLENXAI_API_KEY in ~/.global-keys.env (header X-API-Key, never printed). Docs: https://plenxai.com/docs.md
Price: credits from the public /models list x 74.5 VND/credit (owner pack 149,000 VND = 2,000 credits), logged in USD
at 26,300 VND/USD.
"""
import base64, io, json, os, ssl, sys, time, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import media_ledger as ml  # noqa: E402

API = "https://api.plenxai.com/api/v1/developer"
VND_PER_CREDIT, VND_PER_USD = 74.5, 26300.0
# python.org builds ship without CA certs; use the macOS system bundle.
CTX = ssl.create_default_context(cafile="/etc/ssl/cert.pem")


def key():
    for line in open(os.path.expanduser("~/.global-keys.env")):
        if line.startswith("PLENXAI_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("PLENXAI_API_KEY missing in ~/.global-keys.env")


def call(method, path, body=None, auth=True, timeout=120):
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None)
    req.add_header("Content-Type", "application/json")
    req.add_header("User-Agent", "mj4u-video-pipeline/1.0")
    if auth:
        req.add_header("X-API-Key", key())
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} on {path}: {e.read()[:400]!r}")


UPCACHE = os.path.join(ROOT, ".cache", "plenx-uploads.json")


def upload(path):
    """Upload once per file version (cache 20 h): the direct upload allows only 10 requests a minute."""
    full = os.path.join(ROOT, path)
    st = os.stat(full)
    k = f"{path}|{int(st.st_mtime)}|{st.st_size}"
    try:
        cache = json.load(open(UPCACHE))
    except Exception:
        cache = {}
    if k in cache and time.time() - cache[k]["t"] < 20 * 3600:
        return cache[k]["url"]
    url = _upload(path)
    cache[k] = {"url": url, "t": time.time()}
    os.makedirs(os.path.dirname(UPCACHE), exist_ok=True)
    json.dump(cache, open(UPCACHE, "w"))
    time.sleep(7)
    return url


def _upload(path):
    """Docs' recommended flow is presign -> PUT to R2 -> confirm; /direct (base64) is for small files and was
    returning 504 on 2026-12-01, so it is only the fallback."""
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=92)
    data = buf.getvalue()
    name = os.path.basename(path).rsplit(".", 1)[0] + ".jpg"
    try:
        p = call("POST", "/media-upload/presign", {"filename": name, "content_type": "image/jpeg",
                                                    "file_size": len(data), "media_type": "image"})
        put = urllib.request.Request(p["upload_url"], data=data, method="PUT",
                                     headers={"Content-Type": "image/jpeg", "User-Agent": "mj4u-video-pipeline/1.0"})
        urllib.request.urlopen(put, timeout=120, context=CTX).read()
        c = call("POST", "/media-upload/confirm", {"upload_key": p["upload_key"], "media_type": "image",
                                                    "push_to_cdn": False})
        if c.get("success") and c.get("url"):
            return c["url"]
        print(f"presign upload not confirmed ({c}), trying direct", flush=True)
    except (SystemExit, OSError, KeyError) as e:
        print(f"presign upload failed ({e}), trying direct", flush=True)
    d = call("POST", "/media-upload/direct", {"image_data": base64.b64encode(data).decode(),
                                               "filename": os.path.basename(path).rsplit(".", 1)[0] + ".jpg",
                                               "media_type": "image"})
    if not d.get("success"):
        sys.exit(f"upload failed: {d}")
    return d["url"]


def credits_for(job):
    models = call("GET", "/models", auth=False)
    group = "image_models" if job.get("kind") == "image" else "video_models"
    for m in models.get(group, []):
        if m["id"] != job["model"]:
            continue
        for s in m.get("servers", []):
            if s.get("slug") == job.get("server") or (not job.get("server") and s.get("is_default")):
                for p in s.get("pricing", []):
                    if p.get("quality") == job.get("resolution", "1k" if job.get("kind") == "image" else "720p"):
                        c = float(p["credit_cost"])
                        return c * job.get("duration", 5) if p.get("cost_type") == "per_second" else c
    return 0.0


def main():
    a = sys.argv[1:]
    jf, dest = a[0], a[1]
    label = a[a.index("--label") + 1] if "--label" in a else os.path.splitext(os.path.basename(dest))[0]
    notes = a[a.index("--notes") + 1] if "--notes" in a else ""
    purpose = a[a.index("--purpose") + 1] if "--purpose" in a else "model-test"
    job = json.load(open(jf))
    kind = job.get("kind", "video")
    endpoint = job.get("endpoint", "/generate/image" if kind == "image" else "/generate/video-omni")
    body = {k: v for k, v in job.items() if k not in ("input_image", "end_image", "reference_images", "endpoint", "kind")}
    if job.get("input_image"):
        # /generate/video (Veo I2V) names the first frame start_image_url; video-omni uses input_image_url
        field = "start_image_url" if endpoint == "/generate/video" else "input_image_url"
        body[field] = upload(job["input_image"].removeprefix("@file:"))
    if job.get("end_image"):
        # first + last frame (seedance-2.5 nova/mango/plenex list end_frame; API field end_image_url, 2026-12-18)
        body["end_image_url"] = upload(job["end_image"].removeprefix("@file:"))
    if job.get("reference_images"):
        urls = [upload(p.removeprefix("@file:")) for p in job["reference_images"]]
        body["references_urls" if kind == "image" else "reference_images"] = urls
    if endpoint == "/generate/video" and "resolution" in body:
        body["quality"] = body.pop("resolution")
    credits = credits_for(job)
    src = "list price"
    if "--resume" in a:
        # pick up a task already submitted (e.g. the poller died): no second charge
        tid = a[a.index("--resume") + 1]
    else:
        try:
            r = call("POST", endpoint, body)
        except SystemExit as e:
            # 2026-12-02: a 504 on submit still ran and charged the job (no task id came back). Never resubmit
            # blindly: check the PlenxAI transactions first, then download it from the web history.
            if " 5" in str(e)[:9]:
                sys.exit(f"{e}\n{label}: the job MAY STILL HAVE RUN AND BEEN CHARGED. Check PlenxAI transactions "
                         "before resubmitting; if it ran, download it from the PlenxAI history.")
            raise
        if not r.get("success"):
            sys.exit(f"rejected: {r}")
        tid = r["task_id"]
        if r.get("credits") not in (None, ""):
            # the charge PlenxAI reports on submit beats our list-price estimate
            credits, src = float(r["credits"]), "api"
    print(f"{label}: queued {tid} (~{credits:g} credits)", flush=True)
    t0 = time.time()
    while True:
        time.sleep(5)
        try:
            s = call("GET", f"/status/{tid}", timeout=60)
        except OSError as e:  # one slow status read must not orphan a paid task
            print(f"{label}: status read failed ({e}), retrying", flush=True)
            continue
        if s.get("status") == "completed":
            break
        if s.get("status") == "error":
            sys.exit(f"{label}: error {s.get('error_message')}")
        if time.time() - t0 > 3600:  # 2026-12-02: queue waits of 25+ min seen
            sys.exit(f"{label}: timeout, task {tid}")
    out = os.path.join(ROOT, dest)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    dl = urllib.request.Request(s["result_url"], headers={"User-Agent": "mj4u-video-pipeline/1.0"})
    with urllib.request.urlopen(dl, timeout=300, context=CTX) as r, open(out, "wb") as f:
        f.write(r.read())
    # parallel jobs: hold an exclusive lock over read-append-write so no row is lost
    import fcntl
    lockf = open(os.path.join(ROOT, ".cache", "ledger.lock"), "w")
    fcntl.flock(lockf, fcntl.LOCK_EX)
    rows = ml.read()
    row = {c: "" for c in ml.COLS}
    row.update(ml.infer(out))
    row.update(ml.probe(out))
    # Known partial refunds (seen in the dashboard 2026-12-01/02), detectable from the delivered file:
    # Omni Flash 1080p that comes back 720p refunds 1/3; NBP 2K that comes back 1K refunds 1 cr.
    w = min(int(row.get("width") or 0), int(row.get("height") or 0)) if row.get("width") else 0
    if src != "api" and w:
        if kind != "image" and job.get("resolution") == "1080p" and w < 1000:
            credits, src = credits * 2 / 3, "list price, 720p fallback refund"
        elif kind == "image" and job.get("model") == "nano-banana-pro" and job.get("resolution") == "2k" and w < 1000:
            credits, src = credits - 1, "list price, 1K fallback refund"
    now = time.strftime("%Y-%m-%dT%H:%M:%S")
    row.update({"logged_at": now, "created_at": now[:10], "asset_name": label, "provider": "plenxai",
                "model": f"{job['model']} ({job.get('server', 'default')})", "prediction_id": tid,
                "charge_status": "charged",
                "price_usd": round(credits * VND_PER_CREDIT / VND_PER_USD, 4), "purpose": purpose,
                "status": "generated", "notes": (notes + f" credits={credits:g} ({src})").strip(),
                "prompt": job.get("prompt", ""), "n_ref_images": len(job.get("reference_images") or []),
                "request_params": json.dumps({k: v for k, v in job.items() if k != "prompt"})})
    rows.append(row)
    ml.write(rows)
    fcntl.flock(lockf, fcntl.LOCK_UN)
    print(f"{label}: saved {dest} in {time.time() - t0:.0f}s, ~{credits:g} credits")


if __name__ == "__main__":
    main()
