#!/usr/bin/env python3
"""
PreToolUse guard for AI image/video generation calls.

Blocks a generation whose prompt violates the documented prompt method, and names
the rule + the doc. Advisory rules were ignored three times on 2026-09-26; this is
the mechanical enforcement.

Docs enforced:
  research/reference/image-to-video-prompt-method.md   (THE ONE RULE, length, camera-first)
  research/reference/seedance-prompt-method.md          (named shots, one move, constraints)
  research/reference/ai-film-studio.md                  (scale anchor, best-of-N, draft first)

Routes covered: TopView, AtlasCloud and Unifically MCP tools, PlenxAI (plenx_run.py), BOTSD
(botsd.py run) and kie.ai (scripts/kie_run.py run, since 2026-12-22) job files, plus kie.ai through
Bash (the official kie-cli.mjs `run`, or curl to /api/v1/jobs/createTask). The kie
and Unifically routes were unguarded until 2026-11-27.

Since 2026-12-22 every paid call must also pass the pipeline gate (bash_gate / job_gate below):
no PIPELINE.json, wrong stage, raw API calls and MCP generation are refused with no override.
Prompt-method override (prompt rules only), ACK-<RULE> (e.g. ACK-LENGTH) in any of:
  - commandId (TopView), or anywhere in a Bash command (e.g. a trailing comment);
  - a one-shot file .claude/guard-ack (Unifically has no free-text field). It is
    deleted after the next generation call that goes through.
"""
import json, os, re, shlex, sys

GEN_TOOLS = (
    "submit_topview_canvas_generation_task",
    "seedance_2_video", "bytedance_seedance_video", "kling_video", "kling_v3_turbo_video",
    "veo31_video", "veo3_generate_video", "wan_video", "hailuo_video", "sora_video",
    "atlas_generate_video", "atlas_generate_image", "atlas_quick_generate",
    # image models — these were MISSING until 2026-09-26, so every kie.ai image
    # call went through unguarded, including the one that produced the
    # punched-through hand.
    "nano_banana", "nano_banana_pro_image", "nano_banana_edit",
    "gpt_image", "openai_4o_image", "seedream", "flux2_image",
    "google_imagen4", "ideogram_v3", "wan_image", "recraft",
    # AtlasCloud routes every image model through one generic tool and passes the
    # model id as a parameter, so the tool name alone cannot tell us which model.
    # MODEL_OF() below reads the model/param fields to recover it.
    "atlas_generate", "atlas_quick_generate",
    # Unifically MCP (added 2026-11-27). Its chat/audio/music tools are not guarded.
    "mcp__unifically__generate_video", "mcp__unifically__generate_image",
    "mcp__unifically__edit_video", "mcp__unifically__extend_video",
)

# kie.ai model ids, e.g. minimax-h3/image-to-video, bytedance/seedance-2-mini,
# nano-banana-pro. Music, speech and chat models are not guarded.
KIE_VIDEO = r"video|seedance|kling|veo|hailuo|sora|wan|runway|v2v|i2v|t2v|r2v"
KIE_IMAGE = r"image|banana|seedream|imagen|flux|ideogram|recraft|qwen|4o"

def kie_kind(model):
    m = (model or "").lower()
    if "video" in m:
        return "video"
    if re.search(KIE_IMAGE, m):
        return "image"
    if re.search(KIE_VIDEO, m):
        return "video"
    return None

def _read_json_arg(val, cwd):
    """An --input / -d value: inline JSON, @file, or "$(cat file)". None if unreadable."""
    val = val.strip()
    m = re.fullmatch(r"\$\(\s*cat\s+['\"]?([^'\"$`()]+?)['\"]?\s*\)", val)
    path = m.group(1) if m else (val[1:] if val.startswith("@") else None)
    try:
        if path:
            with open(os.path.join(cwd, os.path.expanduser(path))) as f:
                return json.load(f)
        if "$" in val or "`" in val:
            return None
        return json.loads(val)
    except Exception:
        return None

