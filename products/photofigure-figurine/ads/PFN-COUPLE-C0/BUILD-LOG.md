# BUILD-LOG: PFN-COUPLE-C0 (couple figurine, boyfriend gives girlfriend)

Time in UTC (`date -u +%FT%TZ`). Owner-waiting time kept separately. Script-only run: no paid jobs, cost $0.

| Stage | Start | End | Working time | Owner wait | Jobs | Cost | Notes |
|---|---|---|---|---|---|---|---|
| Brief + read docs (producer) | 2026-12-22T05:44Z | 2026-12-22T05:46Z | ~2 min (+ doc reading) | - | 0 | $0 | BRIEF.md; concept fixed by the owner's idea, 00A-00C skipped |
| Hooks 01 (2 independent passes) | 2026-12-22T05:46Z | 2026-12-22T05:53Z | ~7 min | - | 0 | $0 | 33 cards, 20 kept (10 per pass); merged + shuffled into 3 blind files |
| Hook critic 02 (3 blind judges) | 2026-12-22T05:54Z | 2026-12-22T06:06Z | ~12 min | - | 0 | $0 | 3 judges (3 models), uncalibrated; 11 survive, 9 cut |
| Hook selector 03 | 2026-12-22T06:07Z | 2026-12-22T06:10Z | ~10 min | - | 0 | $0 | H03 (A, photo -> figure) vs H02 (B, reaction, control); reserves H12 / H24; pier photo + Valentine's; 6 cold reads (2 fails: H17, H11); owner decisions D1-D3 in hooks/03-selection.md |
| Script 04 + ad copy | 2026-12-22T06:11Z | 2026-12-22T06:19Z | ~8 min | - | 0 | $0 | 20.0 s, one shared body from 4.4 s; 42/41 caption words |
| Council (craft) on script + 04 applies edits | 2026-12-22T06:20Z | 2026-12-22T06:30Z | ~10 min | - | 0 | $0 | 3 caption cards reworded (cards 2, 3, 5), beats 2-4 visuals tightened; council.md |
| Visual director 05 (shot list + briefs, text only) | 2026-12-22T06:31Z | 2026-12-22T06:39Z | text only | - | 0 | $0 | shotlist.md (10 shots per arm, 7 deviations flagged D-1..D-7), refs-needed.md (Gate B list), briefs.md; blocked at Gate B until PHOTO + couple FIG exist; est. build ~$2.65 |
| Inputs request (producer) | 2026-12-22T06:39Z | 2026-12-22T06:41Z | ~2 min | - | 0 | $0 | INPUTS-NEEDED.md for the shopify-live-previewer session |
| **Total (script run)** | 05:44Z | 06:41Z | **~57 min wall-clock** | 0 (owner not asked yet) | 0 | **$0** | stopped at Gate A (owner approves hooks + script) and Gate B (refs missing) |

## Stopped here
- Gate A: the owner approves the hooks (H03 vs H02) and the script before any build.
- Gate B: needs the couple photo and couple figure from the other session (`INPUTS-NEEDED.md`), dropped in `inputs/`.

## v2 rewrite (owner feedback: no hand-over, no emotion in v1)
| Stage | Start | End | Working time | Owner wait | Jobs | Cost | Notes |
|---|---|---|---|---|---|---|---|
| v2 brief update (producer) | 2026-12-22T06:45Z | 2026-12-22T06:47Z | | - | 0 | $0 | v1 docs kept in _v1-superseded/ |
| Hooks v2: 01 (12 cards) → 02 (3 blind judges) → 03 | 2026-12-22T06:47Z | 2026-12-22T07:03Z | ~30 min | - | 0 | $0 | producer ruled G3 = README §2a (paid by ~10 s) for the owner-fixed spine; A H42 / B H46 (control), reserves H41 / H50 |
| Script v2 (04) + council + shot list v2 (05) | 2026-12-22T07:03Z | 2026-12-22T07:31Z | ~28 min | - | 0 | $0 | 22 s hand-over spine; council cards 2-3 applied by producer; shotlist/briefs/refs v2 |
| Inputs request v2 (producer) | 2026-12-22T06:47Z | 2026-12-22T07:32Z | ~3 min | - | 0 | $0 | box items + flap-window variant added |
| **Total v2** | 06:45Z | 07:32Z | **~47 min** | 0 | 0 | **$0** | stopped at Gate A (owner) and Gate B (inputs/ empty); coordinator asked to stop further agent runs |

