# K06 arm A built fully on PlenxAI — plan (2026-12-01)

Goal: one complete ad (K06 arm A, hook H50, 25 s) made only on PlenxAI, cut the same way as the current kie rough cut, then compared side by side with it on quality and cost.
Runner: `scripts/plenx_run.py`. Fallback when a PlenxAI server is down: retry later or another server; kie only as last resort (marked in the log).

## Route (from the 2026-12-01 tests)
- Frames with people: **Seedream 5.5** (cheap server, 2K, 12 cr, ≤10 refs: cast views, hall, clean product P2-CLEAN, scale plate).
- Product-only / no-people stills: **Nano Banana Pro** (3 cr).
- Clips: **Omni Flash 1.2** (flow, 1080p, 8 s, 48 cr), paced prompt: timed beats, own small actions for every person, clean 1080p line, product + collar lock.

## Shots (arm A)
| shot | time | what the viewer sees | frame | clip | status |
|---|---|---|---|---|---|
| H50 | 0.00–2.40 | son lifts the panel up beside the collar on its hook | Seedream 5.5 | Omni Flash 8 s | to do |
| 2a | 2.40–3.60 | earlier day: Mom's fingertips on the collar, son behind in the kitchen doorway, door glass empty | Seedream 5.5 still | push in the edit | to do |
| 2b | 3.60–4.60 | old photo of Bear (black Lab, red collar) on the fridge | NBP still (no people) | push in the edit | to do |
| 3 | 4.60–7.90 | over his shoulder: the son holds the panel he chose | Seedream 5.5 | Omni Flash 8 s | to do |
| 4 | 7.90–10.40 | real artwork with "Bear" | real file | push in the edit | done (reuse) |
| 5a | 10.40–13.20 | Mom lifts the collar off the hook, son holds the panel | Seedream 5.5 | Omni Flash 8 s | **done** (`5a-ALLPLENX-sd55-omniflash.mp4`) |
| 5b | 13.20–16.20 | hands: the collar held up beside the panel | Seedream 5.5 | Omni Flash 8 s | to do |
| 5c | 16.20–19.60 | collar back on the hook, he hangs the panel on the door glass | Seedream 5.5 | Omni Flash 8 s | to do |
| 5d | 19.60–22.50 | Mom leans her head on his arm, panel in the glass | Seedream 5.5 | Omni Flash 8 s | to do |
| 6 | 22.50–25.00 | end card | template | – | done (reuse) |

## Steps
1. Write the 6 frame prompts (from the K06 shot list + the one-pass NBP prompts, re-pointed to Seedream refs) and 5 clip prompts (paced, per-person beats). $0.
2. Run the frames → I check each (product, cast, collar, size) → retake once if needed.
3. Run the clips → I check each (product holds, action, pacing, faces) → retake once if needed.
4. Edit: same captions, timings, shot 4 and end card as `K06-A-rough.mp4` (reuse `rough_k06.py`, swap sources; pick the best window of each 8 s clip).
5. Deliver: `K06-A-plenx.mp4` + a side-by-side with `K06-A-rough.mp4` + the cost total from the ledger.

## Budget
Frames: 5 × 12 + 1 × 3 + ~3 retakes ≈ 100 cr · Clips: 5 × 48 + ~2 retakes ≈ 340 cr · **Total ≈ 440 cr ≈ 33,000 VND ≈ $1.25** (the kie version of K06 cost ≈ $7.40 including method finding).

## Result (2026-12-01): built, waiting for owner review
- Cut: `products/.../K06/gatec/cuts/K06-A-plenx.mp4` (1080×1920, 24 fps, 25 s; self-check clean: 9/9 cuts, no black/freeze, −16.1 LUFS, captions verbatim). Side-by-side vs the kie cut: `cuts/COMPARE-K06-A-kie-vs-plenx.mp4` (kie left). Contact: `cuts/K06-A-plenx-contact.jpg`.
- Build: `plenx-build/rough_k06_plenx.py` + `plenx-recipe.json` (reuses `gatec/rough_k06.py`; same captions, shot 4, end card, placeholder music). Job files: `plenx-build/prompts/`. Media: `gatec/plenx-build/`.
- Windows used: H50-t2 1.6–4.0 · 2a/2b stills pushed · 3 2.5–5.8 · 5a (`plenx-test/5a-ALLPLENX…`) 1.6–4.4 · 5b 0–3.0 with a 1.3→1.4 tracked zoom (panel clear of the caption band; chins cropped) · 5c 0–3.4 · 5d 4.2–7.1.
- Retakes: FF-3 (son drawn twice), CLIP-H50 (panel pushed onto the hook over the collar). Omni Flash habits: it follows the action fast, then keeps going (5c: he turns to stare at camera after 4 s; 5d: the pair turns from the door to the camera at 3–4 s), so pick windows; pin "beside, never touching" positions explicitly.
- Cost: this session 374 cr (incl. 2 rejected takes; NBP 2b had a 1 cr partial refund, 2K upscale failed → 768×1376) + 5a 60 cr = **434 cr ≈ 32,300 VND ≈ $1.23** for the whole ad (plan estimate 440).
- Watch: Omni Flash 1.2 "1080p" sometimes returns 720×1280 (CLIP-H50 take 1; also an earlier test). Check whether those were charged the 1080p price in the dashboard.
- Tooling: prompt guard now covers `scripts/plenx_run.py` jobs (paced single-shot clips need `ACK-LENGTH ACK-SHOTS`); runner retries failed status reads, has `--resume TASK_ID` and `--purpose`.