def _kie_calls(cmd, cwd):
    """Every kie generation call in a Bash command, as (model, input) or "UNREADABLE"."""
    is_run = re.search(r"kie-cli\.mjs\S*\s+run\b", cmd)
    is_curl = "jobs/createTask" in cmd and re.search(r"\bcurl\b", cmd)
    if not (is_run or is_curl):
        return []
    try:
        toks = shlex.split(cmd, posix=True)
    except ValueError:
        return ["UNREADABLE"]
    calls = []
    for i, t in enumerate(toks):
        if is_run and t.endswith("kie-cli.mjs") and i + 2 < len(toks) and toks[i + 1] == "run":
            model = toks[i + 2]
            if not kie_kind(model):
                continue
            flags = {}
            rest = toks[i + 3:]
            for j, a in enumerate(rest):
                if a.endswith("kie-cli.mjs"):
                    break  # the next call starts here
                if a.startswith("--"):
                    k, _, v = a[2:].partition("=")
                    if not v and j + 1 < len(rest):
                        v = rest[j + 1]
                    flags.setdefault(k, v)
            if "input" in flags:
                inp = _read_json_arg(flags["input"], cwd)
                calls.append((model, inp) if isinstance(inp, dict) else "UNREADABLE")
            elif "prompt" in flags and "$" not in flags["prompt"]:
                calls.append((model, {"prompt": flags["prompt"]}))
            else:
                calls.append("UNREADABLE")
        # curl ... /api/v1/jobs/createTask -d '{"model": ..., "input": {...}}'
        elif is_curl and t in ("-d", "--data", "--data-raw", "--data-binary") and i + 1 < len(toks):
            body = _read_json_arg(toks[i + 1], cwd)
            if not isinstance(body, dict):
                calls.append("UNREADABLE")
            elif kie_kind(body.get("model", "")):
                calls.append((body["model"], body.get("input") or {}))
    return calls

def _plenx_calls(cmd, cwd):
    """PlenxAI REST jobs run through scripts/plenx_run.py <job.json> (added 2026-12-01).
    The job file holds the prompt; "kind": "image" marks image jobs."""
    out = []
    # only a real job call (a .json job file follows), not prose that names the script, e.g. a commit message
    for m in re.finditer(r"plenx_run\.py\s+['\"]?([^\s'\"]+\.json)\b", cmd):
        try:
            with open(os.path.join(cwd, os.path.expanduser(m.group(1)))) as f:
                job = json.load(f)
        except Exception:
            out.append("UNREADABLE")
            continue
        model = "plenx:" + str(job.get("model", "")) + ("-image" if job.get("kind") == "image" else "-video")
        out.append((model, job))
    return out

def _botsd_calls(cmd, cwd):
    """BOTSD jobs run through the botsd skill: botsd.py run <job.json> <out> (added 2026-12-18:
    the K21 test clips went out on BOTSD unchecked). Same job-file shape as PlenxAI."""
    out = []
    for m in re.finditer(r"botsd\.py\s+run\s+['\"]?([^\s'\"]+\.json)\b", cmd):
        try:
            with open(os.path.join(cwd, os.path.expanduser(m.group(1)))) as f:
                job = json.load(f)
        except Exception:
            out.append("UNREADABLE")
            continue
        model = "botsd:" + str(job.get("model", "")) + ("-image" if job.get("kind") == "image" else "-video")
        out.append((model, job))
    return out

def _load_job(p, cwd):
    """A job file path from a command: relative to the hook cwd, else as given (absolute or repo-relative)."""
    for c in (os.path.join(cwd, os.path.expanduser(p)), os.path.expanduser(p), os.path.join(REPO, p)):
        if os.path.isfile(c):
            return os.path.abspath(c), json.load(open(c))
    raise FileNotFoundError(p)

def kie_job_view(job):
    """A kie_run.py job ({kind, model, shot, input:{...}}) in the shape the pipeline gate reads:
    prompt = input.prompt, images = every reference in input order (@file: paths and URLs)."""
    inp = job.get("input") if isinstance(job.get("input"), dict) else {}
    refs = []
    def walk(v):
        if isinstance(v, str) and (v.startswith("@file:") or v.startswith(("http://", "https://"))):
            refs.append(v)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
    for k, v in inp.items():
        if k != "prompt":
            walk(v)
    kind = job.get("kind") or kie_kind(job.get("model", "")) or "video"
    return dict(job, kind=kind, prompt=inp.get("prompt", ""), images=refs)