## Build: gate + cast refs + first frames (2026-12-22, BOTSD images; PlenxAI out of credits)
| Stage | Start | End | Working time | Owner wait | Jobs | Cost | Notes |
|---|---|---|---|---|---|---|---|
| GATE.md (read docs, per-shot plan) | ~07:40Z | 07:51Z | ~11 min | - | 0 | $0 | 11 shots 1:1 from shotlist.md; CP-6 -> CP-7 now a 0.5 s dissolve #044; council caption wording; C1 = T (solid flap, as the box ref), C7 = O, D-3 pose echo |
| Cast refs (HIM/HER front + 3/4) | 07:51Z | 07:53:49Z | ~3 min | - | 4 | 8 P ($0.14) | seedream-5.5 2k, pier photo as ref; one take each |
| First frames (11 shots) | 07:54Z | 07:58:40Z | ~5 min | - | 11 | 31 P ($0.54) | 8 seedream-5.5 2k (people), 3 gpt-image-2.5-flare 2k high (3b, 4, 7); first submit blocked by guard LENGTH cap, prompts cut under 250 words; CP-7 logo composited with foil_logo.py (704,584,w420,red) |
| Frames sheet | 07:58Z | 07:59Z | ~1 min | from 07:59Z | 0 | $0 | qa/FRAMES-FOR-OWNER.jpg opened |
| **Total** | ~07:40Z | 07:59Z | **~20 min** | waiting | 15 | **39 P ($0.68)** | no retakes (owner rule: one take per frame) |

### What the frames show (producer notes, not retaken)
- CP-7 end card: the box holds the OLD man + dog figure from the box reference, not the couple; the framed photo is an empty pier (no couple). Off-model.
- CP-3b: figure in the box is an older couple, not the couple figure. Off-model.
- CPA-1a, CP-5, CP-6: held figure drawn with her in a white dress (not jeans + cream sweater); sizes OK (about half her head).
- CP-4: figure on-model; framed print is an empty pier sunset (no couple); she wears the photo's cream sweater, not the pink cardigan.
- CP-2, CP-6: her face drifts (brunette) from the cast ref. CP-2 box is open with the garden wall showing (should be closed).
- CPB-1a/1b: box shown with open front (no flap shut), ribbon below; no figure visible.
- OK: CPA-1b, CP-3a (closed box, ribbon, candle), CPB-1a framing and box size.

## Frames redo v2 through scripts/pipeline (2026-12-22, BOTSD gpt-image-2.5-flare 2k high)
| Stage | Start | End | Working time | Owner wait | Jobs | Cost | Notes |
|---|---|---|---|---|---|---|---|
| brief: shotlist.json from script v2 | 08:41Z | 08:42Z | ~1 min | - | 0 | $0 | arm A in shots (9), arm B hook in arm_b (2); pipeline has no arms (issue logged) |
| read: READ.md (10 docs quoted) | 08:42Z | 08:43Z | ~1 min (+ reading) | - | 0 | $0 | |
| plan | 08:43Z | 08:44Z | ~1 min | - | 0 | $0 | card 3 is 8 words (script said 7): CP-3b 1.5 -> 1.9 s, later shots +0.4 s, runtime 22.4 s |
| frames | 08:44Z | 08:51Z | ~7 min wall | - | 13 | 65 P ($1.14) | CP-2 people anchor + box/figure plate first; 11 frames + 1 retake (CP-5 t1 wore the figure's cream sweater). Pier photo corner-pinned in CP-4/CP-7 (flare put the figure in the photo frame); real logo composited on CP-7. v1 frames moved to frames/_v1-rejected |
| sheets shown | 08:51Z | 08:52Z | ~1 min | from 08:52Z | 0 | $0 | qa/FRAMES-FOR-OWNER.jpg + qa/PRODUCT-COMPARE.jpg opened; stage frames-go (owner go needed) |
| v3 prep (owner: redo all frames through the new gates, NBP red-box on PlenxAI) | 08:55Z | 09:10Z | ~15 min | waiting for top-up | 0 | $0 | build sent back to frames; shotlist v3 fields (people, L-id light, size cm + anchor, facing, size_ratio); 11 scene jobs + redbox.py; all pass both guards except arm B (guard refuses ids outside "shots"); run order _build/RUN-V3.md |
| v3 frames on PlenxAI NBP (business) | ~09:15Z | 11:05Z | ~110 min wall (mostly 2-6 min per job, one in flight, rate limits) | - | 26 charged + ~12 refused "Quá nhiều request" (not charged) | 52 credits, $0.148 | all came back 1K (768x1376, 2 credits). OK: CP-2, CPA-1b (band fixed), CPA-1a (0.44), CP-4 (0.77, real photo pinned). OUT of size range: CP-3b 2.6, CP-5 1.06 (also sides swapped, she looks older), CP-6 0.71, CP-7 1.32. Flat top band still on CP-3a, CPB-1a, CPB-1b. Place retakes (smaller drawn box) blocked by rate limit; stopped per coordinator rule. Sheets opened; build stays at "frames" |
| **Total v2 frames** | 08:41Z | 08:52Z | **~11 min** | waiting | 13 | **65 P ($1.14)**, 1 retake (5 P waste) | BOTSD 3996 -> 3911 P (85 P drop includes 20 P from another session's jobs in the same window) |
