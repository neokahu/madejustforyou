#!/usr/bin/env python3
"""GENERIC CLONE of kf_job.py (owner 2026-12-28, PFN-C06: "make a copy of skill and if anything change change to cloned one.
do not change the official one"). Same rules, reads kf_templates_generic.json, adds optional extra people (noun2/look2,
noun3/look3 with images person2/person3) and the showcase_frame / showcase_clip templates. Jobs carry "template_book": "generic".
Builds using this set shotlist "keyframe_swap_generic": true (not "keyframe_swap"); since 2026-12-30 the pipeline guard
checks their jobs with check_job() below (prompt word for word, model, locked lines, image roles, size owner_ok, clip angle).

Write a key-frame swap job from v1's fixed templates: the only way to make a job in a build marked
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
BOOK = os.path.join(HERE, "kf_templates_generic.json")
ROLE_OK = {  # template image role -> refs roles that may fill it (any approved portrait fills any cast slot: order is per clip)
    "product": {"product"}, "source_frame": {"source_frame"}, "person": {"person"},
    "size_ref": {"keyframe", "keyframe_fixed"}, "keyframe": {"keyframe"}, "any_keyframe": {"keyframe", "keyframe_fixed"},
    "source_clip": {"source_clip"}, "cast": {"cast", "cast2", "cast3"}, "start_frame": {"keyframe_lowq"}, "end_frame": {"keyframe_lowq"},
    "photo": {"photo"}, "proof_start": {"keyframe", "keyframe_lowq"},
    "person2": {"person2"}, "person3": {"person3"}, "cast2": {"cast", "cast2", "cast3"}, "cast3": {"cast", "cast2", "cast3"},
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
    extra_roles, extra_sent, n = "", "", (4 if t["images"][:1] == ["product"] else 3)  # first extra person follows the first person image
    for i in (("2", "3") if "noun2" in spec else ()):  # optional extra people, in image order after the first person
        if vals.get("noun" + i) and vals.get("look" + i):
            extra_roles += f", Image {n} as the {vals['noun' + i]} to show"
            extra_sent += b["derived_text"]["people_sentence"].format(n=n, noun=vals["noun" + i], look=vals["look" + i])
            n += 1
        elif vals.get("noun" + i) or vals.get("look" + i):
            raise ValueError(f"template {tid}: noun{i} and look{i} go together")
    vals["more_people_roles"], vals["people_sentences"] = extra_roles, extra_sent
    vals["room_copy_sentence"] = ""
    if vals.get("room_copy"):  # the room comes from the person image (a frame of an approved swapped clip)
        if vals.get("room"):
            raise ValueError(f"template {tid}: room and room_copy are alternatives, pass one")
        pimg = 2 if t["images"][:1] == ["source_frame"] else 3
        vals["room_copy_sentence"] = b["derived_text"]["room_copy_sentence"].format(pos=vals.get("pos", "her"), pimg=pimg)
    d = b["derived_text"]
    for name, src in (t.get("derived") or {}).items():
        if vals.get(src):
            v = d[name]
            vals[name] = (v[vals[src]] if isinstance(v, dict) else v).format(**vals)  # dict: text per blank value
        else:
            vals[name] = "" if (name == "keep_scene" and vals.get("room_copy")) else d.get(name + "_default", "").format(**vals)
    return t["text"].format(**vals)


def wanted_images(t, slots):
    """The image roles a job of template t takes: optional personN/castN only when that person is in the prompt."""
    return [r.rstrip("?") for r in t["images"] if not r.endswith("?")
            or slots.get(("p" if r.startswith("cast") else "noun") + r.rstrip("?")[-1])]


def check_job(sl, job, me):
    """None, or why this generic-book job breaks the rules. Used by main() and by the pipeline guard
    (pipeline.py template_gate for shotlist "keyframe_swap_generic": true), so generic builds get the same gate as
    official ones (owner 2026-12-30: "update accordingly for more generic cases")."""
    tid = str(job.get("template", "")).strip()
    slots = job.get("slots") or {}
    try:
        want_prompt = render(tid, slots)
    except (ValueError, KeyError) as e:
        return f"{e}. Write the job with scripts/pipeline/kf_job_generic.py (never by hand)"
    t = book()["templates"][tid]
    if str(job.get("prompt", "")) != want_prompt:
        return f"the prompt is not template {tid!r} rendered from its blanks; write the job with kf_job_generic.py"
    if str(job.get("model", "")) != t["model"]:
        alt = str(job.get("model", "")) in t.get("alt_models", []) and str(job.get("owner_model_ok", "")).strip()
        if not alt:
            return (f"template {tid!r} runs on {t['model']}, not {job.get('model')} (an alt model {t.get('alt_models', [])} only "
                    "after BOTSD refuses, with \"owner_model_ok\": \"<owner's words>\" on the job)")
    norm = lambda x: re.sub(r"\s+", " ", str(x)).strip().rstrip(".").lower()
    for k, rule in t["slots"].items():
        if "locked" in rule and slots.get(k) and norm(slots.get(k)) != norm((me or {}).get(rule["locked"], "")):
            return f"blank {k!r} must be the shot's own {rule['locked']!r} line word for word; change it in shotlist.json"
    imgs = [os.path.basename(str(x).replace("@file:", "")) for x in list(job.get("images") or []) + list(job.get("reference_images") or [])]
    want = wanted_images(t, slots)
    if len(imgs) != len(want):
        return f"template {tid} takes {len(want)} images in this order: {want}; the job has {len(imgs)}"
    refs = {os.path.basename(str(r.get("file", ""))): r for r in (sl or {}).get("refs") or [] if isinstance(r, dict)}
    for n_, (f, role) in enumerate(zip(imgs, want), 1):
        r = refs.get(f, {})
        if str(r.get("role", "")) not in ROLE_OK[role]:
            return f"Image {n_} of {tid} must be a {role}; {f} has role {r.get('role')!r} in shotlist refs"
        if role == "size_ref" and not str(r.get("owner_ok", "")).strip():
            return f"the size reference {f} needs owner_ok on its refs entry"
    if tid == "clip":
        a, b = refs.get(imgs[0], {}), refs.get(imgs[1], {})
        if a.get("product") and b.get("product") and (not a.get("figure_angle") or a.get("figure_angle") != b.get("figure_angle")):
            return (f"start and end frames must show the figure at the same angle (refs figure_angle {a.get('figure_angle')!r} vs "
                    f"{b.get('figure_angle')!r}): a turned end frame makes it rotate and melt (owner 2026-12-27: 'has 2 heads')")
    return None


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
    want = wanted_images(t, slots)
    if len(images) != len(want):
        sys.exit(f"template {tid} takes {len(want)} images in this order: {want}; got {len(images)}")
    refs = {os.path.basename(str(r.get("file", ""))): r for r in sl.get("refs") or [] if isinstance(r, dict)}
    for n_, (f, role) in enumerate(zip(images, want), 1):
        r = refs.get(os.path.basename(f), {})
        if str(r.get("role", "")) not in ROLE_OK[role]:
            sys.exit(f"Image {n_} of {tid} must be a {role}; {os.path.basename(f)} has role {r.get('role')!r} in shotlist refs")
        if role == "size_ref" and not str(r.get("owner_ok", "")).strip():
            sys.exit(f"the size reference {os.path.basename(f)} needs owner_ok on its refs entry")
    job = {"kind": t["kind"], "model": t["model"], "shot": shot, "template": tid, "template_book": "generic", "slots": slots, "prompt": prompt}
    if t["kind"] == "image":
        job.update(server="business", resolution="4k", aspect_ratio=t.get("aspect_ratio", "9:16"),
                   recipe="held-figure-in-scene" if tid in ("keyframe", "keyframe_first", "keyframe_offered", "keyframe_placed", "keyframe_noproduct", "cast", "proof_frame", "showcase_frame") else "fix-edit-of-approved-frame",
                   reference_images=["@file:" + os.path.abspath(p) for p in images])
    else:
        job.update(seconds=seconds or 4, ratio="9:16", resolution="original", images=["@file:" + os.path.abspath(p) for p in images])
        if pss:
            job["pass"] = pss
    why = check_job(sl, dict(job, reference_images=job.get("reference_images"), images=job.get("images")), me)
    if why:
        sys.exit(why)
    json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
    print(f"wrote {out} ({tid}, {len(prompt.split())} words)")


if __name__ == "__main__":
    main()
