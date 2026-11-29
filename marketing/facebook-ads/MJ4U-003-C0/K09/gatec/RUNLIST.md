# MJ4U-003-K09 · Gate C stage 1 run list (role 05, 2026-11-29)

Prompts: `marketing/facebook-ads/MJ4U-003-C0/K09/prompts/gatec/<asset>.json` (36 files). Media root `M` = `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/`. References are written as `@file:` paths; resolve them with `scripts/resolve_refs.py <prompt.json> <out.json>` at run time (later rows reference files that earlier rows create).

**Guard:** every file was fed to `research/scripts/generation-prompt-guard.py` in the Producer's Bash form (`kie-cli.mjs run <model> --input "$(cat <file>)"`): all 36 pass, no ACK used. No paid call was made by 05.

**Models:** `nano-banana-pro` (2K, `--max-credits 18`) for views, props, locations and empty scenes; `seedream/5-pro-image-to-image` (quality high, ≈14.5 credits, `--max-credits 15`) for placements, per the adapters README routing table (scale plate row) and stage-1 rule 7.

## Run order

### A. Views 4–8 (each from that person's views 1–3 only; no chaining)

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 1 | GR-4 | view | nano-banana-pro | `gatec/GR-4.json` | `M/refs/GR-4.png` | GR-1…3 | standing full body, slight stoop; charcoal trousers + brown slippers; bare fingers and wrists |
| 2 | GR-5 | view | nano-banana-pro | `gatec/GR-5.json` | `M/refs/GR-5.png` | GR-1…3 | seated in tan wingback; vest + chambray; **no ring at full res** |
| 3 | GR-6 | view | nano-banana-pro | `gatec/GR-6.json` | `M/refs/GR-6.png` | GR-1…3 | cupped palms: 5 + 5 countable, ring fingers bare, chambray cuffs buttoned |
| 4 | GR-7 | view | nano-banana-pro | `gatec/GR-7.json` | `M/refs/GR-7.png` | GR-1…3 | quiet grief, mouth level (not a smile); same man |
| 5 | GR-8 | view | nano-banana-pro | `gatec/GR-8.json` | `M/refs/GR-8.png` | GR-1…3 | open laugh, teeth natural and even, no jaw distortion |
| 6 | LI-4 | view | nano-banana-pro | `gatec/LI-4.json` | `M/refs/LI-4.png` | LI-1…3 | on tiptoe, right thumb forward; reads 14–16 (07 note: not younger); jeans + white sneakers |
| 7 | LI-5 | view | nano-banana-pro | `gatec/LI-5.json` | `M/refs/LI-5.png` | LI-1…3 | kneeling upright, cupped palms; bare fingers |
| 8 | LI-6 | view | nano-banana-pro | `gatec/LI-6.json` | `M/refs/LI-6.png` | LI-1…3 | 5 + 5, bare fingers, plain short nails, coral cuffs |
| 9 | LI-7 | view | nano-banana-pro | `gatec/LI-7.json` | `M/refs/LI-7.png` | LI-1…3 | closed-mouth secret grin, eyes down; studs only |
| 10 | LI-8 | view | nano-banana-pro | `gatec/LI-8.json` | `M/refs/LI-8.png` | LI-1…3 | warm smile, head tilt; same girl |
| 11 | MX-4 | view | nano-banana-pro | `gatec/MX-4.json` | `M/refs/MX-4.png` | MX-1…3 | child of 7–9, navy joggers + grey sneakers; looking up-left |
| 12 | MX-5 | view | nano-banana-pro | `gatec/MX-5.json` | `M/refs/MX-5.png` | MX-1…3 | seated on chair edge, feet dangling, hands on knees |
| 13 | MX-6 | view | nano-banana-pro | `gatec/MX-6.json` | `M/refs/MX-6.png` | MX-1…3 | small cupped hands, 5 + 5, bare wrists |
| 14 | MX-7 | view | nano-banana-pro | `gatec/MX-7.json` | `M/refs/MX-7.png` | MX-1…3 | closed-mouth grin, eyes down |
| 15 | MX-8 | view | nano-banana-pro | `gatec/MX-8.json` | `M/refs/MX-8.png` | MX-1…3 | delight, eyebrows up; same boy |

