#!/usr/bin/env python3
"""Live build dashboard for the owner: http://localhost:8787 (Python stdlib only).

  python3 scripts/dashboard/server.py [--port 8787]

GET /           one HTML page that polls /api/state every 5 s
GET /api/state  merged JSON: hook events, media cost ledger, BOTSD job journal, GATE.md files,
                PROGRESS.json steps, newest frames/clips/cuts
GET /media/<repo path>  serves an image or mp4 under products/ (byte ranges supported for video)
Every source is read fresh on each request; a broken source shows as an error string, never a crash.
"""
import csv, glob, json, mimetypes, os, re, sys, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.join(ROOT, "scripts", "dashboard")
EVENTS = os.path.join(HERE, "events.jsonl")
LEDGER = os.path.join(ROOT, "marketing", "facebook-ads", "media-cost-ledger.csv")
BOTSD = os.path.expanduser("~/.cache/botsd/jobs.jsonl")
PROGRESS = os.path.join(ROOT, "products", "photofigure-figurine", "ads", "PROGRESS.json")
TESTS = re.compile(r"^(PFN-FS-C0|PFN-COUPLE-C0|MJ4U-.+)$")
MEDIA_EXT = (".png", ".jpg", ".jpeg", ".webp", ".mp4")
RUNNING_WINDOW = 600  # an agent is "running" if its last event is newer than 10 min


def tail_lines(path, n):
    if not os.path.exists(path):
        return []
    with open(path, "rb") as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - 600 * n))
        lines = f.read().decode("utf-8", "replace").splitlines()
    out = []
    for ln in lines[-n:]:
        try:
            out.append(json.loads(ln))
        except ValueError:
            pass
    return out


def rel(p):
    return os.path.relpath(p, ROOT) if os.path.isabs(p) else p


def exists(p, cwd=ROOT):
    return bool(p) and os.path.exists(p if os.path.isabs(p) else os.path.join(cwd or ROOT, p))


ACTIVE_WINDOW = 300  # a session/agent is "active" if it logged an event in the last 5 min
PROJECTS = os.path.expanduser("~/.claude/projects")
_first_task = {}


def project_folder(cwd):
    """Name of the repo (git root) holding cwd, else its last folder."""
    d = cwd or ""
    while d and d != "/":
        if os.path.exists(os.path.join(d, ".git")):
            return os.path.basename(d)
        d = os.path.dirname(d)
    return os.path.basename(cwd or "") or "?"


def first_user_task(session, cwd):
    """First typed user message of a session, from its Claude Code transcript (cached)."""
    if session in _first_task:
        return _first_task[session]
    txt = ""
    cands = [os.path.join(PROJECTS, re.sub(r"[^A-Za-z0-9]", "-", cwd or ""), session + ".jsonl")]
    cands += glob.glob(os.path.join(PROJECTS, "*", session + ".jsonl"))
    for p in cands:
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8", errors="replace") as f:
            for i, ln in enumerate(f):
                if i > 400:
                    break
                try:
                    r = json.loads(ln)
                except ValueError:
                    continue
                if r.get("type") != "user" or r.get("isMeta"):
                    continue
                c = (r.get("message") or {}).get("content")
                if isinstance(c, list):
                    c = " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
                c = (c or "").strip()
                if c and not c.startswith("<"):
                    txt = " ".join(c.split())[:90]
                    break
        break
    if txt:  # only cache hits; a new transcript may not have its first message yet
        _first_task[session] = txt
    return txt


_meta = {}


def subagent_meta(session, agent):
    """Claude Code writes <session>/subagents/agent-<id>.meta.json with the Agent call's description."""
    k = (session, agent)
    if not _meta.get(k):
        hits = glob.glob(os.path.join(PROJECTS, "*", session, "subagents", "agent-" + agent + ".meta.json"))
        try:
            _meta[k] = json.load(open(hits[0])) if hits else None
        except (OSError, ValueError):
            _meta[k] = None
        if _meta[k] is None:
            return {}  # not cached: the file may appear later
    return _meta[k]


