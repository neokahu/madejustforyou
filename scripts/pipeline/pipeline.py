#!/usr/bin/env python3
"""Video build pipeline: one state machine per build, stored in <build>/PIPELINE.json.

Owner 2026-12-22: "Build a rigid pipeline, enforce all the steps, update it while doing if anything
goes wrong; when doing anything follow it; stop making up your own stuff."

Stages run in a fixed order and a stage is left only when its exit checks pass (checked by this
script, never by a tick box). frames-go and review are left only with the owner's own words.
The generation guard (research/scripts/generation-prompt-guard.py) asks guard_job() before any
PlenxAI/BOTSD job: image jobs only in "frames", video jobs only in "clips", references only from
shotlist.json "refs".

  python3 scripts/pipeline/pipeline.py init <build> --ref <reference video> | --original <approved script>
  python3 scripts/pipeline/pipeline.py status [<build>]
  python3 scripts/pipeline/pipeline.py advance <build>
  python3 scripts/pipeline/pipeline.py owner-go <build> "<owner's words>"
  python3 scripts/pipeline/pipeline.py back <build> <stage> "<why>"
  python3 scripts/pipeline/pipeline.py issue <build> "<what went wrong>" --rule "<rule that prevents it>"
  python3 scripts/pipeline/pipeline.py card          # the session card (SessionStart hook)
  python3 scripts/pipeline/pipeline.py selftest      # run by scripts/verify.sh

Python stdlib only. Details per stage: scripts/pipeline/README.md.
"""
import glob, importlib.util, json, os, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
LESSONS = os.path.join(REPO, "research", "reference", "PIPELINE-LESSONS.md")
CARD = os.path.join(HERE, "CARD.md")

STAGES = ["brief", "read", "plan", "frames", "frames-go", "clips", "edit", "review", "done"]
OWNER_STAGES = ("frames-go", "review")
IMAGE_STAGE, VIDEO_STAGE = "frames", "clips"

# Docs every build must prove it read (READ.md quotes them verbatim). Paths from the repo root.
READ_DOCS = [
    "CLAUDE.md",
    "research/reference/video-team/README.md",
    "research/reference/camera-and-transitions-2026-12.md",
    "research/reference/cinematography-for-ai-ads-2026-12.md",
    "research/reference/seedance-prompt-method.md",
    "research/reference/image-to-video-prompt-method.md",
    "research/reference/video-team/adapters/README.md",
    "research/reference/VIDEO-BUILD-GATE.md",
    "research/reference/PIPELINE-LESSONS.md",
    "research/reference/short-form-caption-design.md",
]
MIN_QUOTE_CHARS = 25  # a quote shorter than this proves nothing

# video-team/README.md §2a caption rules
CAP_MAX_WORDS, CAP_MAX_WPS, CAP_MIN_S, CAP_BASE_S, CAP_PER_WORD_S, AD_MAX_WPS = 8, 2.5, 1.5, 0.5, 0.33, 2.2
LAST_JOINS = ("dissolve", "cut-on-action")
CAMERA_RE = re.compile(r"^#\d{3}\b")
LOCKED_RE = re.compile(r"^locked:\s*\S.{2,}")


# ---------------------------------------------------------------- state
def now():
    return time.strftime("%Y-%m-%d %H:%M")


def build_dir(arg):
    p = os.path.abspath(os.path.expanduser(arg))
    if not os.path.isdir(p):
        p2 = os.path.join(REPO, arg)
        if os.path.isdir(p2):
            p = os.path.abspath(p2)
    if not os.path.isdir(p):
        sys.exit(f"No build folder: {arg}")
    return p


def rel(p):
    return os.path.relpath(p, REPO)


def state_path(build):
    return os.path.join(build, "PIPELINE.json")


def load(build):
    sp = state_path(build)
    if not os.path.isfile(sp):
        sys.exit(f"{rel(build)} has no PIPELINE.json. Start with: pipeline.py init {rel(build)} --ref <video> | --original <script>")
    return json.load(open(sp))


def save(build, st):
    json.dump(st, open(state_path(build), "w"), indent=1, ensure_ascii=False)
    mirror_progress(build, st)


