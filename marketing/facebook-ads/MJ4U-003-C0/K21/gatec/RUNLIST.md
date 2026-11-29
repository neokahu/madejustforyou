# MJ4U-003-K21 · Gate C stage 1 run list (role 05, 2026-11-29)

Prompts only. Role 05 ran **no** paid call. The Producer runs every row in order, one call per Bash command, in the form from `05-BRIEF-FOR-VISUAL-DIRECTORS.md` "Pass 2: Method", after `python3 scripts/resolve_refs.py <prompt.json> <resolved.json>` turns each `@file:` into an upload URL.
All 30 prompt files passed a dry run of `research/scripts/generation-prompt-guard.py` (no block, no warning; image cap 250 words, longest 245).

- Prompts: `marketing/facebook-ads/MJ4U-003-C0/K21/prompts/gatec/<asset>.json`
- Media root (all "save to" paths below are relative to it): `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K21/`
- References: accepted Gate B files only (`refs/C1-V1..V3`, `refs/C2-V1b/V2/V3`, `refs/D1-A`, `refs/D1-B`, `refs/P-SCENE`, `refs/P-34L`, `refs/P-34R`, `refs/PS1-hands-v3`, `refs/PS2-window-sd2`). Nothing from `_build/` or `_rejected/` is sent.
- Models: views, locations, empty scenes and the memory still on `nano-banana-pro` (2K, `--max-credits 18`); placements on `seedream/5-pro-image-to-image` (quality high, ≈14.5 credits, $0.0725).

