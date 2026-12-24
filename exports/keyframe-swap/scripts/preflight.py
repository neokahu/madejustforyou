#!/usr/bin/env python3
"""Preflight guard for the keyframe-swap skill: refuses a PlenxAI or BOTSD job that breaks a checkable rule,
before anything is sent or paid for.

  python3 preflight.py <job.json>      check one job file (exit 0 = ok, 2 = refused, reasons printed)
  python3 preflight.py --hook          Claude Code PreToolUse hook (reads the Bash call from stdin)

As a hook it watches every Bash call; when the call runs `plenx.py run <job>` or `botsd.py run <job>` it checks that job
file and blocks the call (exit 2, reasons to Claude) if a rule is broken. Install: see INSTALL.md.

What it checks (each from a real failure, see SKILL.md):
- model: images only nano-banana-pro (server business); video only sd25hd or sd26 (sd26hd returns the source unchanged);
- every job: "rules_checked" = the agent's one-line note of the look and staging rules it checked for this job;
- image prompts: "natural skin texture", "No text"; no AI-perfect words, no cinematic room words; a held figure needs the
  facing line (front toward the holder) and "fingers around its base", and its "product_ref" must be Image 1;
- clip prompts: "Shot 1:", the stillness line, a negative boundary ("no sobbing" / "no open mouth"), no sighs or
  over-acting words, at most 140 words;
- BOTSD references under 1.5 MB;
- key-frame beats (sd25hd with a start and an end frame): "beat": [start, end], "motion": a motion.json read every 0.5 s
  across the beat, both frames are match_quality.py outputs (-lowq), and "fig_head": [start, end] within 15 %
  (or "no_product": true).
Plain Python 3, no packages.
"""
import json, os, re, shlex, sys

MAX_REF = 1.5 * 1024 * 1024
STILL = "keeps exactly the same shape and size the whole time"
IDEAL = re.compile(r"\b(flawless|perfect skin|airbrushed|8k|unreal engine|hyperdetailed|ultra sharp|beautiful model|"
                   r"porcelain skin|smooth skin|glowing skin)\b", re.I)
CINEMATIC = re.compile(r"\b(cinematic|cosy|cozy|moody|golden[- ]hour|film look|amber|dramatic (light|lighting)|"
                       r"warm lamp light|candle ?lit|lamp-lit|atmospheric)\b", re.I)
OVERACT = re.compile(r"\b(sighs?|sighing|breath(es|ing)?|breathes out|sobbing|sobs|tears streaming|weeping|bawling|"
                     r"shoulders shaking|deeply|burst(s)? into tears|wailing)\b", re.I)
NEGATE = re.compile(r"\b(no|never|without|not)\s+[^,.;:]*", re.I)
HELD = re.compile(r"\b(holds?|holding|held|cupped|in (his|her|their|both) hands?)\b", re.I)
PRODUCT = re.compile(r"\b(figurine|figure|product)\b", re.I)


def path_of(ref, base):
    p = str(ref).replace("@file:", "")
    return p if os.path.isabs(p) else os.path.join(base, p)


