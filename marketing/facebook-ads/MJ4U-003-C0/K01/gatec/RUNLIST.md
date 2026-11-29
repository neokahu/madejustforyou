# MJ4U-003-K01 · Gate C stage 1 run list (role 05, 2026-11-29)

Prompts only; nothing here has been run. The Producer runs every paid call in this order. Prompt files: `marketing/facebook-ads/MJ4U-003-C0/K01/prompts/gatec/`. Every file passed the generation guard in a dry run (no blocks, no warnings).

**Paths.** `refs/…` = `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K01/refs/`; `gatec/ff/…` = `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K01/gatec/ff/` (create it). References are written as `@file:`; resolve with `python3 scripts/resolve_refs.py <prompt.json> <resolved.json>` just before each call, so files made earlier in this run resolve when reached.

**Models and price.** `nano-banana-pro` 2K, 18 credits ($0.09). `seedream/5-pro-image-to-image` quality high, 14 credits ($0.07). Placement JSONs use Seedream's keys (`image_urls`, `quality`), as in `scripts/scale_plate.py`.

## A · Views (Nano Banana Pro; each takes views 1–3 only, never another new view)

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 1 | C1-V4 | view | nano-banana-pro | C1-V4.json | refs/C1-V4.png | C1-V1-ear2, V2, V3 | full body: olive trousers, cream socks, crewneck; left ear (picture right) tucked; 10 bare fingers at full res |
| 2 | C1-V5 | view | nano-banana-pro | C1-V5.json | refs/C1-V5.png | C1-V1…V3 | seated, legs folded to her right; hands placed as written; no ring on either hand |
| 3 | C1-V6 | view | nano-banana-pro | C1-V6.json | refs/C1-V6.png | C1-V1…V3 | 5 + 5 fingers with a gap; rust ribbed cuffs; no ring, band or watch at 4× zoom |
| 4 | C1-V7 | view | nano-banana-pro | C1-V7.json | refs/C1-V7.png | C1-V1…V3 | soft closed smile with wet eyes, reads different from V1; same face |
| 5 | C1-V8 | view | nano-banana-pro | C1-V8.json | refs/C1-V8.png | C1-V1…V3 | eyes to camera right, brows drawn; same face; ear side |
| 6 | C2-V4 | view | nano-banana-pro | C2-V4.json | refs/C2-V4.png | C2-V1, V2, V3 | mid-stride, left foot forward; reads 14–16; plain grey top, no logo |
| 7 | C2-V5 | view | nano-banana-pro | C2-V5.json | refs/C2-V5.png | C2-V1…V3 | forearms raised, palms ≈8 in apart, empty hands, 5 fingers each |
| 8 | C2-V6 | view | nano-banana-pro | C2-V6.json | refs/C2-V6.png | C2-V1…V3 | 5 + 5 fingers, grey cuffs, bare wrists |
| 9 | C2-V7 | view | nano-banana-pro | C2-V7.json | refs/C2-V7.png | C2-V1…V3 | chin down, jaw tight; same face and fringe |
| 10 | C2-V8 | view | nano-banana-pro | C2-V8.json | refs/C2-V8.png | C2-V1…V3 | eyes up, small open smile; same face |
| 11 | C2-V9 | view | nano-banana-pro | C2-V9.json | refs/C2-V9.png | C2-V1…V3 | only the top changed: plain faded navy long-sleeve tee; face and hair identical |
| 12 | C2-V10 | view | nano-banana-pro | C2-V10.json | refs/C2-V10.png | C2-V1…V3 | cross-legged, hands on knees, navy tee, grey joggers, white socks |

