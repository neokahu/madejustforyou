# K06 · one-pass held frames + clips run list (role 05, 2026-11-30)

Method: `../../GATE-C-STAGE1-BRIEF.md` "METHOD DECISION" (one Nano Banana Pro call draws the person already holding the panel, then an H3 clip from that frame). Proven on 5a (`FF-5a-onepass.png` → `CLIP-5a-test.mp4`, owner: "clip worked"). **05 ran no paid call.** Prompts: `../prompts/gatec/<asset>.json`, references as `@file:` (resolve with `scripts/resolve_refs.py`).

Save paths are relative to `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/`: frames to `gatec/ff/`, clips to `gatec/clips/`.

**Guard dry run:** all 14 new files pass `research/scripts/generation-prompt-guard.py` with no block and no warning. Frames need no ACK (longest 248 words, cap 250). Every clip needs **`ACK-SHOTS`** in the Bash command, the same as CLIP-5a-test: each is one continuous beat, one camera move, no named shots. Without it every clip is blocked on `[SHOTS]` only.

## What every frame prompt carries
- **References (5 each):** background/composition (empty scene or L1) · cast views (character) · `P2-SCENE` (structure and texture) · scale plate (style, for size).
- **Shape lock:** "Keep the suncatcher exactly as Image 4, nearly square and only slightly wider than tall" (real h/w 0.86).
- **Natural hold, every limb placed:** by its two side frame edges, thumbs on the front border, fingers behind (H50, 3, 5a-v2); one hand under each bottom corner (5b); cup in one hand, the other flat under the bottom edge (5c).
- **Chain rule:** held → "hangs loose from its two top corner holes and falls behind the panel; no part of the chain rises above its top edge". 5c is the hanging moment, so its chain runs in a V up to the suction cup.
- **Must-not-change lists in full.** Son: white, about 35, sandy-brown hair and short even beard, slate-blue oxford rolled twice to mid-forearm, dark grey chinos, ring fingers and wrists bare. Mom: white, about 65, silver-blonde low bun, heather-grey long cardigan, navy top, charcoal trousers, hands bare. Collar: faded red, brass buckle, tag turned to the wall.
- No artwork description, no name, no lettering.

## Run order

