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
  python3 scripts/pipeline/pipeline.py owner-go <build> "<owner's words>" --key sample|v2v-cut|v2v-refs|v2v-pass<N>:<shot>
  python3 scripts/pipeline/pipeline.py back <build> <stage> "<why>"
  python3 scripts/pipeline/pipeline.py issue <build> "<what went wrong>" --rule "<rule that prevents it>"
  python3 scripts/pipeline/pipeline.py rules <stage> # the 5-10 rules that apply at that stage, with sources
  python3 scripts/pipeline/pipeline.py card          # the session card (SessionStart hook)
  python3 scripts/pipeline/pipeline.py selftest      # run by scripts/verify.sh

Python stdlib only. Details per stage: scripts/pipeline/README.md.
"""
import glob, importlib.util, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
LESSONS = os.path.join(REPO, "research", "reference", "PIPELINE-LESSONS.md")
CARD = os.path.join(HERE, "CARD.md")

STAGES = ["brief", "read", "plan", "frames", "frames-go", "clips", "edit", "review", "done"]
OWNER_STAGES = ("frames-go", "review")
IMAGE_STAGE, VIDEO_STAGE = "frames", "clips"
TURNTABLE_MODEL = "sd20minihd"
# content-lab remake_settings.turntable_prompt (ADR 0006): on a turntable nothing but the turntable moves the product.
TURNTABLE_STILL_LINE = "no growing, no morphing; only the turntable moves it"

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
    "research/reference/product-scale-consistency-2026-12.md",
]
# Owner 2026-12-23: "what the point of reading it but forget it and not following it?" The 30-min upfront read is cut:
# a build quotes only the short rule card (SHORT_READ_DOCS); the rules for each step show up at that step (STAGE_RULES,
# guard refusals). The full READ_DOCS read stays only when shotlist.json declares "new_kind": "<new product or shot kind>".
# The full list as it stood before the scale doc joined it; a READ.md passing this still passes the short read.
FULL_READ_BEFORE_2026_12_23 = [d for d in READ_DOCS if d != "research/reference/product-scale-consistency-2026-12.md"]
SHORT_READ_DOCS = ["CLAUDE.md", "research/reference/PIPELINE-LESSONS.md", "scripts/pipeline/CARD.md"]
MIN_QUOTE_CHARS = 25

# Owner 2026-12-22 (PFN-DL-C0 v02): "make the box lying down and man looking at it. Every thing must look natural,
# no one facing the box to camera like that" and "the last scene the image drift, it not the same man any more".
STAGING_MIN_CHARS = 25
POSED_RE = re.compile(r"\b(to|toward|towards|facing|faces|face|at)\s+(the\s+)?(camera|lens|viewer)\b|\bpresent(s|ed|ing)?\b.*\bcamera\b|\bdisplay(ed|s)?\s+(to|for)\b", re.I)
SIZE_RE = re.compile(r"\d+(\.\d+)?\s*cm\b", re.I)
ANCHOR_RE = re.compile(r"\b(than|as (big|tall|wide|long) as|about (the size|as)|hand|palm|head|forearm|mug|finger|shoulder)\b", re.I)
FACING_RE = re.compile(r"\bfac(es|ing|e)\b", re.I)
HELD_RE = re.compile(r"\b(hold|holds|holding|held|palm|in (his|her|their|both) hands?|cupped|lifts?|lifting)\b", re.I)
# Short on purpose (owner-approved 2026-12-22 "do it"): the approved FS recipe used a ~120-word prompt; long required
# lines pushed prompts past the documented 100-word limit.
HELD_LINE = "fingers around its base, same light on hand and figurine"
STILL_LINE = ("The figure itself keeps exactly the same shape and size the whole time: no growing, no expanding, no morphing; "
              "it never moves by itself, only where the hands move it.")
# 2026-12-23 couple log: "wrist to fingertip and 2/3 face = too big"; 2026-12-27 grandma rebuild: "two thirds of her head
# height" drew the figure about twice the approved v1 size.
BIG_SIZE_RE = re.compile(r"\b(two[- ]thirds?|2/3)\s+(of\s+)?(the\s+)?(her|his|their)?\s*(head|face)\b|\bwrist to fingertip", re.I)
LIGHT_ID_RE = re.compile(r"(\bL[1-7]\b|#\d{3}\b)")
SKIN_LINE = "natural skin texture"
IDEAL_RE = re.compile(r"\b(flawless|perfect skin|airbrushed|8k|unreal engine|hyperdetailed|ultra sharp|beautiful model|"
                      r"glamou?r|porcelain skin|smooth skin)\b", re.I)
REF_MAX_BYTES = 1_500_000  # BOTSD ignored 4-6 MB references (PFN-DL-C0 S2/S5 t1)  # a quote shorter than this proves nothing

# video-team/README.md §2a caption rules
CAP_MAX_WORDS, CAP_MAX_WPS, CAP_MIN_S, CAP_BASE_S, CAP_PER_WORD_S, AD_MAX_WPS = 8, 2.5, 1.5, 0.5, 0.33, 2.2
LAST_JOINS = ("dissolve", "cut-on-action")
# Quick-cut style (owner 2026-12-30: "Build new rule. This is new test new style new audience"; style ref YouTube short
# NBfewnDyN54, hub ads/research/STYLE-REF-NBfewnDyN54-rosebox.md: 56 hard cuts in 38 s, median 0.57 s). A shotlist with
# "style": "quick-cut" is checked against these numbers instead of the slow-ad caption, dissolve and last-shot rules.
QC_MAX_CUT_S, QC_MAX_REVEAL_CUT_S, QC_MIN_CUT_S, QC_MAX_MEDIAN_S, QC_REVEAL_SHARE, QC_MAX_ENDCARD_S = 1.0, 2.0, 0.3, 0.7, 0.20, 1.0
QC_OVERRIDE_MAX_CUT_S = 4.0  # with an owner-quoted "_cut_override" (one continuous take per step)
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


def read_docs_for(build):
    """The docs READ.md must quote: the short rule card, or the full READ_DOCS when shotlist.json declares "new_kind"."""
    try:
        sl = json.load(open(os.path.join(build, "shotlist.json")))
    except (OSError, ValueError):
        sl = {}
    return READ_DOCS if str(sl.get("new_kind", "")).strip() else SHORT_READ_DOCS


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
    docs = read_docs_for(build)
    errs = _read_errs(sections, docs)
    if errs and docs is SHORT_READ_DOCS and not _read_errs(sections, FULL_READ_BEFORE_2026_12_23):
        return []  # a full read done before 2026-12-23 already covers the short card (PFN-DL-C0, PFN-FS-V2V, PFN-COUPLE-C0)
    return errs


def _read_errs(sections, docs):
    errs = []
    for doc in docs:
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


def check_quick_cut(sl, shots):
    """Rules for a "style": "quick-cut" ad (see QC_* above). Each shot lists its jump cuts in the edit ("cut_lengths",
    seconds, summing to the shot's time span); "reveal": true marks the slower payoff shots at the end."""
    errs, cuts, reveal_t, runtime = [], [], 0.0, 0.0
    # Owner 2026-12-31 on PF-RM-TT73882897-1 v04: "a bit too choppy". A shotlist may lengthen the cuts only by quoting
    # the owner in "_cut_override" (lowercase "owner" and a quote); then cuts may run to QC_OVERRIDE_MAX_CUT_S.
    ov = str(sl.get("_cut_override", ""))
    override = "owner" in ov.lower() and '"' in ov
    max_cut = QC_OVERRIDE_MAX_CUT_S if override else QC_MAX_CUT_S
    max_med = QC_OVERRIDE_MAX_CUT_S if override else QC_MAX_MEDIAN_S
    for i, s_ in enumerate(shots):
        if s_.get("dropped_in_edit"):
            continue
        sid, sp = s_.get("id", i + 1), span(s_)
        if not sp:
            continue
        dur = sp[1] - sp[0]
        runtime = max(runtime, sp[1])
        cl = s_.get("cut_lengths")
        if not isinstance(cl, list) or not cl or not all(isinstance(x, (int, float)) for x in cl):
            errs.append(f"shot {sid}: quick-cut needs \"cut_lengths\": [seconds of each jump cut in the edit], e.g. [0.6, 0.5, 0.7]")
            continue
        if abs(sum(cl) - dur) > 0.05:
            errs.append(f"shot {sid}: cut_lengths add up to {sum(cl):.2f} s but the shot runs {dur:.2f} s")
        top = max(QC_MAX_REVEAL_CUT_S, max_cut) if s_.get("reveal") else max_cut
        for x in cl:
            if x > top + 1e-6:
                errs.append(f"shot {sid}: a {x:.2f} s cut; quick-cut allows {top:.1f} s at most "
                            f"({'reveal' if s_.get('reveal') else 'before the reveal'}; style ref median 0.57 s)")
            if x < QC_MIN_CUT_S - 1e-6:
                errs.append(f"shot {sid}: a {x:.2f} s cut is under {QC_MIN_CUT_S} s (unreadable)")
        if s_.get("reveal"):
            reveal_t += dur
        else:
            cuts += cl
        if "dissolve" in str(s_.get("join_out", "")).lower() or "dissolve" in str(s_.get("join_in", "")).lower():
            errs.append(f"shot {sid}: quick-cut uses hard cuts only, no dissolve")
        if captions(s_):
            errs.append(f"shot {sid}: quick-cut has one title for the whole ad (shotlist \"title\"), no captions per shot")
    if cuts:
        med = sorted(cuts)[len(cuts) // 2]
        if med > max_med + 1e-6:
            errs.append(f"median cut before the reveal is {med:.2f} s; quick-cut wants {QC_MAX_MEDIAN_S} s or less (ref 0.57 s)")
    if not any(s_.get("reveal") for s_ in shots):
        errs.append("quick-cut needs the payoff marked: \"reveal\": true on the last shot(s)")
    elif runtime and reveal_t / runtime > QC_REVEAL_SHARE + 1e-6:
        errs.append(f"reveal runs {reveal_t:.1f} s of {runtime:.1f} s; keep it to the last {int(QC_REVEAL_SHARE * 100)}% (ref: last 4.5 of 38 s)")
    t = sl.get("title") or {}
    if not str(t.get("text", "")).strip():
        errs.append("quick-cut needs \"title\": {\"text\": \"<2-4 words + emoji>\", \"place\": \"top centre\"} on screen from frame 1")
    elif len(str(t["text"]).split()) > 5:
        errs.append(f"title has {len(str(t['text']).split())} words; quick-cut title is 2-4 words plus an emoji")
    ec = sl.get("end_card_s")
    if not isinstance(ec, (int, float)) or ec <= 0 or ec > QC_MAX_ENDCARD_S + 1e-6:
        errs.append(f"quick-cut needs \"end_card_s\": the brand end card length, at most {QC_MAX_ENDCARD_S} s "
                    "(brand rule keeps the card; the style ref has none, so it stays short)")
    return errs


def check_plan(build, st):
    sl, e = shotlist(build)
    if e:
        return e
    shots = sl.get("shots") or []
    quick = str(sl.get("style", "")).strip() == "quick-cut"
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
        if not (CAMERA_RE.match(cam) or LOCKED_RE.match(cam) or (quick and cam.lower().startswith("handheld"))):
            errs.append(f"shot {sid}: camera must be a motion-prompt id \"#NNN ...\" or \"locked: <reason>\", got \"{cam}\"")
        if not LIGHT_ID_RE.search(str(s.get("light", ""))):
            errs.append(f"shot {sid}: \"light\" must name a setup from cinematography-for-ai-ads 1.3 (L1-L7) or a #NNN "
                        "light id, then the source, side, softness and colour (e.g. \"L5: a warm table lamp at frame-right "
                        "is the only key, cool window behind\")")
        if not isinstance(s.get("people"), bool):
            errs.append(f"shot {sid}: needs \"people\": true/false (people shots get the skin realism line in every prompt)")
        if not str(s.get("no_product", "")).strip():
            sz = str(s.get("size", "")).strip()
            if not SIZE_RE.search(sz) or not ANCHOR_RE.search(sz):
                errs.append(f"shot {sid}: \"size\" must give the product's real size in cm AND anchor it to a body part or "
                            "an object in the same frame (\"box about 18 cm long, shorter than his hand, lower than the mug\"). "
                            "Owner 2026-12-22: 'the box looking too big'")
            if BIG_SIZE_RE.search(sz):
                errs.append(f"shot {sid}: \"size\" says \"{BIG_SIZE_RE.search(sz).group(0)}\": that wording drew the figure too "
                            "big (2026-12-23 couple, 2026-12-27 grandma). Use the approved line: \"about as tall as the flat of her palm, "
                            "about half the height of her face\", or tie it to the size in an approved frame")
            if not FACING_RE.search(stg_ := str(s.get("staging", ""))):
                errs.append(f"shot {sid}: staging must say which way the product faces (toward the person handling it, "
                            "never the viewer). Owner: 'facing the owner, not viewer'")
        stg = str(s.get("staging", "")).strip()
        if len(stg) < STAGING_MIN_CHARS:
            errs.append(f"shot {sid}: \"staging\" missing: say how a real person handles the product here, where it lies "
                        "and where they look (owner 2026-12-22: 'Every thing must look natural')")
        elif POSED_RE.search(stg):
            errs.append(f"shot {sid}: staging poses something toward the camera (\"{POSED_RE.search(stg).group(0)}\"): "
                        "a gift box lies flat, the person looks into it; nothing faces the camera")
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
    if quick:
        errs += check_quick_cut(sl, shots)
    # camera-and-transitions 2026-12: "one dissolve per ad, only at a time or memory jump".
    nd = sum("dissolve" in str(x.get("join_out", "")).lower() for x in shots[:-1])
    if nd > 1:
        errs.append(f"{nd} dissolves: one dissolve per ad at most, only at a time or memory jump; every other join is a cut")
    runtime = prev_end or 0
    if runtime and words_total / runtime > AD_MAX_WPS + 1e-6:
        errs.append(f"whole ad: {words_total} caption words in {runtime:.1f} s = {words_total/runtime:.2f} words/s (max {AD_MAX_WPS})")
    last = shots[-1]
    lj = str(last.get("join_in", "")).strip().lower()
    if not quick and len(shots) > 1 and not any(lj.startswith(j) for j in LAST_JOINS):
        errs.append(f"last shot: join_in must be a dissolve or cut-on-action, never \"{last.get('join_in')}\"")
    if str(last.get("kind", "clip")).lower() != "clip":
        errs.append("last shot: must be a generated clip (\"kind\": \"clip\"), never a still")
    if not CAMERA_RE.match(str(last.get("camera", "")).strip()) and not (quick and str(last.get("camera", "")).lower().startswith("handheld")):
        errs.append("last shot: needs a camera move (#NNN), not locked: the end card is a lit scene with a move"
                    + (" (quick-cut: or \"handheld: ...\" for the reveal)" if quick else ""))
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
            elif not isinstance(r.get("product"), bool):
                errs.append(f"refs: {f} needs \"product\": true/false (does the image hold the exact product?)")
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
    # Owner 2026-12-22: "all figures look different in each scene? where all checking gate and lessons?"
    # Every frame's product is cropped next to the real product photo on one sheet, built by compare_sheet.py.
    shots = sl.get("shots") or []
    if not str(sl.get("product_master", "")).strip() or not os.path.isfile(resolve(build, sl.get("product_master", ""))):
        errs.append("shotlist.json needs \"product_master\": the real product photo every frame's product is compared to")
    for i, s in enumerate(shots, 1):
        box, why = s.get("product_box"), str(s.get("no_product", "")).strip()
        if not (isinstance(box, list) and len(box) == 4) and not why:
            errs.append(f"shot {s.get('id', i)}: needs \"product_box\": [x0, y0, x1, y1] (frame pixels around the product) "
                        "or \"no_product\": \"<why the product is not in this frame>\"")
        elif isinstance(box, list) and len(box) == 4:
            # Owner 2026-12-22: "the box looking too big" / "enforce the rule to control size of objects".
            # Measured on the frame: product width / anchor width must sit in the shot's planned range.
            ab, rng = s.get("anchor_box"), s.get("size_ratio")
            if str(s.get("owner_approved_frame", "")).strip().lower().startswith("owner:"):
                continue  # reused frame the owner already approved, quoted as "owner: <words, date>"
            if not (isinstance(ab, list) and len(ab) == 4 and isinstance(rng, list) and len(rng) == 2):
                errs.append(f"shot {s.get('id', i)}: needs \"anchor_box\": [x0, y0, x1, y1] around the size anchor in the frame "
                            "(the mug, the hand, the head) and \"size_ratio\": [min, max] = product width / anchor width "
                            "from the real sizes; the gate measures it")
            else:
                aw = ab[2] - ab[0]
                r = (box[2] - box[0]) / aw if aw > 0 else 0
                if not (rng[0] <= r <= rng[1]):
                    errs.append(f"shot {s.get('id', i)}: product is {r:.2f}x the anchor width, planned {rng[0]}-{rng[1]}: "
                                "wrong size, regenerate (never resize by hand)")
    cmp_ = os.path.join(build, "qa", "PRODUCT-COMPARE.jpg")
    frames = [resolve(build, s["frame"]) for s in shots if s.get("frame") and os.path.isfile(resolve(build, s["frame"]))]
    if not os.path.isfile(cmp_):
        errs.append("no qa/PRODUCT-COMPARE.jpg: run scripts/pipeline/compare_sheet.py <build> (every frame's product beside "
                    "the real product, same size) and show it to the owner with the frame sheet")
    elif frames and os.path.getmtime(cmp_) < max(os.path.getmtime(f) for f in frames):
        errs.append("qa/PRODUCT-COMPARE.jpg is older than a frame: re-run scripts/pipeline/compare_sheet.py <build>")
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
    if sl.get("v2v"):
        go = st.get("owner_go") or {}
        for cid in sl.get("v2v_assemble") or []:
            if not any(k.startswith("v2v-pass") and k.endswith(":" + str(cid)) for k in go):
                errs.append(f"v2v: the owner has not approved clip {cid} ({V2V_KEYS_HELP})")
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


# ---------------------------------------------------------------- rules at the moment of use
# Owner 2026-12-23: "is rulebook a waste of time, since you read it in beginning, then during the work you never read
# it back and also forget it?" Each stage shows its own rules when it starts (advance, status, rules <stage>), and every
# guard refusal names the rule it enforces. Each entry: (rule in plain words, source doc, exact line from that doc).
# selftest checks every quote is in its doc word for word, like check_read does.
_C = "CLAUDE.md"
_CARD = "scripts/pipeline/CARD.md"
_PR = "scripts/pipeline/README.md"
_AD = "research/reference/video-team/adapters/README.md"
_PS = "research/reference/product-scale-consistency-2026-12.md"
_RF = "research/reference/real-face-reactions-2026-12.md"
_SD = "research/reference/seedance-prompt-method.md"
_CT = "research/reference/camera-and-transitions-2026-12.md"
_CI = "research/reference/cinematography-for-ai-ads-2026-12.md"
_RC = "research/reference/approved-recipes.json"
_IV = "research/reference/image-to-video-prompt-method.md"
_CD = "research/reference/short-form-caption-design.md"
_V2 = "scripts/pipeline/V2V-SWAP-PIPELINE.md"

STAGE_RULES = {
    "brief": [
        ("Replicate the reference 1:1: same shots, order, lengths, moves; nothing added", _C,
         "Same shots, order, durations and camera moves; add no shot, insert, extra reaction or end card it does not have."),
        ("Confirm the exact reference file before anything else", _C, "Confirm the exact reference file first."),
        ("No sharp real photo of this exact product variant: stop and tell the owner, spend nothing", _C,
         "check that a real, sharp reference of that exact product variant exists"),
        ("The product appears only where the story gives a reason", _C,
         "every shot with the panel must answer \"why is it here, in this person's hands, now?\""),
        ("Casting (gender, age, role) matches the caption pronouns", _C,
         "Check every person shot's gender, age and role against the caption pronouns"),
        ("Gift ads show family giving the gift, never the giftee alone", _C,
         "Relatives giving the gift and happy-family memories, never the giftee alone."),
        ("Captions form one chain: therefore or but between every two cards", _C,
         "between every two cards you must be able to say \"therefore\""),
    ],
    "read": [
        ("Re-read the prompt method, routing table and visual director before any batch", _C,
         "Before any generation batch, re-read the prompt method, the routing table and `05-visual-director.md`"),
        ("Route every job by the model routing table", _C, "Route each generation by the \"Model routing by task\" table"),
        ("Lock the product lines once per concept and paste them word for word", _C,
         "Per concept, one panel lock used word for word in every frame and clip prompt"),
        ("Size comes from images and is checked by numbers, not words", _PS,
         "Size is set by images and checked by numbers, not by words."),
        ("Never composite a separately generated product into a frame", _AD,
         "One generative pass for the first frame; never composite a separately generated product back in"),
    ],
    "plan": [
        ("Size: real size anchored to a body part or object in the same frame", _C,
         "real size anchored to the body (\"about as wide as his head\"; \"two and a half palms\" made it huge)"),
        ("Staging: a natural hold, never carried flat like a tray or posed at the camera", _C,
         "never carried flat like a tray"),
        ("One named camera move per shot (one move is not no move)", _SD,
         "One camera movement per shot does not mean no movement."),
        ("Hard cuts; at most one dissolve per ad, only at a time or memory jump", _CT,
         "No crossfade between ordinary scenes; one dissolve per ad, only at a time or memory jump, never in the hook window (E32)."),
        ("Light names an L1-L7 setup with its source, side and colour", _CI,
         "\"single soft daylight from a window at camera-right, cool overcast tone, deep shadow side, no fill, faint dust in the beam\""),
        ("Captions are full connected phrases, each over the shot that shows it", _C,
         "Each card plays over the shot that shows what it says"),
        ("Each shot gets the one emotion its beat needs; no stock sighs", _C,
         "Give each shot the one emotion its story beat needs"),
    ],
    "frames": [
        ("Swap key frames: same figure size against the head in every frame (record fig_head)", _V2,
         "**The figure is the same size in every key frame.*** Measure figure height against head height in each frame side"),
        ("Swap rooms are ordinary homes as a phone films them, never cinematic", _V2,
         "**The room is an ordinary home as a phone films it.*** Plain walls, everyday clutter, flat ceiling light, neutral white"),
        ("Swap key frames: nothing sharper than the source; match_quality.py before animating", _V2,
         "then run every frame through `match_quality.py` and animate its output"),
        ("Sample first: only the sample shot until the owner approves it", _CARD,
         "doing some sample first. stop generate all waste of money"),
        ("Every image job copies an owner-approved recipe (model, resolution, method)", _RC,
         "Every image job must copy one of these owner-approved jobs: same model, same or higher resolution, same method."),
        ("The product (or the size card) is Image 1", _PS,
         "Pass the matching card as the first reference in every frame and clip call"),
        ("The prompt carries the shot's size, staging and light lines word for word", _CARD,
         "image prompt must contain that shot's size, staging and light lines word for word"),
        ("Held figure: one generative pass with hand contact, never placed or pasted", _AD,
         "never composite a separately generated product back in (it reads pasted: flat light, no contact shadow)."),
        ("Size gate: product width / anchor width is measured against size_ratio", _CARD,
         "frames gate MEASURES product_box / anchor_box against \"size_ratio\""),
        ("Never paste the real design over a panel the model drew", _C, "Never paste the real design over a panel the model drew."),
        ("Real skin, no AI-perfect words", _CI, "Avoid \"flawless\", \"perfect skin\", \"airbrushed\", \"8k\", \"unreal engine\"."),
        ("Reactions: medium close-up, over-the-shoulder or profile, never wide", _RF,
         "use medium close-up for reactions, or over-the-shoulder / profile for restraint"),
        ("Max 2 retakes per image, then change the approach; all frames to the owner as one sheet", _C,
         "Max 2 retakes per image or clip, then change the approach."),
    ],
    "frames-go": [
        ("Only the owner's own words pass this gate", _C, "only the owner's words (`owner-go`) pass frames-go and review"),
        ("No self-check rounds or self-initiated retakes: the owner checks", _C,
         "No contact sheets, 2x crops or self-QA passes in between, and no self-initiated retakes: the owner checks and says what to fix."),
        ("What the owner looks for", _C,
         "product size vs heads, on-model, stray objects/limbs, hands, the caption's content visible"),
    ],
    "clips": [
        ("Key-frame beats: read the motion every 0.5 s (motion_read) and write the prompt from it", _V2,
         "**Read the motion every 0.5 s and write the prompt from it.***"),
        ("Clips only from approved frames", _C, "then clips only from approved frames"),
        ("Video always on BOTSD", _C, "\"always botsd for video\""),
        ("Product clips carry the exact stillness line", _CARD,
         "every product video prompt contains the exact stillness line (STILL_LINE)"),
        ("Video prompt: 20-50 words, one move, describe only what moves", _SD, "The prompt is still 20–50 words, one move"),
        ("Image-to-video: the frame already shows the product and text; the prompt says only what moves", _IV,
         "The prompt's only job is **what moves** — camera, one subtle action, lighting shift, timing."),
        ("Never write breaths or sighs into clip prompts", _C, "Never write breaths, sighs or \"breathes out\" into clip prompts"),
        ("Reactions start near neutral and build, never at the peak", _RF,
         "A clip must start at neutral or near-neutral and move toward the emotion; never start a clip at the apex."),
        ("Small emotion words only, with a negative boundary", _RF,
         "Write \"slight\", \"barely\", \"a few millimetres\", never \"deeply\", \"tears streaming\", \"sobbing\"."),
        ("Max 2 retakes per clip, then change the approach", _C, "Max 2 retakes per image or clip, then change the approach."),
    ],
    "edit": [
        ("Hard cuts; one dissolve at most, only at a time or memory jump", _CT,
         "No crossfade between ordinary scenes; one dissolve per ad, only at a time or memory jump, never in the hook window (E32)."),
        ("Each caption plays over the shot that shows what it says", _C, "Each card plays over the shot that shows what it says"),
        ("Captions sit in a safe zone per shot, never over a face or the product", _C,
         "Place each caption card per shot in one of two safe zones"),
        ("Caption text on a solid dark box, or an 8-12 px black outline drawn outside; never colour alone", _CD,
         "Text lives on a **fully-opaque dark box** (or, if boxless, a **8–12px black outline drawn outside**). Never color-only."),
        ("Real artwork only in the name close-up and the end card", _C,
         "The real artwork (`designs/*.png`) appears only in the name close-up and the end card."),
        ("Music is AI-generated; licence check is an owner manual pass", _C, "Ad music is always AI-generated"),
        ("Deliver a 9:16 and a 4:5 cut", _PR, "a 9:16 and a 4:5 cut exist"),
    ],
    "review": [
        ("Show the cuts by opening the cuts folder, not each video", _C,
         "shown by opening the cuts folder in Finder (`open <cuts folder>`), not by popping up each video"),
        ("Re-read the captions alone as one chain on the finished cut", _C,
         "Check this before any footage is made, and again on the finished cut."),
        ("Report cost and waste per concept", _C, "report each concept's cost and waste (`python3 scripts/waste_report.py <test-id>`)"),
        ("Never ask the owner to review clips one by one", _C, "Never end a turn asking the owner to review clips one by one."),
    ],
    "done": [],
}

# The rule behind each guard refusal tag: (rule, source doc, exact line). Printed at the end of every refusal.
GUARD_RULES = {
    "PIPELINE": ("image jobs only at frames, video jobs only at clips (after the owner's frame go)", _C,
                 "then clips only from approved frames"),
    "PIPELINE-SAMPLE": STAGE_RULES["frames"][0],
    "PIPELINE-RECIPE": STAGE_RULES["frames"][1],
    "PIPELINE-SIZECARD": ("held frames use the owner-approved size card as Image 1", _PS,
                          "Pass the matching card as the first reference in every frame and clip call"),
    "PIPELINE-SHOT": STAGE_RULES["read"][2],
    "PIPELINE-LOCK": STAGE_RULES["read"][2],
    "PIPELINE-REAL": STAGE_RULES["frames"][7],
    "PIPELINE-STILL": STAGE_RULES["clips"][2],
    "PIPELINE-REFS": ("every reference is listed in shotlist.json refs with what it shows", _CARD,
                      "guard: every reference must be in shotlist.json refs with what it shows"),
    "PIPELINE-HELD": STAGE_RULES["frames"][4],
    "PIPELINE-BASE": ("the product is Image 1, never only a side reference", _CARD,
                      "guard: Image 1 must be a ref with \"product\": true"),
    "PIPELINE-REFSIZE": ("references stay under 1.5 MB", _CARD, "refs over 1.5 MB refused"),
    "PIPELINE-SIGH": STAGE_RULES["clips"][5],
    "PIPELINE-ACTING": STAGE_RULES["clips"][7],
}
# Owner/human checks that stay out of the guard (no cheap script test): story reason for the product, casting vs
# pronouns, the therefore/but caption chain, the emotion per beat, one camera move in the prompt, 20-50 word video
# prompts (the required lock lines alone pass 50), caption over the matching picture, safe-zone placement, retake count.
SIGH_RE = re.compile(r"\b(sigh|sighs|sighing|sighed|breathes? out|exhales?|exhaling|deep breath)\b", re.I)
OVERACT_RE = re.compile(r"\b(deeply|tears streaming|sobbing|sobs|devastated|extremely|bursts? into tears|wailing)\b", re.I)
NEG_RE = re.compile(r"\bno\s+(grimace,\s*)?(no\s+)?(wide-open mouth,\s*)?(no\s+)?(sobbing|sobs|deep breath|sighs?|sighing)\b", re.I)


def rule_line(tag):
    r = GUARD_RULES.get(tag)
    return f" Rule: {r[0]} (source: {r[1]}: \"{r[2]}\")" if r else ""


def stage_rules_text(stage):
    rules = STAGE_RULES.get(stage) or []
    if not rules:
        return f"Rules for this stage ({stage}): none beyond the earlier stages."
    out = [f"Rules for this stage ({stage}):"]
    for i, (rule, doc, quote) in enumerate(rules, 1):
        out.append(f"  {i}. {rule}\n     source: {doc}: \"{quote}\"")
    return "\n".join(out)


def check_rule_sources():
    """Every STAGE_RULES / GUARD_RULES quote is in its doc word for word (same normalising as check_read)."""
    errs = []
    for stage, rules in list(STAGE_RULES.items()) + [("guard", list(GUARD_RULES.values()))]:
        for rule, doc, quote in rules:
            path = os.path.join(REPO, doc)
            if not os.path.isfile(path):
                errs.append(f"{stage}: source doc missing: {doc}")
            elif _norm(quote) not in _norm(open(path).read()):
                errs.append(f"{stage}: quote not found in {doc}: {quote[:60]!r}")
    return errs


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
    """Called by the generation guard for a PlenxAI/BOTSD/kie job file. Same answer as _guard_job, but every
    refusal ends with the rule it enforces and the doc line it comes from (owner 2026-12-23)."""
    inside, why = _guard_job(job_path, job)
    if why:
        m = re.match(r"^\[(PIPELINE[A-Z-]*)\]", why)
        why = why.rstrip() + (rule_line(m.group(1)) if m else "")
    return inside, why


# ---------------------------------------------------------------- video-to-video swaps
# scripts/pipeline/V2V-SWAP-PIPELINE.md. A build with shotlist "v2v": true replaces the person, figure or room of a real
# video. Owner 2026-12-23: "each step must have owner approve. cut, references, pass before putting all together".
V2V_KEYS_HELP = ("pipeline.py owner-go <build> \"<owner's words>\" --key v2v-cut | v2v-refs | v2v-pass1:<shot> | "
                 "v2v-pass2:<shot> | v2v-pass3:<shot>")
# Any negated phrase ("no film look", "never sharper") is not a request.
NEGATE_RE = re.compile(r"\b(no|never|without|not)\s+[^,.;:]*", re.I)
# Owner 2026-12-24 on PFN-TT-V2V: "the scene, color looking too cinematic, no normal home looking like that".
# A swap replaces a real phone video: the room is an ordinary home as a phone films it, never a styled set.
CINEMATIC_RE = re.compile(r"\b(cinematic|cosy|cozy|moody|golden[- ]hour|film look|amber|dramatic (light|lighting)|"
                          r"warm lamp light|candle ?lit|lamp-lit|atmospheric)\b", re.I)


def _media_width(f):
    """Pixel width of an image or video (ffprobe), or 0."""
    if not f or not os.path.isfile(f):
        return 0
    try:
        import subprocess
        out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width",
                              "-of", "csv=p=0", f], capture_output=True, text=True, timeout=20).stdout
        return int(out.strip().split()[0])
    except Exception:
        return 0


