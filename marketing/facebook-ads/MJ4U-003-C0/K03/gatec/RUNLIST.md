# K03 · Gate C stage 1 run list (role 05, 2026-11-29)

Stills only: views 4–8, empty scenes, first frames and generated stills. No video. **Role 05 ran no paid call.** The Producer runs every row in order.

- **Prompt files:** `marketing/facebook-ads/MJ4U-003-C0/K03/prompts/gatec/<asset>.json`.
  - Nano Banana Pro rows use `{prompt, image_input, aspect_ratio, resolution: 2K, output_format}`.
  - Seedream placement rows use the `scripts/scale_plate.py place` shape: `{prompt, image_urls, aspect_ratio, quality: high, output_format}`.
  - References are `@file:` paths. Resolve them with `python3 scripts/resolve_refs.py <json> <resolved.json>` at run time.
- **Guard:** every file was checked locally against `research/scripts/generation-prompt-guard.py` (the same input the hook reads). All 27 pass with no ACK, 135–247 words each.
- **Media root:** `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K03/`. Below, `refs/` and `gatec/ff/` are relative to it.
  - Empty scenes save as `gatec/ff/<asset>.png`.
  - Marked inputs for placements go in `gatec/ff/_build/<asset>-marked.png`.
  - The pasted-back result is the first frame: `gatec/ff/FF-<shot>.png` or `gatec/ff/STILL-<shot>.png`.
- **References:** only accepted Gate B files. Views 1–3 are the character refs for views 4–8 (never view 4 → 5). `P-SCENE` (name-free) is the product reference. `P-SP1-hands-v2` (in hands) or `P-SP2-window-v3` (hanging) is the scale reference in every product call. `P-34L` / `P-34R` are the product references for angled shots.
- **LOC refs:** the empty scenes FF-S2-empty (L1) and STILL-B6a-empty (L2) are the background refs for later frames of the same place. They are empty on purpose, so no second panel gets copied in. **Look at each at full resolution for ghost objects (especially in the cupped hands) before any later row uses it.**

