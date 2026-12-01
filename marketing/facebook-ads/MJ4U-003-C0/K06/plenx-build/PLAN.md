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