def _kie_run_calls(cmd, cwd):
    """kie.ai jobs run through scripts/kie_run.py run <job.json> <out> (added 2026-12-22: owner chose
    kie.ai Nano Banana Pro for images). The prompt sits in input.prompt."""
    out = []
    for m in re.finditer(r"kie_run\.py\s+run\s+['\"]?([^\s'\"]+\.json)\b", cmd):
        try:
            _, job = _load_job(m.group(1), cwd)
        except Exception:
            out.append("UNREADABLE")
            continue
        kind = kie_job_view(job)["kind"]
        model = "kie:" + str(job.get("model", "")) + ("-image" if kind == "image" else "-video")
        out.append((model, job.get("input") if isinstance(job.get("input"), dict) else {}))
    return out

# ---------------------------------------------------------------- pipeline gate (owner 2026-12-22)
# Every paid image/video call goes through a job file under a build that runs scripts/pipeline/pipeline.py,
# at the stage that allows it (images: "frames", videos: "clips"). No PIPELINE.json = refused.
# Owner: "Build a rigid pipeline, enforce all the steps ... stop making up your own stuff." There is no ACK.
HOSTS_KEYS = re.compile(r"botsd\.pro|plenxai\.com|api\.plenxai|api\.kie\.ai|atlascloud|unifically|"
                        r"BOTSDPRO_TOKEN|PLENXAI_API_KEY|KIE_API_KEY|ATLASCLOUD_API_KEY", re.I)
WRAPPER_NAMES = re.compile(r"plenx_run\.py|botsd\.py|plenx\.py|kie-cli\.mjs|kie_run\.py")
EXECUTOR = re.compile(r"(^|[\s;&|(`$])(curl|wget|python[0-9.]*|node|bash|sh|zsh|perl|ruby|deno|bun|eval|exec|osascript|http|xh|nc)(\s|$)")
GEN_MARK = re.compile(r"createTask|generat|submit|/run\b|\s-d\s|--data|\s-F\s|--form|-X\s*POST|\.post\(|\brun\(|\bcmd_run\b", re.I)
READ_ONLY = re.compile(r"balance|price|status|history|models|credit|account|recordInfo|maintenance", re.I)
# Repo files that only test the guard (they hold the strings on purpose).
GUARD_TEST_FILES = ("scripts/verify.sh", "research/scripts/generation-prompt-guard.py", "scripts/pipeline/pipeline.py")
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INIT = ("Every video build runs through scripts/pipeline/pipeline.py: "
        "python3 scripts/pipeline/pipeline.py init <build> --ref <video> | --original <script>, then status.")
# MCP generation tools have no job file, so they cannot be tied to a build stage: always refused.
MCP_GEN = re.compile(r"chatcut__(submit_image|submit_video|submit_video_remake|submit_avatar_video)$|"
                     r"atlascloud__atlas_(generate_image|generate_video|quick_generate)$|"
                     r"mcp__plenx__.*generat|mcp__unifically__(generate|edit|extend)_|"
                     r"submit_topview_canvas_generation_task|mcp__kie", re.I)