## 35 s re-time (owner, 2026-12-01: "scene changing too fast, hard to follow the text and story" → option 1)
- `cuts/K06-A-plenx-35s.mp4` via `PLENX_RECIPE=plenx-recipe-35s.json`; self-check `rough-selfcheck-35s.json` clean (cuts as planned, no black/freeze, −16.0 LUFS, captions verbatim). Re-edit only, no new generation.
- Shots: H50 2.2 · 2a 4.4 · 2b 2.4 (no caption, Bear's photo) · 3 4.4 · 4 3.6 · 5a 4.2 · 5b 3.8 · 5c 3.4 · 5d 4.1 (now includes her lean) · end 2.5. 9 cuts in 35 s = 0.26 cuts/s (was 0.36).
- Hook caption (owner): one card "He noticed Mom never took / Bear's collar off its hook." 0.2–6.6 s, at **70 px** (76 px runs past the side safe zone; 3 lines at any size run below the bottom safe line). H50 uses src 0.1–2.3 with a 1.15→1.2 top-anchored zoom so the panel sits under the caption.
- Needs owner rulings before it becomes the test standard: E1 length 25 s → 35 s for all 12 ads; E14 hook window 6.6 s (rule ≤5.0); hook card 70 px (rule 76); music placeholder looped to 35 s.

## Arm B at 35 s (owner accepted 35 s on 2026-12-01 → BRIEF E1 / CRITERIA E1, E14 updated)
- `cuts/K06-B-plenx-35s.mp4` (+ `COMPARE-K06-A-vs-B-plenx-35s.mp4`). Self-check clean for both arms; A and B differ only in frames 0–157 (to 6.58 s, inside the 6.6 s hook window), identical after.
- H04: NBP frame `FF-H04.png` (3 cr; hall wall reads cream, not grey-green; owner OK) → Omni Flash clip (net 32 cr: 1080p failed, 720p returned + 16 cr refund). The door swing works on Omni Flash (H3 never did). Used src 0.3–2.5, upscaled to 1080 with a light unsharp (`CLIP-H04-1080sharp.mp4`). Caption "Mom kept Bear's / collar on its hook." 76 px, 0.2–6.6 s.
- PlenxAI outage 2026-12-01 ~23:30: `/media-upload/direct` 504 ×4 → runner now uploads via presign → PUT → confirm (docs' recommended flow), direct as fallback. Then `/generate/video-omni` 504 **but the job ran and charged**; the file came from the PlenxAI web history. Runner now warns on a 5xx submit.
- PlenxAI refunds 16 cr when an Omni Flash 1080p job falls back to 720p (seen on CLIP-H50 t1 and CLIP-H04): 720p costs 32 cr net.
- K06 all-PlenxAI total (A + B, incl. 5a and rejects): 434 + 3 + 32 − 16 (H50 t1 refund) = **453 cr ≈ 33,750 VND ≈ $1.28**.
- B1 caption → "Mom always kept Bear's / collar on its hook." (owner 2026-12-02: same meaning as arm A's "never took it off"); script.md, shotlist.md, capcheck.py updated; both arms rebuilt, self-check clean.

## K06 cine rebuild (2026-12-04)
Edit only, no new generation. Plan: `K06/camera-plan.md`; captions: `K06/CAPTION-CHAIN-K06.md` proposed set, verbatim. Build: `PLENX_RECIPE=plenx-recipe-35s.json rough_k06_plenx.py build` (now also: `music_bed.py` hook, 0.4 s dissolve, buckle deglint, end-card fade). Media: `products/.../K06/gatec/plenx-build/clips/`.

| Shot | Time | Source, window | Edit |
|---|---|---|---|
| H50 (A) | 0.0-2.2 | `CLIP-H50-cine.mp4` 0.0-2.2 (file is 10 s) | push 1.23->1.28 top-anchored (plan 1.15->1.2; raised so the hook card clears all but the panel's top bar) |
| H04 (B) | 0.0-2.2 | `CLIP-H04-1080sharp.mp4` 0.3-2.5 (unchanged) | locked |
| S2a | 2.2-6.6 | `CLIP-S2a-cine.mp4` 0.0-3.96 at 0.9x (blend) | generated push, slowed |
| S2b | 6.6-9.4 | `ST-2b.png` | push 1.0->1.08 |
| S3 | 9.4-13.6 | `CLIP-3-cine-t2.mp4` 0.5-4.7 | 4% top-anchored push |
| S4 | 13.6-17.4 | shot-4 canvas | pan as before |
| S5a | 17.4-21.4 | `CLIP-S5a-cine.mp4` 0.0-3.2 at 0.8x (blend) | generated push, slowed; edit crop at zoom >= 1.0 (`reframe`, 2026-12-05, replaces the rejected shrink + mirrored blurred fill): 1.0 to src 0.4 s, cosine-eased to 1.18 by src 1.7 s, then held; crop bottom-anchored (picture lifts as it pushes) until the top edge reaches source y 270, left edge at source x 0. No fill, no soft band |
| S5b | 21.4-25.0 | `CLIP-5b-cine.mp4` 1.44-5.04 | 1.25x crop -> 1.30, buckle starburst softened (local white-glint removal, r 110 px, panel untouched) |
| S5c | 25.0-28.6 | `CLIP-S5c-cine.mp4` 0.8-4.4 | locked |
| S5d | 28.6-32.5 | `CLIP-S5d-cine.mp4` 0.3-4.2 | generated pull-back; 0.4 s dissolve from S5c (S5c plays to 4.82) |
| End | 32.5-35.0 | end card | push 3%, fade last 0.3 s |

Takes used: H50, S2a, S5a, 5b, S5c, S5d take 1 (cine); S3 take 2 (`CLIP-3-cine-t2`). `_FINAL-CLIPS/K06-01..08-*` link to these.

Spend: PlenxAI 1,040 cr = 8 clip renders x 130 cr on plenex (nova was in maintenance); kie ~$0.70 for frames (PlenxAI Seedream timed out); Lyria K06 track $0.11 generated but unused (owner: one shared track, `_MUSIC/K09-lyria.mp3` used).

Cuts: `products/.../K06/gatec/cuts/K06-A-plenx-35s.mp4`, `K06-B-plenx-35s.mp4` (previous versions kept as `*-prev.mp4`). Self-check `rough-selfcheck-35s.json`: 840 frames (35.0 s) both arms, -16.0 LUFS / -1.8 dBTP, no black, no freeze, all hard cuts at plan (28.6 s is the dissolve, so not a hard cut), A and B differ only in frames 0-157. Rebuilt 2026-12-05 after the S5a reframe: same numbers; the scene detector misses the 28.6 s dissolve (686), as expected.

Caption zones (`plenx-recipe-35s.caption-zones.json`): forced LOWER on hook A (no clear zone: TOP is his face and Mom's head; LOWER touches the panel's top frame bar for ~0.5 s), card 4 on S5a (no clear zone at zoom >= 1.0, LOWER is the least bad: TOP covers both faces in every sample; LOWER never touches a face, and with the reframe lift it is clear of the panel 17.4-19.3 s, then covers a growing strip of the panel's lower part, the dog's feet and name line fully from ~21.0 s to the cut), card 6 on S5c (TOP covers his raised head; LOWER is backs/cardigan). Pace: all cards pass README §2a (<=2.5 w/s); the old kit rule (>=3.5 s, <=2.0 w/s) fails on cards 1, 2, 6, 7 by design of the proposed set.

Flags:
- S5d hung spot sits right of centre vs S5c (visible through the dissolve); the son's face turns into her hair from ~2 s in S5d.
- S5a: the collar is already off the hook in frame 1.
- S3: "Bear" script on the panel smears at 2x.
- S2a: light from camera-left to match the existing hall geography.
- S5a card 4 (2026-12-05, least-bad, owner to decide): the shrink + blurred fill is gone. The generated push carries his panel down all shot (source panel bottom, detector box: y 1268 at 0 s, 1450 at 2.0 s, 1600 at 3.2 s) while both faces fill y ~260-900, so no crop at zoom >= 1.0 clears both: keeping the panel above the card (y 1318) at src 3.2 s needs a bottom-anchored zoom of ~1.9, which crops both heads and Mom; letting the panel leave the frame bottom needs ~1.75 from frame 1 (product gone, son half cut). 0-3.2 s at 0.8x is already the least-pushed window. With the reframe (max 1.18) the card is clear of the panel 17.4-19.3 s (was 17.4-18.2 s at plain 1.0) and then covers it: 20 rows of the panel at 19.4 s, 94 at 20.15 s, all 199 card rows from ~21.0 s (the dog's feet and the name line). Cost of the lift: tighter headroom, his hair touches the top edge from ~20.4 s, Mom sits near the right edge, 1.18x upscale. Real fix needs a new S5a (locked camera or panel held higher), not an edit.
- H04 (arm B hook, unchanged approved clip) shows the panel already hung in the door glass.