def v2v_gate(sl, st, job, is_video, sid, build=None):
    """Video-to-video swap builds (shotlist "v2v": true, scripts/pipeline/V2V-SWAP-PIPELINE.md): the owner approves
    the cut, the references, and every pass before the next step. Returns a refusal or None."""
    if not (sl or {}).get("v2v"):
        return None
    go = st.get("owner_go") or {}
    # Owner 2026-12-23: "the cut not a fix number ... must base on the actual video". Clips come from v2v_cuts.py,
    # and every swap job's "time" sits inside one of them (never across a cut or a dissolve).
    if build is not None:
        cf = os.path.join(build, "_build", "CUTS.json")
        if not os.path.isfile(cf):
            return ("[PIPELINE-V2V] no _build/CUTS.json: run /usr/local/bin/python3 scripts/pipeline/v2v_cuts.py <build> "
                    "and show qa/CUTS-SHEET.jpg to the owner")
        newscene = next((x for x in list(sl.get("shots") or []) + list(sl.get("tests") or [])
                         if isinstance(x, dict) and str(x.get("id")) == sid and x.get("new_scene")), None)
        if is_video and not newscene:  # a new scene (proof shot) is not cut from the source video
            clips = json.load(open(cf)).get("clips") or []
            shot = next((x for x in list(sl.get("shots") or []) + list(sl.get("tests") or [])
                         if isinstance(x, dict) and str(x.get("id")) == sid), {})
            t = shot.get("source_time") or shot.get("time") or []
            if len(t) != 2 or not any(c["time"][0] - 0.1 <= t[0] and t[1] <= c["time"][1] + 0.1 for c in clips):
                return (f"[PIPELINE-V2V] shot {sid} time {t} is not inside one clip of _build/CUTS.json "
                        f"({', '.join(c['id'] + ' ' + str(c['time']) for c in clips)}): cut only where the video cuts")
    if "v2v-cut" not in go:
        return ("[PIPELINE-V2V] the owner has not approved the cut (clip list and cut points). Show it, then: "
                + V2V_KEYS_HELP)
    if not is_video:
        return None
    if "v2v-refs" not in go:
        return ("[PIPELINE-V2V] the owner has not approved the references (portrait and figure). Show them as one sheet, "
                "then: " + V2V_KEYS_HELP)
    # A reference added after the owner's refs go (2026-12-23 background swap) needs a new go.
    if build is not None:
        try:
            at = time.mktime(time.strptime(str(go["v2v-refs"].get("at", "")), "%Y-%m-%d %H:%M")) + 60
        except Exception:
            at = 0
        for r in list(job.get("images") or [])[1:]:
            f = resolve(build, str(r).replace("@file:", ""))
            if at and os.path.isfile(f) and os.path.getmtime(f) > at and not f.endswith(".mp4"):
                return (f"[PIPELINE-V2V] {os.path.basename(f)} is newer than the owner's references go: show it, then a new "
                        "go: " + V2V_KEYS_HELP)
    # Owner 2026-12-23 ("what need to run? The clip from 0-12s done already?"): never pay again for time an
    # owner-approved clip (v2v-pass2) already covers; small leftovers are covered at assembly.
    allx = [x for x in list(sl.get("shots") or []) + list(sl.get("tests") or []) if isinstance(x, dict)]
    me = next((x for x in allx if str(x.get("id")) == sid), {})
    mt = me.get("source_time") or me.get("time") or []
    # A deliberate redo of covered time needs the owner's words: shot/test "redo": "owner-request: <words>".
    redo = re.match(r"^owner-request:\s*\S", str(me.get("redo", "")).strip())
    if len(mt) == 2 and mt[1] > mt[0] and not redo:
        for x in allx:
            xt = x.get("source_time") or x.get("time") or []
            if str(x.get("id")) != sid and f"v2v-pass2:{x.get('id')}" in go and len(xt) == 2:
                ov = max(0.0, min(mt[1], xt[1]) - max(mt[0], xt[0]))
                if ov >= 0.8 * (mt[1] - mt[0]):
                    return (f"[PIPELINE-V2V] {sid} {mt} is already {ov:.1f} s covered by the owner-approved clip "
                            f"{x.get('id')} {xt}: reuse it; cover the rest at assembly, no new pass")
    # Owner 2026-12-23: "the original quality low so image and background must have same quality". An image
    # reference wider than the source clip is sharper than the video: bring it down with match_quality.py first.
    if build is not None:
        src = resolve(build, str((list(job.get("images") or []) or [""])[0]).replace("@file:", ""))
        sw = _media_width(src)
        for r in list(job.get("images") or [])[1:]:
            f = resolve(build, str(r).replace("@file:", ""))
            iw = _media_width(f)
            if sw and iw and not f.endswith(".mp4") and iw > 1.1 * sw:
                return (f"[PIPELINE-V2V] {os.path.basename(f)} is {iw} px wide, the source clip {sw} px: a sharp reference "
                        "reads as pasted. Run /usr/local/bin/python3 scripts/pipeline/match_quality.py <source clip> <image> "
                        "<out.jpg> and use its output")
    p = str(job.get("pass", "")).strip()
    if not p.isdigit() or int(p) < 1:
        return ("[PIPELINE-V2V] a swap job names \"pass\": 1 (the person), 2 (the figure, on the approved pass 1), "
                "3+ (one more thing, e.g. the background, on the approved pass before it)")
    if int(p) > 1 and f"v2v-pass{int(p) - 1}:{sid}" not in go:
        return (f"[PIPELINE-V2V] pass {p} of {sid} runs only on an owner-approved pass {int(p) - 1}. Show it next to the "
                "reference, then: " + V2V_KEYS_HELP)
    return None