def resolve(build, path):
    """A path in shotlist.json or PIPELINE.json: relative to the build, else to the repo."""
    if not path:
        return None
    p = os.path.expanduser(str(path).replace("@file:", ""))
    if os.path.isabs(p):
        return p
    for base in (build, REPO):
        q = os.path.join(base, p)
        if os.path.exists(q):
            return q
    return os.path.join(build, p)


def shotlist(build):
    p = os.path.join(build, "shotlist.json")
    if not os.path.isfile(p):
        return None, ["no shotlist.json in the build folder"]
    try:
        return json.load(open(p)), []
    except Exception as e:
        return None, [f"shotlist.json is not valid JSON: {e}"]


def span(shot):
    """(start, end) seconds from "time": [a, b] or "a-b"."""
    t = shot.get("time")
    try:
        if isinstance(t, str):
            a, b = re.split(r"\s*[-–]\s*", t.strip().rstrip("s"), 1)
            return float(a), float(b)
        return float(t[0]), float(t[1])
    except Exception:
        return None


def captions(shot):
    c = shot.get("captions", shot.get("caption"))
    if not c:
        return []
    return c if isinstance(c, list) else [c]


# ---------------------------------------------------------------- exit checks (each returns a list of reasons)
def check_brief(build, st):
    errs = []
    src = st.get("ref") or st.get("original")
    if not src or not os.path.isfile(resolve(build, src)):
        errs.append(f"{'reference video' if st.get('ref') else 'approved script'} not found: {src}")
    sl, e = shotlist(build)
    if e:
        return errs + e
    shots = sl.get("shots") or []
    if not shots:
        return errs + ["shotlist.json has no shots"]
    allowed = "reference" if st.get("ref") else "script"
    for i, s in enumerate(shots, 1):
        so = str(s.get("source", "")).strip()
        ok = so == allowed or so.startswith(allowed + ":") or re.match(r"^owner-request:\s*\S", so)
        if not ok:
            errs.append(f"shot {s.get('id', i)}: source must be \"{allowed}\" or \"owner-request: <owner's words>\", got \"{so}\"")
    if st.get("ref"):
        n = sl.get("reference_shots")
        if not isinstance(n, int) or n < 1:
            errs.append("shotlist.json needs \"reference_shots\": the number of shots in the reference video")
        else:
            got = sum(1 for s in shots if str(s.get("source", "")).strip() == "reference")
            if got != n:
                errs.append(f"reference has {n} shots but shotlist.json has {got} shots with source \"reference\" "
                            "(replicate = 1:1: none added, none dropped; extra shots need \"owner-request: <words>\")")
    return errs


def _norm(s):
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip()


def check_read(build, st):
    p = os.path.join(build, "READ.md")
    if not os.path.isfile(p):
        return ["no READ.md. Per doc: '## <doc path>', 2+ quoted lines ('> exact text'), one 'applies: ...' line"]
    sections, cur = {}, None
    for line in open(p).read().splitlines():
        m = re.match(r"^##\s+`?([^`]+?)`?\s*$", line)
        if m:
            cur = m.group(1).strip()
            sections[cur] = {"quotes": [], "applies": False}
        elif cur and line.startswith(">"):
            q = line.lstrip("> ").strip()
            if q:
                sections[cur]["quotes"].append(q)
        elif cur and re.match(r"^\s*applies:\s*\S", line, re.I):
            sections[cur]["applies"] = True
    errs = []
    for doc in READ_DOCS:
        path = os.path.join(REPO, doc)
        sec = sections.get(doc)
        if sec is None:
            errs.append(f"READ.md has no section '## {doc}'")
            continue
        if not os.path.isfile(path):
            errs.append(f"{doc} does not exist (tell the owner; the fixed doc list is in pipeline.py)")
            continue
        text = _norm(open(path).read())
        good = [q for q in sec["quotes"] if len(_norm(q)) >= MIN_QUOTE_CHARS and _norm(q) in text]
        bad = [q for q in sec["quotes"] if q not in good]
        if len(set(good)) < 2:
            errs.append(f"{doc}: needs 2 quotes found verbatim in the doc (>= {MIN_QUOTE_CHARS} chars), has {len(set(good))}"
                        + (f"; not found: {bad[0][:70]!r}" if bad else ""))
        if not sec["applies"]:
            errs.append(f"{doc}: no 'applies: ...' line (what this doc changes in this build)")
    return errs