def _pipeline():
    import importlib.util
    spec = importlib.util.spec_from_file_location("pipeline", os.path.join(REPO, "scripts", "pipeline", "pipeline.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def job_gate(path, job, kind=None):
    """A job file about to be sent. Deny reason or None."""
    refs = list(job.get("images") or []) + list(job.get("reference_images") or [])
    # Known failure (adapters README): Seedream 5.5 ignores cast and product references (PFN-COUPLE-C0 2026-12-22).
    if "seedream" in str(job.get("model", "")).lower() and refs:
        return ("[GATE-SEEDREAM] seedream ignores character/product references (adapters README). "
                "Use gpt-image-2.5-flare (BOTSD) or nano-banana-pro (PlenxAI) for any frame with references.")
    if kind:
        job = dict(job, kind=kind)
    try:
        under, reason = _pipeline().guard_job(path, job)
    except Exception as e:
        return f"[PIPELINE] could not read the pipeline state ({e}). " + INIT
    if not under:
        return f"[PIPELINE] {os.path.relpath(path, REPO)} is not under a build with PIPELINE.json. " + INIT
    return reason

def _script_files(cmd, cwd):
    """.py/.sh/.mjs/.js files a Bash command runs, if they sit in the repo or a temp folder."""
    out = []
    for t in re.findall(r"[^\s'\"<>|;&()]+\.(?:py|sh|mjs|js|cjs)\b", cmd):
        p = os.path.abspath(os.path.join(cwd, os.path.expanduser(t)))
        real = os.path.realpath(p)
        if os.path.isfile(p) and (real.startswith(os.path.realpath(REPO)) or real.startswith(("/tmp", "/private/tmp", "/var/folders", "/private/var/folders"))):
            out.append(p)
    return out

def bash_gate(cmd, cwd):
    """Pipeline gate for a Bash command. Deny reason or None."""
    # 1. Allowed wrappers with a job file: plenx_run.py <job>, botsd.py run <job>, plenx.py run <job>.
    jobs = re.findall(r"(?:plenx_run\.py|botsd\.py\s+run|plenx\.py\s+run)\s+['\"]?([^\s'\"]+\.json)\b", cmd)
    for j in jobs:
        path = os.path.abspath(os.path.join(cwd, os.path.expanduser(j)))
        try:
            job = json.load(open(path))
        except Exception:
            return f"[PIPELINE] cannot read job file {j}."
        r = job_gate(path, job)
        if r:
            return r
    # kie_run.py run <job>: same gate, with the kie input mapped to prompt/images (kie_job_view).
    kie_jobs = re.findall(r"kie_run\.py\s+run\s+['\"]?([^\s'\"]+\.json)\b", cmd)
    for j in kie_jobs:
        try:
            path, job = _load_job(j, cwd)
        except Exception:
            return f"[PIPELINE] cannot read job file {j}."
        r = job_gate(path, kie_job_view(job))
        if r:
            return r
    if re.search(r"kie_run\.py\s+run\b", cmd) and not kie_jobs:
        return "[PIPELINE] kie_run.py run without a job file. One job file per call, under a pipeline build. " + INIT
    jobs = jobs + kie_jobs
    if re.search(r"plenx_run\.py\s+(?!.*\.json)|botsd\.py\s+run\b|plenx\.py\s+run\b", cmd) and not jobs:
        return "[PIPELINE] a generation wrapper without a job file. One job file per call, under a pipeline build. " + INIT
    # kie CLI / kie REST: allowed only with a job file under a pipeline build (kind from the model name).
    if re.search(r"kie-cli\.mjs\S*\s+run\b", cmd) or "jobs/createTask" in cmd:
        files = re.findall(r"[@\s'\"]([^\s'\"@$()]+\.json)\b", cmd)
        if not files:
            return "[PIPELINE] kie generation without a job file (--input \"$(cat job.json)\" or -d @job.json under a pipeline build). " + INIT
        for f in files:
            path = os.path.abspath(os.path.join(cwd, os.path.expanduser(f)))
            try:
                job = json.load(open(path))
            except Exception:
                return f"[PIPELINE] cannot read job file {f}."
            model = job.get("model") or (re.search(r"run\s+(\S+)", cmd) or [None, ""])[1]
            r = job_gate(path, job.get("input", job), kind=kie_kind(model) or "video")
            if r:
                return r
        return None
    if jobs:
        return None
    # 2. Raw API use: a host or key name with a program that can send it (curl, python -c, node ...).
    if HOSTS_KEYS.search(cmd) and EXECUTOR.search(cmd):
        if not (READ_ONLY.search(cmd) and not GEN_MARK.search(cmd)):
            return ("[PIPELINE] a raw call to a generation API (host or key name in the command). "
                    "Generate only through plenx_run.py / botsd.py run / kie_run.py run <job.json> under a pipeline build. " + INIT)
    # 3. A script file that holds a host, a key name or a wrapper call and generates.
    for f in _script_files(cmd, cwd):
        relp = os.path.relpath(os.path.realpath(f), os.path.realpath(REPO))
        if os.path.basename(f) in ("plenx_run.py", "botsd.py", "plenx.py", "kie-cli.mjs", "kie_run.py") or relp in GUARD_TEST_FILES:
            continue  # wrappers are handled above; read-only subcommands pass
        try:
            text = open(f, errors="ignore").read()
        except OSError:
            continue
        if (HOSTS_KEYS.search(text) or WRAPPER_NAMES.search(text)) and GEN_MARK.search(text):
            return (f"[PIPELINE] {f} calls a generation API or wrapper. Run one job file per command through "
                    "plenx_run.py / botsd.py run under a pipeline build, so each job is checked. " + INIT)
    return None

def kie_from_bash(cmd, cwd):
    """Find the kie or PlenxAI generation call in a Bash command.
    Returns None (no generation call), "UNREADABLE", "MULTI" (more than one
    call: only one per command can be checked), or (model, input dict)."""
    calls = _kie_calls(cmd, cwd) + _plenx_calls(cmd, cwd) + _botsd_calls(cmd, cwd) + _kie_run_calls(cmd, cwd)
    if not calls:
        return None
    if "UNREADABLE" in calls:
        return "UNREADABLE"
    if len(calls) > 1:
        return "MULTI"
    return calls[0]

# The three image models we have documented methods for.
GPT, NANO, SEED = "gpt-image", "nano-banana", "seedream"

def model_of(tool, ti):
    """Identify the image model from the tool name OR the model parameter
    (AtlasCloud/TopView pass it as a param: openai/gpt-image-2.5-flare/edit,
    bytedance/seedream-v4.7/edit, nano_banana2, gpt-image-2.5-flare ...)."""
    blob = " ".join(str(x) for x in (
        tool, ti.get("model", ""), ti.get("modelId", ""),
        (ti.get("parameters") or {}).get("model", ""))).lower()
    # Unifically generate_image defaults to Nano Banana Pro when no model is given.
    if tool.endswith("unifically__generate_image") and not ti.get("model"):
        return NANO
    if "nano_banana" in blob or "nano-banana" in blob:
        return NANO
    if "gpt-image" in blob or "gpt_image" in blob or "4o_image" in blob:
        return GPT
    if "seedream" in blob:
        return SEED
    return None
DOCS = "research/reference/image-to-video-prompt-method.md · seedance-prompt-method.md · ai-film-studio.md"

CAMERA = r"\b(push[- ]?in|pull[- ]?back|dolly|track(?:ing)?|pan(?:ning)?|tilt(?:ing)?|crane|arc|orbit|zoom|locked[- ]?off|fixed camera|static shot|handheld|wide shot|close[- ]?up|medium shot)\b"

def fail(rule, msg, fix):
    return f"[{rule}] {msg}\n    FIX: {fix}"

def deny(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason}}))
    sys.exit(0)

