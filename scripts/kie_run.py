#!/usr/bin/env python3
"""Run one kie.ai generation job from a job file, the same way plenx_run.py and botsd.py run do.

    python3 scripts/kie_run.py run <job.json> <out-file> [--cwd DIR] [--max-wait S]
    python3 scripts/kie_run.py status <task_id>      # read-only
    python3 scripts/kie_run.py balance               # read-only

The key (KIE_AI_API_KEY) is read from ~/.global-keys.env by this script and never printed.
The generation guard (research/scripts/generation-prompt-guard.py) checks every `kie_run.py run <job.json>`
against the prompt method and the pipeline gate (stage, refs, locked lines) before it runs.

Job file:
    {"kind": "image" | "video", "model": "<kie model id>", "shot": "<shotlist id>", "input": {...model input...}}
Any string in "input" (also inside lists) that starts with "@file:" is uploaded to kie's file store first
(same endpoint as scripts/kie_upload.sh, original file name kept, so the pipeline ref check matches) and
replaced by its public URL. Relative @file: paths resolve against --cwd (default: the job file's folder).

Working example for Nano Banana Pro (schema pulled 2026-12-22 with `kie-cli.mjs doc nano-banana-pro`:
input.prompt, input.image_input = up to 8 reference URLs, input.aspect_ratio 1:1|2:3|3:2|3:4|4:3|4:5|5:4|
9:16|16:9|21:9|auto, input.resolution 1K|2K|4K, input.output_format png|jpg):
    {
      "kind": "image",
      "model": "nano-banana-pro",
      "shot": "S1",
      "input": {
        "prompt": "Using Image 1 as the product reference, ... <the shot's locked size, staging and light lines>",
        "image_input": ["@file:refs/product-plate.jpg", "@file:refs/cast-sheet.jpg"],
        "aspect_ratio": "9:16",
        "resolution": "2K",
        "output_format": "png"
      }
    }

Flow: upload @file refs, POST /api/v1/jobs/createTask {model, input} (120 s timeout), poll
GET /api/v1/jobs/recordInfo?taskId=... until success or fail, download the first result URL to <out-file>.
A create that hits a network error is never resent: the task may exist and be charging. Check it on
kie.ai (Logs) or with `status <task_id>` if an id was printed.

Last stdout line is JSON: {task_id, out, credits, usd, model, status, elapsed_s}. 1 credit = $0.005.
Exit codes: 0 done, 1 usage error, 2 refused before any charge, 3 failed, 4 still running at --max-wait.
"""
import json, mimetypes, os, sys, time, urllib.error, urllib.request, uuid

API = "https://api.kie.ai"
UPLOAD = "https://kieai.redpandaai.co/api/file-stream-upload"
USD_PER_CREDIT = 0.005


def key():
    """KIE_AI_API_KEY from ~/.global-keys.env (never printed)."""
    try:
        for line in open(os.path.expanduser("~/.global-keys.env")):
            if line.startswith("KIE_AI_API_KEY="):
                v = line.split("=", 1)[1].strip().strip("'\"")
                if v:
                    return v
    except OSError:
        pass
    sys.stderr.write("KIE_AI_API_KEY not found in ~/.global-keys.env\n")
    sys.exit(2)


def http(method, url, body=None, headers=None, timeout=60):
    """JSON request. Returns the parsed body; raises urllib errors on network failure."""
    h = {"Authorization": "Bearer " + key()}
    h.update(headers or {})
    data = body
    if isinstance(body, dict):
        data = json.dumps(body).encode()
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode() or "{}") | {"_http": e.code}
        except Exception:
            return {"code": e.code, "msg": f"HTTP {e.code}"}