## Run order

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 1 | C1-V4 | view | nano-banana-pro | `prompts/gatec/C1-V4.json` | `refs/C1-V4.png` | C1-V1..3 | full body standing, head to shoes; gold band on left ring finger only, wrists bare; tan flats; reads 60–68 |
| 2 | C1-V5 | view | nano-banana-pro | `prompts/gatec/C1-V5.json` | `refs/C1-V5.png` | C1-V1..3 | seated full body; 5+5 fingers on her knees; one band, left hand |
| 3 | C1-V6 | view | nano-banana-pro | `prompts/gatec/C1-V6.json` | `refs/C1-V6.png` | C1-V1..3 | 5+5 countable fingers; band on her left hand (viewer-right) only; rust cuffs at the wrists |
| 4 | C1-V7 | view | nano-banana-pro | `prompts/gatec/C1-V7.json` | `refs/C1-V7.png` | C1-V1..3 | reads as laughing through tears (lifted cheeks, open laugh, wet eyes), not sobbing; same face and hair as V1 |
| 5 | C2-V4 | view | nano-banana-pro | `prompts/gatec/C2-V4.json` | `refs/C2-V4.png` | C2-V1..3 | glasses identical; collar points; one band on the left hand; khaki chinos, brown shoes |
| 6 | C2-V5 | view | nano-banana-pro | `prompts/gatec/C2-V5.json` | `refs/C2-V5.png` | C2-V1..3 | seated; 5+5 fingers; glasses on; band on the left hand only |
| 7 | C2-V6 | view | nano-banana-pro | `prompts/gatec/C2-V6.json` | `refs/C2-V6.png` | C2-V1..3 | 5+5 fingers; band on his left hand (viewer-right); olive cuffs |
| 8 | C3-V4 | view | nano-banana-pro | `prompts/gatec/C3-V4.json` | `refs/C3-V4.png` | C3-V1..3 | **sleeves rolled at mid-forearm** (07 N2); ring fingers and wrists bare; white sneakers |
| 9 | C3-V6 | view | nano-banana-pro | `prompts/gatec/C3-V6.json` | `refs/C3-V6.png` | C3-V1..3 | roll folds visible; 5+5 fingers; no ring, no watch |
| 10 | C4-V4 | view | nano-banana-pro | `prompts/gatec/C4-V4.json` | `refs/C4-V4.png` | C4-V1..3 | **sleeves pushed to mid-forearm** (07 N2); hair puff; silver hoops; fingers bare |
| 11 | C4-V6 | view | nano-banana-pro | `prompts/gatec/C4-V6.json` | `refs/C4-V6.png` | C4-V1..3 | mustard sleeves pushed up; 5+5 fingers; bare |
| 12 | FF-S2-empty | empty | nano-banana-pro | `prompts/gatec/FF-S2-empty.json` | `gatec/ff/FF-S2-empty.png` | C1-V5, C2-V5, C4-V6 | **cupped palms empty, no ghost object**; Dad's face ¾ at right third, glasses; daughter's hand on Mom's left shoulder; rings; becomes LOC-L1 |
| 13 | STILL-B6a-empty | empty | nano-banana-pro | `prompts/gatec/STILL-B6a-empty.json` | `gatec/ff/STILL-B6a-empty.png` | C1-V4, C2-V4, C3-V4, C4-V4 | Dad on the stool, palm on the cup at head height; glass under the cup clear; four people right; focus on Dad and the daughter; becomes LOC-L2 |
| 14 | STILL-B4b | still | nano-banana-pro | `prompts/gatec/STILL-B4b.json` | `gatec/ff/STILL-B4b.png` | C3-V6, C4-V6 | each print matches D1–D4 (breed, pose, fade, border); **no panel anywhere**; no writing on prints or tape; two different sleeves; 5 fingers each |
| 15 | FF-1B-empty | empty | nano-banana-pro | `prompts/gatec/FF-1B-empty.json` | `gatec/ff/FF-1B-empty.png` | C1-V7, C4-V6, #12 | face upper-middle, eyes down, wet; lower third plain cardigan front; daughter's hand on her right shoulder |
| 16 | FF-1A-empty | empty | nano-banana-pro | `prompts/gatec/FF-1A-empty.json` | `gatec/ff/FF-1A-empty.png` | C1-V6, C3-V6, #12 | box top clear between their hands; faces at the top thirds; plain box (no print); son's cuffs rolled |
| 17 | FF-B4-empty | empty | nano-banana-pro | `prompts/gatec/FF-B4-empty.json` | `gatec/ff/FF-B4-empty.png` | C1-V6, C3-V4, C4-V4, #12 | Mom's **left** hand ≈25 % frame width, index extended, band; both kids recognisable, soft |
| 18 | FF-B3-empty | empty | nano-banana-pro | `prompts/gatec/FF-B3-empty.json` | `gatec/ff/FF-B3-empty.png` | C1-V4, C2-V4, #12 | dog-door flap and worn step readable; **yard empty of dogs**; no photos anywhere; cupped hands at her right hip visible from behind |
| 19 | FF-B6b-empty | empty | nano-banana-pro | `prompts/gatec/FF-B6b-empty.json` | `gatec/ff/FF-B6b-empty.png` | C2-V6, #13 | cup ≈1/12 frame width at the top centre; glass clear below it; Dad's hand flat on the glass, band; three box tops |
| 20 | STILL-B6c | still | nano-banana-pro | `prompts/gatec/STILL-B6c.json` | `gatec/ff/STILL-B6c.png` | C1-V7, C2-V4, C3-V4, C4-V4, #13 | Mom sharp, the daughter sharp, the men soft; four touching; panel ¾ on-model, front visible, chain V to the cup, no letters; all heads inside the centre 4:5 area |
| 21 | FF-S2 | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-S2-place.json` | `gatec/ff/FF-S2.png` | #12 + box P1 | 8 in vs Dad's face and her cupped hands (±20 %); ≤40 % frame width; chain falls behind; silhouettes in order GSD, Lab, Cocker, Collie; no letters |
| 22 | FF-1B | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-1B-place.json` | `gatec/ff/FF-1B.png` | #15 + box P2 | the frame bottom cuts the panel **above the name line**; four heads readable; ≈1.6 face widths |
| 23 | FF-1A | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-1A-place.json` | `gatec/ff/FF-1A.png` | #16 + box P3 | torn corner shows the spiral and Lady's head and ears; kraft paper plain; hands unchanged, 5 fingers each |
| 24 | FF-B4 | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-B4-place.json` | `gatec/ff/FF-B4.png` | #17 + box P4 | GSD head on-model, ear tip just short of the fingertip; names out of frame; ≈2.4 of her hand breadths |
| 25 | FF-B3 | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-B3-place.json` | `gatec/ff/FF-B3.png` | #18 + box P5 | panel ≤20 % frame width, front toward camera at ¾ (no back), on her cupped palms, chain down |
| 26 | STILL-B6a | place | seedream/5-pro-image-to-image | `prompts/gatec/STILL-B6a-place.json` | `gatec/ff/STILL-B6a.png` | #13 + box P6 | hangs from the cup under Dad's palm, chain V, top edge ≈0.54 panel widths below the cup; size vs Dad's head |
| 27 | FF-B6b | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-B6b-place.json` | `gatec/ff/FF-B6b.png` | #19 + box P7 | ≤45 % frame width; ≈5 cup widths; no glow from the panel; any colour only on the sill (E43); no letters |

## Placement notes (box steps; P1–P7)

Common method (`scripts/scale_plate.py`, routing table "Scale plate"):
1. Measure the anchor in the empty scene's pixels. px/cm = anchor px / anchor cm.
2. Box = true size × px/cm. Panel 20.3 × 16.9 cm (8 in × 6.7 in). Draw with `scale_plate.py box`.
3. **Crop method** when the box is under 30 % of the image width: crop around the box so it is ≈50 % of the crop width (crop ratio 3:4, which Seedream accepts), upscale ×3, place, scale back, paste with a 40 px feather.
4. **Pad method** (P2, P4: the panel continues below the frame):
   - extend the canvas downward with a flat fill by 0.5 × box height and draw the **full** box
   - crop a 3:4 region holding the whole box at 55–65 % of its width, then place
   - scale back and paste **only the rows above the original bottom edge** (40 px feather); the pad is thrown away