def check_plan(build, st):
    sl, e = shotlist(build)
    if e:
        return e
    shots = sl.get("shots") or []
    errs, words_total, prev_end = [], 0, None
    for i, s in enumerate(shots):
        sid = s.get("id", i + 1)
        sp = span(s)
        if not sp or sp[1] <= sp[0]:
            errs.append(f"shot {sid}: \"time\" must be [start, end] seconds with end > start")
        elif prev_end is not None and abs(sp[0] - prev_end) > 0.05:
            errs.append(f"shot {sid}: starts at {sp[0]} but the shot before ends at {prev_end} (gap or overlap)")
        if sp:
            prev_end = sp[1]
        if not str(s.get("what", "")).strip():
            errs.append(f"shot {sid}: \"what\" is empty")
        cam = str(s.get("camera", "")).strip()
        if not (CAMERA_RE.match(cam) or LOCKED_RE.match(cam)):
            errs.append(f"shot {sid}: camera must be a motion-prompt id \"#NNN ...\" or \"locked: <reason>\", got \"{cam}\"")
        if not str(s.get("light", "")).strip():
            errs.append(f"shot {sid}: \"light\" is empty")
        for k in ("join_in", "join_out"):
            if not str(s.get(k, "")).strip():
                errs.append(f"shot {sid}: \"{k}\" is empty")
        if i > 0 and str(s.get("join_in", "")).strip() != str(shots[i - 1].get("join_out", "")).strip():
            errs.append(f"shot {sid}: join_in \"{s.get('join_in')}\" differs from shot {shots[i-1].get('id', i)} join_out \"{shots[i-1].get('join_out')}\"")
        for c in captions(s):
            text = str(c.get("text", "")).strip()
            n = len(text.split())
            words_total += n
            try:
                d = float(c["end"]) - float(c["start"])
            except Exception:
                errs.append(f"shot {sid}: caption \"{text[:40]}\" needs numeric start and end")
                continue
            need = max(CAP_MIN_S, CAP_BASE_S + CAP_PER_WORD_S * n)
            if n > CAP_MAX_WORDS:
                errs.append(f"shot {sid}: caption has {n} words (max {CAP_MAX_WORDS}): \"{text}\"")
            if d < need - 1e-6:
                errs.append(f"shot {sid}: caption on screen {d:.2f} s, needs {need:.2f} s (>= 1.5 s and 0.5 + 0.33 s/word): \"{text}\"")
            if d > 0 and n / d > CAP_MAX_WPS + 1e-6:
                errs.append(f"shot {sid}: caption reads at {n/d:.2f} words/s (max {CAP_MAX_WPS}): \"{text}\"")
    if not shots:
        return ["shotlist.json has no shots"]
    runtime = prev_end or 0
    if runtime and words_total / runtime > AD_MAX_WPS + 1e-6:
        errs.append(f"whole ad: {words_total} caption words in {runtime:.1f} s = {words_total/runtime:.2f} words/s (max {AD_MAX_WPS})")
    last = shots[-1]
    lj = str(last.get("join_in", "")).strip().lower()
    if len(shots) > 1 and not any(lj.startswith(j) for j in LAST_JOINS):
        errs.append(f"last shot: join_in must be a dissolve or cut-on-action, never \"{last.get('join_in')}\"")
    if str(last.get("kind", "clip")).lower() != "clip":
        errs.append("last shot: must be a generated clip (\"kind\": \"clip\"), never a still")
    if not CAMERA_RE.match(str(last.get("camera", "")).strip()):
        errs.append("last shot: needs a camera move (#NNN), not locked: the end card is a lit scene with a move")
    refs = sl.get("refs")
    if not isinstance(refs, list) or not refs:
        errs.append("shotlist.json needs \"refs\": [{\"file\": ..., \"shows\": ...}] (every image a job may pass)")
    else:
        for r in refs:
            f = r.get("file") if isinstance(r, dict) else None
            if not f or not str(r.get("shows", "")).strip():
                errs.append(f"refs entry needs file and shows: {r}")
            elif not os.path.isfile(resolve(build, f)):
                errs.append(f"refs: file not found: {f}")
    return errs


