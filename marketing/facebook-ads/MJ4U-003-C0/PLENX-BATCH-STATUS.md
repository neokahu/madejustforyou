# MJ4U-003 C0 · K01/K03/K09/K11/K21 frames on PlenxAI + kie (status 2026-12-02)

K06 is done (both arms, 35 s, committed `360ed56`; see `K06/plenx-build/PLAN.md`). This file covers the other 5 concepts. **Frames only so far; no clips run.** Owner reviews every frame before animating.

## Where things are
- Job files: `marketing/facebook-ads/MJ4U-003-C0/<K>/plenx-build/prompts/` (PlenxAI `FF-*.json` / `ST-*.json`, retakes `-t2/-t3`; kie jobs `KIE-*.json`). Clip jobs `CLIP-*.json` written, not run, and **not yet updated with the panel lock** (do that before running them).
- Media: `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/gatec/plenx-build/`. Contact sheets: `FRAMES-sheet.jpg` per concept (shows that concept's caption band), `K21-ORIGINAL-vs-FIXED.jpg`, `K03-SIZE-FIX.jpg`, `RETAKES-2026-12-02-sheet.jpg`.
- Cost: `marketing/facebook-ads/media-cost-ledger.csv`. Status per row is `generated` (unreviewed) → `kept` / `rejected` + reason (owner rule 2026-12-02: waste must show).

## Approved frames (use these files; clean copies in `<K>/gatec/plenx-build/FINAL/`, one per shot, with SOURCES.txt)
| K | caption band | frames |
|---|---|---|
| K01 | low (1048–1248) | FF-HA (needs top-anchored push-in in the edit), FF-HB, FF-2a, ST-2b, FF-3, FF-5a, FF-5b |
| K03 | top (270–480) | FF-1A, FF-1B-v7, FF-S2-v7, FF-B4-v6, ST-B4b, ST-B6a, FF-B6b, ST-B6c-t2, KIE-GPT2-B3-sz (B3) |
| K09 | low | FF-S1A, FF-S1B, FF-S2, FF-S3, FF-S4, FF-S6, FF-S7, FF-S8 |
| K11 | upper (285–475) | FF-B2-t2, FF-B3, FF-B4-t2, FF-B5a, FF-B6, KIE-GPT2-HB1 (an earlier outage NBP attempt may have charged 3 cr: reconcile in the dashboard) |
| K21 | top (270–480) | FF-A1-t3, FF-A2-t3, FF-B1-t2 (**size anchor**), FF-B2-t3, FF-S2-t3, FF-S3, ST-S5a, FF-S5b (**window anchor**), KIE-GPT2-S6 (S6) |

## Update 2026-12-02 (later): owner-requested redo on kie GPT Image 2
- K21 A1/A2 reshot from his front three-quarter (owner: never the cradled/baby hold), hold+size from FF-B1-t2.
- K11 all B-shots redone: clean single window, empty cushion, panel at eye height; anchor `KIE-GPT2-B2-v3`; B3 v3 (alone), B4/B5a/B6 v2.
- K09 S6 v2 (full-size armchair), K03 B6b v2 (no hand). `FINAL/` folders updated; `SOURCES.txt` lists each take.

- **Chain rule (owner 2026-12-02):** held shots show the panel bare, no chain; only hung shots show the chain (V to one suction cup). Prompt wording for held: "a bare panel: just the framed glass, nothing attached to it". Clip prompts must follow this too.

- **K03 size (owner 2026-12-02: "too big"):** K03 goes to the 6 in panel. 1B, S2, B4 still fail at 6 in on GPT Image 2 (close framing ignored; S2 turns Mom's back). Next: reframe all three as medium/wide like approved B3, and pass **B3 (`KIE-GPT2-B3-sz.png`) as the size reference** (same couple, approved size). B4 in `FINAL/` is the rejected v4: replace.

- **K03 1B done (owner pick):** Seedream 5.5 take `FF-1B-v7.png` (3-model test, same prompt: Seedream held a real 6 in size, Nano Banana Pro and GPT Image 2 oversized it; `COMPARE-1B-3models.jpg`). No single model wins every shot: run risky held shots on 2 models and pick.
- **Research:** `research/reference/product-scale-consistency-2026-12.md` (causes + recommended method + size-check outline; section 4 = inventory of methods already tested, added by an agent that may still have been writing at commit time: re-read it).
- **Still open in K03:** S2 and B4 (too big; reframe medium/wide, B3 or 1B-v7 as size ref, try Seedream + GPT Image 2). `FINAL/FF-B4.png` is a rejected take: replace.

## Update 2026-12-02 (evening): last three frames, waiting for owner
Same prompt on Seedream 5.5 (PlenxAI) and GPT Image 2 (kie); size + hold reference = approved `FF-1B-v7.png`; framing reframed to medium/wide with camera distance ("85 mm, about 2.5-3 m away"). Sheet: `products/.../K03/gatec/plenx-build/RETAKES-2026-12-02b-sheet.jpg`.
- **K03 S2:** pick `KIE-GPT2-S2-v7.png` (front two-shot on the sofa, panel ~1x Mom's face, no chain, daughter's hand on Mom's shoulder). Alt `FF-S2-v7.png` (Seedream; short chain stub at the right corner).
- **K03 B4:** pick `FF-B4-v6.png` (Seedream; Mom and Dad standing, panel ~Dad's face width, her fingertip on the glass, kids soft behind; minor: the kids look at camera, not at Mom). GPT Image 2 take rejected (panel ~1.5x face). This shot now differs from the shot list (was a CU at ~70 % frame width): the owner's size ruling wins.
- **K11 HB1:** `KIE-GPT2-HB1.png` (B3-v3's window with nobody in it, pre-sunrise cool light, same hang spot and size). Replaces the old `FF-HB1.json` (NBP, old window), which is not run.
- Model score so far on held size: Seedream won K03 1B, S2, B4; GPT Image 2 won K21 B1/S6, K03 B3 (its S2 was "too dark"). Keep running both.
- **Owner verdict (2026-12-02):** S2 GPT2 rejected ("panel too dark"); **S2 = Seedream `FF-S2-v7`** (chain stub acceptable); **B4 = Seedream `FF-B4-v6`**; GPT2 B4 rejected; **HB1 OK**. All three copied into `FINAL/`, ledger set. **All frames for the 5 concepts are now approved.** Seedream won 1B, S2, B4 in K03.
- (done) After owner OK: copy picks into `FINAL/` (replace the rejected `FINAL/FF-B4.png`), set ledger rows to `kept`/`rejected`, then Next step 3 (clip prompts).

## Update 2026-12-02 (late): clip prompts locked (Next step 3 done)
All 34 `CLIP-*.json` (K01 6, K03 6, K09 8, K11 6, K21 8) rewritten against their approved `FINAL/` frame:
- `input_image` now points at `FINAL/FF-<shot>.png` (was the old take names).
- Every prompt ends with a lock: **held** = same size, shape and artwork, upright in the same hands at the same height, never grows/spins/flips/tips flat, nothing new appears on it; **hung** = same size and spot, flat on the glass, same chain V to the one cup; **wrapped** (K09 S1A/S1B/S2/S3/S4) = parcel stays the same, paper moves only where a hand moves it.
- **Held shots now use a locked-off camera** (research: camera moves on held shots go in the edit): K01 2a/3/HA/HB, K03 1A/1B/B3/B4/S2, K09 S1A/S1B/S2/S3/S4/S6/S7, K21 A1/B1/S2/S3/S5b. **The edit adds the push-in/dolly the shot list asks for** (crop in ffmpeg on the clip). Hung-only shots keep their slow camera move; K21 A2/B2 keep a slow pan (constant distance).
- Fixed to match the approved frames: K21 A1/A2/B2/S2 no longer "carried flat and face-up" (now upright at chest; S2 no longer climbs the steps; B1 no longer steps toward camera); K03 S2 (front two-shot, not over-shoulder), B4 (standing two-shot; kids turn their eyes to Mom), B6b (no hand); K01 5b (already sitting with mugs), HA (no lowering move); K09 S3 (already on his knees), S7 (both press the cup); K11 B6 (his hand on her back).
- Guard dry run: all 34 pass except the usual LENGTH + SHOTS flags on paced Omni Flash prompts → run with `ACK-LENGTH ACK-SHOTS` in the command, as for K06.

## Update 2026-12-02 (night): K03 clips, waiting for owner
Omni Flash 1.2 (flow, 8 s, 1080p), ~48 cr each; files `products/.../K03/gatec/plenx-build/clips/`, sheet `K03-CLIPS-sheet.jpg`.
- Pass (my check, panel size steady across 0.2-7.5 s): 1A (tear at 1.5-3 s: start the edit on the tear), 1B, S2, B3, B4 (kids look at camera, as in the frame), B6b-t2.
- **B6b take 1 rejected:** "very slow push-in" became ~2x zoom; boxes left frame by 4.5 s; artwork redrawn. **Lesson: lock the camera on hung shots too; every push-in goes in the edit.** Other concepts' hung clips (K01 5a/5b, K09 S8, K11 all, K21 S6) still ask for a slow move: lock them before running.
- PlenxAI queue was slow (some jobs waited 50+ min queued); `plenx_run.py` now waits 60 min. Timeouts: resume with `--resume <task>`, never resubmit.
- Run generation commands from the repo root: the guard resolves job paths from the shell cwd (from a subfolder it blocks with a misleading "kie UNREADABLE").

## Update 2026-12-02 (night 2): K03 clips approved; K21 clips run, waiting for owner
- K03: owner OK on 1A-t2, 1B, S2, B3, B4, B6b-t2 (ledger `kept`). 1A take 1 rejected (owner: when the wrap fully opens the design changes; the model invents hidden artwork) → **rule: a wrapped/covered panel never fully opens in a clip; only what the start frame shows may appear.** Apply to K09 S1A/S1B/S3/S4 before running.
- K21: all 8 prompts locked camera (A2/B2 walk inside a still frame). Clips in `products/.../K21/gatec/plenx-build/clips/`, sheet `K21-CLIPS-sheet.jpg`. My check: A1, B1, S2, S3, S5b, S6 pass; B2 pass for 0-4.5 s (turns to camera after); A2 usable 0-3 s, came back 720p (PlenxAI fallback, 32 cr) and the panel goes edge-on as he turns to profile.

- **K21 A1/A2 window woman (owner: "white woman in the background, confusing"):** frames edited on GPT Image 2 (`KIE-GPT2-A1-v5`, `-A2-v5`: same frame, only the woman, now clearly C2). Clips rerun (`CLIP-A1-t2`, `CLIP-A2-t2`, 1080p) but Omni Flash still lightens/smears a face this small → **fix in post ($0):** the camera is locked, so the window from the v5 frame is laid over the clip as a still, feathered patch: `CLIP-A1-t2-patched.mp4` (overlay at 612,762, patch 110x146), `CLIP-A2-t2-patched.mp4` (552,638, 112x167); patch = v5 resized to 1080x1920, crop + 6 px pad, 3 px feather. Owner: the still patch made her "too still like a ghost, disturbing" → **replaced by a live patch:** the window area of the v5 frame (A1: 180x320 at 577,675; A2: 180x320 at 518,560) upscaled to 1080x1920, animated alone on Omni Flash (`window-anim/CLIP-WIN-A1/A2.mp4`, 48 cr each: breathes, blinks, glances, half-smile), scaled back and overlaid through a feathered mask of the window opening (`window-anim/mask-A1/A2.png`) → `CLIP-A1-t3-live.mp4`, `CLIP-A2-t3-live.mp4`. A1 t3 rejected (owner: "different woman": the A1-v5 edit had drawn curly hair) → window crop re-edited with C2 refs (`window-anim/WIN-A1-v2.png`), re-animated → `CLIP-A1-t4-live.mp4`; owner: she was sharp while the house is soft → window layer blurred to match (`gblur=sigma=2.5` after the scale) → **`CLIP-A1-t5-live.mp4`**. Match the background depth of field when compositing. Owner then chose a sad window beat over a wave (captions pay her smile off at the end): re-animated `window-anim/CLIP-WIN-A1-sad.mp4` / `-A2-sad.mp4` (eyes down on the empty porch, no smile, no gesture) → **`CLIP-A1-t6-sad.mp4`** (blur 2.5) and **`CLIP-A2-t4-sad.mp4`**. Check the window crop against the character sheet before animating. **Rule: a tiny background person who must stay one identity → animate them alone at full size and composite back; never a frozen still (reads as a ghost), never trust the full-frame clip (lightens/smears small faces).**

## Update 2026-12-02 (night 3): K21 accepted; K01 clips run, waiting for owner
- K01: camera locked on all 6. Clips `products/.../K01/gatec/plenx-build/clips/`, sheet `K01-CLIPS-sheet.jpg`. Pass (my check): HA, HB (sun wash early, ~1.5 s), 3 (720p), 5a, 5b, 2a-t2 (720p; he stops, looks down, turns back toward the door instead of a clear curve). 2a take 1 rejected (walked at camera, blocked her, no avoidance beat).
- PlenxAI often returns 720p for Omni Flash (charges 32 instead of 48 cr). Fine for window layers; for main clips it is softer than 1080p takes.

## Update 2026-12-02 (night 4): product-placement review (owner: "product should only appear where suitable")
New CLAUDE.md hard rule: the panel appears only where the story gives it a reason; the "product in frame by 6 s" target (CRITERIA Q5 / 03 §6) never beats story sense. Review of every shot in K01, K03, K06, K09, K11, K21:
- **Fails:** K01 2a (Mom stands holding it while Sam walks around Maple's spot). K01 HA (Mom kneels holding it down behind the bowl: staged).
- **Borderline:** K09 S1A (grandpa already has the wrapped parcel in the hook, before the kids bring it: reads as a time jump with no cue). K03 B3 (Mom carries it at her hip while looking at the old yard: plausible as "taking it with them").
- **OK (panel has a reason):** K01 HB, 3, 5a, 5b · K03 1A, 1B, S2, B4, B6a-c · K06 all · K09 S1B-S8 · K11 all (hung) · K21 all.
- Fixes go through the script editor (plan-page rule), owner picks first. Not started.

- **Owner rulings on the review (2026-12-02):** (1) K01 2a: no panel; Mom empty-handed watching; Sam steps around the empty sun patch; **Maple appears as a faint memory (see-through, asleep in the sun by the bowl)**. Built as layers: clean frame `KIE-GPT2-2a-v2.png` + dog frame `KIE-GPT2-2a-v2-dog.png`; matte `memory/mask-dog.png` (diff of the two in Maple's area, bowl and Mom's legs cut out, 6 px feather); previews `memory/PREVIEW-40/55/70.png`, sheet `memory/MEMORY-PREVIEW-sheet.jpg`. Owner picked 70%. Built: clean clip `clips/CLIP-2a-v2.mp4` (720p) + ghost `memory/ghost-720-a70.png`, fade in 0.2-0.8 s, out 1.7-2.4 s (before Sam's foot reaches her) → `clips/CLIP-2a-v2-memory.mp4`; owner: keep her there, not flashing, and black and white → **`clips/CLIP-2a-v2-memory-bw.mp4`**: B&W ghost at 70% for the whole clip (fade in 0.2-0.8 s only), hidden wherever Sam passes (per-frame difference from a median clean background, camera locked), so he walks in front of her. Owner: "half her face missing" (the strip cut for Mom's legs cut her head) → Maple keyed out cleanly on a GPT Image 2 green-screen edit (`memory/maple-greenkey.png`, 10 cr) → full dog, bowl kept in front → **`clips/CLIP-2a-v2-memory-bw2.mp4`**. Rule: cut a layer out with a green-key edit, not by differencing two generations. Was: a locked-camera clip of the clean frame (Sam's step) with the ghost faded in/out in the edit. (2) K01 hook A (HA): **dropped**. (3) K09 hook A: **open on the kids in the car (S1B)** instead of grandpa holding the parcel (S1A dropped); arms A and B then share frame 1, so they differ only in caption.

## Update 2026-12-03: K09 and K11 clips run, waiting for owner
- K09 (sheet `K09/gatec/plenx-build/clips/K09-CLIPS-sheet.jpg`): pass S1B, S2 (use 0-4.5 s, 720p), S3, S4-t2 (hands still; take 1 rejected: artwork changed as his thumbs pushed the paper), S6 (720p), S7 (boy's face drifts after 4.5 s), S8.
- K11 (sheet `K11/gatec/plenx-build/clips/K11-CLIPS-sheet.jpg`): pass HB1-t2 (take 1 rejected: model drew a floating flame-like streak of colour), B2, B3 (faint pink flare on her sleeve ~3 s), B4 (720p), B6; B5a usable 0-3 s only (he takes his arm back, 720p).
- **Rule: never ask the video model for coloured light on surfaces** ("wash of colour on the cushion"); it invents floating streaks. Prompt only overall warming; add any colour wash in the edit.

- **K09 owner rejections (2026-12-03):** S2 and S7 — grandpa drifts to a Western man in the clip (his face was small or turned away in the start frame); S2→S3 jump abrupt (kids at the door, then the girl kneeling at his chair). Fix: new frames on GPT Image 2 with GR-1/GR-2 refs and his face clearly visible (`KIE-GPT2-S2-v3.png`: kids by his chair, matching S3; `KIE-GPT2-S7-v3.png`: three-quarter to camera), clips `CLIP-S2-v3` (girl kneels beside him, he looks up) and `CLIP-S7-v3`. **Rule: a main character's face must be clearly visible in every start frame, or the video model re-invents him.** K09 cuts on hold until these pass.

## Update 2026-12-03: 35 s cuts built (rough, 9:16, placeholder music)
All in `products/.../<K>/gatec/cuts/`, built by `marketing/facebook-ads/MJ4U-003-C0/<K>/plenx-build/rough_<k>_plenx.py` (K06 method; K03/K21 wrappers need `~/.local/share/rea-video/.venv/bin/python3` for OpenCV):
- K01: `K01-B-plenx-35s.mp4` only (arm A hook dropped by owner). 5a/5b reframed past 1.08x to keep faces off the band.
- K03: `K03-A-` and `K03-B-plenx-35s.mp4`.
- K09: `K09-B-plenx-35s.mp4` only. **Arm A on hold: owner to pick the hook** (its caption "Grandpa knew those ears right away" needs Grandpa on screen; recommended: open on S6, him laughing with it held up).
- K11: `K11-A-` and `K11-B-plenx-35s.mp4` (soft cushion glow added in the edit in B3).
- K21: `K21-A-` and `K21-B-plenx-35s.mp4` (S2 caption grazes his hair; a lower framing needs a new frame).
- K06: done earlier (`K06-A/B-plenx-35s.mp4`).
Open: music licence (placeholder bed), 4:5 versions, K09 arm A, upload/launch steps.

## Update 2026-12-03: K11 B2 rebuilt with Daisy's bowl (owner: no cups)
- Frame `K11/gatec/plenx-build/KIE-GPT2-B2-bowl.png` (GPT Image 2 edit of FINAL/FF-B2, 10 kie cr): she holds Daisy's small empty steel bowl at her waist, he keeps his mug, ledge bare, panel same size and spot.
- Clip `clips/CLIP-B2-bowl.mp4` (Omni Flash 1.2, 48 cr): she sets the bowl down at the cushion's left corner (partly on it, not quite beside it), fingers on the rim, straightens; he looks up. Nothing else appears on the ledge; panel stable; same woman throughout. Retake `CLIP-B2-bowl-t2` (asked "beside, never on the cushion") rejected: bowl in the middle of the cushion. Earlier B2-t3 rejected (jug and cup pop onto the ledge).
- K11-A/B 35 s cuts rebuilt with B2 = CLIP-B2-bowl 0.2-7.8 s. Caption zones recomputed by `caption_zones.py`: body cards clear; both hook cards (full-frame artwork HA1/HB1-HB2) flagged "no clear zone", the fallback puts them LOWER over the panel's bottom edge/flowers, off the dog and name.

## Open decision
K03 1B and S2: panel reads "ridiculously big" (owner). Shot list sets 8 in; K06's approved look is 6 in. Recommendation: switch K03 to the 6 in panel (brief allows 6 or 8 per ad with a reason), redo 1B and S2 on GPT Image 2 (kie) with the K06 plate `K06/refs/SP1-hands-v6.png` as size reference. Waiting for the owner.

## Lessons (owner corrections this batch; rule in CLAUDE.md "Lock the product")
- Size by text drifts per frame; anchor with an approved frame and compare sizes **across frames side by side** before showing.
- Never the tray hold; upright on cupped palms at the chest, or tilted back toward the holder for over-the-shoulder shots. Chain stated every time.
- One hanging spot per concept, passed as a position reference image.

## Models (2026-12-02)
- PlenxAI Seedream 5.5: 12 cr, server `nova` works; `cheap`/`cheap-2` often in maintenance; uploads and gateway go down for long stretches (504/520/522/525). Queues: scratch `queue3.sh`/`retakes.sh` pattern (server fallback; never resubmit after a 5xx on submit; a 504 on submit can still charge).
- kie GPT Image 2 image-to-image: 10 kie cr ($0.05) at 2K, `input_urls`, held product size best of all tested (K21 B1, S6, K03 B3). Nano Banana Pro on kie 18 cr, drew panels bigger. GPT Image 2.6 is billed per token (blocked by `--max-credits`).
- kie run: `scripts/resolve_refs.py` → `kie-cli.mjs run <model> --input "$(cat file)" --max-credits N` → `scripts/kie_fetch_log.sh` (logs to ledger).

## Next
0. Run every size test and risky held shot on **both Seedream 5.5 and GPT Image 2**, same prompt and refs, pick per shot (K03 1B: Seedream won; K21 B1/S6, K03 B3: GPT Image 2 won). Check whether GenScale covers Seedream.
1. Owner: K03 6 in vs 8 in → redo 1B, S2.
2. K11 HB1.
3. ~~Update every `CLIP-*.json` with the panel lock~~ done 2026-12-02 (see update above).
4. Top up PlenxAI (~1,630 cr for ~34 clips; balance ≈ 690 before this batch's kie spend), then clips concept by concept, each checked, then 35 s cuts per arm (wrapper pattern `K06/plenx-build/rough_k06_plenx.py`).
5. Reconcile the PlenxAI dashboard once for this batch (orphaned/outage jobs).

## Update 2026-12-03: K21 opening hold fixed (owner: "no one would hold the suncatcher like a baby and walk like that")
- New frames (GPT Image 2 i2i on kie, 10 cr each, one take each, all kept): `KIE-GPT2-<A1|A2|B1|B2|S2>-hold.png` (jobs `K21/plenx-build/prompts/KIE-GPT2-*-hold.json`). Standing A1/B1/S2: low at the waist in both hands by the side edges, tilted back, glancing down. Walking A2/B2: one hand on the top edge, arm hanging, panel against the thigh, bare panel. Same man, same 6-inch size.
- Clips (Omni Flash 1.2, `CLIP-*-hold.json` → `clips/CLIP-*-hold.mp4`): all five pass on hold, size and identity. A1, A2, B2 came back 720p (fallback). A2 t1 walks 0-2.5 s then pauses (cut uses 0-3 s); A2 t2 ("keep walking") rejected: the camera tracked him, which breaks the window patch.
- Window woman: A1 window sits at the same pixels as v5 (577,675) and A2 moved +14,-33 (now 532,527, same scale; measured by template match), so the approved `CLIP-WIN-A1-sad` / `-A2-sad` animations and masks were reused, $0 → `clips/CLIP-A1-hold-live.mp4` (gblur 2.5), `clips/CLIP-A2-hold-live.mp4`. Lesson: an i2i edit that only touches the foreground can keep the background pixel-aligned; measure before re-animating.
- Recipe `plenx-recipe-35s.json` points A1/A2/B1/B2/S2 at the new clips; cuts rebuilt.

## Update 2026-12-03: K11 clips redone without sighs (owner: "the woman sigh too much, like every scene")
- Cause: the clip prompts said "breathe out softly", "breathes slowly", "after a breath"; Omni Flash 1.2 acted each one as a big visible sigh (chest and shoulders heave).
- New jobs `K11/plenx-build/prompts/CLIP-<B2-bowl|B3|B4|B5a-t2|B6>-nosigh.json`: same start frame and action, every breath word removed, plus "Quiet, restrained acting: no sighs, no deep breaths, chest and shoulders stay still; life shows only in a blink, a small movement of the eyes and, where natural, a faint smile." B3 no longer asks for a colour wash on the cushion (overall warming only; the soft glow stays in the edit).
- All five pass on first take (176 PlenxAI cr; B2, B3, B4, B6 came back 720p, B5a 1080p): no visible sigh or heave, same people, panel unchanged, nothing new on the ledge, no floating light. B2: the bowl now lands on the bare ledge left of the cushion (the old take had it on the cushion corner). B5a: his arm stays on her the whole clip; his free hand rises to his chest ~1.5-3 s (inside the cut, reads as natural) and goes to a pocket at ~5 s (outside the cut). B6: hand on her shoulder; they turn to each other instead of up at the panel.
- K11-A/B 35 s cuts rebuilt with these clips (recipe move `src` rescaled to each clip's resolution). Old clips kept on disk, ledger rows marked `replaced`. `_FINAL-CLIPS/K11-0N-*-nosigh.mp4` links updated.
- **Lesson (CLAUDE.md-worthy): never prompt breaths or sighs on Omni Flash; it over-acts them.** Ask for quiet, restrained acting (blink, eye movement, faint smile) instead.

## Update 2026-12-03: K01/K03/K09/K21 no-sigh redo, prompts ready, BLOCKED on PlenxAI credits
- 26 new jobs written, one per final clip in `_FINAL-CLIPS/` (K01 HB, 2a-v2 base, 3, 5a, 5b; K03 1A-t2, 1B, S2, B3, B4, B6b-t2; K09 S1B, S2-v3, S3, S4-t2, S6, S7-v3, S8; K21 A1-hold and A2-hold bases, B1-hold, B2-hold, S2-hold, S3, S5b, S6): `<K>/plenx-build/prompts/CLIP-<clip>-emo.json`. Same start frame, action, locked camera and product lock; the "Slow, unhurried, emotional pacing" opener and every breath/sigh word removed; each opens with one acting note for its beat (e.g. K09 S1B giddy secret excitement, S2 quiet sadness by stillness alone, S6 full joy; K21 A1/B1/S2 nervous hope, S3 surprised then touched, S6 warm and easy; K03 1A surprise and delight, 1B laughing through tears, B3 wistful; K01 2a guarded sadness, 5a peaceful, 5b tender) plus "Restrained, natural acting: no sighs, no deep breaths; chest and shoulders stay still except for the action." 129-217 words each (guard cap 250). Generator: rerun is just `plenx_run.py` per job.
- Run stopped at the first three K01 jobs: HB and 2a-v2 rejected `insufficient_credits` (no charge), clip 3 queued (task `59b0808c-0669-4e20-aeb7-55d70eb8481d`) then failed on PlenxAI's side ("Tạo nội dung thất bại"; not in the ledger, should be refunded, check the dashboard). The account has under ~100 credits; the batch needs ~1,250 (26 x 48) plus retakes.
- **Next (after a PlenxAI top-up of ~1,500 cr):** run the 26 jobs (`--label <K>-CLIP-<clip>-emo`, output `clips/CLIP-<clip>-emo.mp4`, notes with ACK-LENGTH ACK-SHOTS), check each, re-run the composites (K01 2a: Maple B&W 70 % keyed layer, occlusion by Sam; K21 A1/A2: reuse `CLIP-WIN-A1-sad`/`-A2-sad` + masks, A1 blur 2.5), rebuild K01-B, K03-A/B, K09-B, K21-A/B, refresh `_FINAL-CLIPS`. Cuts and links are unchanged until then.

## Update 2026-12-03 (late): K09 arm B cine rebuild, the 4 open issues fixed
- **S1B push overshoot:** the generated push-through measures +34 % by 4.3 s (ORB scale fit; take 1 said "slow" and gave ~40 %, take 2 "very slow, subtle" gave 31 %: words do not set the push size on Seedance 2.5). Fixed in the edit: counter-zoom 1.135 -> 1.0 linear about the push's fixed point (source 243,482). Measured on the cut: +7 % at 2.1 s, +18 % at 4.25 s (under the 5 %/s cap). No retake.
- **S4 chain:** the chain was in the start frame (top-right ring down past his hand onto his lap). Edit-side inpaint smeared the panel's right frame bar: dropped. Fixed at the source: Seedream 5.5 edit `FINAL/FF-S4-cine-v2.png` (chain removed, 12 cr) -> `clips/CLIP-S4-cine-v2.mp4` (same prompt + "no chain appears anywhere").
- **S7 pink dots on Grandpa's cheek:** recoloured per frame inside a face box right of the panel (`K09/plenx-build/patch/s7_cheek_fix.py`) -> `clips/CLIP-S7-cine-t2-fix.mp4`. Panel flowers untouched.
- **S8 continuity:** Seedream edit `FINAL/FF-S8-cine-v2.png` (panel moved to the lower pane just under the bar = S7 hang spot, same size; Duke's lead draped over the armrest, 12 cr) -> `clips/CLIP-S8-cine-v2.mp4` (Seedance 2.5 nova 1080p, 75 cr, locked; ACK-SHOTS: one 3.6 s beat, cuts in the edit). Identity, panel and lead hold across the clip.
- **Edit:** recipe `K09/plenx-build/plenx-recipe-35s.json` now uses the cine clips; S5 tilt ears -> name (~7 %); S8 edit push 8 %; one 0.4 s dissolve S7 -> S8 (new `dissolve_from` in `rough_k09_plenx.py`). J/L-cuts in the camera plan are sound cues; with no clip audio and the placeholder bed they wait for the licensed music.
- **Owner approved the K09 arm B cine cut (2026-12-03): "approve".** It is the reference look for K01, K03, K11, K21: relit cine start frames (named light setup), Seedance 2.5 nova 1080p clips, realism words in the prompt, moves only where the beat earns them (camera-plan per concept), edit-side fixes (counter-zoom, recolour, dissolve), caption zones per card with `force_zone` when LOWER would cover the panel.
- **Owner 2026-12-03: "the caption not quite match the scene" (K09).** The laugh card played over the name close-up, and the laugh shot had no card. Re-timed: name close-up 4.4 s (was 7.2), S4 3.6 s, S6 laugh 19.4-23.4 with "He read it / and laughed out loud.", S7 23.4-27.7, S8 27.7-32.5; card 1 ends on the S2/S3 cut. Rule for all concepts (sent to the K01/K03/K11/K21 rebuild agents): each card plays over the shot that shows what it says.

## Update 2026-12-04: all four concepts rebuilt in the K09 cine look, new caption chains
- Owner approved the caption chains (therefore/but, R7b) for K01, K03, K11, K21: words in `CAPTION-CHAIN-REVIEW-2026-12-04.md`, applied to the recipes; hooks unchanged. All 7 cuts rebuilt and checked card by card.
- K11 B3 = `CLIP-B3-cine-v2` (owner dashboard download): Ruth at the sill, blue-grey cushion, panel square-on at the hang spot, sun glowing through it.
- K21 S2 = real stainless dog bowl (owner: "no bowl, just like plant pot"): frame on kie GPT Image 2 (PlenxAI face filter refused twice, then timed out), clip on PlenxAI plenex server (nova in maintenance; mango takes only 15 s+).
- K03 B6c = locked retake on plenex; 1A = locked retake; B6b = cine clip (owner download plenxai-video-472b44f1, renamed CLIP-B6b-cine.mp4), card forced LOWER off the suction cup. K03 complete.
- PlenxAI servers for Seedance 2.5: nova (default, 15 cr/s at 1080p), plenex (26 cr/s, takes 5 s), mango (14 cr/s but only 15/20/25/30 s), max (208 cr/s).
- **Owner 2026-12-04 on the rebuilt cuts:** K11 "first 3 scenes switching too quickly" -> hooks 2.4 -> 4.0 s (arm B: HB1 window 2.6 s while the sun rises + HB2 name 1.4 s; arm A: HA1 pull-back 4.0 s), body shifted (B2 4.0-10.0, B3 10.0-15.0, B4 15.0-20.0), cards re-timed. K03-B "first 2 scenes almost the same" (1B Mom holding it, then S2 Mom and Dad holding it) -> arm B hook = 1B alone 0-5.4 s at 0.93x; S2 now only in arm A (after the unwrap). Note: the two arms' hook cards are near-twins by design (the test varies only the hook).
- **Owner 2026-12-04: "approve all".** All MJ4U-003 C0 cuts approved: K09-B, K01-B, K03-A/B, K11-A/B, K21-A/B (`products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/gatec/cuts/<K>-<arm>-plenx-35s.mp4`). Next: music licence (all cuts use the MJ4U-133 placeholder bed), 4:5 versions, then upload per the plan page.
- **Music (owner 2026-12-04: "Use lyria").** Test on K09 (`_MUSIC-TEST/`, ~$1.28): ElevenLabs Music v2.5, Sonilo v1.1 video-to-music (2), Mureka v9.5 soundtrack, Google Lyria 3.5, Suno v6 (2), all via AtlasCloud (PlenxAI has no music models). Owner picked Lyria. One timed score per concept (felt piano + soft cello, no drums/vocals, sections timed to each cut's beats): `_MUSIC/<K>-lyria.mp3` (K09 = the test track). Recipes name it in `music_src`; `music_bed.py` trims to 35 s, fades, 2-pass loudnorm -16 LUFS / -1.5 dBTP. All 9 cuts rebuilt. Licence: Google grants commercial use of paid-API Lyria output (SynthID watermark, no attribution); AtlasCloud terms: outputs are ours, no non-infringement warranty.
- Not in this set: K06 cuts are still the older look with the placeholder bed.
- **Owner 2026-12-04: one music track for all videos.** All concepts now use `_MUSIC/K09-lyria.mp3` (recipes `music_src`); the per-concept scores stay in `_MUSIC/` unused. Also keeps the concept test clean (music is constant across arms and concepts). K01/K03/K11/K21 rebuilt, -16.0 LUFS, checks pass; K06 rebuild (agent, in progress) told to use the same track.
- **K06 rebuilt (2026-12-05)** in the cine look, shared K09 Lyria track, proposed caption chain (`K06/CAPTION-CHAIN-K06.md`, awaiting owner approval). Owner-approved reshoots: H04 (arm B hook: Mom at the hook with the collar, no panel), S5a (locked, panel clear of card 4), S5d (frame recomposed to the S5c layout); S5c→S5d now a hard cut. Frames on kie GPT Image 2 (PlenxAI Seedream timed out every time), clips on PlenxAI plenex (nova/mango in maintenance). K06 spend ≈ $4.8.
- **Owner 2026-12-05: K06 approved** (cuts + caption chain). All six MJ4U-003 C0 concepts approved: K01-B, K03-A/B, K06-A/B, K09-B, K11-A/B, K21-A/B, one shared Lyria track. Next: 4:5 versions, then upload per the plan page.
- **4:5 versions built (2026-12-05), all 10 approved ads** (the "11" counted the K06 compare reel): `<K>/gatec/cuts/<K>-<arm>-plenx-35s-4x5.mp4`, all linked in `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/_CUTS-4x5/`. 1080x1350, 24 fps, 35.0 s, -16.0 LUFS / -1.8 dBTP, same shared Lyria track. Tool: `reframe_45.py <K> build` (loads each concept's own builder, so clips, moves, dissolves and music are identical to the 9:16). Per shot ONE fixed 1350 window (YuNet faces, YOLOX dogs, SIFT panel; faces under 0.85 score count as low-weight "head"), each card TOP (box top y 80) or LOWER (box bottom y 1200, >=10 % bottom clear), starting from the approved 9:16 zone. End card rendered natively at 4:5 (text 150, logo 262, panel centred 830). Detection misses (wrapped panel, tight close-ups) fixed from QA in `<recipe stem>.reframe45-overrides.json` per concept (fixed crop, forced zone, per-shot card centre, gentler push), each with its reason. Notable: K03-B and K21-B hooks and K06-A hook put the card on the torso between face and panel (no clear strip at 4:5; same spot the 9:16 used on K06/K21); K21 S2 card between feet and bowl; K03 S2, K06 H50, K03 1B, K21 B1 use a smaller edit push than the 9:16 so face + panel fit. Every shot checked at full size. Next: upload per the plan page (9:16 -> Stories/Reels, 4:5 -> Feed, E11).