def keyframe_gate(sl, st, job, sid, build=None):
    """Key-frame method (V2V-SWAP-PIPELINE.md "Key-frame method"): a v2v video job animated from a start frame and an
    end frame (@image1 is an image, not the source clip). Refuses it unless the beat's motion was read from the source
    every 0.5 s, both frames are at the source video's quality, and the figure is the same size in both. None = ok."""
    if not (sl or {}).get("v2v"):
        return None
    imgs = [str(x).replace("@file:", "") for x in list(job.get("images") or [])]
    if not imgs or imgs[0].lower().endswith((".mp4", ".mov")):
        return None
    allx = [x for x in list(sl.get("shots") or []) + list(sl.get("tests") or []) if isinstance(x, dict)]
    me = next((x for x in allx if str(x.get("id")) == sid), {})
    if me.get("new_scene"):  # proof shot / new scene: no source motion to read
        return None
    # "source_time": where the beat sits in the source video when the edit timeline ("time") differs (a beat dropped).
    t = me.get("source_time") or me.get("time") or []
    # Owner 2026-12-24: a generic motion line was "mediocre"; the prompt written from the real 0.5 s motion read
    # was "good. Much better". The read is stored on the shot/test as "motion_read": [{"t": s, "does": "..."}].
    mr = [m for m in me.get("motion_read") or [] if isinstance(m, dict) and str(m.get("does", "")).strip()]
    ts = [float(m.get("t", -1)) for m in mr]
    if (len(t) != 2 or len(ts) < 2 or ts != sorted(ts) or ts[0] > t[0] + 0.55 or ts[-1] < t[1] - 0.55
            or max(b - a for a, b in zip(ts, ts[1:])) > 0.55):
        return (f"[PIPELINE-KEYFRAME] {sid}: write \"motion_read\" on the shot/test first: what the person does every "
                f"0.5 s across {t} from source frames, [{{\"t\": 24.0, \"does\": \"...\"}}, ...]; the prompt follows it beat by beat")
    if build is not None:
        sw = _media_width(resolve(build, str(st.get("ref") or "")))
        # Owner 2026-12-27 (PFN-C02 B5): frames brought down to a 576 px source made the figure "oddly blur and
        # distorted, quality too low for normal phone camera"; a build may name a wider clip-frame width with the
        # owner's words: "clip_frame_width": {"px": 1080, "owner": "<words>"}.
        cfw = (sl or {}).get("clip_frame_width") or {}
        if isinstance(cfw, dict) and str(cfw.get("owner", "")).strip() and int(cfw.get("px", 0) or 0) > sw:
            sw = int(cfw["px"])
        for f in imgs:
            iw = _media_width(resolve(build, f))
            if sw and iw and iw > 1.1 * sw:
                return (f"[PIPELINE-KEYFRAME] {os.path.basename(f)} is {iw} px wide, the source video {sw} px: run "
                        "/usr/local/bin/python3 scripts/pipeline/match_quality.py <source> <frame> <out.jpg> and animate its output")
    # Owner 2026-12-24 on C01 clip 2: "sometimes the figure grow in size": key frames drawn at different figure sizes
    # make the video grow it between them. Each product frame records its measured figure height / head height.
    refs = {os.path.basename(str(r.get("file", ""))): r for r in sl.get("refs") or [] if isinstance(r, dict)}
    ratios = []
    for f in imgs:
        r = refs.get(os.path.basename(f), {})
        if r.get("product"):
            try:
                ratios.append(float(r["fig_head"]))
            except (KeyError, TypeError, ValueError):
                return (f"[PIPELINE-KEYFRAME] {os.path.basename(f)} shows the figure: measure its height against the head "
                        "in the frame and record it on its refs entry as \"fig_head\" (e.g. 0.65)")
    if len(ratios) == 2 and max(ratios) > 1.15 * min(ratios):
        return (f"[PIPELINE-KEYFRAME] the figure is {ratios[0]:.2f} x the head in the start frame and {ratios[1]:.2f} x in the "
                "end frame: the video will grow or shrink it. Fix the off frame with the other as the size reference")
    return None