def check_frames(build, st):
    sl, e = shotlist(build)
    if e:
        return e
    errs = []
    for i, s in enumerate(sl.get("shots") or [], 1):
        f = s.get("frame")
        if not f or not os.path.isfile(resolve(build, f)):
            errs.append(f"shot {s.get('id', i)}: frame file missing ({f or 'no \"frame\" path in shotlist.json'})")
    if not os.path.isfile(os.path.join(build, "qa", "FRAMES-FOR-OWNER.jpg")):
        errs.append("no qa/FRAMES-FOR-OWNER.jpg (one labelled sheet of every first frame, for the owner)")
    return errs


def check_clips(build, st):
    sl, e = shotlist(build)
    if e:
        return e
    errs = []
    for i, s in enumerate(sl.get("shots") or [], 1):
        f = s.get("clip")
        if not f or not os.path.isfile(resolve(build, f)):
            errs.append(f"shot {s.get('id', i)}: clip file missing ({f or 'no \"clip\" path in shotlist.json'})")
    return errs


def check_edit(build, st):
    sl, _ = shotlist(build)
    cuts = (sl or {}).get("cuts") or {}
    files = [resolve(build, v) for v in cuts.values()] + glob.glob(os.path.join(build, "cuts", "*.mp4"))
    files = [f for f in files if f and os.path.isfile(f)]
    errs = []
    for label, pat in (("9:16", r"9[x:_-]?16"), ("4:5", r"4[x:_-]?5")):
        if not any(re.search(pat, os.path.basename(f)) for f in files):
            errs.append(f"no {label} cut (cuts/*{label.replace(':', 'x')}*.mp4 or shotlist.json \"cuts\")")
    return errs


def check_owner(stage):
    def f(build, st):
        if (st.get("owner_go") or {}).get(stage):
            return []
        return [f"waiting for the owner: run owner-go with the owner's own words (only the owner can pass {stage})"]
    return f


CHECKS = {"brief": check_brief, "read": check_read, "plan": check_plan, "frames": check_frames,
          "frames-go": check_owner("frames-go"), "clips": check_clips, "edit": check_edit,
          "review": check_owner("review"), "done": lambda b, s: []}


def blockers(build, st, upto=None):
    """Exit checks of every stage up to and including `upto` (default: the current stage).
    Earlier stages are re-checked so a later edit cannot undo them unseen."""
    upto = upto or st["stage"]
    out = []
    for stage in STAGES[: STAGES.index(upto) + 1]:
        out += [f"[{stage}] {r}" for r in CHECKS[stage](build, st)]
    return out


# ---------------------------------------------------------------- dashboard mirror
def mirror_progress(build, st):
    """Show the pipeline stage on the nearest PROGRESS.json board above the build (if any)."""
    d = os.path.dirname(build)
    for _ in range(3):
        pj = os.path.join(d, "PROGRESS.json")
        if os.path.isfile(pj):
            break
        d = os.path.dirname(d)
    else:
        return
    try:
        data = json.load(open(pj))
        name = os.path.basename(build)
        bid = "pipe-" + name.lower()
        entry = next((b for b in data["builds"] if b.get("id") == bid), None)
        if entry is None:
            entry = {"id": bid, "name": f"{name}: pipeline stages (scripts/pipeline)", "steps": []}
            data["builds"].append(entry)
        cur = STAGES.index(st["stage"])
        hist = {h["stage"]: h["at"][-5:] for h in st.get("history", [])}
        steps = []
        for i, s in enumerate(STAGES[:-1]):
            status = "done" if i < cur else ("running" if i == cur else "todo")
            step = {"step": s, "status": status}
            if s in hist:
                step["start"] = hist[s]
            nxt = STAGES[i + 1]
            if status == "done" and nxt in hist:
                step["end"] = hist[nxt]
            if status == "running":
                b = blockers(build, st)
                step["status"] = "blocked" if b else "running"
                step["note"] = (b[0][:120] if b else "checks pass: run advance")
            steps.append(step)
        entry["steps"] = steps
        json.dump(data, open(pj, "w"), indent=1, ensure_ascii=False)
        pb = os.path.join(os.path.dirname(pj), "progress_board.py")
        if os.path.isfile(pb):
            spec = importlib.util.spec_from_file_location("progress_board", pb)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            m.render(data)
    except Exception as e:  # the board is a mirror; never block the pipeline on it
        print(f"(progress board not updated: {e})")