## B · Stills and empty scenes (no placement needed)

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 13 | ST-2b | still | nano-banana-pro | ST-2b.json | gatec/ff/ST-2b.png | LOC-K, D1 | no person, no panel; one small soft framed photo of one seated Golden (not three dogs); bowl at 68–85 % height; no text |
| 14 | ST-2b-alt | still | nano-banana-pro | ST-2b-alt.json | gatec/ff/ST-2b-alt.png | ST-2b | the shelf is bare; everything else unchanged (diff check) |
| 15 | FF-HA-empty | empty | nano-banana-pro | FF-HA-empty.json | gatec/ff/FF-HA-empty.png | LOC-K, C1-V6, C1-V4 | floor-level lens; bowl sharp lower third; empty cupped palms above the middle with room above; no face; bare fingers; no ghost object in her hands |
| 16 | FF-HB-empty | empty | nano-banana-pro | FF-HB-empty.json | gatec/ff/FF-HB-empty.png | LOC-K, C1-V6, C1-V4 | door glass in cool shade (reads morning, not night); backs of both hands on the glass with a clear gap; cuffs at the lower corners; no face |
| 17 | FF-2a-empty | empty | nano-banana-pro | FF-2a-empty.json | gatec/ff/FF-2a-empty.png | LOC-K, C1-V4, C1-V8, C2-V4, C2-V7 | LOC-K layout kept; Mom left of the door with empty cupped palms; Sam in the right doorway; both faces above 54 % height |
| 18 | FF-3-empty | empty | nano-banana-pro | FF-3-empty.json | gatec/ff/FF-3-empty.png | LOC-K, C2-V5, C2-V3, C1-V2 | Sam left, Mom right, both in profile at 25–40 % height; Sam's palms on the glass with a hand-length gap; one clear cup under Mom's fingers above the gap; bare fingers |
| 19 | FF-5a-empty | empty | nano-banana-pro | FF-5a-empty.json | gatec/ff/FF-5a-empty.png | LOC-K, C2-V10, C2-V9, C1-V4 | glass clear and empty at 15–30 % height; Sam cross-legged in the patch at 66–84 %; bowl at his left knee; Mom soft at the counter, rust and hair readable |
| 20 | FF-5b-empty | empty | nano-banana-pro | FF-5b-empty.json | gatec/ff/FF-5b-empty.png | LOC-K, C2-V10, C2-V9, C1-V5, C1-V1-ear2 | low angle; pane wider than half the frame with empty glass at 12–30 %; both faces at 32–50 %; mugs plain and held by whole hands; Mom mid-sit |

Check each empty scene at full resolution for ghosts (a faint panel or board in the hands or on the glass) before drawing a box (GATE-B-FIX-PASS-2 lesson).

## C · Placements (Seedream 5 Pro i2i, red box at true size)

The panel is 8 in wide × 6.7 in tall (aspect 1.19 : 1). Box height = box width / 1.19. Draw boxes with `scripts/scale_plate.py box <in> <out> x0 y0 x1 y1`. Under ~30 % of the image width use the **crop method**: crop a 3:4 region so the box is ≈50 % of the crop width, upscale ×3, place, scale back, paste into the empty scene with a 40 px feathered edge. The output of each placement is checked by 05 against its anchor, then 07.

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 21 | FF-HA | place | seedream/5-pro-image-to-image | FF-HA-place.json | gatec/ff/FF-HA-placed.png → final gatec/ff/FF-HA.png | FF-HA-empty, P-SCENE, SP3-bowl-v4 | panel width 0.9 × bowl rim; stands on her palms; chain falls behind; no lettering; dog seated as the export |
| 22 | FF-HB | place | seedream/5-pro-image-to-image | FF-HB-place.json | gatec/ff/FF-HB.png | FF-HB-empty, P-SCENE, SP1-door | 2.4 palm widths; flat on the glass; muted unlit colours; chain falls behind; 10 bare fingers |
| 23 | FF-2a | place (crop) | seedream/5-pro-image-to-image | FF-2a-place.json | gatec/ff/FF-2a-placed.png → pasted gatec/ff/FF-2a.png | FF-2a-empty, P-SCENE, SP2-hands-v4 | 1.35 face widths; on her cupped palms; ≥1/6 frame width; no seam at the paste edge |
| 24 | FF-3 | place (crop) | seedream/5-pro-image-to-image | FF-3-place.json | gatec/ff/FF-3-placed.png → pasted gatec/ff/FF-3.png | FF-3-empty, P-SCENE, SP1-door | 0.36 × pane; one inverted V to the one cup; hands on the frame edges, none through the panel or glass |
| 25 | FF-5a | place (crop) | seedream/5-pro-image-to-image | FF-5a-place.json | gatec/ff/FF-5a-placed.png → pasted gatec/ff/FF-5a.png | FF-5a-empty, P-SCENE, SP1-door | 0.36 × pane; top edge ≈61 in above the threshold; one cup added at the apex; floor tint soft and shapeless |
| 26 | FF-5b | place (crop) | seedream/5-pro-image-to-image | FF-5b-place.json | gatec/ff/FF-5b-placed.png → pasted gatec/ff/FF-5b.png | FF-5b-empty, P-SCENE, SP1-door | 0.36 × pane at the panel's height; ≥1/5 frame width, fully in frame at 12–30 %; faces untouched by the paste |