def sessions_state(ev, now):
    """Group events by session, then by agent (main + each subagent), with readable labels."""
    sess = {}
    for e in ev:
        sid = e.get("session") or "unknown"
        s = sess.setdefault(sid, {"id": sid, "agents": {}, "cwds": {}})
        s["cwds"][e.get("cwd", "")] = s["cwds"].get(e.get("cwd", ""), 0) + 1
        aid = e.get("agent") or "main"
        a = s["agents"].setdefault(aid, {"id": aid, "events": [], "type": ""})
        a["events"].append(e)
        if e.get("agent_type"):
            a["type"] = e["agent_type"]
    out = []
    for s in sess.values():
        cwd = max(s["cwds"], key=s["cwds"].get) if s["cwds"] else ""
        launches = [e for a in s["agents"].values() for e in a["events"] if e.get("tool") in ("Agent", "Task")]
        launches.sort(key=lambda e: e.get("ts", 0))
        metas = {subagent_meta(s["id"], k).get("description") for k in s["agents"] if k != "main"}
        used = {id(l) for l in launches if l.get("summary") in metas}  # claimed by a meta file
        agents = []
        for a in s["agents"].values():
            es = sorted(a["events"], key=lambda e: e.get("ts", 0))
            first, last = es[0], es[-1]
            label = ""
            if a["id"] == "main":
                label = first_user_task(s["id"], cwd)
            else:
                m = subagent_meta(s["id"], a["id"])
                label = m.get("description", "")
                a["type"] = a["type"] or m.get("agentType", "")
            if a["id"] != "main" and not label and any(e.get("tool") != "SubagentStop" for e in es):
                # explicit link from the hook, else the nearest earlier unclaimed Agent call
                hit = next((l for l in launches if l.get("child") == a["id"]), None)
                if not hit:
                    prior = [l for l in launches if not l.get("child") and id(l) not in used
                             and l.get("ts", 0) <= first.get("ts", 0) + 2]
                    hit = prior[-1] if prior else None
                if hit:
                    used.add(id(hit))
                    label = hit.get("summary", "")
                    a["type"] = a["type"] or hit.get("subagent_type", "")
            if not label:
                descs = [e["summary"] for e in es if e.get("tool") == "Bash" and e.get("summary")]
                other = [e["summary"] for e in es if e.get("tool") != "SubagentStop" and e.get("summary")]
                label = max(set(descs), key=descs.count) if descs else other[0] if other else (a["type"] or "subagent")
            cur = next((e for e in reversed(es) if e.get("tool") != "SubagentStop"), last)
            agents.append({
                "id": a["id"], "main": a["id"] == "main", "type": a["type"], "label": label,
                "start": first.get("t"), "last": last.get("t"), "last_ts": last.get("ts", 0),
                "start_ts": first.get("ts", 0),
                "status": "finished" if last.get("tool") == "SubagentStop"
                          else "active" if now - last.get("ts", 0) < ACTIVE_WINDOW else "idle",
                "count": len(es), "current": f'{cur.get("tool")}: {cur.get("summary", "")}',
                "timeline": [{"t": e.get("t"), "ts": e.get("ts"), "tool": e.get("tool"), "summary": e.get("summary", "")}
                             for e in es[-40:][::-1]]})
        agents.sort(key=lambda a: (not a["main"], -a["last_ts"]))
        main = next((a for a in agents if a["main"]), None)
        last_ts = max(a["last_ts"] for a in agents)
        out.append({"id": s["id"], "short": s["id"][:8], "folder": project_folder(cwd),
                    "task": (main or {}).get("label") or agents[0]["label"],
                    "start": min(a["start"] or "" for a in agents), "last": max(a["last"] or "" for a in agents),
                    "last_ts": last_ts, "start_ts": min(a["start_ts"] for a in agents), "status": "active" if now - last_ts < ACTIVE_WINDOW else "idle",
                    "count": sum(a["count"] for a in agents), "current": max(agents, key=lambda a: a["last_ts"])["current"],
                    "agents": agents})
    out.sort(key=lambda s: -s["last_ts"])
    return out


def events_state(now):
    ev = tail_lines(EVENTS, 2000)
    last = {}
    for e in ev:
        key = (e.get("session", "")[:8], e.get("agent", ""))
        last[key] = e
    running = [dict(e, elapsed_s=int(now - e.get("ts", now)))
               for e in last.values()
               if now - e.get("ts", 0) < RUNNING_WINDOW and e.get("tool") != "SubagentStop"]
    running.sort(key=lambda e: -e.get("ts", 0))
    # PlenxAI jobs (and BOTSD runs) seen in hook events whose output file is not there yet
    gen = [dict(provider=e["gen"]["provider"], job=e["gen"]["job"], out=e["gen"]["out"],
                elapsed_s=int(now - e["ts"]), source="hook")
           for e in ev if e.get("gen") and now - e.get("ts", 0) < 3600
           and e["gen"].get("out") and not exists(e["gen"]["out"], e.get("cwd"))]
    return ev[::-1], running, gen, safe(sessions_state, ev, now)


def ledger_state():
    tests = {}
    with open(LEDGER, newline="") as f:
        for r in csv.DictReader(f):
            tid = (r.get("test_id") or "").strip()
            if not TESTS.match(tid):
                # older rows have no test_id; fall back to the test folder in the output path
                m = re.search(r"/(PFN-[A-Z]+-C0|MJ4U-[^/]+-C0)/", r.get("output_file") or "")
                tid = m.group(1) if m else ""
            if not TESTS.match(tid):
                continue
            t = tests.setdefault(tid, {"test_id": tid, "cost_usd": 0.0, "jobs": 0, "keeper": 0,
                                       "rejected": 0, "other": 0, "newest": []})
            try:
                t["cost_usd"] += float(r.get("price_usd") or 0)
            except ValueError:
                pass
            t["jobs"] += 1
            st = (r.get("status") or "").lower()
            t["keeper" if st == "keeper" else "rejected" if st == "rejected" else "other"] += 1
            t["newest"].append({"t": r.get("logged_at"), "name": r.get("asset_name"), "status": st,
                                "usd": r.get("price_usd"), "file": r.get("output_file")})
    for t in tests.values():
        t["cost_usd"] = round(t["cost_usd"], 2)
        t["newest"] = sorted(t["newest"], key=lambda x: x["t"] or "")[-5:][::-1]
    return sorted(tests.values(), key=lambda t: t["newest"][0]["t"] or "", reverse=True)