# ---------------------------------------------------------------- generation guard hook
def find_state(path):
    """Nearest PIPELINE.json at or above `path` (5 levels). Returns (build_dir, state) or (None, None)."""
    d = path if os.path.isdir(path) else os.path.dirname(path)
    for _ in range(6):
        p = os.path.join(d, "PIPELINE.json")
        if os.path.isfile(p):
            try:
                return d, json.load(open(p))
            except Exception:
                return d, {"stage": "?"}
        nd = os.path.dirname(d)
        if nd == d:
            break
        d = nd
    return None, None


def guard_job(job_path, job):
    """Called by the generation guard for a PlenxAI/BOTSD job file.
    Returns (True, deny reason or None) when the job is under a pipeline build, (False, None) otherwise."""
    build, st = find_state(os.path.abspath(job_path))
    if not build:
        return False, None
    stage = st.get("stage")
    is_video = job.get("kind") != "image"
    need = VIDEO_STAGE if is_video else IMAGE_STAGE
    if stage != need:
        return True, (f"[PIPELINE] {rel(build)} is at stage \"{stage}\"; {'video' if is_video else 'image'} jobs run only in "
                      f"\"{need}\". Run: python3 scripts/pipeline/pipeline.py status {rel(build)}")
    refs = list(job.get("images") or []) + list(job.get("reference_images") or [])
    if refs:
        sl, _ = shotlist(build)
        listed = {os.path.basename(str(r.get("file", ""))) for r in (sl or {}).get("refs") or [] if isinstance(r, dict)}
        missing = [os.path.basename(str(r).replace("@file:", "")) for r in refs
                   if os.path.basename(str(r).replace("@file:", "")) not in listed]
        if missing:
            return True, ("[PIPELINE-REFS] reference(s) not in shotlist.json \"refs\": " + ", ".join(missing)
                          + ". Open each image, check it shows only what the shot needs, add {file, shows}.")
    return True, None


# ---------------------------------------------------------------- commands
def cmd_init(build, args):
    if os.path.isfile(state_path(build)):
        sys.exit(f"{rel(build)} already has PIPELINE.json. Use status.")
    st = {"build": rel(build), "created": now(), "stage": "brief", "ref": None, "original": None,
          "history": [{"stage": "brief", "at": now(), "by": "init"}], "owner_go": {}, "issues": []}
    if "--ref" in args:
        st["ref"] = args[args.index("--ref") + 1]
    elif "--original" in args:
        st["original"] = args[args.index("--original") + 1]
    else:
        sys.exit("init needs --ref <reference video> or --original <approved script>")
    src = st["ref"] or st["original"]
    if not os.path.isfile(resolve(build, src)):
        sys.exit(f"Not found: {src}")
    save(build, st)
    print(f"Started {rel(build)} at stage brief.")
    cmd_status(build)


def cmd_status(build):
    st = load(build)
    print(f"Build:  {st['build']}   ({'replicate ' + st['ref'] if st.get('ref') else 'original script ' + str(st.get('original'))})")
    line = "  ".join((f"[{s}]" if s == st["stage"] else s) for s in STAGES)
    print(f"Stage:  {line}")
    done = STAGES[: STAGES.index(st["stage"])]
    print("Done:   " + (", ".join(done) if done else "nothing yet"))
    for k, v in (st.get("owner_go") or {}).items():
        print(f"Owner go ({k}): {v['at']}: \"{v['words']}\"")
    if st["stage"] == "done":
        print("Build is done.")
        return
    b = blockers(build, st)
    if b:
        print(f"Blocks leaving \"{st['stage']}\" ({len(b)}):")
        for r in b:
            print("  - " + r)
    else:
        nxt = "owner-go" if st["stage"] in OWNER_STAGES else "advance"
        print(f"Checks pass. Next: pipeline.py {nxt} {st['build']}")
    allowed = {"frames": "image jobs", "clips": "video jobs"}.get(st["stage"], "no paid generation")
    print(f"Allowed now: {allowed}")
    for i in st.get("issues", [])[-5:]:
        print(f"Issue {i['at']}: {i['what']} | rule: {i['rule']}")