5. The prompt JSON's `aspect_ratio` matches the marked input: 9:16 if uncropped, 3:4 if cropped. Change it if the box falls on the other side of the 30 % line.
6. Report px/cm, the box and the measured result. 07 measures again with a ±20 % band (6.4–9.6 in).

| box | shot | anchor (cm) | box size | position | method |
|---|---|---|---|---|---|
| P1 | FF-S2 | Dad's face cheek to cheek at eye level 14.5; cross-check: her two cupped palms side by side ≈17 (P-SP1: panel ≈2.47 single palms) | 20.3 × 16.9 cm; target ≤40 % W | bottom edge on the line of her palm heels, centred on her hands | full frame if ≥30 % W, else crop |
| P2 | FF-1B | Mom's face cheek to cheek 14; the panel stands ≈25 cm in front of her face, so +10 % | 22.3 × 18.6 cm (≈1.6 face widths) | horizontally centred under her chin; **frame bottom crosses the panel at 62 % of its height** (just below the hearts; the name line is at ≈69 %), so box top = H − 0.62 × box h | pad |
| P3 | FF-1A | palms on the box top, same depth as the package: Mom 8.5, son 9.0 | package 21.5 × 18 cm (≈2.5 of her palm widths); target ≈38 % W | bottom edge on the box top, centred between their hands | full frame if ≥30 % W, else crop |
| P4 | FF-B4 | Mom's hand breadth across the knuckles 8.5 (at the panel's depth) | panel turned 15° → 19.6 × 16.9 cm; target ≈70 % W (accept 60–80 %) | frame bottom crosses at 62 % of the panel height; shift the box so Lady's left ear tip (measure its x/y fraction on `P-SCENE`) sits ≈2 cm right of the fingertip | pad |
| P5 | FF-B3 | her cupped palms ≈17; cross-check her head width from behind ≈15 | panel at ≈30° (P-34R) → 17.6 × 16.9 cm bounding box; ≤20 % W expected | bottom edge on her palm heels in front of her right hip | crop (3:4, box ≈50 %) |
| P6 | STILL-B6a | Dad's head crown to chin 23 (profile); cup 4 | panel at ≈45° to camera → 14.4 × 16.9 cm bounding box (≈0.88 × 0.73 head heights) | top-edge centre 11 cm (≈0.54 panel widths) below the cup centre (11.8 in chain: two 5.9 in legs over a 4 in half-span → 4.3 in drop) | crop (3:4) |
| P7 | FF-B6b | cup 4 (prompted ≈1/12 W); cross-check Dad's palm 9 | 20.3 × 16.9 cm (≈5 cup widths); target ≤45 % W | centred under the cup, top-edge centre 11 cm below the cup centre | full frame (expected ≈40 % W) |

- **P6 product reference:** default `P-34L` (its left edge is the near one). If the window wall in STILL-B6a-empty recedes to the left instead, swap `image_urls[1]` to `P-34R.png`. Never mirror.
- **If a box comes out over its width cap** (P1 >40 %, P7 >45 %), the empty scene is framed too tight. Re-run the empty row; don't shrink the panel.

## Calls and cost

| group | calls | model | $ each | $ |
|---|---|---|---|---|
| Views 4–8 (C1 V4–V7, C2 V4–V6, C3 V4/V6, C4 V4/V6) | 11 | Nano Banana Pro 2K | 0.09 | 0.99 |
| Empty scenes (S2, B6a, 1B, 1A, B4, B3, B6b) | 7 | Nano Banana Pro 2K | 0.09 | 0.63 |
| Generated stills with no placement (B4b, B6c) | 2 | Nano Banana Pro 2K | 0.09 | 0.18 |
| Placements (S2, 1B, 1A, B4, B3, B6a, B6b) | 7 | Seedream 5 Pro i2i, high | 0.07 | 0.49 |
| **Stage 1, one take each** | **27** | | | **$2.29** (≈458 kie credits: 20 × 18 + 7 × 14) |

Against `asset-plan.md`:
- Ceilings: later views $1.17 + first frames and stills $2.43 = **$3.60**. Floors: $0.99 + $2.07 = $3.06.
- Stage 1 first pass: **$2.29**, leaving **$1.31** for re-runs (≈14 Nano Banana Pro calls, or a mix with $0.07 re-placements).
- The asset plan's multi-take counts (FF-1A ×3, FF-S2 ×3, B6a/B6c ×3, the rest ×2) become re-runs of the same file from that headroom, after self-check.
- The two-step frames (empty + place = $0.16) cost more per frame than one $0.09 still. That is the price of rule 7 (true scale), and it fits inside the ceiling.
- Every image goes on the ledger with `--purpose gatec-ff` or `gatec-view`.
