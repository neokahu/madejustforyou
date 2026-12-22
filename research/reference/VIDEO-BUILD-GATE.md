# Video build gate (owner 2026-12-22)

**Superseded the same day by `scripts/pipeline/` (owner: "Build a rigid pipeline, enforce all the steps").** The guard no longer reads GATE.md: a build without `PIPELINE.json` is refused. The lessons below still hold and are checked by the pipeline.

Every video build folder (the folder holding `_build/`, `frames/`, `clips/`) has a `GATE.md` copied from the template below.
The generation guard (`research/scripts/generation-prompt-guard.py`) finds the nearest `GATE.md` above a PlenxAI or BOTSD job file and:
- **refuses any image job** while a line without `[OWNER-GO]` is still `- [ ]`;
- **refuses any video job** while any line, including `[OWNER-GO]`, is still `- [ ]`.
No `GATE.md` = refused. Tick a box only when it is true, and write the answer on the line, not just the tick.

Why: owner 2026-12-22, PFN-FS-C0: built on the wrong reference, invented shots, unreadable captions, a dead-still end card and abrupt cuts into the last scene, all against docs that already existed: "build a gate before you do any video. What to read, what to follow. Stop inventing."

## Template (copy to `<build>/GATE.md`)

```
# GATE: <test id>

## 1. Reference and scope
- [ ] Reference file confirmed with the owner (path): 
- [ ] "Replicate" = the reference's shot list 1:1 (CLAUDE.md). Shot list copied below with time, shot, camera move; no shot added, none dropped. Every change forced by a rule is named here: 

## 2. Read before writing any prompt (write one line of what applies)
- [ ] research/reference/video-team/README.md §2a (caption speed, time on screen, words per ad, peak, end card): 
- [ ] research/reference/camera-and-transitions-2026-12.md (a) Rules, Decision table, Never: 
- [ ] research/reference/cinematography-for-ai-ads-2026-12.md 1.1-1.6 (light, angles, moves, transitions, gimmick guard): 
- [ ] research/reference/seedance-prompt-method.md + image-to-video-prompt-method.md: 
- [ ] research/reference/video-team/adapters/README.md (routing + known model behaviour): 
- [ ] Skills loaded: motion-prompt (one named #ID move per moving shot), botsd, plenxai: 

## 3. Plan (one row per shot, filled before any frame)
| Shot | Time | What (from the reference) | Camera move (#ID) or "locked: why" | Light (#ID) | Join in / out | Caption card (words, s, w/s) + zone |
|---|---|---|---|---|---|---|

- [ ] Every join planned: no hard cut into the last scene or the end card (dissolve 0.4-0.6 s, cut on action, or match cut); one dissolve per time jump only.
- [ ] End card / box shot is a lit scene with a named move, never a dead still.
- [ ] Product lock: true size anchored to a hand/head/object, held the way a person holds it (faces the holder), every detail of the product present (e.g. the bench).
- [ ] Captions pass §2a (≤8 words, ≤2.5 w/s, ≥0.5+0.33 s/word, ≤2.2 words per second of runtime, not over faces/product, not in the bottom 350 px).

## 4. Owner
- [ ] [OWNER-GO] All first frames shown to the owner as one labelled sheet and the owner said go (date, words): 
```

## Mechanical checks added 2026-12-22 (after the couple frames)
- `## Approved references` section required in every GATE.md: one line per reference image, `- file.png: what it shows` (opened and checked: shows only what the shot needs, e.g. "BOX-C2-empty.png: the window box, EMPTY, no figure"). The guard refuses any job that passes an unlisted image. Why: a box reference with the old man + dog figure inside put the wrong figure in the couple's box.
- Seedream (any route) with reference images is refused: it ignores cast and product references (adapters README). Use gpt-image-2.5-flare (BOTSD) or nano-banana-pro (PlenxAI). Why: her hair and clothes changed in every couple frame.
- People must stay the same across shots: make later frames as edits of one approved frame of the same person, and pass that person's portrait refs every time.