def cmd_advance(build):
    st = load(build)
    if st["stage"] == "done":
        sys.exit("Already done.")
    if st["stage"] in OWNER_STAGES:
        sys.exit(f"REFUSED: \"{st['stage']}\" is passed only by the owner: pipeline.py owner-go {st['build']} \"<owner's words>\"")
    b = blockers(build, st)
    if b:
        print(f"REFUSED: \"{st['stage']}\" exit checks fail:")
        for r in b:
            print("  - " + r)
        sys.exit(1)
    _move(build, st, STAGES[STAGES.index(st["stage"]) + 1], "advance")


def _move(build, st, stage, by):
    st["stage"] = stage
    st.setdefault("history", []).append({"stage": stage, "at": now(), "by": by})
    save(build, st)
    print(f"{st['build']} is now at stage \"{stage}\".")


def cmd_owner_go(build, words):
    st = load(build)
    if st["stage"] not in OWNER_STAGES:
        sys.exit(f"REFUSED: owner-go is only for {OWNER_STAGES}; stage is \"{st['stage']}\".")
    if len(words.split()) < 2:
        sys.exit("REFUSED: quote the owner's own words (what they said), not a tick.")
    prev = STAGES[STAGES.index(st["stage"]) - 1]
    b = blockers(build, st, prev)
    if b:
        print("REFUSED: earlier checks fail again:")
        for r in b:
            print("  - " + r)
        sys.exit(1)
    st.setdefault("owner_go", {})[st["stage"]] = {"words": words, "at": now()}
    _move(build, st, STAGES[STAGES.index(st["stage"]) + 1], "owner-go")


def cmd_back(build, stage, why):
    st = load(build)
    if stage not in STAGES or STAGES.index(stage) >= STAGES.index(st["stage"]):
        sys.exit(f"back goes to an earlier stage than \"{st['stage']}\".")
    if not why.strip():
        sys.exit("back needs the reason.")
    for s in OWNER_STAGES:  # an owner go on later work no longer holds
        if STAGES.index(s) >= STAGES.index(stage):
            (st.get("owner_go") or {}).pop(s, None)
    st.setdefault("issues", []).append({"at": now(), "what": f"went back to {stage}: {why}", "rule": "(back)"})
    _move(build, st, stage, f"back: {why}")


def cmd_issue(build, what, rule):
    st = load(build)
    if not what.strip() or not rule.strip():
        sys.exit("issue needs what went wrong and --rule.")
    st.setdefault("issues", []).append({"at": now(), "what": what, "rule": rule})
    save(build, st)
    with open(LESSONS, "a") as f:
        f.write(f"- {now()} {st['build']}: {what} | Rule: {rule}\n")
    print(f"Logged in {rel(LESSONS)} and {rel(state_path(build))}.")
    print("If the rule can be checked by a script, add the check to scripts/pipeline/pipeline.py in this same change.")


def cmd_card():
    print(open(CARD).read().rstrip())
    try:
        lines = [l.rstrip() for l in open(LESSONS) if l.startswith("- ")]
        print("\n## Latest lessons (research/reference/PIPELINE-LESSONS.md)")
        print("\n".join(lines[-10:]))
    except OSError:
        pass
    builds = sorted(glob.glob(os.path.join(REPO, "products", "*", "ads", "*", "PIPELINE.json"))
                    + glob.glob(os.path.join(REPO, "products", "*", "ads", "*", "*", "PIPELINE.json")))
    live = []
    for p in builds:
        try:
            s = json.load(open(p))
            if s.get("stage") != "done":
                live.append(f"- {rel(os.path.dirname(p))}: {s.get('stage')}")
        except Exception:
            pass
    if live:
        print("\n## Builds in flight\n" + "\n".join(live))