## How the first frames are built (brief rule 7)
Every K21 first frame shows the panel next to a measurable anchor (his palms, or the window pane), so all eight are **empty scene (NBP) → local box → Seedream placement**:
1. Run the `<shot>-empty` prompt. **Check it at full resolution for a ghost object between his hands** (lesson from fix pass 2) and for rings; reject before measuring.
2. Measure the anchor in px, compute px/cm, draw the box at true size with `scripts/scale_plate.py box`.
3. Crop method: crop a 3:4 region so the box is ≈50 % of the crop width, upscale ×3, save as `gatec/_build/<shot>-crop-marked.png`, run `<shot>-place`, scale back and paste into the empty scene with a 40 px feathered edge → `gatec/ff/<shot>.png`. (A2's box is ≈35 % of the frame: a full-frame placement is allowed, but the crop prompt works for both; keep the 3:4 crop for consistency.)
4. Each placement carries `P-SCENE` (structure and texture), the angle view where the shot is oblique, and the matching scale plate (`PS1-hands-v3` for hands, `PS2-window-sd2` for the window) as a pose reference (E45).

Grips (brief rule 6, chain rule): face-up carries (A1, A2, B2, S2) rest the panel **flat on his two upturned palms**, thumbs on the black frame at the left and right edges, no hand on the top edge. Upright holds (B1, S3) stand the panel **on his cupped palms**. Every held panel uses the falling-chain wording; only S5b and S6 (hanging) run the chain up to the cup.

## Run order

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 1 | C1-V4 back view | view | nano-banana-pro | `prompts/gatec/C1-V4.json` | `refs/C1-V4.png` | C1-V1..V3 | bald crown + silver-white fringe + beard edge from behind match V1; shawl collar flat; hands out of frame |
| 2 | C1-V5 full standing | view | nano-banana-pro | `prompts/gatec/C1-V5.json` | `refs/C1-V5.png` | C1-V1..V3 | charcoal trousers, brown shoes, two lower buttons done; both hands at full res: bare ring fingers, no watch |
| 3 | C1-V6 hands | view | nano-banana-pro | `prompts/gatec/C1-V6.json` | `refs/C1-V6.png` | C1-V1..V3 | 5 + 5 countable fingers, gap between hands, **no ring, band or watch** (07 asked for this view) |
| 4 | C1-V7 hopeful small smile | view | nano-banana-pro | `prompts/gatec/C1-V7.json` | `refs/C1-V7.png` | C1-V1..V3 | closed-mouth small smile, distinct from V8; same face and beard |
| 5 | C1-V8 warm open smile | view | nano-banana-pro | `prompts/gatec/C1-V8.json` | `refs/C1-V8.png` | C1-V1..V3 | open smile, eyes creased; turned ¾ right; identity holds |
| 6 | C2-V4 full standing | view | nano-banana-pro | `prompts/gatec/C2-V4.json` | `refs/C2-V4.png` | C2-V1b, V2, V3 | locs tied back low; blue jeans, white sneakers; bare hands and wrists; plain gold studs only |
| 7 | C2-V5 seated with mug, laughing | view | nano-banana-pro | `prompts/gatec/C2-V5.json` | `refs/C2-V5.png` | C2-V1b, V2, V3 | mug plain white (no print); fingers around it countable; no ring; locs still tied back |
| 8 | C2-V6 hands | view | nano-banana-pro | `prompts/gatec/C2-V6.json` | `refs/C2-V6.png` | C2-V1b, V2, V3 | 5 + 5 fingers, **no ring, no bracelet** |
| 9 | C2-V7 moved | view | nano-banana-pro | `prompts/gatec/C2-V7.json` | `refs/C2-V7.png` | C2-V1b, V2, V3 | right fingertips on lips with five fingers; eyes glistening, **cheeks dry (no tears)** |
| 10 | C2-V8 warm smile | view | nano-banana-pro | `prompts/gatec/C2-V8.json` | `refs/C2-V8.png` | C2-V1b, V2, V3 | smile, cheeks lifted; turned ¾ right; identity holds |
| 11 | L1 her house front | still (location) | nano-banana-pro | `prompts/gatec/L1.json` | `refs/L1.png` | — | grey-blue clapboard, 3 steps, white door, 6-over-1 sash window left of door, slate-blue bowl; hedge with centre gap; **trees in leaf** (07 season note); no decor, numbers or lettering |
| 12 | L2 picket fence and gate | still (location) | nano-banana-pro | `prompts/gatec/L2.json` | `refs/L2.png` | L1 | hip-high white picket fence, gate open at centre; same season and light as L1; no hedge |
| 13 | L3 inside her front window | still (location) | nano-banana-pro | `prompts/gatec/L3.json` | `refs/L3.png` | L1 | same 6-over-1 sash as L1 and PS2; glass bare; no light patterns on walls; no pictures of dogs |
| 14 | A1-empty | empty | nano-banana-pro | `prompts/gatec/A1-empty.json` | `gatec/ff/A1-empty.png` | C1-V4, L1 | over his **right** shoulder; empty upturned palms side by side, little fingers touching, **no ghost object**; hedge only (no fence or gate); woman readable in her window; bowl by the door |
| 15 | A2-empty | empty | nano-banana-pro | `prompts/gatec/A2-empty.json` | `gatec/ff/A2-empty.png` | C1-V4, L1, A1-empty | in the hedge gap mid-stride; same house and light as A1-empty; she is still at the window; empty palms, no ghost |
| 16 | B1-empty | empty | nano-banana-pro | `prompts/gatec/B1-empty.json` | `gatec/ff/B1-empty.png` | C1-V5, L2 | frontal, head to mid-thigh, in the open gate; cupped empty palms at lower chest, ≈17 cm across; bare fingers; no hedge |
| 17 | B2-empty | empty | nano-banana-pro | `prompts/gatec/B2-empty.json` | `gatec/ff/B2-empty.png` | C1-V5, L1 | true profile, walking left to right; feet planted; nobody in her window; her house matches L1 |
| 18 | S2-empty | empty | nano-banana-pro | `prompts/gatec/S2-empty.json` | `gatec/ff/S2-empty.png` | L1 | high angle from the porch; bowl lower-left, blank (no paw print); plain mat; his face ¾; palms empty |
| 19 | S3-empty | empty | nano-banana-pro | `prompts/gatec/S3-empty.json` | `gatec/ff/S3-empty.png` | C2-V7, C1-V7, L1 | door open inward; her profile at right, left hand on the door edge; his face ¾; his cupped palms between them at her chest height; two sharp faces only |
| 20 | S5b-empty | empty | nano-banana-pro | `prompts/gatec/S5b-empty.json` | `gatec/ff/S5b-empty.png` | C1-V4, L3 | camera square to the window; her palm on a ≈4 cm clear cup just under the meeting rail; his left fingertips on the glass at pane centre; both from behind, hair and clothes on-model |
| 21 | S6-empty | empty | nano-banana-pro | `prompts/gatec/S6-empty.json` | `gatec/ff/S6-empty.png` | L3 | ≈40° off the window axis from the right; window and cup at frame-left; her farther, him nearer; his hands clasped (no ring); faces ¾ |
| 22 | S5a memory still | still | nano-banana-pro | `prompts/gatec/S5a.json` | `gatec/ff/S5a.png` | C2-V5, L1, L2 | **hold until N4 is ruled (question 1)**. Bailey = D1 (tricolour, drop ears, 4 legs, 1 tail, plain collar, no tag text); past grade; ≤2 sharp faces; no panel |
| 23 | A1 placement | place | seedream/5-pro-image-to-image | `prompts/gatec/A1-place.json` | `gatec/ff/A1.png` | A1-empty + box + crop | see placement A1 below |
| 24 | A2 placement | place | seedream/5-pro-image-to-image | `prompts/gatec/A2-place.json` | `gatec/ff/A2.png` | A2-empty + box + crop | see placement A2 |
| 25 | S5b placement | place | seedream/5-pro-image-to-image | `prompts/gatec/S5b-place.json` | `gatec/ff/S5b.png` | S5b-empty + box + crop | see placement S5b |
| 26 | S2 placement | place | seedream/5-pro-image-to-image | `prompts/gatec/S2-place.json` | `gatec/ff/S2.png` | S2-empty + box + crop | see placement S2 |
| 27 | S3 placement | place | seedream/5-pro-image-to-image | `prompts/gatec/S3-place.json` | `gatec/ff/S3.png` | S3-empty (mirrored) + box + crop | see placement S3 (now **P-34R**, staging mirrored, Producer ruling 2026-11-30) |
| 28 | S6 placement | place | seedream/5-pro-image-to-image | `prompts/gatec/S6-place.json` | `gatec/ff/S6.png` | S6-empty + box + crop, S5b (continuity) | see placement S6 |
| 29 | B1 placement | place | seedream/5-pro-image-to-image | `prompts/gatec/B1-place.json` | `gatec/ff/B1.png` | B1-empty + box + crop | see placement B1 |
| 30 | B2 placement | place | seedream/5-pro-image-to-image | `prompts/gatec/B2-place.json` | `gatec/ff/B2.png` | B2-empty + box + crop | see placement B2 |

Placements follow the shot list's priority: **A1, A2, S5b first** (the hardest product-motion shots), then S2, S3, S6, B1, B2. Rows 14–21 can run in any order once their views and plates exist.

## Placement notes (anchor, px per cm, target box)
Panel: 8 in = 20.3 cm wide × 17.0 cm tall (aspect 1.19). Band 6.4–9.6 in. NBP 9:16 output is 1536 × 2752, so the shot list's 1080-wide pixel targets × 1.42.
Palm anchor = the back of one hand across the knuckles = 8.5 cm, so **px/cm = palm px ÷ 8.5** and the panel is ≈2.4 palm widths. Cupped hands side by side span ≈17 cm (the panel is ≈1.2× the span).

| shot | anchor and method | target box (on the 1536-wide empty scene) | cross-check | crop |
|---|---|---|---|---|
| **A1** | palm width (either hand, knuckle line) → W = 20.3 cm × px/cm | W ≈ 340–430 px (shot list 240–300 px at 1080), centred x ≈ 800–1220, y ≈ 1350–1680; H ≈ 0.75 W for the face-up view from above and behind (match the tilted quad in `PS1-hands-v3`: top edge ≈777, depth ≈540 at ≈785 across) | half his shoulder width (≈42 cm shoulders); box clear of the action rail (x < 1280 below y 1560) | yes (box ≈25 % of width) |
| **A2** | palm width, as A1 | W ≈ 540 px (shot list ≈380 at 1080), x ≈ 600–1140, y ≈ 1390–1760; H ≈ 0.75 W | as A1 | 3:4 crop for consistency (box ≈35 %) |
| **S5b** | **lower-pane glass width = 60 cm** → panel = 0.33 × glass width (band 0.27–0.40); px/cm = glass px ÷ 60 | W ≈ 0.33 × measured glass px (shot list ≈280 at 1080 → ≈400 px), centred under her cup, bottom edge at his fingertips; H = W ÷ 1.19 | his left palm at the same depth (2.4 palms); cup ≈4 cm ≈ 1/5 of the panel | yes |
| **S2** | palm width (seen from above) | W = 20.3 cm × px/cm; H ≈ 0.6–0.7 W (steeper top-down view than A1) | step riser ≈18 cm at about the same depth; Beagle outline must read from above | yes |
| **S3** | span of his cupped hands ≈17 cm → px/cm = span ÷ 17 | panel seen at its ¾ angle: H = 17 cm × px/cm; W = H × (panel w/h **measured on `P-34R`** = 0.71; staging mirrored) | ≈1.35× his head width (≈15 cm) only if his head is at the panel's depth; it stands on his palms, front toward her | yes |
| **S6** | **lower-pane glass width at the same ¾ angle** → W = 0.33 × projected glass width (same plane, same foreshortening) | box hung from the cup already in the scene, top edge ≈ one hand-width under the cup; aspect = panel w/h **measured on `P-34R`** (shot list ≈210 px at 1080 → ≈300 px) | ≈1.1× his head width after depth (it is ≈1 m behind them); shrink ≈10 % if it reads larger than the pane rule | yes (≈19 %) |
| **B1** | span of his cupped hands ≈17 cm (or one palm 8.5 cm) | W ≈ 400 px (shot list ≈280 at 1080), standing on his palms, front square to camera; H = W ÷ 1.19 | 1.35× his head width (same depth, frontal) | yes (≈26 %) |
| **B2** | his full height ≈178 cm (crown to sole, profile) → px/cm = height px ÷ 178; palm as a second check where visible | W = 20.3 cm × px/cm (≈0.114 × his height; shot list ≈180 px at 1080 → ≈255 px); H ≈ 0.35 W (face-up, tilted 20° toward camera, seen side-on) | head length ≈23 cm → panel ≈0.9 head lengths | yes |

07 measures every placed frame against its anchor before any video (E45), and again across the used window of each clip (LESSONS 2).

## Paid calls and cost

| group | calls | unit | cost |
|---|---|---|---|
| Views 4–8 (C1 ×5, C2 ×5) | 10 | $0.09 | $0.90 |
| Location plates L1–L3 | 3 | $0.09 | $0.27 |
| Empty scenes (8 shots) | 8 | $0.09 | $0.72 |
| Memory still S5a | 1 | $0.09 | $0.09 |
| Seedream placements (8 shots) | 8 | $0.0725 | $0.58 |
| **Stage 1, one take each** | **30** | | **$2.56** (22 × 18 + 8 × ≈14.5 ≈ 512 credits) |

Against `asset-plan.md`: post-Gate-B refs (13 + 3 reserve) $1.44, image first frames (22) $1.98, S5a (3) $0.27 = **$3.69 planned for this stage**. One take of everything is $2.56, leaving ≈$1.13 for retakes (about 12 NBP re-runs, or a mix with placements). Retakes are re-runs of the same prompt file. The empty-scene + placement method costs $0.16 per first frame against the plan's $0.09, but it replaces the rejected-for-size NBP takes the plan's 22 first-frame images assumed.

## Producer rulings (2026-11-30)
Cupped palms in B1 and S3: yes. **S3 uses P-34R with the staging mirrored**: `S3-place.json` now references `refs/P-34R.png` (was P-34L), and the empty scene is mirrored locally before the box (`gatec/_build/S3-empty-mirror.png`; people only, no text, so a mirror is safe). B2 runs without an extra profile view. A1 fallback noted. S5a holds for the owner's N4 ruling.

## Local step: checks, measurements, boxes (role 05, 2026-11-30, $0)
All files below are under `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K21/gatec/`. Machine-readable record: `_build/K21-boxes.json`. Full-frame check images (red = box, blue = crop): `_build/<shot>-box-check.jpg`.
Marked crops follow the Producer's `cropbox.py` convention: a 3:4 crop of the empty scene resized to 1728 wide, box drawn at the same scale. **Paste-back:** resize the Seedream output to the crop size and paste it at the crop origin with the 40 px feathered mask (`pasteback.py <base> <placed> <out> x0 y0 x1 y1`, with the crop rectangle and the base named below).

### Full-resolution check of each empty scene

| scene | ghosts | rings / watch | limbs | other | verdict |
|---|---|---|---|---|---|
| A1-empty | none between or on the hands | his hands bare (2× crop); hers too small to judge | two palms up, staggered (the left hand reaches further left), 5 fingers each countable | camera nearer than planned: house ≈3–4 m, not 6; no hedge gap between him and the house (the hedge sits lower-left); she leans in an **open** sash window, her locs hang forward (tie not visible at this size); the bowl reads as a **tall planter** (inherited from L1) | **usable with notes** (07 to judge the hedge-gap read and the bowl) |
| B1-empty | none | bare (2× crop) | cupped palms side by side, little fingers touching, 5 + 5 | cardigan **buttoned all the way** (must-not-change: two lower buttons done); fence and open gate fine; no hedge | **accept with note** (button count; S3 at phone size) |
| B2-empty | none | too small to judge | hands forward at chest, one palm turned out | **too wide:** he is 750 px tall, so a true-size panel is ≈85 px wide (5 % of the frame; plan ≈255 px); a **boxwood hedge fills the foreground**, arm A's signifier in arm B (03 §4) | **reject**: re-run the revised `B2-empty.json` (medium-wide, open lawn to the bottom of frame, figure ≈2/3 of frame height, charcoal trousers and bare hands stated). No marked file made |
| S2-empty | none | bare (2× crop) | cupped palms at waist, 5 + 5 | **khaki trousers** (C1 wears charcoal); the "bowl" is a **tall glazed planter pot**, not a dog water bowl, and S2's card is "Bailey's bowl was still by her door" | **reject** (or a $0.09 NBP edit: "make his trousers charcoal; replace the tall pot with a low wide shallow dog water bowl with water in it"). Revised `S2-empty.json` names both. Marked file made so it is ready if the edit route is taken (the hands do not move in an edit) |
| S3-empty | none | **a black watch strap on his right wrist** (2× crop, under the up-turned palm) | his hands overlap, one palm up, cupping the other; her hand flat on the door frame, 5 fingers | her locs long and loose down her back (tie unclear); navy trousers read close to charcoal | **reject or local fix**: the strap would stay visible under the panel. Revised `S3-empty.json` states bare wrists and tied-back locs. Marked file made on the mirrored scene |
| S5b-empty | none | **gold band on his left ring finger** (2× crop): the H17/H61 "her = his wife" misread | her palm sits in front of the cup, not pressing it; his hand hangs in the air, fingertips off the glass | khaki trousers; framed medium-wide, not MCU; cup ≈8 cm (plan 4 cm) | **reject**: re-run the revised `S5b-empty.json` (fingertips flat on the glass below her hand, bare ring finger, charcoal trousers). Marked file made (box centred under the existing cup) in case the band is painted out instead |
| S6-empty | none | **gold ring on her right hand** (2× crop); a possible second ring on her left hand | his hands clasped at his waist; her arms down, hands against her thighs | khaki trousers; the cup sits at the **bottom** of the lower pane, so a panel hung from it would fall off the glass: cloned out locally (`_build/S6-empty-nocup.png`, a feathered 80 × 97 px patch from the lawn beside it), and the place prompt now asks Seedream to add the cup at the chain's apex (K03 method) | **reject or fix the ring** (NBP edit "make her fingers bare", $0.09, keeps the scene). Marked file made on the no-cup base |

Root cause for the trousers and rings: my empty-scene prompts carried the hand-and-wardrobe lock only for the hand pose (TRAY/CUP), not the trousers or C2's hands. Fixed in the revised prompts (re-checked with the guard: all 30 pass, longest 248 words).
**L1 note:** the slate-blue "bowl" in `refs/L1.png` is a tall planter, and A1/S2 inherited it. If S2 is re-run, the bowl wording in its prompt now overrides L1; 07 should judge A1's bowl at phone size.

### Measurements and boxes (px in the empty scene; scenes are 1536 × 2752, B1/S3 1536 × 2730)

| shot | anchor measured | px/cm | box (x0, y0, x1, y1) · W × H | why this H | crop (x0, y0, x1, y1) · size · box share | paste base | marked file |
|---|---|---|---|---|---|---|---|
| **A1** | palm across the knuckles ≈175–205 px (two hands) | ≈22.4 | (333, 1675, 788, 1905) · **455 × 230** | face-up at a shallow over-shoulder angle: H ≈ 0.5 W | (104, 1183, 1016, 2399) · 912 × 1216 · 0.50 | `ff/A1-empty.png` | `_build/A1-crop-marked.png` |
| **B1** | cupped span ≈410 px = 17 cm (24/cm); palm ≈148 px; head width 326 px ≈ 15.5 cm (21/cm) → used 21.5 | ≈21.5 | (550, 1470, 990, 1840) · **440 × 370** | frontal, H = W ÷ 1.19; bottom edge on the palms; = 1.35× his head width | (329, 1067, 1211, 2243) · 882 × 1176 · 0.50 | `ff/B1-empty.png` | `_build/B1-crop-marked.png` |
| **S2** | palm ≈115 px (13.5/cm), cupped span ≈276 px (16.2/cm); hands nearer the camera than his head (head ≈13.8/cm) → used 15 | ≈15 | (665, 1340, 965, 1520) · **300 × 180** | face-up seen from above at ≈40°: H ≈ 0.6 W | (515, 1030, 1115, 1830) · 600 × 800 · 0.50 | `ff/S2-empty.png` | `_build/S2-crop-marked.png` |
| **S3** (mirrored) | up-turned palm ≈150 px (17.6/cm); his head ≈300 px ≈ 15.5 cm (19.4/cm) → used 18.5 | ≈18.5 | (669, 1385, 893, 1700) · **224 × 315** | standing on his palms, front toward her (frame-left): H = 17 cm × 18.5; W = 0.71 H (P-34R measured w/h 0.71); centred on his hands at x ≈ 781, clear of her hand on the door frame | (557, 1263, 1005, 1860) · 448 × 597 · 0.50 | `_build/S3-empty-mirror.png` | `_build/S3-crop-marked.png` |
| **S5b** | her palm ≈105 px, his ≈100 px (≈12/cm); lower-pane glass ≈790 px → 66 cm at 12/cm (pane rule 0.33 × 790 = 260) | ≈12 | (610, 1600, 860, 1810) · **250 × 210** | frontal on the glass, H = W ÷ 1.19; centred under the cup (735, 1450), top edge ≈12 cm below it | (485, 1371, 986, 2039) · 501 × 668 · 0.50 | `ff/S5b-empty.png` | `_build/S5b-crop-marked.png` |
| **S6** | lower-pane glass ≈440 px wide as seen at ¾ → panel = 0.33 × 440; his head ≈190 px ≈ 15.5 cm at ≈1 m nearer, scaled for 40° and depth → ≈136–145 px | — (pane rule) | (378, 1420, 523, 1580) · **145 × 160** | ¾ at ≈40°: w/h ≈ 1.19 × 0.77 = 0.91; top edge ≈80 px under the meeting rail for the chain and the cup | (269, 1258, 632, 1742) · 363 × 484 · **0.40** (a 50 % crop would be 290 px, a ×6 upscale) | `_build/S6-empty-nocup.png` | `_build/S6-crop-marked.png` |
| B2 | rejected, see above | | | | | | none |
| A2 | follows when A2-empty lands | | | | | | |

Sizes vs the shot list: A1's panel is ≈30 % of the frame width (plan ≈25 %) because the camera stands nearer than planned; it is true size by his palms. B1 ≈29 % (plan ≥25 %) ✓. S6 ≈9 % (plan ≈19 %): the drawn window is farther and smaller than planned; the Beagle outline will be ≈60–70 px at 1080 width, the low end of the E42 check.

## Questions for the Producer (no change made)
1. **N4, S5a fence (still open).** S5a is written as the script says (the picket fence between the yards), which shows a fence in arm A, whose hook world has a hedge only. The accepted `PS2-window-sd2` plate already shows a white picket fence along her street front through her window, which fits the ALT (`briefs/K21-S5a.md`: the fence on her sidewalk, him on a morning walk). Run row 22 as written, or should I rewrite it as the ALT first?
2. **Grip change in B1 and S3.** The shot list has his hands on the panel's side edges. Following brief rule 6 and the fix-pass lessons, B1 and S3 now stand the panel on his cupped palms, and the face-up carries rest it flat on his upturned palms (thumbs on the side frame edges, never the top edge). Is that acceptable for B1's "holds it up toward camera" read?
3. **S3 angle view.** 07 measured `P-34L` at only ≈15–25° against S3's ≈45° camera. S3-place uses P-34L as planned, with the box aspect taken from P-34L. Should S3 instead use `P-34R`, with the staging mirrored (her at frame-left)?
4. **B2 body angle.** 07 noted that no C1 view shows his body in profile. B2 is a full-figure profile walk; C1-V5 is a frontal standing view as planned. Add one extra view, a profile walk ($0.09), before B2-empty?
5. **A1 woman size.** At ≈6 m she is ≈150 px of torso at 1080. If A1-empty fails the cold read ("a woman watching the porch"), the planned fallback is moving her window nearer (≈5 m), a re-run with one distance change.

## Paste-back and A2 (role 05, 2026-11-30, $0)
Owner: placements only for the scenes that passed. B2, S2, S3, S5b and S6 stay on hold.

| file | how it was made | self-check (full resolution) | verdict |
|---|---|---|---|
| `gatec/ff/A1.png` | `A1-crop-placed.png` pasted into `ff/A1-empty.png` on crop (104, 1183, 1016, 2399), **band-limited to y ≥ 1540** with `_build/pasteband.py`. A plain full-crop paste (`pasteback.py`) left a semi-transparent ghost of his ear and beard over her front door: Seedream had drawn his head into the top-right of the crop. The band paste keeps the empty scene above the panel, so the ghost is gone (checked at 1:1 over the door). | **Size:** edges ≈398 px (top) and ≈437 px (bottom), mean ≈420 px → 18.8 cm at 22.4 px/cm ≈ **7.4 in** (band 6.4–9.6) ✓. **Chain:** a jump ring at each top tab, two strands fall straight down behind his hands, nothing above the top edge ✓. **Lettering:** none; silhouette head-left, heart, daisies, rainbow, four spirals, black frame ✓. **Hands:** bare, 5 fingers visible, no ring or watch; the left thumb rests on the lower-left frame corner. **Seams:** edge-band diff 3–5 on the left, right and bottom; the y 1540 band edge sits over the porch steps and blends (no visible line at 1:1). **Notes:** the panel is held tilted toward the camera rather than flat face-up (reads better at frame 1); the frame's bottom edge shows a thin brownish thickness. The A1-empty notes stand (camera nearer than planned, planter-like bowl). | **pass with notes** → 07 |
| `gatec/ff/B1.png` | `B1-crop-placed.png` pasted into `ff/B1-empty.png` on crop (329, 1067, 1211, 2243) with `pasteback.py` (full crop; no hallucination in the crop). | **Size:** panel ≈444 px wide → 20.6 cm at 21.5 px/cm ≈ **8.1 in**; ≈1.36× his head width ✓; w/h ≈1.13 (true 1.19, fine for a slight forward tilt). **Chain:** a small ring on each top tab, nothing loops or rises (owner ruling 4) ✓. **Lettering:** none; on-model ✓. **Hands:** cupped palms under the bottom border, fingertips in front of it, bare ✓. **Seams:** edge-band diff 1.5–2.9 (clean); Seedream re-rendered the cardigan inside the crop (inner diff 36) but the texture and colour match. The fully buttoned cardigan from B1-empty remains. | **pass with note** (buttons) → 07 |

**A2-empty check:** no ghost between or on the hands; both hands bare (2× crop), palms up, staggered as in A1, five fingers each countable; the woman is in the same open sash window (same read as A1). The cardigan buttons can't be seen from behind. Note: the framing is almost the same as A1 (he stands near the same spot, slightly nearer, not mid-stride in the hedge gap). Size grows as planned, so the A1→A2 cut still steps up in scale, but 07 should judge whether it reads as "he steps through into her yard". **Verdict: pass with note.**

**A2 box:** palm across the knuckles ≈200 px → ≈23.5 px/cm → box **(162, 1725, 639, 1965), 477 × 240** (face-up at the A1 angle, H ≈ 0.5 W), centred between the two palms at x ≈ 400. Crop **(0, 1209, 954, 2481)**, 954 × 1272, box 0.50 of the crop; it touches the image's left edge, so the paste keeps the 40 px feather there. Marked file: `gatec/_build/A2-crop-marked.png`; check image `_build/A2-box-check.jpg`.
**Paste-back for A2:** use the band paste, as in A1, because his back and shoulder sit inside the crop's upper right:
`python3 _build/pasteband.py ff/A2-empty.png ff/A2-crop-placed.png ff/A2.png 0 1209 954 2481 1620 2481`