def _guard_job(job_path, job):
    """Called by the generation guard for a PlenxAI/BOTSD job file.
    Returns (True, deny reason or None) when the job is under a pipeline build, (False, None) otherwise."""
    build, st = find_state(os.path.abspath(job_path))
    if not build:
        return False, None
    stage = st.get("stage")
    is_video = job.get("kind") != "image"
    # Product turntable (content-lab ADR 0006, the man-dog-bench sheet): one sd20minihd orbit of the front view, stills
    # picked as the other views. It makes references for frames, so it runs at "frames" on a plate marked
    # "turntable": true. Owner 2026-12-27: "just pick front then create a turnaround video then screnshot it".
    sl_t, _ = shotlist(build)
    tplate = next((x for x in (sl_t or {}).get("plates") or [] if isinstance(x, dict)
                   and str(x.get("id")) == str(job.get("shot", "")).strip() and x.get("turntable")), None)
    turntable = bool(is_video and tplate)
    if turntable and str(job.get("model", "")) != TURNTABLE_MODEL:
        return True, (f"[PIPELINE-TURNTABLE] a product turntable runs on {TURNTABLE_MODEL} (routing table: product angle "
                      f"views = Seedance 2.0 Mini orbit), not {job.get('model')}")
    # A swap reference clip (v1 grandma 2026-12-24: the 0-24 s person swap whose last frame was Image 3 of every key
    # frame) makes a reference for the frames, so it runs at "frames" too: a test marked "ref_clip": true. It still
    # passes every v2v gate (refs go, pass number, inside one CUTS clip). Owner 2026-12-27: "generate video and use frames".
    refclip = bool(is_video and (sl_t or {}).get("v2v") and any(
        isinstance(x, dict) and str(x.get("id")) == str(job.get("shot", "")).strip() and x.get("ref_clip")
        for x in (sl_t or {}).get("tests") or []))
    need = IMAGE_STAGE if (turntable or refclip) else VIDEO_STAGE if is_video else IMAGE_STAGE
    if stage != need:
        return True, (f"[PIPELINE] {rel(build)} is at stage \"{stage}\"; {'video' if is_video else 'image'} jobs run only in "
                      f"\"{need}\". Run: python3 scripts/pipeline/pipeline.py status {rel(build)}")
    # Owner 2026-12-22: "why are you ignoring all the rules?" The prompt must carry the shot's locked lines verbatim,
    # so size and staging rules reach the model instead of staying in a doc.
    sl0, _ = shotlist(build)
    arm_b = (sl0 or {}).get("arm_b") or {}
    extra = arm_b.get("shots", []) if isinstance(arm_b, dict) else arm_b if isinstance(arm_b, list) else []
    # Plates (references made for later frames: cast portraits, figure plates, key frames) and owner-requested
    # tests ("tests": one-off jobs, never assembled) are checked like shots, their locked lines pasted word for word.
    extra = list(extra) + [x for x in list((sl0 or {}).get("plates") or []) + list((sl0 or {}).get("tests") or [])
                           if isinstance(x, dict)]
    shots0 = {str(x.get("id")): x for x in list((sl0 or {}).get("shots") or []) + list(extra) if isinstance(x, dict)}
    sid = str(job.get("shot", "")).strip()
    # A turntable is a product reference, not a swap of the source video: the swap gates do not apply to it.
    why = None if turntable else (v2v_gate(sl0, st, job, is_video, sid, build) or (is_video and keyframe_gate(sl0, st, job, sid, build)))
    if why:
        return True, why
    # Owner 2026-12-22: "doing some sample first. stop generate all waste of money". Until the owner approves the
    # sample (owner-go key "sample"), only the one shot named in shotlist.json "sample_shot" can be generated.
    if not (st.get("owner_go") or {}).get("sample"):
        samp = str((sl0 or {}).get("sample_shot", "")).strip()
        if not samp:
            return True, ("[PIPELINE-SAMPLE] name one \"sample_shot\" in shotlist.json; only that shot is generated until "
                          "the owner approves it: pipeline.py owner-go <build> \"<words>\" --key sample")
        if sid != samp:
            return True, (f"[PIPELINE-SAMPLE] only the sample shot {samp} can be generated before the owner approves it "
                          "(one sample, owner checks, then the rest)")
    # Owner 2026-12-22: "include all research and lessons from other products ... you did not add any rules to
    # prevent". Every image job copies an owner-approved recipe: same model, same or higher resolution, same method.
    if not is_video:
        try:
            book = json.load(open(os.path.join(REPO, "research", "reference", "approved-recipes.json")))["recipes"]
        except Exception:
            book = {}
        name = str(job.get("recipe", "")).strip()
        if name not in book:
            return True, ("[PIPELINE-RECIPE] image jobs must name \"recipe\": one of " + ", ".join(sorted(book))
                          + " (research/reference/approved-recipes.json: owner-approved jobs). Copy that job's model, "
                          "resolution and method; never invent a new method.")
        rec = book[name]
        try:
            rj = json.load(open(os.path.join(REPO, rec["job"])))
        except Exception:
            # 2026-12-27: after the PhotoFigure move the recipe jobs were missing and every model check was skipped.
            return True, (f"[PIPELINE-RECIPE] recipe {name}: its job file {rec.get('job')} is missing or unreadable; "
                          "fix the path in research/reference/approved-recipes.json")
        order = ["1k", "2k", "4k"]
        jres = str(job.get("resolution") or (job.get("input") or {}).get("resolution", "")).lower()
        rres = str(rj.get("resolution", "")).lower()
        if rj.get("model") and str(job.get("model", "")) != rj.get("model"):
            return True, f"[PIPELINE-RECIPE] recipe {name} uses model {rj.get('model')}, this job uses {job.get('model')}"
        # Owner 2027-01-02 ("OK 2K", BOTSD nano-banana-pro is fixed at 2K): a build may run a recipe at a lower
        # resolution only with shotlist "_res_override": {"res": "2k", "owner": "<owner's quoted words>"}.
        ro = (sl0 or {}).get("_res_override") or {}
        ro_ok = isinstance(ro, dict) and str(ro.get("res", "")).lower() == jres and '"' in str(ro.get("owner", ""))
        if rres in order and jres in order and order.index(jres) < order.index(rres) and not ro_ok:
            return True, f"[PIPELINE-RECIPE] recipe {name} runs at {rres}, this job at {jres}"
        if job.get("method") == "red-box" and rec.get("method") != "red-box":
            return True, f"[PIPELINE-RECIPE] recipe {name} is \"{rec.get('method')}\", not a placement pass: placed products read as pasted"
    if sid == "SIZE-CARD":
        # Concept-level size card (product-scale-consistency rule 1): GPT Image, the real product as Image 1,
        # hand contact, real skin and a named light. The owner approves it before any held frame uses it.
        p = _norm(str(job.get("prompt", ""))).lower()
        imgs = [os.path.basename(str(x).replace("@file:", "")) for x in list(job.get("images") or []) + list(job.get("reference_images") or [])]
        master = os.path.basename(str((sl0 or {}).get("product_master", "")))
        if job.get("kind") != "image" or "gpt-image" not in str(job.get("model", "")).lower():
            return True, "[PIPELINE-SIZECARD] the size card is an image job on a GPT Image model"
        if not imgs or imgs[0] != master:
            return True, f"[PIPELINE-SIZECARD] Image 1 of the size card must be the real product photo (product_master: {master})"
        for need in (HELD_LINE, SKIN_LINE):
            if _norm(need).lower() not in p:
                return True, f"[PIPELINE-SIZECARD] the size card prompt must contain word for word: \"{need}\""
        if not LIGHT_ID_RE.search(str(job.get("prompt", ""))):
            return True, "[PIPELINE-SIZECARD] the size card prompt must name a light setup (L1-L7 or #NNN)"
        return True, None
    if sid not in shots0:
        return True, (f"[PIPELINE-SHOT] the job needs \"shot\": one of {sorted(shots0)} (the shotlist.json shot it makes); "
                      "its locked size and staging lines must be in the prompt word for word")
    # Owner 2026-12-27 on PFN-C02-GM-EVERYDAY ("the figure size drifting across frames", "the size was correct already"):
    # key frames built on the approved look frame copied its composition and guessed pose and size; v1's frames, each an
    # edit of the real take's frame, held both. A swap key frame's Image 1 is a frame of the take (or an approved edit of
    # it) at this shot's time: its refs entry carries "source_t" (seconds in the source) inside the shot's source_time.
    me0 = shots0[sid]
    stime = me0.get("source_time")
    if (sl0 or {}).get("v2v") and not is_video and isinstance(stime, list) and len(stime) == 2:
        # The product photo stays Image 1 (CLAUDE.md "the exact product must already be in Image 1"); the take's frame
        # must be in the job too, so pose, framing and held size come from the footage, never from a look frame.
        names = [os.path.basename(str(x).replace("@file:", "")) for x in list(job.get("images") or [])
                 + list(job.get("reference_images") or []) + list((job.get("input") or {}).get("image_input") or [])]
        rmap = {os.path.basename(str(r.get("file", ""))): r for r in (sl0 or {}).get("refs") or [] if isinstance(r, dict)}
        def _t(n):
            try:
                return float(rmap.get(n, {}).get("source_t"))
            except (TypeError, ValueError):
                return None
        if not any(_t(n) is not None and stime[0] - 0.1 <= _t(n) <= stime[1] + 0.1 for n in names):
            return True, (f"[PIPELINE-KEYBASE] shot {sid}: the job needs a frame of the source take at {stime[0]}-{stime[1]} s "
                          "(or an approved edit of one), its refs entry marked \"source_t\": <seconds>. Pose, framing and held "
                          "size come from it; the product photo stays Image 1")
    # Owner 2026-12-31 (PF-RM-TT73882897-1v2): "why the fuck after animating the fucking table keep fucking flashing
    # into different table". Two separately made key frames differ in light and detail, so the clip morphs between them.
    # Outside the v1/generic template builds (their own gates), an end frame must be an edit of the start frame.
    # Storyboard method (owner 2027-01-02: "Generate a list of images in story and use 1 master command to animate
    # all"): each image is one named shot's reference ("Shot 2 @image2 ..."), not an end frame. Needs shotlist
    # "storyboard": {"owner": "<owner's quoted words>"} and a prompt that ties every image to its own shot.
    sb = (sl0 or {}).get("storyboard") or {}
    storyboard = (isinstance(sb, dict) and '"' in str(sb.get("owner", ""))
                  and bool(re.search(r"Shot\s*2\s*@image2\b", str(job.get("prompt", "")), re.I)))
    if is_video and not turntable and not storyboard and not (sl0 or {}).get("keyframe_swap") and not (sl0 or {}).get("keyframe_swap_generic"):
        imgs = [os.path.basename(str(x).replace("@file:", "")) for x in list(job.get("images") or [])]
        # A video-to-video edit (Image 1 is the source clip) keeps the real motion; its other images are references.
        if len(imgs) >= 2 and not imgs[0].lower().endswith((".mp4", ".mov", ".webm")):
            rmap = {os.path.basename(str(r.get("file", ""))): r for r in (sl0 or {}).get("refs") or [] if isinstance(r, dict)}
            if os.path.basename(str(rmap.get(imgs[1], {}).get("edit_of", ""))) != imgs[0]:
                return True, (f"[PIPELINE-ENDFRAME] the end frame {imgs[1]} must be an edit of the start frame {imgs[0]} "
                              "(its refs entry: \"edit_of\": \"<start frame>\"), or run the clip from the start frame alone. "
                              "Two separately made key frames make the room flash (owner 2026-12-31)")
    why = template_gate(sl0, job, sid, shots0[sid], is_video)
    if why:
        return True, why
    prompt_n = _norm(str(job.get("prompt", ""))).lower()
    # Owner 2026-12-22: "rules about lighting ... making the human look natural and most human, not AI idealistic human".
    bad = IDEAL_RE.search(prompt_n)
    if bad:
        return True, (f"[PIPELINE-REAL] \"{bad.group(0)}\" makes the AI-perfect look (cinematography-for-ai-ads 1.3): "
                      "remove it; use the skin realism line instead")
    # CLAUDE.md "Emotion varies with the beat; no stock sighs" and real-face-reactions rule 1: small emotion words only.
    # Negative boundaries ("no sobbing", "no sighs") are allowed.
    pos = NEG_RE.sub(" ", prompt_n)
    if (sl0 or {}).get("v2v") and not is_video and CINEMATIC_RE.search(NEGATE_RE.sub(" ", prompt_n)):
        return True, (f"[PIPELINE-HOME] \"{CINEMATIC_RE.search(NEGATE_RE.sub(' ', prompt_n)).group(0)}\": a swap room is an "
                      "ordinary home as a phone films it (flat ceiling light, neutral white balance, everyday clutter), never "
                      "a styled set. Owner 2026-12-24: \"no normal home looking like that\"")
    if is_video and SIGH_RE.search(pos):
        return True, (f"[PIPELINE-SIGH] \"{SIGH_RE.search(pos).group(0)}\" in a clip prompt: the model over-acts it into a visible "
                      "sigh every shot. Give the beat its one emotion instead")
    if OVERACT_RE.search(pos):
        return True, (f"[PIPELINE-ACTING] \"{OVERACT_RE.search(pos).group(0)}\" makes the model over-act: write \"slight\", "
                      "\"barely\", one small change, and a boundary like \"no grimace, no wide-open mouth, no sobbing\"")
    if shots0[sid].get("people") and not is_video and _norm(SKIN_LINE).lower() not in prompt_n:
        return True, (f"[PIPELINE-REAL] shot {sid} has people: the prompt must contain the skin realism line word for word: "
                      f"\"{SKIN_LINE}\"")
    # Image jobs carry all three lines. Video prompts stay 20-50 words and describe only what moves
    # (image-to-video-prompt-method), so they carry the staging line only: the frame already holds size and light.
    # Owner 2026-12-22: "must add command the figure stay exactly still, no moving, no expanding".
    if turntable and _norm(TURNTABLE_STILL_LINE).lower() not in prompt_n:
        return True, f"[PIPELINE-STILL] a product turntable prompt must contain word for word: \"{TURNTABLE_STILL_LINE}\""
    if is_video and not turntable and not str(shots0[sid].get("no_product", "")).strip() and _norm(STILL_LINE).lower() not in prompt_n:
        return True, (f"[PIPELINE-STILL] shot {sid} shows the product: the video prompt must contain word for word: \"{STILL_LINE}\"")
    for key in (("staging",) if is_video else ("size", "staging", "light")):
        line = _norm(str(shots0[sid].get(key, ""))).lower()
        if line and line not in prompt_n:
            return True, (f"[PIPELINE-LOCK] shot {sid} prompt does not contain its locked \"{key}\" line word for word: "
                          f"\"{shots0[sid].get(key)}\". Paste it into the prompt; change it in shotlist.json, not by hand.")
    refs = list(job.get("images") or []) + list(job.get("reference_images") or [])
    if refs:
        sl, _ = shotlist(build)
        listed = {os.path.basename(str(r.get("file", ""))) for r in (sl or {}).get("refs") or [] if isinstance(r, dict)}
        missing = [os.path.basename(str(r).replace("@file:", "")) for r in refs
                   if os.path.basename(str(r).replace("@file:", "")) not in listed]
        if missing:
            return True, ("[PIPELINE-REFS] reference(s) not in shotlist.json \"refs\": " + ", ".join(missing)
                          + ". Open each image, check it shows only what the shot needs, add {file, shows}.")
        prod = {os.path.basename(str(r.get("file", ""))): r.get("product") for r in (sl or {}).get("refs") or [] if isinstance(r, dict)}
        names = [os.path.basename(str(r).replace("@file:", "")) for r in refs]
        redbox = {os.path.basename(str(r.get("file", ""))) for r in (sl or {}).get("refs") or [] if isinstance(r, dict) and r.get("red_box")}
        # Documented red-box scale plate (adapters README): Image 1 = the scene with a red box drawn at the measured size,
        # Image 2 = the product plate. Allowed on Nano Banana Pro only, which follows Image 2 (flare does not).
        # Owner 2026-12-22: "all images with human holding figure, figure looking too fake, like pasting into image".
        # A placed product carries its own light and edges; never place a HELD product, generate the hold in one pass.
        if job.get("method") == "red-box" and HELD_RE.search(str(shots0[sid].get("staging", ""))):
            return True, (f"[PIPELINE-HELD] shot {sid} has the product in someone's hands: red-box placement reads as pasted. "
                          "Generate the hold in one pass with the product as Image 1 and the hand contact in the prompt: "
                          f"\"{HELD_LINE}\"")
        held = (not is_video and not str(shots0[sid].get("no_product", "")).strip()
                and HELD_RE.search(str(shots0[sid].get("staging", ""))))
        # Owner 2026-12-22: "why all other just fine, check the dog memorial, candle warmer lamp". What worked there
        # (product-scale-consistency-2026-12.md): GPT Image for held frames, an owner-approved size card as Image 1.
        # Owner 2026-12-22 (explicit: "do it"): jobs copying an owner-approved recipe keep that recipe's model.
        if held and job.get("recipe") not in ("held-figure-in-scene", "fix-edit-of-approved-frame") and "gpt-image" not in str(job.get("model", "")).lower():
            return True, (f"[PIPELINE-SIZECARD] shot {sid} is a held-product frame: use a GPT Image model (holds held size "
                          "best; Nano Banana Pro draws it bigger). product-scale-consistency-2026-12.md rule 5")
        if held and job.get("recipe") not in ("held-figure-in-scene", "fix-edit-of-approved-frame"):
            cards = {os.path.basename(str(r.get("file", ""))) for r in (sl0 or {}).get("refs") or [] if isinstance(r, dict) and r.get("size_card")}
            first = os.path.basename(str((list(job.get("images") or []) + list(job.get("reference_images") or []) or [""])[0]).replace("@file:", ""))
            if first not in cards:
                return True, (f"[PIPELINE-SIZECARD] shot {sid}: Image 1 must be the owner-approved size card (a refs entry with "
                              "\"size_card\": true: the cast holding the real product at true size, medium shot, head and both "
                              "hands in frame). Build it first and get the owner's OK. product-scale-consistency rule 1-3")
        if held and _norm(HELD_LINE).lower() not in prompt_n:
            return True, f"[PIPELINE-HELD] shot {sid} is a held-product shot: the prompt must contain word for word: \"{HELD_LINE}\""
        red_ok = (job.get("method") == "red-box" and "nano-banana" in str(job.get("model", "")) and names[0] in redbox
                  and len(names) > 1 and prod.get(names[1]))
        if not is_video and not red_ok and any(prod.get(n) for n in names) and not prod.get(names[0]):
            return True, ("[PIPELINE-BASE] the product is only a side reference (image 2+); models ignore those and draw "
                          "a different product. Image 1 must be a ref with \"product\": true (an approved frame or plate "
                          "that already holds the exact product). Owner 2026-12-22: 'it not the same man any more'.")
        for r in refs:
            f = resolve(build, str(r).replace("@file:", ""))
            botsd_model = str(job.get("model", "")).startswith(("sd2", "gpt-image-2.5", "seedream-5.5"))
            if botsd_model and os.path.isfile(f) and os.path.getsize(f) > REF_MAX_BYTES:
                return True, (f"[PIPELINE-REFSIZE] {os.path.basename(f)} is {os.path.getsize(f)//1024} KB: BOTSD ignores big "
                              "references. Pass a <=1280 px JPEG copy (under 1.5 MB), listed in refs.")
    return True, None