def cmd_selftest():
    """Fake build in a temp folder: the guard refuses images outside frames, videos outside clips,
    unlisted references; plan checks catch a bad caption, a hard cut into the last shot and a still end."""
    import subprocess, tempfile
    guard = os.path.join(REPO, "research", "scripts", "generation-prompt-guard.py")
    tmp = tempfile.mkdtemp()
    b = os.path.join(tmp, "FAKE-C0")
    os.makedirs(os.path.join(b, "_build"))
    open(os.path.join(b, "ref.mp4"), "w").write("x")
    open(os.path.join(b, "ok.png"), "w").write("x")
    st = {"build": b, "stage": "plan", "ref": "ref.mp4", "history": [], "owner_go": {}, "issues": []}
    json.dump(st, open(os.path.join(b, "PIPELINE.json"), "w"))
    sl = {"reference_shots": 2, "refs": [{"file": "ok.png", "shows": "the product alone"}], "shots": [
        {"id": "S1", "source": "reference", "time": [0, 3], "what": "a", "camera": "#012 push", "light": "x",
         "join_in": "open", "join_out": "hard", "caption": {"text": "one two three four five six seven eight nine", "start": 0, "end": 1}},
        {"id": "S2", "source": "reference", "time": [3, 6], "what": "b", "camera": "locked: still", "light": "x",
         "join_in": "hard", "join_out": "end", "kind": "still"}]}
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    fails = []
    errs = check_plan(b, st)
    for want in ("9 words", "last shot: join_in", "never a still", "needs a camera move"):
        if not any(want in e for e in errs):
            fails.append(f"plan check missed: {want}")

    def run_guard(kind, refs):
        job = os.path.join(b, "_build", "job.json")
        json.dump({"kind": kind, "model": "nano-banana-pro", "prompt": "Using Image 1 as the product reference, a hand rests on a table.",
                   "images": refs}, open(job, "w"))
        inp = json.dumps({"tool_name": "Bash", "cwd": tmp, "tool_input": {"command": f"python3 plenx_run.py {job}"}})
        return subprocess.run([sys.executable, guard], input=inp, capture_output=True, text=True).stdout

    if "[PIPELINE]" not in run_guard("image", []):
        fails.append("guard let an image job through at stage plan")
    st["stage"] = "frames"; json.dump(st, open(os.path.join(b, "PIPELINE.json"), "w"))
    if "[PIPELINE" in run_guard("image", ["ok.png"]):
        fails.append("guard refused an image job with a listed ref at stage frames")
    if "[PIPELINE-REFS]" not in run_guard("image", ["other.png"]):
        fails.append("guard let an unlisted reference through")
    if "[PIPELINE]" not in run_guard("video", []):
        fails.append("guard let a video job through at stage frames")
    st["stage"] = "clips"; json.dump(st, open(os.path.join(b, "PIPELINE.json"), "w"))
    if "[PIPELINE]" in run_guard("video", []):
        fails.append("guard refused a video job at stage clips (pipeline part)")
    if "[PIPELINE]" not in run_guard("image", []):
        fails.append("guard let an image job through at stage clips")
    # Every other route to a paid model (owner 2026-12-22: "no way around it"). Strings are built in
    # pieces so this file does not trip the guard's own script scan.
    host, key = "botsd" + ".pro", "PLENXAI" + "_API_KEY"
    outside = os.path.join(tmp, "job-outside.json")
    json.dump({"kind": "image", "model": "nano-banana-pro", "prompt": "x"}, open(outside, "w"))
    gen_py = os.path.join(tmp, "gen.py")
    open(gen_py, "w").write(f"import requests\nrequests.post('https://{host}/api/v1/video', json={{}})\n")
    plain_py = os.path.join(tmp, "plain.py")
    open(plain_py, "w").write("print('hello')\n")
    bash_cases = [  # (label, command, should_block)
        ("no PIPELINE.json: plenx_run.py job", f"python3 scripts/plenx_run.py {outside} out.png", True),
        ("no PIPELINE.json: botsd.py run job", f"python3 ~/.claude/skills/botsd/scripts/botsd.py run {outside} o.png", True),
        ("(a) curl POST to a generation host", f"curl -X POST https://{host}/api/v1/video -d '{{}}'", True),
        ("(a) python -c with a key name", f"python3 -c \"import os,requests; requests.post('https://x', headers={{'k': os.environ['{key}']}})\"", True),
        ("(a) read-only curl balance", f"curl -s https://{host}/api/v1/balance", False),
        ("(b) plenx.py run without a job file", "python3 ~/.claude/skills/plenxai/scripts/plenx.py run --prompt hi", True),
        ("(b) plenx.py run job, no pipeline", f"python3 ~/.claude/skills/plenxai/scripts/plenx.py run {outside} o.png", True),
        ("(b) kie-cli run inline prompt", "node ~/.claude/skills/kie-models/scripts/kie-cli.mjs run nano-banana-pro --prompt hi", True),
        ("(b) kie-cli list (read-only)", "node ~/.claude/skills/kie-models/scripts/kie-cli.mjs list --q h3", False),
        ("(b) botsd.py balance (read-only)", "python3 ~/.claude/skills/botsd/scripts/botsd.py balance", False),
        ("(c) temp script that posts to a host", f"python3 {gen_py}", True),
        ("(c) temp script with no API", f"python3 {plain_py}", False),
    ]
    mcp_cases = [
        ("(d) chatcut submit_image", "mcp__plugin_chatcut_chatcut__submit_image", True),
        ("(d) chatcut submit_video_remake", "mcp__plugin_chatcut_chatcut__submit_video_remake", True),
        ("(d) chatcut submit_avatar_video", "mcp__plugin_chatcut_chatcut__submit_avatar_video", True),
        ("(d) atlas generate_video", "mcp__atlascloud__atlas_generate_video", True),
        ("(d) atlas quick_generate", "mcp__atlascloud__atlas_quick_generate", True),
        ("(d) plenx MCP generate", "mcp__plenx__generate_image", True),
        ("(d) atlas get_balance (read-only)", "mcp__atlascloud__atlas_get_balance", False),
    ]
    rows = []
    for label, tool, block in [(l, ("Bash", c), b) for l, c, b in bash_cases] + [(l, (t, None), b) for l, t, b in mcp_cases]:
        name, cmd = tool
        ti = {"command": cmd} if cmd else {"prompt": "Shot 1: slow push-in. The panel remains exactly the same."}
        out = subprocess.run([sys.executable, guard], input=json.dumps({"tool_name": name, "cwd": REPO, "tool_input": ti}),
                             capture_output=True, text=True).stdout
        got = "[PIPELINE" in out
        rows.append(f"  {'BLOCKED' if got else 'allowed'}  {label}")
        if got != block:
            fails.append(f"{label}: expected {'blocked' if block else 'allowed'}")
    if "-v" in sys.argv:
        print("\n".join(rows))
    if fails:
        print("SELFTEST FAILED:\n  " + "\n  ".join(fails))
        sys.exit(1)
    print(f"ok: pipeline checks, guard stage/refs gating, {len(rows)} bypass routes checked")


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    c = a[0]
    if c == "card":
        return cmd_card()
    if c == "selftest":
        return cmd_selftest()
    if c == "status" and len(a) == 1:
        found = sorted(glob.glob(os.path.join(REPO, "products", "*", "ads", "*", "PIPELINE.json"))
                       + glob.glob(os.path.join(REPO, "products", "*", "ads", "*", "*", "PIPELINE.json")))
        if not found:
            print("No pipeline builds yet. Start one: pipeline.py init <build> --ref <video> | --original <script>")
        for p in found:
            cmd_status(os.path.dirname(p)); print()
        return
    if len(a) < 2:
        sys.exit(__doc__)
    build = build_dir(a[1])
    if c == "init":
        cmd_init(build, a[2:])
    elif c == "status":
        cmd_status(build)
    elif c == "advance":
        cmd_advance(build)
    elif c == "owner-go" and len(a) >= 3:
        cmd_owner_go(build, a[2])
    elif c == "back" and len(a) >= 4:
        cmd_back(build, a[2], a[3])
    elif c == "issue" and "--rule" in a and len(a) >= 5:
        cmd_issue(build, a[2], a[a.index("--rule") + 1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
