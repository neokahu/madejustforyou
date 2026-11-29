# K06 · Gate C stage 1 run list (role 05, 2026-11-29)

Brief: `../../GATE-C-STAGE1-BRIEF.md`. Plan: `../shotlist.md`, `../refs/REFS-PLAN.md`, `../asset-plan.md`. Prompts: `../prompts/gatec/<asset>.json` (references written as `@file:`, resolve with `scripts/resolve_refs.py`). **05 ran no paid call.** All 24 prompt files pass a dry run of `research/scripts/generation-prompt-guard.py` (no ACK needed; FF-5a-empty sits at exactly 250 words, the cap, so add nothing to it).

**Save paths** are relative to the media root `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/`: views to `refs/`, everything else to `gatec/ff/`.
**Models:** `nano-banana-pro` (2K, 18 credits, $0.09) · `seedream/5-pro-image-to-image` (quality high, $0.07). Seedream JSONs use `image_urls` (the tested SP1-hands-v6 format), Nano Banana Pro JSONs use `image_input`.

## Pose decision applied (see question Q1)
Every in-hand shot (H50, 3, 5a, 5b, 5c) starts from **cupped palms** (the panel standing on them, chain falling behind), matching the accepted scale plate `SP1-hands-v6.png` and fix-pass lesson 2 (a two-edge grip lets NBP space the hands for an oversized panel). `C2-V6` is therefore the cupped-palms pose, empty, not "holding an imaginary flat object by its edges".