### Box notes per placement (measure on the empty scene; I can draw the boxes if the Producer hands the empty scenes back)

- **FF-HA (anchor: the bowl, at nearly the same depth).** Measure the bowl's top rim outer width `W_bowl` in px. Box width = **0.90 × W_bowl** (the panel stands ≈1 ft behind the bowl), height = width / 1.19. Box bottom edge on her cupped fingertips, centred on her palms. Expect the box ≥30 % of the frame width, so direct placement; use the crop method if it comes out smaller. **Then a free local crop:** take a 9:16 window about 0.8× the image size (≈1229 × 2202 from 1536 × 2752; never under 1080 wide), anchored low, so that only the panel's lower 35–45 % and her palms show at the top edge and the bowl sits at 68–88 % height. That crop is `FF-HA.png` (the shot list's frame 1: the panel's bottom edge and her hands entering from the top). Keep `FF-HA-placed.png` as the full-panel reference for the clip.
- **FF-HB (anchor: her hands; the pane is wider than the frame here).** Measure one hand's width across the knuckles `W_palm`. Box width = **2.4 × W_palm**, height = width / 1.19, centred between her thumbs, each side overlapping the inner ≈10 % of a hand. The plan wants the panel ≈45 % of the frame width (≈690 px at 1536 w); if 2.4 palms and 45 % disagree by more than 20 %, the palm number wins and I flag the framing to 07. Direct placement.
- **FF-2a (anchor: her face; SP2 relation).** Measure her face cheekbone to cheekbone `W_face`. Box width = **1.35 × W_face** (SP2-hands-v4 was accepted at 1.28; plan 1.4); cross-check ≈2.3 × one cupped palm. Box bottom edge resting on her cupped palms, centred on them. Crop method (box ≈1/6 of the frame).
- **FF-3 (anchor: the glass pane).** Measure the pane's inner width `W_pane` on the row at Sam's hands. Box width = **0.36 × W_pane** (8 in / 22 in, as SP1), centred in the gap between his palms, top edge **0.20 × W_pane** (≈4.5 in) below the cup. If the full door height shows, cross-check: px/in = door height px / 80. Crop method.
- **FF-5a (anchor: the pane; height from the door).** Box width = **0.36 × W_pane**. Top edge ≈**61 in** above the threshold (px/in = door height px / 80, as 07 measured on SP1); horizontally centred on the pane. Leave a hand's width of clear glass above the box for the cup that Seedream adds at the chain's apex (K03 method). Crop method.
- **FF-5b (anchor: the pane at the panel's height; low angle foreshortens).** Box width = **0.36 × W_pane measured on the row where the box goes**; box fully inside 12–30 % height with cup room above. If the box comes out under 1/5 of the frame width, stop: the empty scene is framed too wide, and 5b needs a re-run of #20 (not a bigger box). Crop method.

## Count and cost

| line | calls | credits | $ |
|---|---|---|---|
| Views C1-V4…V8, C2-V4…V10 | 12 NBP | 216 | 1.08 |
| ST-2b, ST-2b-alt | 2 NBP | 36 | 0.18 |
| Empty scenes ×6 | 6 NBP | 108 | 0.54 |
| Placements ×6 | 6 Seedream | 84 | 0.42 |
| **Stage 1 total, one take each** | **26** | **444** | **$2.22** |

Against `asset-plan.md`: views after Gate B $1.35 + first frames and stills $1.44 = **$2.79**. One take of everything costs $2.22, leaving **$0.57** for retakes (about 6 NBP or 8 Seedream re-runs). Not in this run: **FF-HB-lit** (the HB fallback last frame) is made only if the HB clip misses the light timing in stage 2 ($0.09 from the same line). Boxes, crops, pastes and the FF-HA crop are local and free.

## Changes from the Gate B-era briefs (all forced by owner rules; words and timing unchanged)
- **Held panels use cupped palms** (HA, 2a), not a grip on the side edges, and every held or pressed panel (HA, HB, 2a) uses the falling-chain wording. The briefs' "chain in a loose loop above the top edge" (HB) and "hands on its side edges" (HA, 2a) are superseded.
- **Every first frame that shows the product is built empty → Seedream placement**, so the briefs' single-still FF takes become two calls each (inside the budget above).
- **FF-5a uses P-SCENE (face-on) for the placement**, not P-34R: the panel is flat on the glass and the camera is only slightly off-axis, and P-34R carries a blurred window that Seedream could copy. P-34R stays a clip reference for the 5a track.
- **C2-V5's hands are ≈8 in apart** (the product width), not 9 in.

---

## D · Local step done (2026-11-30, role 05, $0): checks, anchors, boxes

Every empty scene was read at full resolution (1536 × 2752) with PIL crops and 20/50 px grids, plus edge scans along pixel rows for the panes. Boxes are drawn 6 px red on the files the place prompts reference. Panel = 8 in × 6.7 in = 20.3 × 17.0 cm; box height = width / 1.19.

### Scene checks

| scene | ghosts | rings / fingers | limbs and staging | verdict |
|---|---|---|---|---|
| FF-HA-empty | none in the hands; floor clean | 5 + 5, bare. A ≈30 px grey crescent on the outer edge of the picture-left little fingertip (x ≈605, y ≈1566) reads as a nail seen from below, not a ring (S3, 07 to confirm) | kneeling, cupped empty palms at 45–58 % height, bowl 72–85 % ✓. Her chin and lips touch the top edge (removed by the final crop). The bowl is a tapered steel bowl on a black rubber base (matches SP3's bowl, not LOC-K's; S3 continuity) | **accept** |
| FF-HB-empty | a faint pale rectangle in the glass behind the box (it will be covered by the panel) | 5 + 5, bare, cuffs ✓ | **NBP sparkle watermark** at (1281, 2497): cloned out locally from the grass above → `FF-HB-empty-clean.png` (checked at 2×, no trace). Hands are spread flat with the thumbs ≈50 px apart, so the panel cannot sit between them: staged **above** the hands instead, fingertips of the index and middle fingers pressing its bottom edge (place prompt edited to say so; guard re-run clean). Garden reads overcast morning, not night ✓ | **accept** (cleaned, restaged) |
| FF-2a-empty | none | Mom 5 + 5 bare at 3× ✓ | **Mom stands in profile facing Sam**, with her cupped hands stretched out toward the door frame at waist height. A panel on those palms either faces Sam (edge-on to camera) or is held unnaturally sideways. The panel comes out ≈185 px = **12 % of the frame width, under the 1/6 acceptance** (the scene is LOC-K-wide). Sam reads ~15, faces at ≈33 % ✓ | **reject: re-run** with Mom turned three-quarters toward camera, palms at chest, a step closer |
| FF-3-empty | **pale rectangular reflection** in the glass left of the box (inherited from LOC-K) | **Mom's left hand at her waist wears a silver ring** (x ≈970–1000, y ≈1315–1345): C1 must-not-change fails (S2; clonable for $0) | full-body wide shot, not MS: pane 512 px, so the panel is ≈12 % of frame width (plan ≈22 % at the start, ≥25 % at the end). Both stand a step back from the door; Sam's hands read as near the glass, not pressed flat on it | **reject**. Per the ruling, go to the fallback staging (panel already hung, Sam's hands at his sides, Mom's hand leaving the cup), as a new empty scene framed MS |
| FF-5a-empty | **pale rectangle reflection** in the glass directly below the box, about panel-sized (Seedream may turn it into a second panel) | Mom's pouring and counter hands bare ✓ | **Sam sits against the right wall, outside the sun patch and away from the bowl** (the bowl is by Mom's feet at the door). The caption "Sam sat where Maple slept" needs him in the patch by the bowl. His face is at 50–58 % height, inside the caption band. Mom is sharp, not soft | **reject: re-run** |
| FF-5b-empty | pale rectangle reflection below-left of the box | Mom's mug hand bare; her other hand sits behind his shoulder ✓ | the pane is 500 px wide → panel 180 px = **11.7 % of the frame width, under the ≥1/5 rule** (the agreed stop). Sam's face spans 46–55 % (touches the band). Mom crouches on her toes beside him, which reads as mid-sit ✓; neither is in the sun patch | **reject: re-run #20** (as ruled) |