### B. Generated stills: props and locations

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 16 | PROP-gift-W1 | still | nano-banana-pro | `gatec/PROP-gift-W1.json` | `M/refs/PROP-gift-W1.png` | P-SCENE | paper top edge just below the ears (lower two-thirds covered); folded ears on-model; **no lettering**; plain kraft, pale-blue ribbon; chain falls behind |
| 17 | PROP-gift-W2 | still | nano-banana-pro | `gatec/PROP-gift-W2.json` | `M/refs/PROP-gift-W2.png` | P-SCENE, #16 | paper top edge just below the heart, white florals and name area covered; same paper and ribbon as W1 |
| 18 | PROP-lead | still | nano-banana-pro | `gatec/PROP-lead.json` | `M/refs/PROP-lead.png` | — | worn tan leather, brass clip; no tag, no collar, nothing written |
| 19 | LOC-living | still | nano-banana-pro | `gatec/LOC-living.json` | `M/refs/LOC-living.png` | #18 | window at frame left = chair's right; **full-size sash** (07 note on SCALE-window-sd); mug on sill; lead on chair's left arm; no dog pictures, no Christmas, no readable text; sun out of frame |
| 20 | LOC-car | still | nano-banana-pro | `gatec/LOC-car.json` | `M/refs/LOC-car.png` | — | no badges, screens, stickers or plates |

### C. Empty scenes for the first frames (NBP; the product is added in D)

FF-2 shots (S1A, S1B, S6, S8) run the same file twice (`-a`, `-b`); 05 picks one before placement. All others run once.

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 21–22 | K09-S1A-empty (a, b) | empty | nano-banana-pro | `gatec/K09-S1A-empty.json` | `M/gatec/ff/K09-S1A-empty-a.png`, `-b.png` | GR-1, GR-2, GR-6, GR-7, LOC-living | face y ≈ 17–37 % of height, cupped palms just below middle, **hands empty** (no invented object), bare fingers, window frame left |
| 23–24 | K09-S1B-empty (a, b) | empty | nano-banana-pro | `gatec/K09-S1B-empty.json` | `M/gatec/ff/K09-S1B-empty-a.png`, `-b.png` | LI-1, LI-2, MX-1, MX-3, MX-6, LI-7, MX-7, LOC-car | ages 15 and 8, heads close, Max's cupped palms empty, no car branding |
| 25 | K09-S2-empty | empty | nano-banana-pro | `gatec/K09-S2-empty.json` | `M/gatec/ff/K09-S2-empty.png` | LOC-living, GR-5, GR-7, LI-2, MX-1, MX-4 | Grandpa sharp, head bowed at the lead on left arm; kids from behind; Max's cupped hands behind his back, empty |
| 26 | K09-S3-empty | empty | nano-banana-pro | `gatec/K09-S3-empty.json` | `M/gatec/ff/K09-S3-empty.png` | GR-1, GR-5, LI-1, LI-5, MX-1, MX-4, LOC-living | three faces readable; Lily's cupped palms empty at knee height; Max's hand on her shoulder |
| 27 | K09-S4-empty | empty | nano-banana-pro | `gatec/K09-S4-empty.json` | `M/gatec/ff/K09-S4-empty.png` | GR-3, GR-6, LI-1, MX-1, LOC-living | high over-shoulder; cupped palms centred; chambray cuffs; kids soft above |
| 28–29 | K09-S6-empty (a, b) | empty | nano-banana-pro | `gatec/K09-S6-empty.json` | `M/gatec/ff/K09-S6-empty-a.png`, `-b.png` | GR-1, GR-8, LI-8, MX-2, MX-7, LOC-living | laugh starting; raised cupped palms at eye height in front of the window; three faces visible |
| 30 | K09-S7-empty | empty | nano-banana-pro | `gatec/K09-S7-empty.json` | `M/gatec/ff/K09-S7-empty.png` | GR-1, GR-4, LI-1, LI-4, MX-1, MX-8, LOC-living | Lily's thumb on glass ≈ two hand-lengths above Grandpa's fingertips, clear glass between; **mug on sill in frame** (anchor) |
| 31–32 | K09-S8-empty (a, b) | empty | nano-banana-pro | `gatec/K09-S8-empty.json` | `M/gatec/ff/K09-S8-empty-a.png`, `-b.png` | GR-1, GR-5, LI-1, LI-8, MX-1, MX-5, PROP-lead, LOC-living | six arms placed and countable; lead on left arm; clear glass area upper left with a measurable pane |