def upload(path):
    """Upload one local file to kie's file store, keep its name, return the public URL."""
    name = os.path.basename(path)
    boundary = uuid.uuid4().hex
    ctype = mimetypes.guess_type(name)[0] or "application/octet-stream"
    parts = []
    for k, v in (("uploadPath", "images/mj4u-refs"), ("fileName", name)):
        parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode())
    parts.append(f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\n"
                 f"Content-Type: {ctype}\r\n\r\n".encode() + open(path, "rb").read() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    d = http("POST", UPLOAD, b"".join(parts), {"Content-Type": f"multipart/form-data; boundary={boundary}"}, timeout=120)
    url = (d.get("data") or {}).get("downloadUrl") if d.get("success") else None
    if not url:
        raise RuntimeError(f"upload failed for {name}: {str(d.get('msg') or d)[:200]}")
    return url


def resolve_files(v, base):
    """Replace every "@file:<path>" string (also inside lists and dicts) by its uploaded URL."""
    if isinstance(v, str) and v.startswith("@file:"):
        p = os.path.expanduser(v[len("@file:"):])
        p = p if os.path.isabs(p) else os.path.join(base, p)
        if not os.path.isfile(p):
            raise FileNotFoundError(f"reference not found: {p}")
        return upload(p)
    if isinstance(v, list):
        return [resolve_files(x, base) for x in v]
    if isinstance(v, dict):
        return {k: resolve_files(x, base) for k, x in v.items()}
    return v


def record(task_id):
    return http("GET", f"{API}/api/v1/jobs/recordInfo?taskId={task_id}", timeout=60)


def result(task_id, d, model, out, t0):
    data = d.get("data") or {}
    credits = data.get("creditsConsumed")
    return {"task_id": task_id, "out": out, "credits": credits,
            "usd": round(credits * USD_PER_CREDIT, 4) if isinstance(credits, (int, float)) else None,
            "model": model or data.get("model"), "status": data.get("state"),
            "elapsed_s": round(time.time() - t0, 1)}


def done(obj, code):
    print(json.dumps(obj))
    sys.exit(code)


def cmd_run(job_path, out, cwd=None, max_wait=900):
    t0 = time.time()
    try:
        job = json.load(open(job_path))
    except Exception as e:
        done({"error": f"cannot read job file: {e}", "status": "refused"}, 2)
    model, inp = job.get("model"), job.get("input")
    if not model or not isinstance(inp, dict) or not inp.get("prompt"):
        done({"error": "job needs \"model\" and \"input\" with a \"prompt\"", "status": "refused"}, 2)
    base = cwd or os.path.dirname(os.path.abspath(job_path))
    try:
        inp = resolve_files(inp, base)
    except Exception as e:  # uploads are free: nothing charged yet
        done({"error": str(e), "status": "refused"}, 2)
    try:
        d = http("POST", f"{API}/api/v1/jobs/createTask", {"model": model, "input": inp}, timeout=120)
    except Exception as e:
        done({"error": f"network error on create ({e}). NOT resent: the task may exist. Check kie.ai Logs "
                       "before running this job again.", "status": "unknown", "model": model}, 3)
    if d.get("code") != 200:
        code = 2 if d.get("code") in (400, 401, 402, 422) else 3
        done({"error": f"create refused: code {d.get('code')} {str(d.get('msg'))[:200]}", "status": "refused",
              "model": model}, code)
    task_id = (d.get("data") or {}).get("taskId")
    sys.stderr.write(f"task {task_id} created\n")
    delay = 5
    while True:
        try:
            r = record(task_id)
        except Exception as e:
            sys.stderr.write(f"poll error ({e}), retrying\n")
            r = {}
        if r.get("code") == 200:
            state = (r.get("data") or {}).get("state")
            if state == "success":
                urls = json.loads((r["data"].get("resultJson") or "{}")).get("resultUrls") or []
                if not urls:
                    done(result(task_id, r, model, None, t0) | {"status": "fail", "error": "no result URL"}, 3)
                os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
                with urllib.request.urlopen(urls[0], timeout=180) as f, open(out, "wb") as w:
                    w.write(f.read())
                done(result(task_id, r, model, out, t0), 0)
            if state == "fail":
                data = r.get("data") or {}
                done(result(task_id, r, model, None, t0) | {"error": f"{data.get('failCode')} {data.get('failMsg')}"}, 3)
        elif r:
            sys.stderr.write(f"poll: code {r.get('code')} {str(r.get('msg'))[:120]}\n")
        if time.time() - t0 > max_wait:
            done({"task_id": task_id, "out": None, "model": model, "status": "running",
                  "elapsed_s": round(time.time() - t0, 1),
                  "note": f"still running; check with: python3 scripts/kie_run.py status {task_id}"}, 4)
        time.sleep(delay)
        delay = min(delay + 5, 20)


def cmd_status(task_id):
    r = record(task_id)
    if r.get("code") != 200:
        done({"task_id": task_id, "error": f"code {r.get('code')} {r.get('msg')}"}, 3)
    data = r.get("data") or {}
    urls = json.loads(data.get("resultJson") or "{}").get("resultUrls") if data.get("resultJson") else None
    done(result(task_id, r, None, None, time.time()) | {"elapsed_s": None, "result_urls": urls,
                                                       "fail": data.get("failMsg")}, 0)


def cmd_balance():
    r = http("GET", f"{API}/api/v1/chat/credit", timeout=30)
    if r.get("code") != 200:
        done({"error": f"code {r.get('code')} {r.get('msg')}"}, 3)
    c = r.get("data")
    done({"credits": c, "usd": round(c * USD_PER_CREDIT, 2) if isinstance(c, (int, float)) else None}, 0)


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    if a[0] == "balance":
        return cmd_balance()
    if a[0] == "status" and len(a) == 2:
        return cmd_status(a[1])
    if a[0] == "run" and len(a) >= 3:
        cwd, max_wait, rest = None, 900, a[3:]
        while rest:
            flag = rest.pop(0)
            if flag == "--cwd" and rest:
                cwd = rest.pop(0)
            elif flag == "--max-wait" and rest:
                max_wait = float(rest.pop(0))
            else:
                sys.exit(f"unknown option {flag}\n" + __doc__)
        return cmd_run(a[1], a[2], cwd, max_wait)
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