# ---------------------------------------------------------------- v1 templates (key-frame swaps)
# Owner 2026-12-27 (PFN-C02-GM-EVERYDAY), after 23 invented steps against the approved v1 grandma build: "build it to
# official skills with check gate ... so your ass cannot invent no shit over and over again". A build with shotlist
# "keyframe_swap": true runs only jobs written by scripts/pipeline/kf_job.py from scripts/pipeline/kf_templates.json.
def template_gate(sl, job, sid, me, is_video):
    """None, or the refusal for a keyframe_swap job that is not v1's template word for word with the right images."""
    if (sl or {}).get("keyframe_swap_generic"):  # the generic clone's book, same gate (owner 2026-12-30)
        try:
            import kf_job_generic
        except ImportError:
            sys.path.insert(0, HERE)
            import kf_job_generic
        why = kf_job_generic.check_job(sl, job, me)
        return f"[PIPELINE-TEMPLATE] {why} (keyframe-swap-generic)" if why else None
    if not (sl or {}).get("keyframe_swap"):
        return None
    try:
        import kf_job
    except ImportError:
        sys.path.insert(0, HERE)
        import kf_job
    tid = str(job.get("template", "")).strip()
    slots = job.get("slots") or {}
    try:
        want = kf_job.render(tid, slots)
    except (ValueError, KeyError) as e:
        return f"[PIPELINE-TEMPLATE] {e}. Write the job with scripts/pipeline/kf_job.py (never by hand)"
    t = kf_job.book()["templates"][tid]
    if str(job.get("prompt", "")) != want:
        return (f"[PIPELINE-TEMPLATE] the prompt is not template {tid!r} rendered from its blanks: v1's text is fixed, only the "
                "blanks change. Write the job with scripts/pipeline/kf_job.py")
    if str(job.get("model", "")) != t["model"] or (job.get("kind") == "image") != (t["kind"] == "image"):
        return f"[PIPELINE-TEMPLATE] template {tid!r} runs on {t['model']} ({t['kind']}), not {job.get('model')}"
    for k, rule in t["slots"].items():
        if "locked" in rule and _norm(str(slots.get(k, ""))).rstrip(".") != _norm(str(me.get(rule["locked"], ""))).rstrip("."):
            return (f"[PIPELINE-TEMPLATE] blank {k!r} must be shot {sid}'s own {rule['locked']!r} line word for word "
                    f"(\"{me.get(rule['locked'], '')}\"); change it in shotlist.json, not in the job")
    imgs = [os.path.basename(str(x).replace("@file:", "")) for x in list(job.get("images") or [])
            + list(job.get("reference_images") or [])]
    roles = t["images"]
    if len(imgs) != len(roles):
        return f"[PIPELINE-TEMPLATE] template {tid!r} takes {len(roles)} images in this order: {roles}; the job has {len(imgs)}"
    refs = {os.path.basename(str(r.get("file", ""))): r for r in (sl or {}).get("refs") or [] if isinstance(r, dict)}
    for n, (f, role) in enumerate(zip(imgs, roles), 1):
        r = refs.get(f, {})
        if str(r.get("role", "")) not in kf_job.ROLE_OK[role]:
            return (f"[PIPELINE-TEMPLATE] Image {n} of {tid!r} must be a {role} ({kf_job.book()['roles'][role]}); "
                    f"{f} has role {r.get('role')!r} in refs")
        if role == "size_ref" and not str(r.get("owner_ok", "")).strip():
            return f"[PIPELINE-TEMPLATE] the size reference {f} needs \"owner_ok\": \"<the owner's words>\" on its refs entry"
    if tid == "clip":
        a, b = refs.get(imgs[0], {}), refs.get(imgs[1], {})
        if a.get("product") and b.get("product") and (not a.get("figure_angle") or a.get("figure_angle") != b.get("figure_angle")):
            return (f"[PIPELINE-TEMPLATE] start and end frames must show the figure at the same angle (refs \"figure_angle\": "
                    f"{a.get('figure_angle')!r} vs {b.get('figure_angle')!r}): a turned end frame makes it rotate by itself and "
                    "melt (owner 2026-12-27: 'the figure rotate itself and the dog image distorted (has 2 heads)')")
    return None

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
    print()
    print(stage_rules_text(st["stage"]))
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
    print()
    print(stage_rules_text(stage))
    if stage == "done":
        # A finished build's real motion reads and the prompts in its cut join the reaction library
        # (owner 2026-12-29). Best effort: a library error never blocks the pipeline.
        lib = os.path.join(os.path.dirname(HERE), "reactions", "reactions.py")
        r = subprocess.run([sys.executable, lib, "build"], capture_output=True, text=True)
        print("Reaction library: " + (r.stdout.strip().splitlines() or [r.stderr.strip()])[0])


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
    open(os.path.join(b, "room.png"), "w").write("x")
    st = {"build": b, "stage": "plan", "ref": "ref.mp4", "history": [], "owner_go": {}, "issues": []}
    json.dump(st, open(os.path.join(b, "PIPELINE.json"), "w"))
    sl = {"reference_shots": 2, "sample_shot": "S1", "refs": [{"file": "ok.png", "shows": "the product alone", "product": True},
                                         {"file": "room.png", "shows": "an empty room", "product": False}], "shots": [
        {"id": "S1", "source": "reference", "time": [0, 3], "what": "a", "camera": "#012 push", "light": "x",
         "size": "box about 10 cm, smaller than the hand",
         "join_in": "open", "join_out": "hard", "caption": {"text": "one two three four five six seven eight nine", "start": 0, "end": 1}},
        {"id": "S2", "source": "reference", "time": [3, 6], "what": "b", "camera": "locked: still", "light": "x",
         "join_in": "hard", "join_out": "end", "kind": "still",
         "staging": "the gift box stands upright facing the camera while he cries", "size": "big box"}]}
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    fails = []
    errs = check_plan(b, st)
    for want in ("9 words", "last shot: join_in", "never a still", "needs a camera move",
                 "shot S1: \"staging\" missing", "staging poses something toward the camera", "shot S2: \"size\" must give"):
        if not any(want in e for e in errs):
            fails.append(f"plan check missed: {want}")

    def run_guard(kind, refs, prompt=None):
        job = os.path.join(b, "_build", "job.json")
        json.dump({"kind": kind, "model": "nano-banana-pro", "shot": "S1", "recipe": "fix-edit-of-approved-frame",
                   "prompt": prompt or "Using Image 1 as the product reference, a hand rests on a table. box about 10 cm, smaller than the hand.",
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
    if "[PIPELINE-LOCK]" not in run_guard("image", ["ok.png"], prompt="Using Image 1 as the product, a big box."):
        fails.append("guard let a prompt through without the shot's locked size line")

    def run_turn(model, shot="TURN"):  # product turntable plate (content-lab ADR 0006) runs at frames
        job = os.path.join(b, "_build", "turn.json")
        json.dump({"model": model, "shot": shot, "seconds": 10, "ratio": "1:1", "prompt": "turntable", "images": ["@file:ok.png"]},
                  open(job, "w"))
        inp = json.dumps({"tool_name": "Bash", "cwd": tmp, "tool_input": {"command": f"python3 botsd.py run {job} o.mp4"}})
        return subprocess.run([sys.executable, guard], input=inp, capture_output=True, text=True).stdout
    sl["plates"] = [{"id": "TURN", "turntable": True, "staging": "on a turntable"}]
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    if "[PIPELINE] " not in run_turn(TURNTABLE_MODEL, shot="S1"):
        fails.append("guard let an ordinary video job run at stage frames")
    if "[PIPELINE-TURNTABLE]" not in run_turn("sd25hd"):
        fails.append("guard let a turntable run on a model other than the routed orbit model")
    if "[PIPELINE] " in run_turn(TURNTABLE_MODEL):
        fails.append("guard refused a product turntable plate at stage frames")
    sl["v2v"] = True
    sl["tests"] = [{"id": "RC", "ref_clip": True, "time": [0, 3]}]
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    if "[PIPELINE] " in run_turn("sd26", shot="RC"):
        fails.append("guard refused a v2v reference clip at stage frames")
    if "[PIPELINE-V2V]" not in run_turn("sd26", shot="RC"):
        fails.append("guard let a v2v reference clip skip the swap gates")
    sl.pop("v2v"); sl.pop("tests")
    del sl["plates"]
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    # Swap key frames: Image 1 must be a frame of the take at the shot's time (owner 2026-12-27, grandma rebuild).
    json.dump({"clips": [{"id": "C1", "time": [0, 6]}]}, open(os.path.join(b, "_build", "CUTS.json"), "w"))
    st["owner_go"] = {"v2v-cut": {"at": "2026-12-27 10:00", "words": "x"}, "sample": {"at": "2026-12-27 10:00", "words": "x"}}
    json.dump(st, open(os.path.join(b, "PIPELINE.json"), "w"))
    sl["v2v"] = True
    sl["shots"][0]["source_time"] = [0, 3]
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    if "[PIPELINE-KEYBASE]" not in run_guard("image", ["ok.png"]):
        fails.append("guard let a swap key frame through whose Image 1 is not a frame of the take")
    sl["refs"][0]["source_t"] = 1.0
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    if "[PIPELINE-KEYBASE]" in run_guard("image", ["ok.png"]):
        fails.append("guard refused a swap key frame built on the take's frame at the shot's time")
    for k in ("v2v",):
        sl.pop(k, None)
    sl["shots"][0].pop("source_time", None)
    sl["refs"][0].pop("source_t", None)
    st["owner_go"] = {}
    json.dump(st, open(os.path.join(b, "PIPELINE.json"), "w"))
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    def run_kie(prompt=None):  # kie_run.py job: prompt and refs sit inside "input" (owner chose kie.ai 2026-12-22)
        job = os.path.join(b, "_build", "kie-job.json")
        json.dump({"kind": "image", "model": "nano-banana-pro", "shot": "S1", "recipe": "fix-edit-of-approved-frame", "input": {
            "prompt": prompt or "Using Image 1 as the product reference, a hand rests on a table. box about 10 cm, smaller than the hand.",
            "image_input": ["@file:ok.png"], "aspect_ratio": "9:16", "resolution": "4K"}}, open(job, "w"))
        inp = json.dumps({"tool_name": "Bash", "cwd": tmp, "tool_input": {"command": f"python3 scripts/kie_run.py run {job} o.png"}})
        return subprocess.run([sys.executable, guard], input=inp, capture_output=True, text=True).stdout
    if "[PIPELINE" in run_kie() or "BLOCKED" in run_kie():
        fails.append("guard refused a valid kie_run.py image job at stage frames")
    if "[PIPELINE-LOCK]" not in run_kie(prompt="Using Image 1 as the product, a hand rests on a big box."):
        fails.append("guard let a kie_run.py job through without the shot's locked size line")
    if "[PIPELINE-REAL]" not in run_guard("image", ["ok.png"], prompt="Image 1 product. box about 10 cm, smaller than the hand. x. flawless skin"):
        fails.append("guard let an AI-perfect word (flawless) through")
    if "[PIPELINE-BASE]" not in run_guard("image", ["room.png", "ok.png"]):
        fails.append("guard let the product through as a side reference (image 2)")
    if "[PIPELINE" in run_guard("image", ["ok.png", "room.png"]):
        fails.append("guard refused a job with the product as image 1")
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
    outside_kie = os.path.join(tmp, "kie-outside.json")
    json.dump({"kind": "image", "model": "nano-banana-pro", "shot": "S1", "input": {"prompt": "x"}}, open(outside_kie, "w"))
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
        ("no PIPELINE.json: kie_run.py run job", f"python3 scripts/kie_run.py run {outside_kie} o.png", True),
        ("(b) kie_run.py run without a job file", "python3 scripts/kie_run.py run o.png", True),
        ("(b) kie_run.py balance (read-only)", "python3 scripts/kie_run.py balance", False),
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
    # Rules at the moment of use (owner 2026-12-23): sources verbatim, status shows the stage rules, refusals quote them.
    fails += [f"rule source: {e}" for e in check_rule_sources()]
    for stg in STAGES[:-1]:
        if not (STAGE_RULES.get(stg)) and stg != "done":
            fails.append(f"no STAGE_RULES for {stg}")
    out = subprocess.run([sys.executable, os.path.abspath(__file__), "status", b], capture_output=True, text=True).stdout
    if "Rules for this stage (clips)" not in out:
        fails.append("status did not print the rules for the current stage")
    if "Rule:" not in run_guard("image", []) or "(source: " not in run_guard("image", []):
        fails.append("a guard refusal did not quote its rule and source")
    if "[PIPELINE-SIGH]" not in run_guard("video", [], prompt="She sighs and smiles at the figure."):
        fails.append("guard let a sigh into a clip prompt")
    if "[PIPELINE-ACTING]" not in run_guard("video", [], prompt="She looks down, tears streaming."):
        fails.append("guard let an over-acting word through")
    if "[PIPELINE-ACTING]" in run_guard("video", [], prompt="She looks down, a slight smile; no grimace, no wide-open mouth, no sobbing."):
        fails.append("guard refused a negative boundary (no sobbing)")
    sl2 = dict(sl, shots=[dict(sl["shots"][0], join_out="dissolve"), dict(sl["shots"][1], join_in="dissolve", join_out="dissolve"),
                          dict(sl["shots"][1], id="S3", time=[6, 9], join_in="dissolve")])
    json.dump(sl2, open(os.path.join(b, "shotlist.json"), "w"))
    if not any("2 dissolves" in e for e in check_plan(b, st)):
        fails.append("plan check missed two dissolves")
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    # Short READ (owner 2026-12-23): 2 verbatim quotes from each SHORT_READ_DOCS doc pass; with "new_kind" the full read is needed.
    def two_lines(doc):
        lines = [l.strip().lstrip("#>-*| ").strip() for l in open(os.path.join(REPO, doc)).read().splitlines()]
        lines = [l for l in lines if len(l) >= 40 and "`" not in l and _norm(l) in _norm(open(os.path.join(REPO, doc)).read())]
        return lines[:2]
    open(os.path.join(b, "READ.md"), "w").write("".join(
        f"## {d}\n" + "".join(f"> {q}\n" for q in two_lines(d)) + "applies: test\n\n" for d in SHORT_READ_DOCS))
    if check_read(b, st):
        fails.append(f"short READ.md failed without new_kind: {check_read(b, st)[:1]}")
    json.dump(dict(sl, new_kind="a new product type"), open(os.path.join(b, "shotlist.json"), "w"))
    if not check_read(b, st):
        fails.append("short READ.md passed although shotlist.json declares new_kind (full read required)")
    json.dump(sl, open(os.path.join(b, "shotlist.json"), "w"))
    if "-v" in sys.argv:
        print("\n".join(rows))
    if fails:
        print("SELFTEST FAILED:\n  " + "\n  ".join(fails))
        sys.exit(1)
    # v2v owner gates
    vsl = {"v2v": True, "tests": [{"id": "L", "time": [0, 4]}]}
    vst = {"owner_go": {}}
    vjob = {"pass": 2}
    assert "cut" in (v2v_gate(vsl, vst, vjob, True, "L") or ""), "v2v: job ran before the cut was approved"
    vst["owner_go"]["v2v-cut"] = {"at": "2026-12-24 10:00"}
    assert v2v_gate(vsl, vst, {}, False, "L") is None, "v2v: image job refused after the cut go"
    assert "references" in (v2v_gate(vsl, vst, vjob, True, "L") or ""), "v2v: video ran before the refs go"
    vst["owner_go"]["v2v-refs"] = {"at": "2026-12-24 10:00"}
    assert "pass" in (v2v_gate(vsl, vst, {}, True, "L") or ""), "v2v: video job without a pass number"
    assert "pass 2" in (v2v_gate(vsl, vst, vjob, True, "L") or ""), "v2v: pass 2 ran before pass 1 was approved"
    vst["owner_go"]["v2v-pass1:L"] = {"at": "2026-12-24 10:00"}
    assert v2v_gate(vsl, vst, vjob, True, "L") is None, "v2v: approved pass 2 refused"
    # Key-frame method: motion read, figure size match between start and end frame.
    ksl = {"v2v": True, "tests": [{"id": "K", "time": [0, 2]}],
           "refs": [{"file": "a.jpg", "product": True, "fig_head": 0.65}, {"file": "b.jpg", "product": True}]}
    kjob = {"images": ["@file:a.jpg", "@file:b.jpg"]}
    assert keyframe_gate(ksl, {}, {"images": ["@file:src.mp4", "@file:a.jpg"]}, "K") is None, "keyframe: a video edit was gated"
    assert "motion_read" in (keyframe_gate(ksl, {}, kjob, "K") or ""), "keyframe: animated without a motion read"
    ksl["tests"][0]["motion_read"] = [{"t": 0, "does": "x"}, {"t": 1.5, "does": "y"}]
    assert "motion_read" in (keyframe_gate(ksl, {}, kjob, "K") or ""), "keyframe: a 1.5 s gap passed as a 0.5 s read"
    ksl["tests"][0]["motion_read"] = [{"t": x / 2, "does": "x"} for x in range(5)]
    assert "fig_head" in (keyframe_gate(ksl, {}, kjob, "K") or ""), "keyframe: figure size not measured"
    ksl["refs"][1]["fig_head"] = 1.0
    assert "grow" in (keyframe_gate(ksl, {}, kjob, "K") or ""), "keyframe: 0.65 vs 1.0 figure size passed"
    ksl["refs"][1]["fig_head"] = 0.7
    assert keyframe_gate(ksl, {}, kjob, "K") is None, "keyframe: matched frames refused"
    # v1 templates (keyframe_swap builds): exact text, image roles, same figure angle at both ends of a clip.
    import kf_job
    tsl = {"keyframe_swap": True, "refs": [
        {"file": "s.jpg", "role": "keyframe_lowq", "product": True, "figure_angle": "man-right"},
        {"file": "e.jpg", "role": "keyframe_lowq", "product": True, "figure_angle": "man-right"},
        {"file": "f.jpg", "role": "keyframe_lowq", "product": True, "figure_angle": "man-left"},
        {"file": "k.png", "role": "keyframe_fixed", "product": True}]}
    tme = {"staging": "she sits in the armchair with the figure, looking down at it"}
    tsl_slots = {"setup": tme["staging"], "motion": "She looks at it.", "Pos": "Her"}
    tjob = {"model": "sd25hd", "template": "clip", "slots": tsl_slots, "prompt": kf_job.render("clip", tsl_slots),
            "images": ["@file:s.jpg", "@file:e.jpg"]}
    assert template_gate(tsl, tjob, "C", tme, True) is None, "template: a v1 clip job was refused"
    assert "rendered" in (template_gate(tsl, dict(tjob, prompt=tjob["prompt"] + " Also turn it."), "C", tme, True) or ""), \
        "template: an edited prompt passed"
    assert "same angle" in (template_gate(tsl, dict(tjob, images=["@file:s.jpg", "@file:f.jpg"]), "C", tme, True) or ""), \
        "template: a clip between two figure angles passed"
    assert "must be a" in (template_gate(tsl, dict(tjob, images=["@file:k.png", "@file:e.jpg"]), "C", tme, True) or ""), \
        "template: a wrong image role passed"
    # Quick-cut style (owner 2026-12-30): jump-cut lengths, hard cuts, one title, short end card, reveal at the end.
    qs = [{"id": "A", "time": [0, 3.0], "cut_lengths": [0.6, 0.5, 0.7, 0.6, 0.6], "join_in": "open", "join_out": "hard"},
          {"id": "R", "time": [3.0, 3.6], "cut_lengths": [0.6], "reveal": True, "join_in": "hard", "join_out": "end"}]
    qsl = {"style": "quick-cut", "title": {"text": "Gift idea ❤️", "place": "top centre"}, "end_card_s": 1.0}
    assert check_quick_cut(qsl, qs) == [], f"quick-cut: a good plan was refused: {check_quick_cut(qsl, qs)}"
    bad = [dict(qs[0], cut_lengths=[1.5, 1.5], join_out="dissolve"), dict(qs[1], join_in="dissolve")]
    qe = " | ".join(check_quick_cut(dict(qsl, end_card_s=3), bad))
    for want in ("1.50 s cut", "no dissolve", "median cut", "end_card_s"):
        assert want in qe, f"quick-cut: missed {want!r}: {qe}"
    # The generic clone's book gets the same gate (owner 2026-12-30).
    import kf_job_generic
    gsl = dict(tsl, keyframe_swap=False, keyframe_swap_generic=True)
    gjob = dict(tjob, prompt=kf_job_generic.render("clip", tsl_slots), template_book="generic")
    assert template_gate(gsl, gjob, "C", tme, True) is None, "generic template: a clip job was refused"
    assert "same angle" in (template_gate(gsl, dict(gjob, images=["@file:s.jpg", "@file:f.jpg"]), "C", tme, True) or ""), \
        "generic template: a clip between two figure angles passed"
    assert "rendered" in (template_gate(gsl, dict(gjob, prompt=gjob["prompt"] + " Also turn it."), "C", tme, True) or ""), \
        "generic template: an edited prompt passed"
    assert "alt model" in (template_gate(gsl, dict(gjob, model="seedance-2.5"), "C", tme, True) or ""), \
        "generic template: an alt video model passed without the owner's words"
    assert template_gate(gsl, dict(gjob, model="seedance-2.5", owner_model_ok="yes, run it on plenx"), "C", tme, True) is None, \
        "generic template: an owner-approved alt model was refused"
    try:
        kf_job.render("clip", dict(tsl_slots, motion="Keep Image 2 and turn it."))
        raise AssertionError("template: an instruction smuggled into a blank passed")
    except ValueError:
        pass
    assert BIG_SIZE_RE.search("about two thirds of her head height") and not BIG_SIZE_RE.search("about half the height of her face"), \
        "size: the too-big 'two thirds of her head' wording passed, or the approved line was refused"
    assert CINEMATIC_RE.search("a warm cosy living room") and not CINEMATIC_RE.search(NEGATE_RE.sub(" ", "plain walls, no film look")), \
        "home: cinematic room words not caught, or a negated one refused"
    print(f"ok: pipeline checks, guard stage/refs gating, v2v + key-frame gates, {len(rows)} bypass routes checked")


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    c = a[0]
    if c == "card":
        return cmd_card()
    if c == "selftest":
        return cmd_selftest()
    if c == "rules":
        if len(a) < 2 or a[1] not in STAGES:
            sys.exit("rules <stage>: one of " + ", ".join(STAGES))
        return print(stage_rules_text(a[1]))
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
    elif c == "owner-go" and len(a) >= 5 and a[3] == "--key" and a[4] == "sample":
        if len(a[2].split()) < 2:
            sys.exit("REFUSED: quote the owner's own words about the sample.")
        st = load(build)
        st.setdefault("owner_go", {})["sample"] = {"at": now(), "words": a[2]}
        save(build, st)
        print(f"Owner approved the sample for {rel(build)}: \"{a[2]}\". The other shots can now be generated.")
    elif c == "owner-go" and len(a) >= 5 and a[3] == "--key" and re.match(r"^v2v-(cut|refs|pass\d+:\S+)$", a[4]):
        if len(a[2].split()) < 2:
            sys.exit("REFUSED: quote the owner's own words.")
        st = load(build)
        st.setdefault("owner_go", {})[a[4]] = {"at": now(), "words": a[2]}
        save(build, st)
        print(f"Owner approved {a[4]} for {rel(build)}: \"{a[2]}\".")
    elif c == "owner-go" and len(a) >= 3 and "--key" not in a:
        cmd_owner_go(build, a[2])
    elif c == "back" and len(a) >= 4:
        cmd_back(build, a[2], a[3])
    elif c == "issue" and "--rule" in a and len(a) >= 5:
        cmd_issue(build, a[2], a[a.index("--rule") + 1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