def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)

    tool = data.get("tool_name", "") or ""
    ti = data.get("tool_input", {}) or {}
    proj = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
    ack_file = os.path.join(proj, ".claude", "guard-ack")
    kind = None  # "video"/"image" when the route tells us directly

    if tool == "Bash":
        cmd = ti.get("command") or ""
        cwd = data.get("cwd") or proj
        found = kie_from_bash(cmd, cwd)
        g = bash_gate(cmd, cwd)
        if found is None:
            if g:
                deny(g)
            sys.exit(0)
        ack_text = cmd
        if found == "UNREADABLE":
            deny("BLOCKED: a kie.ai generation call whose prompt the guard cannot read.\n"
                 "[UNREADABLE] the prompt is built from a shell variable, a heredoc or a loop, so it "
                 "would go out unchecked.\n"
                 "    FIX: one call per prompt, with --input as inline JSON, --input \"$(cat file.json)\" "
                 "or curl -d @file.json, under a pipeline build. No override.")
        if found == "MULTI":
            deny("BLOCKED: more than one kie.ai generation call in one Bash command.\n"
                 "[MULTI] the guard checks one prompt per command, so the others would go out unchecked.\n"
                 "    FIX: one generation call per Bash command (run them as separate background "
                 "commands for parallel jobs).")
        if g:
            deny(g)
        model, inp = found
        kind = kie_kind(model)
        # Flatten to the MCP-style shape the rules below read.
        ti = dict(inp, model=model)
        tool = "kie-cli:" + model
    elif MCP_GEN.search(tool) or any(t in tool for t in GEN_TOOLS):
        deny("[PIPELINE] MCP generation tools are not allowed: they cannot be tied to a build stage. "
             "Write a job file under the build and run it through plenx_run.py or botsd.py run. " + INIT)
    else:
        sys.exit(0)

    try:
        with open(ack_file) as f:
            ack_text += " " + f.read()
        ack_from_file = True
    except OSError:
        ack_from_file = False

    # AtlasCloud nests the prompt inside "params" (found 2026-11-26: every Atlas call bypassed the guard).
    prompt = (ti.get("prompt") or (ti.get("params") or {}).get("prompt") or "").strip()
    if not prompt:
        sys.exit(0)

    task     = (ti.get("taskType") or "")
    media    = (ti.get("mediaType") or "")
    params   = ti.get("parameters") or {}
    res      = str(params.get("resolution", ti.get("resolution", "")))
    umodel   = str(ti.get("model") or "").lower()
    is_video = kind == "video" or (kind is None and (media == "video" or "video" in task or "video" in tool))
    # motion_control takes its motion from a reference VIDEO, not from prose shot
    # structure. Shot/camera rules do not apply; identity constraints still do.
    # Unifically edit/extend calls change or continue an EXISTING clip, so the
    # same exemption applies to them.
    is_motion_control = ("motion_control" in task or "motion-control" in umodel
                         or tool.endswith(("__edit_video", "__extend_video")))

    # v1 key-frame swap templates (scripts/pipeline/kf_templates.json): the pipeline guard checks the prompt is the
    # template word for word; rules the template is exempt from (the sd26 edit template's length and shot form) pass.
    tmpl_exempt = set()
    if ti.get("template"):
        try:
            _b = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                                             "scripts", "pipeline", "kf_templates.json")))
            tmpl_exempt = set(_b["templates"].get(str(ti["template"]), {}).get("prompt_rules_exempt", []))
        except Exception:
            tmpl_exempt = set()

    def acked(rule):
        return rule in tmpl_exempt or f"ACK-{rule}" in ack_text.upper()

    problems, warnings = [], []
    words = len(prompt.split())

    # --- universal -------------------------------------------------------
    # The 20-50 word guidance in image-to-video-prompt-method.md is for FREEFORM i2v.
    # The Seedance named-shot recipe is structurally longer and our best-measured
    # results are long: testE3 = 185 words -> hook3 14.90; testC3 similar. Applying the
    # short cap to structured prompts would have blocked both. So: strict cap when
    # unstructured, generous cap when the named-shot structure is present (that
    # structure is separately validated by SHOTS/ONEMOVE/OPENMOVE/CONSTRAINT).
    structured = bool(re.search(r"\bShot\s*1\b", prompt))
    # The 20-50 word guidance is from image-to-video-prompt-method.md and applies to
    # ANIMATING an existing image. Image GENERATION formulas are structurally longer
    # (GPT Image's background->subject->details->constraints; Nano Banana's
    # subject+action+location+composition+style) and Seedream's own limit is ~600 words.
    if not is_video:
        cap = 250
    else:
        cap = 220 if structured else 100
    if words > cap and not acked("LENGTH"):
        detail = ("a named-shot prompt may run long, but this exceeds even that budget"
                  if structured else
                  "'20-50 words. Tight wins; quality fragments past ~80-100 words.'")
        problems.append(fail("LENGTH",
            f"prompt is {words} words (cap {cap} for {'structured' if structured else 'freeform'}). {detail}",
            "cut to the camera move + ONE action + mood. Delete everything the reference image already shows."))

    # THE ONE RULE — re-describing the product
    caps = re.findall(r"\b[A-Z][A-Z'’]{2,}(?:\s+[A-Z][A-Z'’]{2,}){2,}", prompt)
    quoted = re.findall(r"[\"“]([^\"”]{100,})[\"”]", prompt)
    if (caps or quoted) and not acked("REDESCRIBE"):
        ev = (caps[0][:60] if caps else quoted[0][:60])
        problems.append(fail("REDESCRIBE",
            f"the prompt appears to reproduce the product's own printed text/design (e.g. \"{ev}...\"). "
            "THE ONE RULE: 'the image already defines the product, composition, and text. Never re-describe "
            "the product — it is the #1 cause of warping/morphing' and it makes the print outrank your pose.",
            "delete the product description entirely. Refer to it generically ('the blanket', 'the panel')."))

    soft = re.search(r"\b(reproduce|do not reword|re-?letter|original wording|original colours|original colors)\b", prompt, re.I)
    if soft and re.search(r"\b(text|wording|poem|letter|artwork|design|print(?:ed)?|names?)\b", prompt, re.I) and not acked("REDESCRIBE"):
        warnings.append(fail("REDESCRIBE-SOFT",
            "prompt instructs the model to reproduce the artwork/text.",
            "the reference already carries it; such instructions raise the print above the pose/action you actually want."))

    # --- image-specific (image-prompt-method.md) -------------------------
    if not is_video:
        neg = re.search(r"\b(only [^.,]{0,40}\b(show|shows|showing|visible)|no [a-z]+s? (?:are |is )?(?:visible|shown)|without (?:any )?[a-z]+)", prompt, re.I)
        if neg and not acked("NEGFRAME"):
            problems.append(fail("NEGFRAME",
                f"exclusionary framing: \"{neg.group(0)[:50]}\". Google: 'Use positive framing: describe what "
                "you want, not what you don't want.' This produced the punched-through hand in testD5a.",
                "say what IS there and where. 'Her right hand rests on the top edge near her collarbone, fingers visible.'"))
        limb = re.search(r"\b(hand|hands|arm|arms|fingers|palm)\b", prompt, re.I)
        if limb and not re.search(r"\b(rest(?:s|ing)?|hold(?:s|ing)?|touch(?:es|ing)?|grip|against|on top of|beside|behind|across|near|under|inside|around|toward)\b", prompt, re.I) and not acked("LIMB"):
            problems.append(fail("LIMB",
                "a limb is named but never located. THE LIMB RULE: every hand/arm gets a position AND a contact point.",
                "add where it is and what it touches."))
        mdl = model_of(tool, ti)
        has_ref = bool(ti.get("image_input") or ti.get("image_urls") or ti.get("inputs")
                       or ti.get("image_url") or ti.get("input_urls") or ti.get("reference_image_urls")
                       or re.search(r"@?\bImage\s*\d|reference image", prompt, re.I))
        is_edit = "edit" in (task or "").lower() or "edit" in tool.lower() or has_ref

        if mdl == GPT and is_edit and not acked("GPTTERSE"):
            flowery = re.search(r"\b(beautiful|beautifully|artistically|stunning|please|gorgeous|breathtaking|in order to|so that it (?:looks|feels))\b", prompt, re.I)
            if flowery:
                problems.append(fail("GPTTERSE",
                    f"GPT Image edit prompt contains prose (\"{flowery.group(0)}\"). OpenAI: write DIRECT "
                    "COMMANDS, be TERSE, no flowery language, no justifications.",
                    "'Change background to sunset beach. Keep subject unchanged.'"))

        if mdl == NANO and has_ref and not acked("NANOREL"):
            if not re.search(r"\b(using|use|combine|place|transform|blend|merge|apply|keep|replace|based on)\b", prompt, re.I):
                problems.append(fail("NANOREL",
                    "Nano Banana with references needs a RELATIONSHIP instruction. Google's formula is "
                    "[reference images] + [relationship instruction] + [new scenario].",
                    "start with a strong verb naming the operation: 'Using Image 1 as the texture, place ...'"))

        if mdl == SEED and re.search(r"\b(text|word|words|headline|caption|title|sign|label)\b", prompt, re.I) \
           and not re.search(r'"[^"]+"', prompt) and not acked("SEEDQUOTE"):
            warnings.append(fail("SEEDQUOTE",
                "Seedream renders text best when the exact string is wrapped in DOUBLE QUOTES.",
                'quote it, place it, keep it short: Design a poster with the title "ALTITUDE".'))

        if re.search(r"@?\bImage\s*\d|reference image", prompt, re.I) and not re.search(r"\bas [^.]{0,40}\b(character|style|pose|composition|background|texture|pattern|structure|colour|color)\b", prompt, re.I) and not acked("REFROLE"):
            warnings.append(fail("REFROLE",
                "a reference is used but given no role.",
                "'Use Image 1 as the pattern and texture reference.' Roles: character/style/pose/composition/background/texture."))

    # --- video-specific --------------------------------------------------
    if is_video and not is_motion_control:
        if not re.search(r"\bShot\s*1\b", prompt) and not acked("SHOTS"):
            problems.append(fail("SHOTS",
                "no named 'Shot 1'. The settled recipe is TWO named shots, each with its own single camera move.",
                "structure as 'Shot 1: <move>. ... Shot 2: <different move>. ...' — this also buys the cuts/s the gate needs."))

        if re.search(r"\b\d+\s*[-–]\s*\d+\s*(s|sec|seconds)\b", prompt) and not acked("TIMECODE"):
            problems.append(fail("TIMECODE",
                "prompt contains timecodes. Official: 'support for precise timing is unstable and may lead to abnormal generation results.'",
                "convert beat timings to named shots. Beat sheets are for us, not the model."))

        m = re.search(r"Shot\s*1\s*:(.*?)(?=Shot\s*2\s*:|$)", prompt, re.S|re.I)
        if m:
            s1 = m.group(1)
            moves = set(x.lower() for x in re.findall(CAMERA, s1, re.I))
            statics = {"locked-off","locked off","fixed camera","static shot"}
            if not moves and not acked("OPENMOVE"):
                problems.append(fail("OPENMOVE",
                    "Shot 1 has no camera move. Verified: a fixed opening shot dropped hook3 from 14.90 to 5.87.",
                    "give Shot 1 its own single move (slow push-in or smooth lateral track)."))
            elif moves and moves.issubset(statics) and not acked("OPENMOVE"):
                problems.append(fail("OPENMOVE",
                    "Shot 1 is static. Verified: a fixed opening dropped hook3 14.90 -> 5.87 with everything else identical.",
                    "give Shot 1 its own move. If this is a mid-film beat not measured by hook3, add ACK-OPENMOVE."))
            framing = {"wide shot","close-up","close up","medium shot"}
            real = moves - statics - framing
            if len(real) > 1 and not acked("ONEMOVE"):
                problems.append(fail("ONEMOVE",
                    f"Shot 1 has {len(real)} camera moves ({', '.join(sorted(real))}). Official: more 'will increase image instability.'",
                    "one move per shot. Move the second to Shot 2."))

    if is_video:
        if not re.search(r"(remain[s]? exactly|does not change|do not change|unchanged|stays? (seated|still|the same)|keeps its shape)", prompt, re.I) and not acked("CONSTRAINT"):
            problems.append(fail("CONSTRAINT",
                "no constraint pinning what must not change. 'Constraint words are very important. They can effectively avoid visual flaws, deformities, breakdowns.'",
                "add a constraint naming OUR failure mode (pose, geometry, identity, lettering) — not generic boilerplate."))

    # --- economy ---------------------------------------------------------
    if res in ("4K", "2160") and not acked("RES"):
        warnings.append(fail("RES",
            f"generating at {res} on what may be a first pass.",
            "doc: 'Draft 720p/2K to find the shot cheap, re-run the keeper at full res.'"))

    if not problems and ack_from_file:
        try:
            os.remove(ack_file)  # one-shot: spent on the call it let through
        except OSError:
            pass

    if not problems and not warnings:
        sys.exit(0)

    lines = []
    if problems:
        lines.append("BLOCKED — this generation prompt violates the documented prompt method.\n")
        lines += problems
    if warnings:
        lines.append("\nWarnings (not blocking):")
        lines += warnings
    lines.append(f"\nDocs: {DOCS}")
    lines.append("READ the relevant doc, rewrite the prompt, resubmit.")
    lines.append("Deliberate exception: add ACK-<RULE> to commandId (TopView) or the Bash command, "
                 "or write it to .claude/guard-ack (Unifically, one-shot), and say why in your message to the user.")
    reason = "\n".join(lines)

    if problems:
        deny(reason)
    else:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "additionalContext": reason}}))
    sys.exit(0)

if __name__ == "__main__":
    main()
