#!/usr/bin/env python3
"""Write a key-frame swap job from v1's fixed templates: the only way to make a job in a build marked
shotlist "keyframe_swap": true. The prompt is never written by hand.

  python3 scripts/pipeline/kf_job.py <build> <template> <shot> <out.json> \
      --slot name=value [--slot ...] --image <ref path> [--image ...] [--seconds N] [--pass N]
  python3 scripts/pipeline/kf_job.py list                 # templates, their blanks and image roles

Templates, blanks and image roles live in scripts/pipeline/kf_templates.json (v1's prompts word for word).
Slots marked "locked" are filled from the shot's own size/staging/light lines, never typed. The guard
(pipeline.py, PIPELINE-TEMPLATE) re-renders the prompt from "template" + "slots" and refuses any difference.
Owner 2026-12-27: "build it to official skills with check gate ... so your ass cannot invent no shit over and over again".
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(HERE, "kf_templates.json")
ROLE_OK = {  # template image role -> refs roles that may fill it
    "product": {"product"}, "source_frame": {"source_frame"}, "person": {"person"},
    "size_ref": {"keyframe", "keyframe_fixed"}, "keyframe": {"keyframe"}, "any_keyframe": {"keyframe", "keyframe_fixed"},
    "source_clip": {"source_clip"}, "cast": {"cast"}, "start_frame": {"keyframe_lowq"}, "end_frame": {"keyframe_lowq"},
    "photo": {"photo"}, "proof_start": {"keyframe", "keyframe_lowq"},
}
# Free blanks may not carry instructions about images or extra edits (the way invented steps got in).
SMUGGLE_RE = re.compile(r"(@?\bimage\s*\d|\bimage\b|\bkeep\b|\bchange\b|\breplace\b|\bmake it\b|\bturn it\b|\bignore\b)", re.I)


def book():
    return json.load(open(BOOK))


def render(tid, slots):
    """The prompt for template tid with these slots, or raise ValueError naming what is wrong."""
    b = book()
    t = b["templates"].get(tid)
    if not t:
        raise ValueError(f"unknown template {tid!r}: one of {sorted(b['templates'])}")
    spec = t["slots"]
    extra = sorted(set(slots) - set(spec))
    if extra:
        raise ValueError(f"template {tid}: no such blank(s) {extra}; blanks are {sorted(spec)}")
    vals = {}
    for k, rule in spec.items():
        v = str(slots.get(k, "")).strip()
        if not v:
            if rule.get("optional"):
                vals[k] = ""
                continue
            raise ValueError(f"template {tid}: blank {k!r} is required")
        if "enum" in rule and v not in rule["enum"]:
            raise ValueError(f"template {tid}: blank {k!r} must be one of {rule['enum']}, got {v!r}")
        if "max_words" in rule and len(v.split()) > rule["max_words"]:
            raise ValueError(f"template {tid}: blank {k!r} has {len(v.split())} words (max {rule['max_words']})")
        if "enum" not in rule and "locked" not in rule and SMUGGLE_RE.search(v):
            raise ValueError(f"template {tid}: blank {k!r} carries an instruction ({SMUGGLE_RE.search(v).group(0)!r}); "
                             "blanks describe, they never add edits or mention images")
        vals[k] = v.rstrip(".") if not rule.get("sentence") else (v[0].upper() + v[1:]).rstrip(".") + "."
    d = b["derived_text"]
    for name, src in (t.get("derived") or {}).items():
        if vals.get(src):
            vals[name] = d[name].format(**vals)
        else:
            vals[name] = d.get(name + "_default", "")
    return t["text"].format(**vals)


def main():
    a = sys.argv[1:]
    if a[:1] == ["list"]:
        for tid, t in book()["templates"].items():
            print(f"{tid}: {t['kind']} {t['model']}  blanks: {', '.join(t['slots'])}  images: {t['images']}  ({t['source']})")
        return
    if len(a) < 4:
        sys.exit(__doc__)
    build, tid, shot, out = a[0], a[1], a[2], a[3]
    slots, images, seconds, pss = {}, [], None, None
    i = 4
    while i < len(a):
        if a[i] == "--slot":
            k, _, v = a[i + 1].partition("=")
            slots[k] = v
        elif a[i] == "--image":
            images.append(a[i + 1])
        elif a[i] == "--seconds":
            seconds = int(a[i + 1])
        elif a[i] == "--pass":
            pss = int(a[i + 1])
        i += 2
    t = book()["templates"][tid]
    sl = json.load(open(os.path.join(build, "shotlist.json")))
    allx = {str(x.get("id")): x for x in list(sl.get("shots") or []) + list(sl.get("plates") or []) + list(sl.get("tests") or [])
            if isinstance(x, dict)}
    me = allx.get(shot)
    if me is None:
        sys.exit(f"no shot/plate/test {shot!r} in shotlist.json")
    for k, rule in t["slots"].items():  # locked blanks come from the shot's own lines, never typed
        if "locked" in rule:
            if k in slots:
                sys.exit(f"blank {k!r} is locked to the shot's {rule['locked']!r} line: do not pass it")
            slots[k] = me.get(rule["locked"], "")
    prompt = render(tid, slots)
    job = {"kind": t["kind"], "model": t["model"], "shot": shot, "template": tid, "slots": slots, "prompt": prompt}
    if t["kind"] == "image":
        job.update(server="business", resolution="4k", aspect_ratio=t.get("aspect_ratio", "9:16"),
                   recipe="held-figure-in-scene" if tid in ("keyframe", "keyframe_noproduct", "cast", "proof_frame") else "fix-edit-of-approved-frame",
                   reference_images=["@file:" + os.path.abspath(p) for p in images])
    else:
        job.update(seconds=seconds or 4, ratio="9:16", resolution="original", images=["@file:" + os.path.abspath(p) for p in images])
        if pss:
            job["pass"] = pss
    json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
    print(f"wrote {out} ({tid}, {len(prompt.split())} words)")


if __name__ == "__main__":
    main()