def check(job, base):
    errs = []
    model = str(job.get("model", "")).lower()
    prompt = str(job.get("prompt", ""))
    low = prompt.lower()
    pos = NEGATE.sub(" ", low)
    is_image = job.get("kind") == "image"
    refs = list(job.get("reference_images") or []) + list(job.get("images") or [])
    botsd = model.startswith("sd2") or model.startswith(("gpt-image", "seedream"))

    if not str(job.get("rules_checked", "")).strip():
        errs.append("add \"rules_checked\": one line naming the look and staging rules you checked for this job "
                    "(SKILL.md 'Look and staging rules')")
    for r in refs:
        f = path_of(r, base)
        if not os.path.isfile(f):
            errs.append(f"reference not found: {f}")
        elif botsd and os.path.getsize(f) > MAX_REF:
            errs.append(f"{os.path.basename(f)} is {os.path.getsize(f) // 1024} KB: BOTSD ignores references over 1.5 MB "
                        "(≤1280 px JPEG for images, 576-720 px video)")

    if is_image:
        if model != "nano-banana-pro" or str(job.get("server", "")) != "business":
            errs.append(f"images run on nano-banana-pro, server business (this job: {model} {job.get('server', '')}). "
                        "Seedream changes the person every frame; flare ignores side references and size words")
        if "natural skin texture" not in low:
            errs.append("image prompt needs \"natural skin texture\" (real skin, not AI-perfect)")
        if "no text" not in low:
            errs.append("image prompt needs \"No text.\"")
        m = IDEAL.search(pos)
        if m:
            errs.append(f"\"{m.group(0)}\" makes the AI-perfect look; describe real skin instead (pores, wrinkles, uneven tone)")
        m = CINEMATIC.search(pos)
        if m:
            errs.append(f"\"{m.group(0)}\": the room is an ordinary home as a phone films it (flat light, neutral colours, clutter)")
        if PRODUCT.search(low) and HELD.search(low) and not job.get("no_product"):
            if "toward her face" not in low and "toward his face" not in low and "toward their face" not in low \
                    and "facing her" not in low and "facing him" not in low:
                errs.append("a held figure faces the person holding it, not the viewer: add e.g. \"turned at a side angle "
                            "with its front toward her face\"")
            if "fingers around its base" not in low:
                errs.append("a held figure needs \"fingers around its base, same light on hand and figurine\"")
            pr = job.get("product_ref")
            if not pr:
                errs.append("a job showing the product names \"product_ref\": the real product photo or an approved frame "
                            "that holds it (it must be Image 1)")
            elif refs and os.path.basename(path_of(refs[0], base)) != os.path.basename(str(pr)):
                errs.append(f"the product must be Image 1 (first reference); Image 1 is {os.path.basename(path_of(refs[0], base))}, "
                            f"product_ref is {os.path.basename(str(pr))}")
        return errs

    # video
    if model == "sd26hd":
        errs.append("sd26hd returns the source video unchanged (and charges): use sd26 for edits, sd25hd to animate frames")
    elif model not in ("sd25hd", "sd26"):
        errs.append(f"video runs on BOTSD sd25hd (animate key frames) or sd26 (video edit); this job: {model}")
    if model == "sd26":
        if not refs or not str(refs[0]).lower().endswith((".mp4", ".mov")):
            errs.append("an sd26 edit takes the source clip as @image1 (the first item in images)")
        return errs
    if not prompt.strip().startswith("Shot 1:"):
        errs.append("clip prompt starts with \"Shot 1: handheld phone, slight natural drift.\"")
    if STILL not in low and not job.get("no_product"):
        errs.append("clip prompt needs the stillness line: \"The figure itself keeps exactly the same shape and size the "
                    "whole time: no growing, no expanding, no morphing; it never moves by itself, only where the hands move it.\"")
    if "no sobbing" not in low and "no open mouth" not in low and "no grimace" not in low:
        errs.append("clip prompt needs a negative boundary: \"No sobbing, no open mouth beyond speaking.\"")
    m = OVERACT.search(pos)
    if m:
        errs.append(f"\"{m.group(0)}\" makes the model over-act; use small words (eyes wet, lips pressed, a slight smile)")
    if len(prompt.split()) > 140:
        errs.append(f"clip prompt is {len(prompt.split())} words; keep it under 140 (the motion read, beat by beat, no extras)")
    imgs = list(job.get("images") or [])
    if len(imgs) >= 2 and not str(imgs[0]).lower().endswith((".mp4", ".mov")):
        b = job.get("beat") or []
        if len(b) != 2:
            errs.append("a key-frame beat names \"beat\": [start s, end s] in the source video")
        mf = job.get("motion")
        if not mf or not os.path.isfile(path_of(mf, base)):
            errs.append("a key-frame beat names \"motion\": the motion.json read from the source every 0.5 s (step 3)")
        elif len(b) == 2:
            ts = sorted(float(x["t"]) for x in json.load(open(path_of(mf, base)))
                        if isinstance(x, dict) and str(x.get("does", "")).strip() and b[0] - 0.01 <= float(x["t"]) <= b[1] + 0.01)
            if len(ts) < 2 or ts[0] > b[0] + 0.55 or ts[-1] < b[1] - 0.55 or max(y - x for x, y in zip(ts, ts[1:])) > 0.55:
                errs.append(f"motion.json does not cover the beat {b} every 0.5 s: read the motion first, then write the prompt from it")
        for r in imgs[:2]:
            if "-lowq" not in os.path.basename(str(r)):
                errs.append(f"{os.path.basename(str(r))}: animate the match_quality.py output (*-lowq.jpg), never the clean frame")
        if not job.get("no_product"):
            fh = job.get("fig_head") or []
            if len(fh) != 2:
                errs.append("a key-frame beat names \"fig_head\": [start, end] = figure height / head height measured in "
                            "each frame (or \"no_product\": true)")
            elif max(fh) > 1.15 * min(fh):
                errs.append(f"the figure is {fh[0]}x the head in the start frame and {fh[1]}x in the end frame: it will grow "
                            "or shrink on screen. Fix the off frame first (edit it with the other as the size reference)")
    return errs


JOB_RE = re.compile(r"(plenx\.py|botsd\.py)\s+run\b")


def from_hook():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = str((data.get("tool_input") or {}).get("command", ""))
    if not JOB_RE.search(cmd):
        return 0
    try:
        words = shlex.split(cmd)
    except ValueError:
        words = cmd.split()
    jobs = [w for i, w in enumerate(words) if i > 0 and words[i - 1] == "run" and w.endswith(".json")]
    base = data.get("cwd") or os.getcwd()
    if not jobs:
        print("BLOCKED by keyframe-swap preflight: run one job file per call, e.g. python3 .../botsd.py run job.json out.mp4 "
              "(no heredoc or variable jobs, so the rules can be checked)", file=sys.stderr)
        return 2
    bad = []
    for j in jobs:
        f = j if os.path.isabs(j) else os.path.join(base, j)
        try:
            job = json.load(open(f))
        except Exception as e:
            bad.append(f"{j}: cannot read the job file ({e})")
            continue
        bad += [f"{os.path.basename(j)}: {e}" for e in check(job, base)]
    if bad:
        print("BLOCKED by keyframe-swap preflight (nothing sent, nothing paid). Fix the job, then run it again:\n- "
              + "\n- ".join(bad), file=sys.stderr)
        return 2
    return 0


def main():
    a = sys.argv[1:]
    if a and a[0] == "--hook":
        sys.exit(from_hook())
    if not a:
        sys.exit(__doc__)
    job = json.load(open(a[0]))
    errs = check(job, os.getcwd())
    if errs:
        print("REFUSED:\n- " + "\n- ".join(errs))
        sys.exit(2)
    print("ok")


if __name__ == "__main__":
    main()