### Anchors and boxes

| shot | anchor measured | px/cm at the panel | box (x0, y0, x1, y1) on the full scene | box size | method | marked file |
|---|---|---|---|---|---|---|
| FF-HA | one palm across the knuckles ≈207 px (8.4 cm) → panel 2.4 palms. Cross-check: bowl top rim 667 px (x 435–1102), nearer the camera, so the box is 0.75 × rim | 24.6 | (520, 1000, 1020, 1420), bottom edge in the palms' hollow | 500 × 420 (33 % width) | direct | `gatec/ff/FF-HA-marked.png` |
| FF-HB | one hand across the knuckles ≈280 px (avg of 275 and 295) → 2.4 palms | 33.3 | (431, 725, 1103, 1290); fingertips overlap the bottom 60–120 px | 672 × 565 (44 % width, plan 45 %) | direct, on `FF-HB-empty-clean.png` | `gatec/ff/FF-HB-marked.png` |
| FF-2a | crown to chin 215 px (≈22.5 cm) and standing height 1420 px (≈162 cm) → mean 9.1 px/cm (profile, so face width is unusable) | 9.1 | (522, 1180, 707, 1335), bottom on her palms | 185 × 155 (12 % width) | crop | `gatec/ff/FF-2a-crop-marked.png` |
| FF-3 | pane inner width 512 px (x 514–1026); door height 1630 px = 80 in gives 8.0 px/cm, pane gives 9.2 (12 % apart, inside the band) | ≈8.9 | (750, 1002, 930, 1153): 0.35 × pane, centred under the cup at (840, 900), top 102 px (4.5 in) below it | 180 × 151 | crop | `gatec/ff/FF-3-crop-marked.png` |
| FF-5a | pane 425 px (x 615–1040); door 1580 px = 80 in. Both give 7.6–7.8 px/cm | 7.7 | (750, 735, 905, 865); top edge 61 in above the threshold (y ≈1940); room above for the cup | 155 × 130 | crop | `gatec/ff/FF-5a-crop-marked.png` |
| FF-5b | pane 500 px (x 566–1066) | 8.9 | (726, 575, 906, 726); top 61 in above the estimated threshold (y ≈1960, hidden behind the people) | 180 × 151 (11.7 % width) | crop | `gatec/ff/FF-5b-crop-marked.png` |