### D. Placements (Seedream with a red box at the measured size)

For every row: (1) 05 or the Producer picks the empty take; (2) measure the anchor in px on it; (3) px/cm = anchor px ÷ anchor cm; (4) box width = 15.2 cm × px/cm (× the factor in the row), box height = width ÷ 1.19 (× 0.87 where the panel tilts back); (5) draw it with `scripts/scale_plate.py box <empty> <marked> x0 y0 x1 y1` and save to `M/gatec/ff/_build/K09-<shot>-marked.png`; (6) run the placement. **Crop method** (box under ~30 % of the image width): crop a square so the box is ≈50 % of the crop width, upscale ×3, mark the crop, place at 1:1, scale back and paste with a 40 px feathered edge (`scale_plate.py` steps, K01/K06 door plates). If the measured box differs from the target share by more than 25 %, stop and hand the empty back to 05: the framing is off, not the box.

Each placement passes the matching scale plate as Image 3 (E45): SCALE-hands-v4 for hand shots, SCALE-window-sd for window shots. W = empty image width in px.

| # | asset | kind | model | prompt file | save to | depends on | anchor and target box | self-check focus |
|---|---|---|---|---|---|---|---|---|
| 33 | K09-S1A-ff | place | seedream/5-pro-image-to-image | `gatec/K09-S1A-ff.json` (9:16) | `M/gatec/ff/K09-S1A-ff.png` | #21/22 pick, PROP-gift-W2, SCALE-hands-v4 | Grandpa's palm breadth across the knuckles = 8.5 cm → box ≈ 1.8 palms wide, height × 0.87 (tilt); bottom edge on the palms; target ≈ 0.44 W. Cross-check ≈ 1 face width | paper at W2 (head, chest, heart only); no lettering; 5 + 5 fingers; 6 in ±15 % vs SCALE-hands-v4 ratio; chain falls behind |
| 34 | K09-S1B-ff | place | seedream | `gatec/K09-S1B-ff.json` (9:16) | `M/gatec/ff/K09-S1B-ff.png` | #23/24 pick, PROP-gift-W1, SCALE-hands-v4 | Max's palm breadth = 6.0 cm → ≈ 2.5 child palms; target ≈ 0.40 W. Cross-check ≈ 1.15 × his face width | W1 (ears only above paper); child hands small and bare; Lily's fingertips on the sleeve side |
| 35 | K09-S2-ff | place | seedream | `gatec/K09-S2-ff.json` (9:16) | `M/gatec/ff/K09-S2-ff.png` | #25, PROP-gift-W1, SCALE-hands-v4 | Max's palm breadth (back of hand) = 6.0 cm → ≈ 2.5 palms; cross-check ≈ 0.55 × his shoulder width (≈ 28 cm). Expected ≈ 0.30 W: crop method if under 0.30 W | gift soft like his hands, front to camera, ears readable; Grandpa still sharp |
| 36 | K09-S3-ff | place | seedream | `gatec/K09-S3-ff.json` (1:1 crop) | `M/gatec/ff/K09-S3-ff.png` | #26, PROP-gift-W1, SCALE-hands-v4 | Lily's palm breadth = 7.5 cm → ≈ 2.0 palms, width × 0.9 (front turned toward Grandpa); target ≈ 0.28 W → **crop method** | giver → receiver reads; W1; her fingers bare; gift not floating |
| 37 | K09-S4-ff | place | seedream | `gatec/K09-S4-ff.json` (9:16) | `M/gatec/ff/K09-S4-ff.png` | #27, PROP-gift-W1, SCALE-hands-v4 | Grandpa's palm breadth = 8.5 cm → ≈ 1.8 palms, height × 0.87 (tilt); target ≈ 0.57 W | thumbs on the paper front, clear of the head; W1; ears sharp; 5 + 5 |
| 38 | K09-S6-ff | place | seedream | `gatec/K09-S6-ff.json` (1:1 crop) | `M/gatec/ff/K09-S6-ff.png` | #28/29 pick, P-SCENE, SCALE-hands-v4, P-34R | Grandpa's palm breadth = 8.5 cm → 1.8 palms × 0.87 (30° turn) ≈ 1.55 palms; target ≈ 0.21 W → **crop method** | bare panel on-model, name area unreadable (< 26 px at 1080 w); colour glow on the panel only, none on faces or wall (E43); chain falls behind; P-34R edge copied black, not bronze (07 S3 note) |
| 39 | K09-S7-ff | place | seedream | `gatec/K09-S7-ff.json` (1:1 crop) | `M/gatec/ff/K09-S7-ff.png` | #30, P-SCENE, SCALE-window-sd | Mug on the sill = 9.5 cm tall → px/cm, × 0.95 (glass just behind the mug); box top 13 cm below Lily's thumb tip; cross-check ≈ 0.22 of the 70 cm lower pane; target ≈ 0.20 W → **crop method** | hanging shot: chain V up to one clear cup under her thumb; Grandpa's fingertips on the bottom edge; panel flat on glass; no glow on faces |
| 40 | K09-S8-ff | place | seedream | `gatec/K09-S8-ff.json` (1:1 crop) | `M/gatec/ff/K09-S8-ff.png` | #31/32 pick, **#39 accepted**, P-SCENE, SCALE-window-sd | No same-plane object in S8: take the lower pane's glass width in cm from #39 (pane px ÷ mug px/cm), then measure the same pane in S8 → px/cm, box × 0.95; fallback ≈ 0.22 × pane width; target ≈ 0.16 W → **crop method** | panel in window, soft, flat on glass, where S7 left it; on-model at playback size; faces unlit by colour |