| # | asset | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|
| 1 | FF-H04 (placement) | seedream/5-pro-image-to-image | `FF-H04-place-v2.json` | `gatec/ff/FF-H04-crop2-placed.png` → paste-back + 9:16 crop → `gatec/ff/FF-H04.png` | `FF-H04-crop2-marked.png` (exists) | panel inside the box, artwork **mirrored** (vs `P2-BACK-HERO`), chain V to one cup, crop not redrawn (low diff outside the mask); final panel 36–40 % of frame width |
| 2 | FF-5d (placement) | seedream/5-pro-image-to-image | `FF-5d-place-v2.json` | `gatec/ff/FF-5d-crop2-placed.png` → paste-back → `gatec/ff/FF-5d.png` | `FF-5d-crop2-marked.png` (exists) | ≈27 % of the pane, top ≈13 cm below the cup, front into the hall, no projected light; diff outside the glass mask = 0 |
| 3 | FF-H50-onepass | nano-banana-pro | `FF-H50-onepass.json` | `gatec/ff/FF-H50-onepass.png` | FF-H50-empty, C2-V1, C2-V2, P2-SCENE, SP1-hands-v6 | face ¾ at the top, collar on its hook beside his face, panel front to camera in the lower third and ≥1/3 frame width; held by the side edges (not cupped); chain behind; nearly square; no ring or watch; chinos dark grey |
| 4 | FF-3-onepass | nano-banana-pro | `FF-3-onepass.json` | `gatec/ff/FF-3-onepass.png` | FF-3-empty, C2-V3, C2-V7, P2-SCENE, SP1-hands-v6 | reads as a man from behind the shoulder (cheek, beard, ear); panel in the **upper half** (above the caption band y 1040 at 1080×1920); front tilted to camera; small smile; no fridge or photo |
| 5 | FF-5b-onepass | nano-banana-pro | `FF-5b-onepass.json` | `gatec/ff/FF-5b-onepass.png` | FF-5b-empty, C1-V6, C2-V1, P2-SCENE, SP1-hands-v6 | both chins at the top; three hands, 5 fingers each, no merged fingers on the strap; collar loop beside the right edge, **slightly lower**, never over the silhouette; panel ≤45 % width |
| 6 | FF-5c-onepass | nano-banana-pro | `FF-5c-onepass.json` | `gatec/ff/FF-5c-onepass.png` | **L1**, C1-V4, C2-V4, P2-SCENE, SP2-door | collar already on the hook, her hand resting on it; his cup on the glass by the hook, chain V, his left hand under the panel; **one panel only** (SP2 shows it hung: check for a second one); ≈1/4 of the pane; faces ¾, not into the lens |
| 6b | *optional* FF-5a-onepass-v2 | nano-banana-pro | `FF-5a-onepass-v2.json` | `gatec/ff/FF-5a-onepass-v2.png` | FF-5a-empty, C2-V1, C1-V1, P2-SCENE, SP1-hands-v6 | **only if Q1 is yes.** Mom beside the hook, fingers under the collar strap; son holds the panel by its side edges, chain behind, watching her; no ring |
| — | **gate** | — | — | — | 1–6 | 05 self-check at full res, then 07 shot mode, then the owner, before any clip |
| 7 | CLIP-H04 | minimax-h3/image-to-video, 768P, 5 s | `CLIP-H04.json` | `gatec/clips/CLIP-H04.mp4` | FF-H04 | door moves by 0.5 s; panel sways ≤10°, never edge-on; stays mirrored; no people; no glow |
| 8 | CLIP-5c | minimax-h3/image-to-video, 768P, **6 s** | `CLIP-5c.json` | `gatec/clips/CLIP-5c.mp4` | FF-5c-onepass | pull-back actually moves; panel ends hanging flat on the glass, no spin; collar stays on the hook; both faces readable |
| 8a | CLIP-H04-mini | bytedance/seedance-2-mini, 720p, 5 s | `CLIP-H04-mini.json` | `gatec/clips/CLIP-H04-mini.mp4` | FF-H04, #7 judged weak | **run only if #7 is weak** (routing: product motion). Same checks |
| 8b | CLIP-5c-mini | bytedance/seedance-2-mini, 720p, 6 s | `CLIP-5c-mini.json` | `gatec/clips/CLIP-5c-mini.mp4` | FF-5c-onepass, #8 judged weak | **run only if #8 is weak** (routing: pull-back). Same checks. If Mini wins, the route lock moves the whole ad (E17) |
| 9 | CLIP-H50 | minimax-h3/image-to-video, 768P, 5 s | `CLIP-H50.json` | `gatec/clips/CLIP-H50.mp4` | FF-H50-onepass | hands moving by 0.30; panel ends beside the collar, face-on, no flip; collar still; 5 fingers |
| 10 | CLIP-3 | minimax-h3/image-to-video, 768P, 5 s | `CLIP-3.json` | `gatec/clips/CLIP-3.mp4` | FF-3-onepass | panel stays still and the same shape (watch for widening, see Q1 note); smile forms; push passes the shoulder |
| 11 | CLIP-5b | minimax-h3/image-to-video, 768P, 5 s | `CLIP-5b.json` | `gatec/clips/CLIP-5b.mp4` | FF-5b-onepass | collar rises level beside the edge and never covers the silhouette; four hands' fingers stable; chins stay in |
| 12 | CLIP-5d | minimax-h3/image-to-video, 768P, 5 s | `CLIP-5d.json` | `gatec/clips/CLIP-5d.mp4` | FF-5d | a mother's lean (temple on his upper arm), not an embrace; panel still on the glass; light only through the panel |
| 12b | *optional* CLIP-5a-v2 | minimax-h3/image-to-video, 768P, 5 s | `CLIP-5a-v2.json` | `gatec/clips/CLIP-5a-v2.mp4` | FF-5a-onepass-v2 | **only if Q1 is yes.** one clean lift off the hook, one collar, the hook empty afterwards |