### Paste-back (crop shots)

Each crop is 3:4 (0.75), upscaled ×3 with Lanczos, with the box drawn ×3 (box = 50 % of the crop width). After Seedream: resize its output to the crop size, then paste at the crop origin into the **empty** scene with a ≈13 px feathered edge (40 px at ×3 scale).

| shot | crop origin (x, y) | crop size | upscale | marked size | box in marked file |
|---|---|---|---|---|---|
| FF-2a | (430, 1011) | 370 × 493 | ×3 | 1110 × 1479 | (276, 507, 831, 972) |
| FF-3 | (660, 850) | 360 × 480 | ×3 | 1080 × 1440 | (270, 456, 810, 909) |
| FF-5a | (673, 594) | 310 × 413 | ×3 | 930 × 1239 | (231, 423, 696, 813) |
| FF-5b | (636, 445) | 360 × 480 | ×3 | 1080 × 1440 | (270, 390, 810, 843) |

### FF-HA final crop (ruling: full-panel placement, then a local crop)
A crop that hides the panel's upper part cannot keep 9:16 at ≥1080 wide: with the panel at 1000–1420 and the bowl at 1990–2350, showing only the lower 40 % of the panel needs a window 838 × 1490 from (349, 1262). That window also lifts the bowl to 49–73 % height, into the caption band. **Recommended crop:** (28, 120) size 1480 × 2632. It trims her chin off the top edge and keeps the panel at 33–49 % and the bowl at 71–85 %, so frame 1 shows the whole panel on her palms above the bowl. The narrow crop is listed here if the Producer prefers it (≥768 wide, enough for 768p video).

