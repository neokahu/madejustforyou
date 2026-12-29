#!/usr/bin/env python3
"""Reaction library: real reactions read from sample videos, and the clip prompts that played them.

Owner 2026-12-29: "For all reactions we learnt from sample videos, we should build a library for it, so if we
build a video independently we know what to prompt models to best realistic emotion/actions."

Every keyframe-swap build reads its source video every 0.5 s (shotlist.json shots[].motion_read: what a real
person actually does) and writes a clip prompt from it (_build/CLIP-<shot>*.json, slot "motion"). This tool
collects all of them from every build, tags each beat with an emotion and an action (vocab.json), marks which
take made a cut the owner approved, and writes:

  research/reference/reactions/library.json      every entry, machine-readable
  research/reference/reactions/REACTION-LIBRARY.md  by emotion: the rules, then real examples and their prompts

Usage:
  python3 scripts/reactions/reactions.py build                 # re-harvest all builds, rewrite both files
  python3 scripts/reactions/reactions.py find --emotion moved-tears [--action hand-to-mouth] [--text box]
  python3 scripts/reactions/reactions.py tags                  # list emotion and action tags

Run `build` after any build reaches review or done; new builds are picked up from BUILD_ROOTS on their own.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT_DIR = REPO / "research/reference/reactions"
VOCAB = OUT_DIR / "vocab.json"
BUILD_ROOTS = [
    Path.home() / "Desktop/projects-restored/photofigure/ads/builds",  # PhotoFigure hub
    REPO / "products",                                                  # MJ4U builds
]


def load_vocab() -> dict:
    return json.loads(VOCAB.read_text())


def tag_text(text: str, vocab: dict) -> tuple[list[str], list[str]]:
    """Emotion and action tags whose match phrases occur in text."""
    t = text.lower()
    emo = [k for k, v in vocab["emotions"].items() if any(m in t for m in v["match"])]
    act = [k for k, v in vocab["actions"].items() if any(m in t for m in v["match"])]
    return emo, act


def _json(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return {}


def _slots(job: dict) -> dict:
    s = job.get("slots") or {}
    return s if isinstance(s, dict) else {}


def _base(stem: str) -> str:
    """Take name without its retake and size suffixes: CLIP-CB3-r1, CLIP-CB3-1080 -> CLIP-CB3."""
    return re.sub(r"(-(r|v)\d+|-1080)+$", "", stem)


def harvest_build(bdir: Path, vocab: dict) -> list[dict]:
    """One entry per shot that has a real motion read or a clip prompt with a motion slot."""
    shotlist = _json(bdir / "shotlist.json")
    if not shotlist.get("shots"):
        return []
    pipe = _json(bdir / "PIPELINE.json")
    review = (pipe.get("owner_go") or {}).get("review")
    approved = bool(review) or pipe.get("stage") == "done"
    issues = pipe.get("issues") or []
    source_video = pipe.get("original") or pipe.get("ref") or shotlist.get("reference")
    build_dir = bdir / "_build"
    jobs = {p.stem: _json(p) for p in sorted(build_dir.glob("CLIP-*.json"))} if build_dir.is_dir() else {}
    cast = [(_slots(j).get("who") or "").strip() for p in sorted(build_dir.glob("CAST-*.json"))
            for j in [_json(p)]] if build_dir.is_dir() else []
    cast = [c for c in cast if c]
    # Clip names the cut scripts assemble: a clip made for a shot the owner later dropped (PFN-C02 B5: "use
    # B1-B3 only") is not in the cut, even though the shot still points at it.
    asm = " ".join(p.read_text(errors="ignore") for p in list(bdir.glob("*.py")) + list(build_dir.glob("CUTS*.json"))
                   if p.is_file()) if bdir.is_dir() else ""

    entries = []
    for shot in shotlist["shots"]:
        sid = str(shot.get("id"))
        beats = shot.get("motion_read") or []
        takes = []
        used = Path(str(shot.get("clip") or "")).stem
        for stem, job in jobs.items():
            # A take belongs to the shot by its "shot" field, its name, or the clip the shot uses
            # (PFN-C02 names clips CLIP-CB1 for shot B1).
            if not (job.get("shot") == sid or _base(stem) == f"CLIP-{sid}" or (used and _base(stem) == _base(used))):
                continue
            motion = _slots(job).get("motion")
            text = motion or job.get("prompt")
            if not text:
                continue
            takes.append({"job": stem, "model": job.get("model"), "motion": text, "full_prompt": not motion,
                          "setup": _slots(job).get("setup"), "used": False})
        # The take that made the clip the shot uses: the same name, else the job it is a retake of
        # (CLIP-CB3-r1.mp4 was a rerun of CLIP-CB3.json).
        names = [t["job"] for t in takes]
        pick = used if used in names else _base(used) if used and _base(used) in names else None
        for t in takes:
            t["used"] = t["job"] == pick
        if not beats and not takes:
            continue
        # Per-beat tags give the real sequence; the union gives the entry's tags.
        seq, emos, acts = [], set(), set()
        for b in beats:
            e, a = tag_text(b.get("does", ""), vocab)
            emos.update(e); acts.update(a)
            seq.append({"t": b.get("t"), "does": b.get("does"), "emotions": e, "actions": a})
        for tk in takes:
            e, a = tag_text(tk["motion"], vocab)
            emos.update(e); acts.update(a)
        used_any = any(t["used"] for t in takes) and (not asm or not used or f"{used}.mp4" in asm)
        verdict = ("in an owner-approved cut" if approved and used_any else
                   "used, cut not approved yet" if used_any else
                   "real read only (no clip used)" if beats else "prompt only")
        shot_issues = [i for i in issues if re.search(rf"\b{re.escape(sid)}\b", str(i.get("what", "")))]
        entries.append({
            "id": f"{bdir.name}/{sid}",
            "build": bdir.name,
            "build_path": str(bdir),
            "shot": sid,
            "what": shot.get("what"),
            "source_video": source_video if beats else None,
            "source_time": shot.get("source_time"),
            "cast": cast,
            "beats": seq,
            "emotions": sorted(emos),
            "actions": sorted(acts),
            "takes": takes,
            "verdict": verdict,
            "owner_review": review.get("words") if isinstance(review, dict) else None,
            "issues": [{"at": i.get("at"), "what": i.get("what"), "rule": i.get("rule")} for i in shot_issues],
        })
    return entries


def harvest(vocab: dict) -> list[dict]:
    seen, out = set(), []
    for root in BUILD_ROOTS:
        for f in sorted(glob.glob(str(root / "**/shotlist.json"), recursive=True)):
            bdir = Path(f).parent.resolve()
            if bdir in seen or "/_" in str(bdir.relative_to(root.resolve())) + "/":
                continue
            seen.add(bdir)
            out += harvest_build(bdir, vocab)
    return out


RANK = {"in an owner-approved cut": 0, "used, cut not approved yet": 1, "real read only (no clip used)": 2, "prompt only": 3}


def _sequence(e: dict) -> str:
    """Compressed beat-by-beat arc, e.g. 'quiet-attention > hand-to-mouth > moved-tears'."""
    arc = []
    for b in e["beats"]:
        tag = (b["actions"] or b["emotions"] or [None])[0]  # what the beat is mostly about
        if tag and (not arc or arc[-1] != tag):
            arc.append(tag)
    return " > ".join(arc)


def render_md(entries: list[dict], vocab: dict) -> str:
    L = ["# Reaction library", "",
         "Real reactions read every 0.5 s from the sample videos we remade, the clip prompt each became, and",
         "whether it made a cut the owner approved. Use it to write the `{motion}` slot of a clip prompt when a build",
         "has no source video to read. Generated by `scripts/reactions/reactions.py build`; do not edit by hand",
         "(tags live in `vocab.json`, rules in `real-face-reactions-2026-12.md`).", "",
         "How to use: pick the emotion, copy the real beat order (that is the acting), then start from the prompt of",
         "an approved take and change only the people, object and room. Keep the rules: build, never start at the",
         "apex; small amplitude; hand to mouth 1-2 s then down; one person peaks.", "",
         f"Entries: {len(entries)} shots from {len({e['build'] for e in entries})} builds. "
         f"In approved cuts: {sum(e['verdict'] == 'in an owner-approved cut' for e in entries)}.", ""]
    for key, emo in vocab["emotions"].items():
        rows = sorted([e for e in entries if key in e["emotions"]], key=lambda e: (RANK[e["verdict"]], e["id"]))
        L += [f"## {emo['label']} (`{key}`)", "",
              f"- Do: {emo['do']}",
              f"- Never write: {', '.join(emo['avoid'])}",
              f"- Rules and muscle detail: `{emo['doc']}`", ""]
        if not rows:
            L += ["No real example yet.", ""]
            continue
        for e in rows:
            L.append(f"### {e['id']} ({e['verdict']})")
            src = f"`{Path(e['source_video']).name}` at {e['source_time']}" if e["source_video"] else "no source video"
            L.append(f"- Source: {src}. Shot: {e['what'] or ''}")
            if e["beats"]:
                L.append(f"- Arc: {_sequence(e)}")
                L.append("- Real beats: " + "; ".join(f"{b['t']} {b['does']}" for b in e["beats"]))
            for tk in e["takes"]:
                mark = "USED" if tk["used"] else "not used"
                kind = "full prompt" if tk.get("full_prompt") else "motion line"
                L.append(f"- {kind} ({tk['model']}, {tk['job']}, {mark}): \"{tk['motion']}\"")
            for i in e["issues"]:
                L.append(f"- Problem {i['at']}: {i['what']} Rule: {i['rule']}")
            L.append("")
    L += ["## Actions index", ""]
    for key, act in vocab["actions"].items():
        ids = [e["id"] for e in sorted(entries, key=lambda e: RANK[e["verdict"]]) if key in e["actions"]]
        L.append(f"- **{act['label']}** (`{key}`): " + (", ".join(ids) if ids else "none yet"))
    return "\n".join(L) + "\n"


def cmd_build(_args) -> None:
    vocab = load_vocab()
    entries = harvest(vocab)
    (OUT_DIR / "library.json").write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n")
    (OUT_DIR / "REACTION-LIBRARY.md").write_text(render_md(entries, vocab))
    by = {}
    for e in entries:
        by[e["verdict"]] = by.get(e["verdict"], 0) + 1
    print(f"{len(entries)} entries from {len({e['build'] for e in entries})} builds: {by}")
    print(f"wrote {OUT_DIR / 'library.json'} and REACTION-LIBRARY.md")


def cmd_find(args) -> None:
    entries = json.loads((OUT_DIR / "library.json").read_text())
    hits = [e for e in entries
            if (not args.emotion or args.emotion in e["emotions"])
            and (not args.action or args.action in e["actions"])
            and (not args.text or args.text.lower() in json.dumps(e).lower())]
    for e in sorted(hits, key=lambda e: (RANK[e["verdict"]], e["id"]))[: args.limit]:
        print(f"== {e['id']}  [{e['verdict']}]  {e['what'] or ''}")
        if e["beats"]:
            print(f"   arc: {_sequence(e)}")
        for tk in e["takes"]:
            print(f"   {'USED' if tk['used'] else 'unused'} {tk['job']}: {tk['motion']}")
    if not hits:
        print("no match; see `tags`")


def cmd_tags(_args) -> None:
    v = load_vocab()
    print("emotions:", ", ".join(v["emotions"]))
    print("actions: ", ", ".join(v["actions"]))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build").set_defaults(fn=cmd_build)
    f = sub.add_parser("find")
    f.add_argument("--emotion"); f.add_argument("--action"); f.add_argument("--text")
    f.add_argument("--limit", type=int, default=8)
    f.set_defaults(fn=cmd_find)
    sub.add_parser("tags").set_defaults(fn=cmd_tags)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