def botsd_state(now):
    out = []
    for j in tail_lines(BOTSD, 60):
        if j.get("out") and not os.path.exists(j["out"]):
            try:
                ts = time.mktime(time.strptime(j["t"][:19], "%Y-%m-%dT%H:%M:%S"))
            except (ValueError, KeyError):
                ts = now
            if now - ts > 6 * 3600:
                continue  # abandoned long ago, not "rendering"
            out.append({"provider": "botsd", "job": j.get("job_id"), "model": j.get("model"),
                        "out": rel(j["out"]), "points": j.get("cost"), "elapsed_s": int(now - ts),
                        "source": "journal"})
    return out


def gates_state():
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "products", "**", "GATE.md"), recursive=True)):
        txt = open(p, encoding="utf-8", errors="replace").read()
        ticked = len(re.findall(r"^\s*- \[[xX]\]", txt, re.M))
        open_ = len(re.findall(r"^\s*- \[ \]", txt, re.M))
        go = re.search(r"^\s*- \[([ xX])\].*OWNER[- ]GO", txt, re.M | re.I)
        title = (re.search(r"^# (.+)", txt, re.M) or [None, os.path.basename(os.path.dirname(p))])[1]
        out.append({"path": rel(p), "title": title, "ticked": ticked, "open": open_,
                    "owner_go": None if not go else go.group(1).lower() == "x",
                    "mtime": os.path.getmtime(p)})
    return out


def progress_state():
    d = json.load(open(PROGRESS))
    for b in d["builds"]:
        s = b["steps"]
        b["pct"] = round(100 * sum(x["status"] == "done" for x in s) / max(1, len(s)))
    return d["builds"]


def media_state(n=8):
    files = []
    for kind in ("frames", "clips", "cuts"):
        for p in glob.glob(os.path.join(ROOT, "products", "**", kind, "**", "*"), recursive=True):
            if p.lower().endswith(MEDIA_EXT) and "/_archive/" not in p:
                try:
                    files.append((os.path.getmtime(p), p, kind))
                except OSError:
                    pass
    files.sort(reverse=True)
    return [{"path": rel(p), "kind": k, "mtime": m, "video": p.lower().endswith(".mp4")}
            for m, p, k in files[:n]]


def safe(fn, *a):
    try:
        return fn(*a)
    except Exception as e:  # one broken source must not blank the page
        return {"error": f"{type(e).__name__}: {e}"}


def state():
    now = time.time()
    ev = safe(events_state, now)
    events, running, hook_gen, sessions = ev if isinstance(ev, tuple) else ([], [], [], [])
    bj = safe(botsd_state, now)
    rendering = (bj if isinstance(bj, list) else []) + [
        g for g in hook_gen if not (isinstance(bj, list) and any(g["out"] and b["out"].endswith(g["out"].lstrip("./")) for b in bj))]
    return {"now": time.strftime("%Y-%m-%d %H:%M:%S"), "builds": safe(progress_state),
            "tests": safe(ledger_state), "gates": safe(gates_state), "running": running,
            "rendering": rendering, "events": events[:60], "sessions": sessions, "media": safe(media_state),
            "errors": {k: v["error"] for k, v in (("events", ev), ("botsd", bj)) if isinstance(v, dict)}}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = unquote(self.path.split("?")[0])
        if path == "/":
            return self.send(200, open(os.path.join(HERE, "index.html"), "rb").read(), "text/html; charset=utf-8")
        if path == "/api/state":
            return self.send(200, json.dumps(state(), default=str).encode(), "application/json")
        if path.startswith("/media/"):
            return self.media(path[len("/media/"):])
        self.send(404, b"not found", "text/plain")

    def media(self, relpath):
        p = os.path.realpath(os.path.join(ROOT, relpath))
        if not p.startswith(os.path.join(ROOT, "products") + os.sep) or not p.lower().endswith(MEDIA_EXT) \
                or not os.path.isfile(p):
            return self.send(404, b"not found", "text/plain")
        size = os.path.getsize(p)
        ctype = mimetypes.guess_type(p)[0] or "application/octet-stream"
        m = re.match(r"bytes=(\d*)-(\d*)", self.headers.get("Range", ""))
        start, end = 0, size - 1
        if m and (m.group(1) or m.group(2)):
            if m.group(1):
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else size - 1
            else:
                start = max(0, size - int(m.group(2)))
            end = min(end, size - 1)
        self.send_response(206 if m else 200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(end - start + 1))
        if m:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        with open(p, "rb") as f:
            f.seek(start)
            left = end - start + 1
            try:
                while left > 0:
                    chunk = f.read(min(1 << 20, left))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    left -= len(chunk)
            except (BrokenPipeError, ConnectionResetError):
                pass


if __name__ == "__main__":
    port = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 8787
    print(f"Dashboard on http://localhost:{port}  (Ctrl+C to stop)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
