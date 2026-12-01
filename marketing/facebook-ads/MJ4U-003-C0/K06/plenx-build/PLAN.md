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