## Calls and cost

| block | calls | model | unit | dollars | credits |
|---|---|---|---|---|---|
| A views 4–8 | 15 | NBP 2K | $0.09 | $1.35 | 270 |
| B props + locations | 5 | NBP 2K | $0.09 | $0.45 | 90 |
| C empty scenes (8 files, 4 run twice) | 12 | NBP 2K | $0.09 | $1.08 | 216 |
| D placements | 8 | Seedream 5 Pro i2i | ≈ $0.0725 | $0.58 | ≈ 116 |
| **stage 1 total** | **40** | | | **$3.46** | **≈ 692** |

Against `K09/asset-plan.md`: the same items were planned at 32 stills = $2.88 (views $1.35, props/locations $0.45, first frames $1.08). The 8 placements (+$0.58) are new from stage-1 rule 7, which came after the plan. Take counts are unchanged: one prompt per still, FF 2 only where the plan says so. Retakes are re-runs of the same file from the reserve ($0.59 for 3 stills + 2 clips). K09 planned total moves from $8.63 to $9.21, still under the ≈ $10 target.

## Deviations from `shotlist.md` built into these prompts (05's own "how"; owner or Producer may overrule)

1. **Cupped palms in every in-hand shot** (S1A, S1B, S3, S4, S6), per stage-1 rule 6 and the Gate B lesson that a two-sided grip lets NBP space the hands for an oversized panel. GR-6, LI-6 and MX-6 are therefore cupped palms, not palms down.
2. **S2:** Max carries the gift behind his back on cupped hands, front to the camera. Seen from behind the kids, "held at his chest, ears to camera" would show the gift's back.
3. **S7:** Grandpa steadies the panel with one hand's fingertips on its bottom edge, not two hands on two corners, so his hand spacing cannot set the panel width. The panel still never swings free.
4. **S1B frame 0:** Lily's fingertips touch the sleeve's side; the flap lift is left to the clip.
5. **LOC-living has a white mug on the sill** as the S7 anchor (carried to S8 through the pane width), and a full-size sash (07 note).
6. **Wrap states measured from the top:** W1 = paper top edge just below the ears (covers the lower two-thirds), W2 = just below the heart (lower half). The shot list's "≈ 35 % / ≈ 52 %" read from the top; read from the bottom, W1 would expose the name.
7. **Props are shot front-on, standing** (not flat from 45° above) so they work as the placement structure reference. They carry no scale plate: they are not shots, and their size is set by the box in D.
