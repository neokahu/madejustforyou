# K06 full build on the mixed route (plan, 2026-12-01)

Both ads of concept K06 "Bear's collar on the hook". **Arm A** opens with hook H50, **arm B** with hook H04; from 4.60 s on they are identical.
Route (from the T1–T3 tests): **every frame and still made by Muse Image**; video by **Muse Video when the product or the camera makes a big move and the product is large in frame**, by **H3 when the product is small or the shot is still** (Muse redraws small products; H3 keeps the frame's pixels). Cast and set = `../S1-cast-and-set/` (son, mom, hall); product = `../S0-product/`.

| shot | time | what the viewer sees | frame / still | video | status |
|---|---|---|---|---|---|
| **H50** (arm A hook) | 0.00–2.40 | son lifts the panel up beside the collar on its hook | Muse, `H50/1-FRAME-PROMPT.txt` | **Muse** `H50/2-VIDEO-PROMPT.txt` (product large, big lift) | to make |
| **H04** (arm B hook) | 0.00–2.40 | the panel in the door glass from outside; the door swings in | done: `../T1-H04-door/t1-frame.webp` | **Muse** clip v2, done (use 3.0–5.4 s) | ✓ |
| 2a | 2.40–3.60 | earlier day: Mom's fingertips on the collar, son behind in the kitchen doorway, door glass empty | Muse still, `2a/1-STILL-PROMPT.txt` | none: still + push in the edit | to make |
| 2b | 3.60–4.60 | the old photo of Bear (black Lab, red collar) on the fridge | Muse still, `2b/1-STILL-PROMPT.txt` | none: still + push in the edit | to make |
| 3 | 4.60–7.90 | over his shoulder: the son holds the panel he chose | Muse, `3/1-FRAME-PROMPT.txt` | **Muse** `3/2-VIDEO-PROMPT.txt` (product large) | to make |
| 4 | 7.90–10.40 | the real artwork with "Bear" (name close-up) | real design file, no generation | push in the edit | ✓ (in rough cut) |
| 5a | 10.40–13.20 | Mom lifts the collar off the hook, son beside her holding the panel | Muse, `5a/1-FRAME-PROMPT.txt` | **H3** (product small in a two-shot); I run it | to make |
| 5b | 13.20–16.20 | hands: the collar held up beside the panel, chins at the top edge | done: `../T2-5b-hands/_rejected/t2-v2-chins-only.webp` | **H3** clip done (`../T2-5b-hands/h3-from-muse-frame.mp4`) | ✓ (panel ~10 in: size still open) |
| 5c | 16.20–19.60 | collar on its hook, he hangs the panel on the door glass beside it | Muse, `5c/1-FRAME-PROMPT.txt` | **H3** (product small, wide shot); I run it | to make |
| 5d | 19.60–22.50 | Mom leans her head on his arm, panel in the glass, collar beside | done: `../T3-5d-lean/t3.webp` | **H3** clip done (`../T3-5d-lean/h3-from-muse-frame.mp4`) | ✓ |
| 6 | 22.50–25.00 | end card | template | – | ✓ (in rough cut) |

## What you run in Muse (6 images + 2 videos)
| # | step | upload, in order | paste | save as |
|---|---|---|---|---|
| 1 | H50 frame | son, product-front, hall | `H50/1-FRAME-PROMPT.txt` | `H50/frame` |
| 2 | 2a still | mom, son, hall | `2a/1-STILL-PROMPT.txt` | `2a/still` |
| 3 | 2b still | (none) | `2b/1-STILL-PROMPT.txt` | `2b/still` |
| 4 | 3 frame | son, product-front | `3/1-FRAME-PROMPT.txt` | `3/frame` |
| 5 | 5a frame | son, mom, hall, product-front | `5a/1-FRAME-PROMPT.txt` | `5a/frame` |
| 6 | 5c frame | hall, mom, son, product-front | `5c/1-FRAME-PROMPT.txt` | `5c/frame` |
| 7 | H50 video | H50 frame, product-front, son | `H50/2-VIDEO-PROMPT.txt` | `H50/clip.mp4` |
| 8 | 3 video | 3 frame, product-front, son | `3/2-VIDEO-PROMPT.txt` | `3/clip.mp4` |

Send each image to me for its gate before the next step that uses it. I run the H3 clips for 5a and 5c (~$0.44) once their frames pass, then the 06 editor cuts both arms with the same captions and end card as the current rough cut, and I put the result beside the NBP + H3 rough cut.

## Cost tracking
Note the Muse usage % before and after each step. Muse so far: 7 % (H50 tests) + Stage 1 and T1–T3 (owner to fill). H3 so far: $0.40 (two tests) + $0.44 to come. Current route for comparison: ≈$2.13 for the same K06 build.

## Open
- Panel size: Muse draws it ~1.6× too big in hand shots (T2). If H50 or 3 come out big, we try a size-anchor fix before going on.
- E17 (one video route per ad) is broken on purpose here; the owner decides after seeing the cut.