## Run order

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 1 | C1-V4 | view | nano-banana-pro | `prompts/gatec/C1-V4.json` | `refs/C1-V4.png` | C1-V1..V3 | full body matches V1–3 (bun, grey cardigan, charcoal trousers); both hands bare at full res; age 62–68 |
| 2 | C1-V6 | view | nano-banana-pro | `prompts/gatec/C1-V6.json` | `refs/C1-V6.png` | C1-V1..V3 | 5 + 5 fingers countable, gap between hands; **no ring, watch or bracelet**; grey cuffs at the wrists; skin reads ≈65 |
| 3 | C1-V7 | view | nano-banana-pro | `prompts/gatec/C1-V7.json` | `refs/C1-V7.png` | C1-V1..V3 | eyes lowered, mouth soft and level (not a smile); identity = V3 |
| 4 | C1-W2 | view | nano-banana-pro | `prompts/gatec/C1-W2.json` | `refs/C1-W2.png` | C1-V1..V3 | plum cardigan, same navy top and face; clearly a different day from the grey cardigan; no earrings or necklace |
| 5 | C2-V4 | view | nano-banana-pro | `prompts/gatec/C2-V4.json` | `refs/C2-V4.png` | C2-V1..V3 | full body = V1–3 (beard even, two roll folds at mid-forearm, dark grey chinos); ring fingers bare |
| 6 | C2-V6 | view | nano-banana-pro | `prompts/gatec/C2-V6.json` | `refs/C2-V6.png` | C2-V1..V3 | cupped palms side by side, ≈17 cm span (≈2 palm widths), 5 + 5 fingers; **ring fingers bare**, no watch; rolled cuffs |
| 7 | C2-V7 | view | nano-banana-pro | `prompts/gatec/C2-V7.json` | `refs/C2-V7.png` | C2-V1..V3 | small closed-mouth smile, eyes down, head ≈10° down; identity = V3 |
| 8 | C2-W2 | view | nano-banana-pro | `prompts/gatec/C2-W2.json` | `refs/C2-W2.png` | C2-V1..V3 | charcoal crew-neck, sleeves down; face, hair and beard = V1 |
| 9 | ST-2a | still | nano-banana-pro | `prompts/gatec/ST-2a.json` | `gatec/ff/ST-2a.png` | C1-W2, C2-W2 (+ C1-V1, L1) | Mom in **plum**, fingertips resting on the strap (not gripping), no ring; son soft in the lit doorway, reads male ≈35 in the charcoal sweater; **door glass empty**, blue dusk + warm kitchen light; collar tag to the wall; no product anywhere |
| 10 | ST-2b | still | nano-banana-pro | `prompts/gatec/ST-2b.json` | `gatec/ff/ST-2b.png` | D1-A | black Lab (no white blaze), drop ears, red collar with brass buckle; **lying, facing camera** (never the silhouette's seated back view; compare with D1-B); one print, one plain magnet, plain fridge; no lettering anywhere; nothing stained-glass in frame |
| 11 | FF-H50-empty | empty | nano-banana-pro | `prompts/gatec/FF-H50-empty.json` | `gatec/ff/FF-H50-empty.png` | C2-V6 (+ C2-V1..V3, L1) | hook + collar upper right, cupped empty palms in the lower third (y ≈1800–2280 at 1536×2730), beard edge at the top; ring fingers bare; **no ghost object in the palms** |
| 12 | FF-H04-empty | empty | nano-banana-pro | `prompts/gatec/FF-H04-empty.json` | `gatec/ff/FF-H04-empty.png` | L1 | outside view; **whole pane in frame** (≈85 % width) so it can be measured; glass empty; hook + collar soft through the left half of the glass; no people |
| 13 | FF-3-empty | empty | nano-banana-pro | `prompts/gatec/FF-3-empty.json` | `gatec/ff/FF-3-empty.png` | C2-V6, C2-V7 (+ C2-V1..V3) | OTS reads as a man (cheek, beard edge, ear); cupped palms a little above centre; window + pale cabinets behind; **no fridge, no photo** |
| 14 | FF-5a-empty | empty | nano-banana-pro | `prompts/gatec/FF-5a-empty.json` | `gatec/ff/FF-5a-empty.png` | C2-V6 (+ C1-V1, V2, C2-V1, V2, L1) | both faces identity-matched, main-day wardrobe; his empty cupped palms at chest; her hand at her waist; collar on the hook; 4 ring fingers bare |
| 15 | FF-5b-empty | empty | nano-banana-pro | `prompts/gatec/FF-5b-empty.json` | `gatec/ff/FF-5b-empty.png` | C1-V6, C2-V6 (+ C1-V1, C2-V1, L1) | both chins at the top edge; 3 hands × 5 fingers; collar loop just right of his hands, thumb on the buckle; tag turned away; no ring |
| 16 | FF-5c-empty | empty | nano-banana-pro | `prompts/gatec/FF-5c-empty.json` | `gatec/ff/FF-5c-empty.png` | C1-V4, C2-V4, C2-V6 (+ C1-V1, C2-V1, L1) | whole door + pane + hook wall in frame; Mom looping the collar onto the hook; son by the glass with empty cupped palms; **glass empty** (no cup, no panel ghost) |
| 17 | FF-5d-empty | empty | nano-banana-pro | `prompts/gatec/FF-5d-empty.json` | `gatec/ff/FF-5d-empty.png` | (C1-V1, V2, C2-V1, V2, L1) | from behind-¾ left, Mom nearer on the left, son on her right, clearly older/younger; **whole pane in frame and empty**; collar on its hook at frame right |
| 18 | FF-H50 | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-H50-place.json` | `gatec/ff/FF-H50.png` | 11 + box P1 | panel ≈1.75 palm widths, ≥1/3 frame width, ≤45 %; chain falls behind (nothing above the top edge); no lettering; hook/collar untouched |
| 19 | FF-H04 | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-H04-place.json` | `gatec/ff/FF-H04-crop-placed.png` → paste → `gatec/ff/FF-H04.png` | 12 + box P2 | **artwork mirrored** (check vs `P2-BACK-HERO.png`, dog faces the same way as P2-BACK); 27 % of the pane; chain V to one cup; no glow, no light patch; after the final crop, panel ≈36–40 % of frame width |
| 20 | FF-3 | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-3-place.json` | `gatec/ff/FF-3.png` | 13 + box P3 | front faces him and camera; ≈1.75 palm widths; inside y 300–1030 (at 1080×1920); chain falls behind |
| 21 | FF-5a | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-5a-place.json` | `gatec/ff/FF-5a-crop-placed.png` → paste → `gatec/ff/FF-5a.png` | 14 + box P4 | ≈1.1 of his face widths and ≈1.75 palm widths; faces unchanged by the paste; chain falls behind |
| 22 | FF-5b | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-5b-place.json` | `gatec/ff/FF-5b.png` | 15 + box P5 | panel ≈1.75 palm widths, ≤45 % width; collar beside the right edge, never over the silhouette; loop ≈1.8× panel height; fingers unchanged |
| 23 | FF-5c | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-5c-place.json` | `gatec/ff/FF-5c-crop-placed.png` → paste → `gatec/ff/FF-5c.png` | 16 + box P6 | in his palms at ≈1.75 palm widths and ≈27 % of the pane width (same depth); chain falls behind; glass still empty |
| 24 | FF-5d | place | seedream/5-pro-image-to-image | `prompts/gatec/FF-5d-place.json` | `gatec/ff/FF-5d-crop-placed.png` → paste → `gatec/ff/FF-5d.png` | 17 + box P7 | 27 % of the pane, 6 strap widths, height ≈0.55 × collar loop; chain V to one cup; panel top ≈13 cm below the cup; front into the hall; light only through the panel, no projected shape |

## Placement notes (planning targets, written before the empty scenes existed; the measured boxes are in the next section)

General: panel = **15.2 × 13.0 cm** (6 in, h/w 0.86). Measure the anchor in px on the empty scene, px/cm = anchor px ÷ anchor cm, box = 15.2 cm × px/cm wide, height = 0.86 × width. Shrink ≈10 % if the panel sits behind the anchor (none of these: the hands are the panel's own plane). Draw with `scripts/scale_plate.py box`. **Direct** placement when the box is ≥ 30 % of the image width; otherwise the **crop method**: cut a 3:4 crop around the box so the box is ≈50 % of the crop width, upscale ×3, place (aspect `3:4` is already set in those JSONs), scale back, paste with a 40 px feather **confined to the glass or the hands region** (SP2-door ghost lesson), and check the diff against the empty scene stays inside that region. Check every empty scene at full resolution for ghosts before drawing the box (fix-pass lesson).

| box | shot | anchor | method | target |
|---|---|---|---|---|
| P1 | FF-H50 | one palm, measured across the knuckles of either cupped hand = 8.7 cm (cross-check: the collar strap = 2.54 cm, it sits on the wall behind, so it should read ≈5–6 strap widths) | direct | ≈1.75 palm widths wide; bottom edge on the line of the cupped fingertips; expected ≈33–40 % of frame width (≈510–610 px at 1536 w). If it measures under 30 %, use the crop method |
| P2 | FF-H04 | clear-glass pane width at the box's height = 55.9 cm (22 in) | crop | box = 27.2 % of the pane width; top ≈13 cm below where the cup will sit, upper third of the pane, near the **left** side of the pane as seen from outside (the hook side). After paste-back: a 9:16 crop centred on the panel so it fills **36–40 %** of the crop width, upscale with Lanczos to 1080×1920 (keep the upscale ≤1.5×). Measure 07's "27 % of the pane" on the wide plate, before the crop |
| P3 | FF-3 | palm across the knuckles = 8.7 cm (his hands are at the panel plane) | direct | ≈1.75 palm widths; expected ≈35–45 % of frame width; panel inside y ≈425–1465 at 1536×2730 (y 300–1030 at 1080 w) |
| P4 | FF-5a | his palm = 8.7 cm **and** his face cheek to cheek = 14 cm (average the two px/cm values; they are at the same depth) | crop | ≈1.75 palm widths ≈1.1 face widths; expected ≈12–18 % of frame width |
| P5 | FF-5b | palm = 8.7 cm; cross-check the collar strap = 2.54 cm (6 strap widths) and the loop ≈24 cm (panel height ≈0.55 × loop) | direct | ≈1.75 palm widths, ≈42 % of frame width, between his palms' fingertips and y ≈420–900 (1080 w); its right edge just left of the collar loop |
| P6 | FF-5c | his palm = 8.7 cm; cross-check the pane width 55.9 cm (he stands at the door plane) | crop | ≈1.75 palm widths ≈27 % of the pane width; expected ≈10–14 % of frame width |
| P7 | FF-5d | pane width at the box's height = 55.9 cm; cross-checks: collar strap 2.54 cm (6 strap widths), collar loop (panel height ≈0.55 × loop) | crop | 27.2 % of the pane, near the pane's right edge (the hook side), upper half; same height as the collar. Expected ≈12–16 % of frame width (see Q2) |

## Measured boxes (05, 2026-11-30; free local step done)

Rulings received 2026-11-30 (Producer): clips follow cupped palms · 5d keeps the true small size · L1e dropped · H04 wide-then-crop accepted · 2a framing as written.

All seven empty scenes are 1536×2752. Every marked file is in `gatec/ff/` and is exactly the `@file:` path its place prompt names. Boxes were drawn with `scripts/scale_plate.py box` (direct) or the same red 6 px outline on a ×3 Lanczos upscale of a 3:4 crop (crop method; box = 50 % of the crop width). Coordinates below are in the 1536×2752 empty scene unless marked "up" (upscaled crop).

**Prompt change (no new call):** NBP drew the hands side-on in H50, 5b and 5c, and from behind in shot 3. The place prompts now say "its bottom edge resting along the length of his hands" (H50, 5b, 5c) and "his fingertips curled against the back of its bottom border, behind it" (3). Falling-chain wording unchanged. All 7 place prompts re-pass the guard dry run.

| shot | marked file | anchor measured | px/cm used | box (x0,y0–x1,y1) · size | % frame width | method |
|---|---|---|---|---|---|---|
| H50 | `FF-H50-marked.png` | near hand wrist→fingertip 645 px, far hand 560 px (19 cm) → 34 / 29.5; finger thickness ≈48 px (1.6 cm) → 30 | **31** | 875,1555–1346,1960 · **471×405** | 30.7 % | direct |
| H04 | `FF-H04-crop-marked.png` | clear glass at the box height x 75–1060 = **985 px = 55.9 cm** → 17.6 | **17.6** (width) | 470,1000–740,1258 · **270×258** (27.4 % of the pane; h/w 0.96 for the ≈25° turn) | 17.6 % | crop 335,769–875,1489 (540×720) → up 1620×2160, box up 405,693–1215,1467 |
| 3 | `FF-3-marked.png` | two cupped palms outer span x 800–1440 = 640 px, less ≈80 px of thumbs = 2 palms (17.4 cm) → 32 | **32** | 877,1262–1363,1680 · **486×418** | 31.6 % | direct |
| 5a | `FF-5a-crop-marked.png` | his right palm ≈145 px (8.7 cm) → 16.7; ear 110 px (6.5 cm) → 16.9; chin to crown ≈425 px (23.5 cm) → 18 | **17** | 471,1478–729,1700 · **258×222** | 16.8 % | crop 342,1245–858,1933 (516×688) → up 1548×2064, box up 387,699–1161,1365 |
| 5b | `FF-5b-marked.png` | collar strap 100–105 px (2.54 cm, held at the panel plane) → 40; near hand wrist→tip ≈620 px (19 cm) → 33 | **36** | 380,1080–927,1550 · **547×470** | 35.6 % | direct |
| 5c | `FF-5c-crop-marked.png` | upper hand wrist→tip ≈240 px (19 cm) → 12.6; finger thickness ≈22 px (1.7 cm) → 13. Pane at the door plane 455 px → 8.1 (he stands ≈1/3 nearer the camera, so the pane gives no direct check) | **12.5** | 740,1422–930,1585 · **190×163** | 12.4 % | crop 645,1250–1025,1757 (380×507) → up 1140×1521, box up 285,516–855,1005 |
| 5d | `FF-5d-crop-marked.png` | glass at y 945 x 450–1037 = **587 px = 55.9 cm** → 10.5; glass height y 520–1383 = 863 px (76.2 cm) → 11.3 (agree within 8 %) | **10.7** | 860,875–1023,1015 · **163×140** (27.8 % of the pane; top ≈13 cm = 140 px below the cup at y ≈735) | 10.6 % | crop 778,727–1105,1163 (327×436) → up 981×1308, box up 246,444–735,864 |

**Cross-checks:** 5b collar loop 885 px tall = 1.88 × the box height (target ≈1.8) and the box's right edge is 93 px (≈2.6 cm) left of the strap. 5d collar strap ≈35 px (it hangs on the side wall, nearer the camera: 13.8 px/cm), so the panel reads ≈0.48 × the loop height against the plan's 0.55 at equal depth, as expected.

### Paste-back geometry (Producer, free)
- **Direct (H50, 3, 5b):** resize the Seedream 9:16 output to 1536×2752 (Lanczos; ≈0.8 % aspect change), then paste back into the empty scene **only the box grown by 20 % on each side plus the chain area below it**, with a 40 px feather, so faces, collar and wall stay pixel-exact. Diff against the empty scene: zero outside that region.
- **Crop (H04, 5a, 5c, 5d):** resize the 3:4 Seedream output back to the crop size (540×720, 516×688, 380×507, 327×436), paste at the crop origin above with a mask = box grown by 25 % (cup and chain included for H04 and 5d), feather 40 px on the upscaled scale = **13 px native**. For H04 and 5d keep the mask inside the glass (SP2-door ghost lesson). Diff outside the mask: zero.
- **H50 frame-1 crop (local, after paste):** the box is 30.7 % of the full width, under the ≥1/3 acceptance at frame 0. Crop **x 40–1425, y 0–2462** (1385×2462, 9:16): panel = 34.0 %, fingertips (x 1390) and the beard edge stay in frame. Use this crop as `FF-H50.png`.
- **H04 frame-1 crop (local, after paste):** crop **x 225–955, y 700–1998** (730×1298, 9:16), Lanczos to 1080×1920 (×1.48): panel = 37 % of width, collar (x 270–410) in frame. Measure 07's "27 % of the pane" on the uncropped wide plate.
- **FF-3 note:** the box bottom (y 1680 = y 1172 on a 1920-high frame) sits inside the caption band (1040–1250) at frame 0. The plan only asks for y 300–1030 by 1.5 s (the clip's push-in and lift); 07 checks that frame, not frame 0.

### Empty-scene checks (05 self-check, full resolution; 07 grades)
| scene | ghosts | rings / jewellery | limbs | other | verdict |
|---|---|---|---|---|---|
| FF-H50-empty | none in the palms | his fingers and wrists bare ✓ | 5 + 5, cupped, side-on | **he stands side-on, profile**, not facing the camera; sleeves rolled to just above the elbow (plan: mid-forearm, S3); shirt reads grey-blue | accept with note |
| FF-H04-empty | none, glass empty ✓ | n/a | n/a | the drawn pane is ≈22 × 41 in if the width is true (height says 32 px/cm, width 17.6); I sized by the width (07's metric). No people ✓, collar visible through the glass ✓ | accept with note |
| FF-3-empty | none | bare ✓ | 5 + 5, cupped, seen from behind | profile shows more face than a true OTS (cheek, beard, ear, eye); sink tap behind the hands; no fridge, no photo ✓ | accept |
| FF-5a-empty | none | **Mom: both hands bare ✓**; son bare ✓ | 4 hands placed as asked | Mom looks at him, not at the collar (S3); his shirt a darker grey-blue and black trousers; **Mom in jeans, not charcoal trousers** (must-not-change S3; same in 5c and 5d, so the hall shots match each other but not C1-V4) | accept with note |
| FF-5b-empty | none | Mom's hand bare ✓; his bare ✓ | 3 hands × 5 fingers ✓ | her thumb is on the strap above the D-ring, not on the buckle (S3); the tag is not visible (reads as turned away) | accept |
| FF-5c-empty | none, glass empty ✓ | bare ✓ | his hands cupped side-on; Mom's right hand on the collar at the hook ✓ | **both look straight into the lens**, and he stands square to the camera with his back to the door: reads as a posed photo, and the clip must turn both of them | **reject: re-run `FF-5c-empty.json` once before placing** (box drawn anyway) |
| FF-5d-empty | none, glass empty ✓ | hands bare as far as visible ✓ | her hands at her waist, his left hand at his thigh ✓ | whole pane in view ✓, collar on its hook ✓; glass is blown to white (the panel will be backlit, as the plan wants) | accept |

**Also seen (not placements):** `ST-2b` Bear's coat reads **dark chocolate-brown** under the warm print grade and the collar reads pink. E48 says never chocolate. A local fix in 06 is probably enough (cool and desaturate the coat inside the print, $0); otherwise one re-run. 07 should rule on it. `ST-2a` and the eight views look on-model at sheet size (no rings seen); I did not grade them at full resolution in this pass.

## Finals after placement (05, 2026-11-30; local, $0)

Alignment: each Seedream output was matched to its empty scene by the lowest mean difference outside the box. Direct outputs (1530×2720) fit by height (×1.0118, centred; dx 0 / −2 / +2 for H50 / 3 / 5b). The 5a crop output fits by width. Mask for direct shots: box + 25 % on the sides, + 45 % above (keeps the tab links) and + 45 % below, 40 px feather. Pixels outside the mask are unchanged from the empty scene.

| final | size | panel measured | inches (band 4.8–7.2) | chain | hands / seams | verdict |
|---|---|---|---|---|---|---|
| `gatec/ff/FF-H50.png` (frame-1 crop of `_FF-H50-full.png`, x 40–1425, y 0–2462) | 1385×2462 | 550×485 px (box was 471: Seedream drew it 1.17× larger) | **≈7.0** at 31 px/cm, top of the band | 2–4 links arc over each tab, ≈1.3 cm, then drop behind (owner ruling 4: pass) | hands redrawn, natural; a faint see-through fingertip right of the near hand (S3); no seam | accept with note: 39.7 % of frame width (≥1/3 ✓, ≤45 % ✓); 07 to measure the size |
| `gatec/ff/FF-3.png` | 1536×2752 | 484×425 px | **≈5.95** at 32 px/cm | links drape at the tabs | palms under the panel, no seam | accept; bottom edge at y 1166 of 1920 sits in the caption band at frame 0 (07 checks the 1.5 s frame) |
| `gatec/ff/FF-5a.png` | 1536×2752 | 287×260 px (box 258) | **≈6.6** at 17 px/cm | a few links at the tabs | cupped hands redrawn under the panel, continuous through the mask edge; left hand 5 fingers, right thumb hidden | accept |
| `gatec/ff/FF-5b.png` | 1536×2752 | 540×455 px | **≈5.9** at 36 px/cm | links drape at the tabs | collar 82 px (≈2.3 cm) right of the panel, never over the silhouette; loop = 1.95 × panel height; no seam | accept |

None of the four shows any lettering. The silhouette, heart, florals, spirals and black frame are all on-model.

**Rejected raw outputs (no final made):** `FF-H04-crop-placed.png` and `FF-5d-crop-placed.png`. Seedream ignored both crops and redrew a whole door scene from Image 3, the SP2-door composition reference (alignment error 51 and 93 against 5–9 for the good ones). H04 came out as an inside view, so the mirror check doesn't apply. Both crops gave it nothing to hold on to: a plain wall seen through glass, or all-white glass.
**Fix, ready to run (2 Seedream calls, ≈$0.14):** wider crops with context, the box at 40 % of the crop, and **no Image 3**. The box carries the scale; the SP2 plate is what pulled the recomposition, so this is a deliberate exception to "pass the scale plate", for 07 to note.
- `prompts/gatec/FF-H04-place-v2.json` → `gatec/ff/FF-H04-crop2-marked.png`. Crop x 300–975, y 680–1580 (675×900, includes the hook and the collar seen through the glass), ×3 → 2025×2700, box up 510,960–1320,1734.
- `prompts/gatec/FF-5d-place-v2.json` → `gatec/ff/FF-5d-crop2-marked.png`. Crop x 700–1108, y 673–1217 (408×544, includes the pane's right wooden edge and the door paint), ×3 → 1224×1632, box up 480,606–969,1026.
- Paste-back as before: resize the output to the crop size, mask = box + 25 % (+ 100 % above for the cup and chain), 13 px feather, kept inside the glass. Then the H04 frame-1 crop x 225–955, y 700–1998 → 1080×1920.

## Calls and cost

| | calls | credits | dollars |
|---|---|---|---|
| Views 4–8 (C1 V4, V6, V7, W2 · C2 V4, V6, V7, W2) | 8 NBP | 144 | $0.72 |
| Generated stills (2a, 2b) | 2 NBP | 36 | $0.18 |
| First-frame empty scenes | 7 NBP | 126 | $0.63 |
| First-frame placements | 7 Seedream | ≈98 | $0.49 |
| **Total, one take each** | **24** | **≈404** | **$2.02** |

Against `asset-plan.md` for the same items: planned $1.62 (8 views + L1e + 2a + 2b + 7 FF at one take), budget $2.79 (with retakes). This run is $0.40 over the planned line because each FF is now two calls (empty $0.09 + place $0.07 = $0.16 instead of $0.09; GATE-C brief rule 7), partly offset by dropping L1e (-$0.09, Q3). It leaves **$0.77 of the budget for retakes** (about 5 more calls). Retakes re-run the same file; no new prompts.

## Questions for the Producer / owner (nothing changed without a yes)

- **Q1 · Cupped palms for every in-hand shot?** The shot list says H50, 3 and 5a hold the panel "by its left and right frame edges" and 5b "by its two bottom corners". I wrote all their first frames, and C2-V6, as cupped palms (the panel standing on them), to match the accepted SP1-hands-v6 plate and the scale lesson. Is that accepted for the clips too? In H50 he lifts the panel on his palms up beside the collar; in 5c he would free his right hand for the suction cup with the panel resting on his left palm.
- **Q2 · 5d panel width.** The shot list asks for the hung panel at ≈30 % of frame width with the collar on its hook in the same frame. At 6 in that is not possible: a 6 in panel at 30 % means a frame only ≈20 in wide at the door, narrower than the 22 in pane, and the hook is ≈12 in past the door frame. Honest size with pane + hook in frame is ≈12–16 % of frame width. Keep 6 in and accept the smaller panel (my plan), or reframe tighter on the panel and drop the hook from 5d?
- **Q3 · Drop L1e?** The plan had a separate evening plate (L1e) before 2a. I wrote 2a in one call with L1 as the background and style reference instead (saves $0.09 and one drift step). L1e was used by no other shot. OK?
- **Q4 · H04 framing.** At 38 % of frame width the 22 in pane runs past both frame edges, so nothing in the frame-1 picture anchors the size. I planned a wider empty scene (pane fully in frame), placement at 27 % of the pane, then a local crop to the 38 % framing. The perspective is from ≈1 m, not the shot list's ≈60 cm. Acceptable?
- **Q5 · 2a geometry.** With the camera in the door corner looking down the hall (so the kitchen doorway shows deep left), the door is beside the camera; the "empty glass" shows only as a sliver of blue dusk at the left frame edge. Enough for the "earlier day, no panel" read, or should 2a look back towards the door instead (losing the lit kitchen doorway behind Mom)?

## Known risks
- Seedream may un-mirror P2-BACK in FF-H04 because SP2-door (inside view) is passed as the composition reference: check against P2-BACK-HERO first.
- The SP1 plate passed as Image 3 could pull the placed panel towards SP1's framing; the red box should win (it did in the Gate B placements), but measure every placement.
- FF-5b is the hand-anatomy risk (three hands, a strap). Retake budget goes here first.