H04 and 5c run first among the clips (05-NOTES N9): they are the likeliest to fail on H3, and a route move would change every other clip.

## Calls and cost (one take each)

| | calls | dollars |
|---|---|---|
| Placements H04, 5d (Seedream $0.07) | 2 | $0.14 |
| One-pass frames H50, 3, 5b, 5c (NBP 2K $0.09) | 4 | $0.36 |
| H3 clips H04, 5c (6 s), H50, 3, 5b, 5d: 31 s × $0.04 | 6 | $1.24 |
| **Required** | **12** | **$1.74** |
| Mini comparisons H04, 5c (only if H3 is weak): 11 s × $0.041 | +2 | +$0.45 → $2.19 |
| 5a fix (only if Q1 is yes): 1 NBP + 1 H3 5 s | +2 | +$0.29 → $2.48 |

Retakes: the method allows at most 2 takes per frame (+$0.36 for all four). Retakes re-run the same file. If H50 copies the empty scene's profile or cupped palms, change one variable on take 2: Image 1 → `refs/L1.png`.

## Notes on the proven 5a
- **The 5a frame and test clip don't show what card 5a says.** The card reads "Mom finally took / the collar down". In `FF-5a-onepass.png` the collar hangs on the hook behind the son, Mom stands on the far side and can't reach it, and the clip shows him raising the panel to her. → Q1.
- **The panel shape in the clip.** `CLIP-5a-test-sheet.jpg` squashes each 9:16 frame into a square tile (vertical scale ≈0.56), so the panel looks far wider in the sheet than in the clip. Corrected from the sheet, the clip panel is about h/w ≈0.7 against ≈0.88 in the first frame: some widening, not the "long rectangle" the sheet suggests. I couldn't pull real frames to confirm because the local `ffmpeg` and `ffprobe` fail to load (missing `libx265.216.dylib`). Fix: `brew reinstall x265 ffmpeg`, then build sheets that keep the aspect ratio. Every new clip prompt carries the shape and size lock.
- **The son wears a ring** on his left ring finger in `FF-5a-onepass.png`. The method ruling says rings don't matter in one-pass frames, so this is noted only. The new prompts still list the bare hands.

## Questions (no change made without a yes)
- **Q1 · 5a re-make?** The proven 5a doesn't show "Mom took the collar down". Should we run `FF-5a-onepass-v2` + `CLIP-5a-v2` (Mom at the hook lifting the collar off while he holds the panel, +$0.29), or keep the test clip and accept the caption mismatch?
- **Q2 · Chain vs natural hold.** The owner's example "raise it by its chain" makes the chain rise above the top edge, which breaks the chain rule. I used side-edge and bottom-corner holds, with the chain falling behind, in every held frame. The chain rises only in 5c, where it is being hung. Is that right, or should one shot use the chain lift?
- **Q3 · H50 frame 0 shows his face.** In the shot list his head enters from the top as he lifts the panel. A lift doesn't move his head into frame without a second move. So frame 0 already has his face ¾ at the top, the collar beside it and the panel low. "Face by 1.0 s" holds from frame 0. OK?
- **Q4 · 5c as the hang only.** H3 needs one action, so 5c starts with the collar already back on the hook (her hand resting on it). This is the shot list's own fallback, and the clip is just him hanging the panel. "They hung Bear's suncatcher by the collar" still reads, but the visible "put it back first" step is lost. OK? I used L1 as the background because the earlier `FF-5c-empty` stares into the lens.
- **Q5 · Shot 3 OTS.** From behind his shoulder, a panel whose front faces the camera faces away from him. The accepted FF-3 did the same. Keep it, or turn it toward him and lose the front?
- **Q6 · Hanging finals.** If either v2 placement (#1, #2) fails again, should H04 and 5d also move to a one-pass NBP frame with the panel drawn hanging (size judged by eye), or stay with placement and try a third crop?
</content>
</invoke>