## E · Final first frames, HA and HB (2026-11-30, role 05, $0)

Direct placements; Seedream returned the whole frame at 1530 × 2720 (exact 9:16), so there is no paste-back seam. Measured on the Seedream output at full resolution with 20 px grids.

| file | how made | panel size | chain | lettering, artwork | hands, rings | verdict |
|---|---|---|---|---|---|---|
| `gatec/ff/FF-HA.png` (1462 × 2600) | crop (34, 120) of `FF-HA-placed.png` (the agreed 1480 × 2632 crop, re-mapped to Seedream's 1530 × 2720 frame); her face is above the frame, only hair ends at the top edge | outer 590 × 490 px (1.20 : 1, export 1.19). **0.90 × the bowl rim** (rim 652 px), exactly the plan's rule for a panel ≈1 ft behind the bowl; against the palm anchor it is +18 % of the 500 px box (inside ±20 %, at the edge: 07 to judge) | a jump ring at each tab with a few links draped inward over the top edge and down behind it; nothing loops in mid-air (owner ruling 4) | no lettering; silhouette, heart, florals, butterflies, tail right, four spirals, black frame ✓ | Seedream restyled her hands: fingers wrap the side edges and cup under the bottom edge; nails visible, no ring or band at 3× | **accept, flag scale to 07** |
| `gatec/ff/FF-HB.png` (1530 × 2720) | `FF-HB-placed.png` with both standing jump rings painted out above the tab tops (diffusion fill on the blurred garden, x 438–530 / y 629–704 and x 1018–1088 / y 635–716); a short link stays through each hole | outer 666 × 585 px vs the 672 px box (−1 %); 44 % of frame width (plan ≈45 %); centre at ≈36 % height ✓ | before the fix, each tab carried a tall upright ring ≈70 px above the tab (reads as a hanger); after the fix nothing rises above the tabs, the chain is out of sight behind | no lettering; artwork ✓; aspect 1.14 (export 1.19, −4 %) | index and middle fingertips of both hands press the bottom frame edge; the right index tip sits just below the dog's tail, not on the silhouette; 5 + 5, bare, cuffs ✓ | **accept**, with a note |

Notes for 07 and the HB clip:
- **HB light:** the panel already reads vivid under the overcast sky, so the shade → sun change in the clip has less headroom. If the clip's onset reads weak, use the planned FF-HB-lit fallback (first + last frame).
- **HB repaint:** at 2× a faint smooth patch shows where the rings were; at 1:1 it reads as out-of-focus garden.
- **HA continuity:** the bowl is the tapered one with a black rubber base (as SP3, not LOC-K).
