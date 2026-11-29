# K11 · Gate C stage 1 run list (role 05, 2026-11-29)

Prompts only. Nothing here has been run. The Producer runs every call in this order, one call per Bash command, with `scripts/resolve_refs.py` turning each `@file:` path into an upload URL first. All 20 prompt files pass a dry run of `research/scripts/generation-prompt-guard.py` (no ACK needed).

- Prompt files: `marketing/facebook-ads/MJ4U-003-C0/K11/prompts/gatec/<asset>.json`
- Media root (`save to` is relative to it): `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K11/`
- Accepted Gate B refs used: C1-V1, C1-V2b (Ruth's ¾ left, accepted), C1-V3-studs, C2-V1, C2-V2, C2-V3b, P-SCENE, P-34R. P-34L stays dropped (owner ruling).
- **New local file, $0:** `refs/SET-SILL-empty.png` is a copy of `_SCALE-TEST/empty-sill.png`, the panel-free plate that the accepted SCALE-SILL-sd was placed on. It is the set reference for every empty scene, so no generator sees a panel it could copy at the wrong size. If the Producer prefers not to use it, swap Image 1 in the five `FF-*-empty.json` files for `refs/SCALE-SILL-sd.png` (risk: NBP copies the panel into the empty scene).
- H-B1's frame 1 is the accepted `refs/SCALE-SILL-sd.png` (reuse, no new still). HA1 and HB2 are real-artwork still moves (local, $0). K11 has no other generated stills.

## Run order

| # | asset | kind | model | prompt file | save to | depends on | self-check focus |
|---|---|---|---|---|---|---|---|
| 1 | C1-V4 | view | nano-banana-pro | `C1-V4.json` | `refs/C1-V4.png` | C1-V1, C1-V2b, C1-V3-studs | full figure same face; one band on the LEFT ring finger (hand on the picture's right), bare right hand, no watch |
| 2 | C1-V5 | view | nano-banana-pro | `C1-V5.json` | `refs/C1-V5.png` | C1-V1, C1-V2b, C1-V3-studs | ¾ profile faces frame-left; mug held by both hands, ring on left ring finger; plain dome studs |
| 3 | C1-V6 | view | nano-banana-pro | `C1-V6.json` | `refs/C1-V6.png` | C1-V1, C1-V2b, C1-V3-studs | **ring proof**: 5+5 fingers, one thin gold band on the left ring finger, right hand bare, cardigan cuffs, bare wrists (100 % crop) |
| 4 | C1-V7 | view | nano-banana-pro | `C1-V7.json` | `refs/C1-V7.png` | C1-V1, C1-V2b, C1-V3-studs | eyes lifted up-left, head level, lips parted; reads quiet, not smiling; studs plain |
| 5 | C1-V8 | view | nano-banana-pro | `C1-V8.json` | `refs/C1-V8.png` | C1-V1, C1-V2b, C1-V3-studs | soft closed-mouth smile, eyes down; clearly different from V7 |
| 6 | C2-V4 | view | nano-banana-pro | `C2-V4.json` | `refs/C2-V4.png` | C2-V1, C2-V2, C2-V3b | full figure; khaki trousers; band on left ring finger only, no watch |
| 7 | C2-V5 | view | nano-banana-pro | `C2-V5.json` | `refs/C2-V5.png` | C2-V1, C2-V2, C2-V3b | seated, forearms on table, right hand round mug, left hand flat with band; faces frame-left |
| 8 | C2-V6 | view | nano-banana-pro | `C2-V6.json` | `refs/C2-V6.png` | C2-V1, C2-V2, C2-V3b | **ring proof**: 5+5 fingers, band on the left ring finger (picture right), right hand bare, no watch |
| 9 | C2-V7 | view | nano-banana-pro | `C2-V7.json` | `refs/C2-V7.png` | C2-V1, C2-V2, C2-V3b | eyes up-left, soft; moustache trimmed, chin clean |
| 10 | C2-V8 | view | nano-banana-pro | `C2-V8.json` | `refs/C2-V8.png` | C2-V1, C2-V2, C2-V3b | eyes closed, head tilted to frame-left, faint smile |
| — | **07 shot mode on views 4–8** (rings at view 6 are the hard gate before any first frame) | | | | | | |
| 11 | FF-B2-empty | empty | nano-banana-pro | `FF-B2-empty.json` | `gatec/ff/FF-B2-empty.png` | SET-SILL-empty, C1-V1, C1-V2b, C1-V5, C2-V1, C2-V5 | before-sun cool light; window frame-left; Ruth ¾ profile at the ledge with two mugs; husband seated background right, face readable; **bare glass, no panel, no ghost** in the lower pane; rings |
| 12 | FF-B3-empty | empty | nano-banana-pro | `FF-B3-empty.json` | `gatec/ff/FF-B3-empty.png` | SET-SILL-empty, C1-V1, C1-V2b, C1-V6 | left hand flat on the cushion's front edge, 5 fingers + band; mug on the glass side; shade with a sliver of warm light on the outer frame only; bare glass left of her face |
| 13 | FF-B4-empty | empty | nano-banana-pro | `FF-B4-empty.json` | `gatec/ff/FF-B4-empty.png` | SET-SILL-empty, C1-V1, C1-V7 | glass fills the frame; warm sun from beyond, sun disc out of frame; Ruth soft at lower right, face toward the glass; centre of the glass bare |
| 14 | FF-B5a-empty | empty | nano-banana-pro | `FF-B5a-empty.json` | `gatec/ff/FF-B5a-empty.png` | SET-SILL-empty, C1-V1, C1-V2b, C1-V7, C2-V1, C2-V2, C2-V6 | husband at her left side (camera-right), his bare right hand behind her back, not touching; both faces readable, same age; bare glass just above the ledge at left middle |
| 15 | FF-B6-empty | empty | nano-banana-pro | `FF-B6-empty.json` | `gatec/ff/FF-B6-empty.png` | SET-SILL-empty, C1-V1, C1-V6, C1-V8, C2-V1, C2-V6, C2-V8 | his right arm across her back, hand on her far shoulder; her left hand above the cushion with the band; mug at the glass side; bare glass above the mug–cushion gap; after-sun warmth |
| — | **Producer: measure each empty scene, draw the box** (notes below; `scripts/scale_plate.py box`; crop method where marked). Check every empty scene at full resolution for a panel ghost first. | | | | | | |
| 16 | FF-B2 | place | seedream/5-pro-image-to-image | `FF-B2-place.json` | `gatec/ff/FF-B2-crop-placed.png` → pasted back = `gatec/ff/FF-B2.png` | FF-B2-empty, `gatec/ff/FF-B2-crop-marked.png`, P-34R | box size held (±20 %); chain inverted V to one cup; muted colours, no glow; no lettering; feather seam invisible |
| 17 | FF-B3 | place | seedream/5-pro-image-to-image | `FF-B3-place.json` | `gatec/ff/FF-B3-crop-placed.png` → `gatec/ff/FF-B3.png` | FF-B3-empty, `gatec/ff/FF-B3-crop-marked.png`, P-34R | size vs the mug; panel in shade (no colour on cushion or hand yet); her hand and face unchanged |
| 18 | FF-B4 | place | seedream/5-pro-image-to-image | `FF-B4-place.json` | `gatec/ff/FF-B4-crop-placed.png` → `gatec/ff/FF-B4.png` | FF-B4-empty, `gatec/ff/FF-B4-crop-marked.png`, P-SCENE | E42 on-model at 100 % (ears, heart, florals, spirals, two holes); **zero lettering**, silhouette plain black; lit from behind only; one cup above |
| 19 | FF-B5a | place | seedream/5-pro-image-to-image | `FF-B5a-place.json` | `gatec/ff/FF-B5a-crop-placed.png` → `gatec/ff/FF-B5a.png` | FF-B5a-empty, `gatec/ff/FF-B5a-crop-marked.png`, P-SCENE (changed 2026-11-30) | size vs their heads and the pane; backlit; faces untouched |
| 20 | FF-B6 | place | seedream/5-pro-image-to-image | `FF-B6-place.json` | `gatec/ff/FF-B6-crop-placed.png` → `gatec/ff/FF-B6.png` | FF-B6-empty, `gatec/ff/FF-B6-crop-marked.png`, P-SCENE (changed 2026-11-30) | size vs the mug; wash on the cushion soft and shapeless, never an outline or letters (E43); if Seedream adds no wash, keep the take (the clip brings the light) |

## Placement notes (steps 16–20)

**Product and set facts.** Panel 6.0 × 5.0 in, black frame, on its chain from one suction cup ≈5 in above the panel's top edge; panel bottom ≈4 in above the ledge top, at the glass, hung above the gap between the mug and the cushion so its light lands on the cushion. Ratios measured on the accepted plate SCALE-SILL-sd (07 re-check): panel width = **1.84 × mug body width**, = **1.36 × mug body height** (mug 176 × 237 px, panel 323 px), = **0.42 × the pane's inner width** (this set's narrow pane), = 0.52 × the cushion's width.

**Box formulas** (pixels of the empty scene):
- vertical scale at the glass `s` px/in = mug body height px ÷ 3.74 (9.5 cm). If the mug stands forward of the glass, × 0.9 (the Producer's depth rule).
- box height = 5.0 × `s`. Box width = **1.04 × height** for the ≈30° shots (P-34R; the 6 in width foreshortened by cos 30°), **1.2 × height** head-on (B4).
- cross-check 1 (coplanar, best when no mug): box width ≈ 0.42 × the pane's inner width measured on the same row (pane and panel share the glass, so they foreshorten together).
- cross-check 2 (people): box height ≈ 0.55 × a head's crown-to-chin height for a head at the glass, ≈ 0.47 × for a head about 1.5 ft nearer the camera.
- If the two anchors disagree by more than 20 %, the empty scene's set is off: re-roll the empty scene, don't average.
- **Crop method** when the box is under ~30 % of the image width: square crop centred on the box so the box is ≈50 % of the crop width, upscale to 2048², redraw the box on the upscaled crop (`<asset>-crop-marked.png`), place, scale back down, paste into the empty scene with a 40 px feather (`scripts/scale_plate.py`, K01/K06 door method). The place JSONs are set to 1:1 for that crop.

| shot | primary anchor | cross-check | expected box (planning only; measure) | method |
|---|---|---|---|---|
| FF-B2 | pane inner width (her mugs are in her hands, not at the glass): width = 0.42 × pane | Ruth's head: height ≈ 0.47 × her crown-to-chin | ≈ 8–10 % of image width | crop |
| FF-B3 | mug height (mug at the glass side of the cushion) | pane; Ruth's hand length ≈7 in at the cushion's front edge, nearer the camera, so the hand looks ≥1.2× the box width | ≈ 15–20 % | crop |
| FF-B4 | box width = 45 % of image width (≈690 px at 1536 w), centred; cup ≈5 in (≈575 px) above the box top | box width ≤ 1.05 × Ruth's head width (her head is nearer the camera, so it must look bigger than the panel); the pane must read wider than the frame (0.42 rule) | 45 % | direct (no crop) |
| FF-B5a | pane inner width (0.42) | both heads (0.47 × crown-to-chin) | ≈ 8–12 % | crop |
| FF-B6 | mug height (mug on the ledge at the glass side) | pane; heads | ≈ 10–14 % | crop |

## Calls and cost

| line | calls | unit | cost |
|---|---|---|---|
| Views 4–8 (Nano Banana Pro, 2K, 18 credits) | 10 | $0.09 | $0.90 |
| Empty scenes (Nano Banana Pro) | 5 | $0.09 | $0.45 |
| Placements (Seedream 5 Pro i2i, quality high) | 5 | ≈$0.0725 | ≈$0.36 |
| **Stage 1 total** | **20** | | **≈$1.71** |

Against the asset plan: views $0.90 (planned $0.90, +$0.18 reserve for two ring re-rolls) and first frames $0.81 (planned $0.90 for 5 × 2 takes). Total $1.71 of the planned $1.80. A retake is a re-run of the same file: a ring re-roll on view 6 costs $0.09, an empty-scene re-roll $0.09, a re-place $0.07. The reserve covers about one retake per first frame before the $1.98 line (planned + view reserve) is passed.

## Shots to question (not changed in the shot list)

1. **Panel height in frame (B2, B3, B5a, B6).** The accepted plate hangs the panel low (bottom ≈4 in, cup ≈15 in above the ledge), so the panel sits at the people's waist-to-chest height, not "above their heads" or at head height as `shotlist.md` gives (B2 y 560–720, B5a/B6 "upper-left/upper third, above their heads"). The empty-scene prompts follow the plate's geometry: the panel sits low at the glass beside them, just above the ledge. Keep that (continuity with H-B1 and the light landing on the cushion), or move the cup higher for the whole ad (H-B1's plate would then need a remake)?
2. **Panel size in frame.** The shotlist's px targets (B2 ≈180 px, B5a ≈180 px tall at 1080 w) are ≈1.3–1.6× what 6 in measures next to the people at those framings. The boxes come from the anchors (E45), so the panel will read smaller in B2, B5a and B6 (roughly 90–150 px wide at 1080 w). Acceptable as "in frame"?
3. **B4, Ruth "at the lower edge, looking up".** With the panel at ledge height that only works if her head is below it. FF-B4 puts her close to the camera at the lower right, soft, chin lifted toward the glass (she leans down toward it). OK, or drop Ruth from B4 and make it panel-only?
4. **B5a/B6 arm anatomy.** The shotlist has his right arm across her back with his right hand on her **left** shoulder while he stands camera-right of her. With her ¾ profile facing frame-left, camera-right is her **left** side, so his right arm reaches round to her **right** (far) shoulder. The prompts use that; his ringed left hand stays down by his side, which keeps the ring check simple. Confirm.
5. **B5a eye line.** Both now look slightly down toward the low panel, not up. The caption does not depend on it.

## Placement step, measured (role 05, 2026-11-30, local, $0)

Producer rulings 2026-11-29 applied: the plate's low panel height, the true-size smaller panel, B4 as written, the arm as written, the eye line. `refs/SET-SILL-empty.png` is approved as the set reference.

Tool: `marketing/facebook-ads/MJ4U-003-C0/K11/gatec/k11_plate.py` (geometry in its `BOXES`).
- `k11_plate.py mark` already ran. It drew the boxes and wrote the files below.
- After Seedream, save its output as `gatec/ff/<FF>-crop-placed.png`, then run `k11_plate.py paste <FF>`.
- Paste-back: the 2048² result is resized to the crop side and pasted at the crop origin. It goes through a polygon mask: a 70 px cap round the cup, widening along the chain to the box plus 40 px, Gaussian-feathered (radius 20). Pixels outside that mask stay the empty scene's, so faces, hands and the mug are never replaced. It writes `<FF>.png` and `<FF>-pastemask.png`.
- Panel bottom rule: **1.5 in above the visible bottom edge of the glass** (from the accepted SCALE-SILL-sd, where the panel bottom sits ≈1.4 in above the glass's bottom rail). Cup: 5 in above the box top.

### Checks on the generated files (full resolution)

| file | verdict | evidence |
|---|---|---|
| C1-V4 | PASS | band on her left ring finger (the hand on the picture's right, palm against the thigh); right hand on the counter is bare; no watch; charcoal slacks; black flats; plain studs |
| C1-V5 | PASS | faces frame-left; the near (left) hand round the mug carries the band; far hand bare |
| C1-V6 (ring proof) | PASS | 5 + 5 fingers. One thin plain gold band on the third finger of the hand on the picture's right (her left; thumbs point to the centre, backs up). Right hand bare. Mustard ribbed cuffs, bare wrists. Note: the thumbs nearly touch (not "a hand's width apart"). |
| C1-V7 | PASS, note | the eyes look out to the left and only a little up; head level; lips barely parted. Usable for B3's eye lift. |
| C1-V8 | PASS | soft closed-mouth smile, eyes down; clearly different from V7 |
| C2-V4 | PASS | band on the left ring finger (hand on the picture's right); right hand bare; khaki trousers, brown shoes |
| C2-V5 | PASS, note | band on the near (left) hand. Both hands hold the mug; the prompt asked for the left hand flat beside it (cosmetic). |
| C2-V6 (ring proof) | PASS, note | One plain gold band (warm, slightly rose tone) on the ring finger of the hand on the picture's right (his left: index, middle, ring, pinky counted from the thumb side). Right hand bare. His right hand's middle and ring fingers overlap at the tips, so 5 can't be counted on it; the anatomy reads natural. |
| C2-V7, C2-V8 | PASS | eyes up-left, soft; eyes closed, head tilted to frame-left, faint smile |
| **FF-B2-empty** | **REJECT (S1 casting)** | Ruth reads East Asian, 50s, fully grey hair, blue jeans. The husband is a different man: dark hair, no moustache, 50s. Also two cushions, and the far mug sits at his table, not in her hand. Likely cause: my short keep block named no ethnicity or age (B3, B5a and B6 held identity because their references dominated). The Producer should also confirm all six references resolved in that call. **Prompt fixed** (`FF-B2-empty.json`: ethnicity, age, "one worn cushion", "two mugs, one in each hand"; guard PASS, 249 words). Re-run it; no box drawn yet. |
| FF-B3-empty | PASS | Ruth on-model (silver-streaked black bun, plain dome stud, mustard cardigan over a white tee). Left hand flat on the cushion: index, middle, ring (band) and pinky; the thumb is hidden under the hand. Her right hand rests at the ledge's front edge, bare. Mug on the stool at the glass. Cool shade with a warm sliver on the left jamb. No ghost. |
| **FF-B4-empty** | **REJECT (S2 framing / eye line)** | Not a close-up: the pane is 66 % of the frame width. Ruth is sharp, seated mid-right, looking up at the upper glass, well above where the low panel hangs. Prompt tightened (`FF-B4-empty.json`: glass edge to edge, her eyes on the lower middle of the glass just above the ledge; guard PASS). A provisional box is drawn for this file in case the Producer keeps it (below). |
| FF-B5a-empty | PASS, note | Both on-model, same age, faces readable. He stands at her right (window side), half behind her. The hand raised behind her back is his **left** and carries the band; his right hand rests on the ledge, bare. That is the natural arm from his side, and it keeps the ring on the left hand: accept, and the clip brief should say "left arm across her shoulders". Ruth: left hand with the band on the ledge, right hand bare. No ghost. |
| FF-B6-empty | PASS, note | His right arm across her back (fingers on her far shoulder) and his left hand, with the band, on her near shoulder. Her bare right hand hovers over the cushion; her left hand, with the band, rests on the ledge's front edge (the prompt had the hands the other way round; rings correct). His face is partly cut at the right edge but readable. Mug on the ledge, forward of the glass. No ghost. |

### Measurements and boxes

| FF | anchor (px, empty scene) | px/in at the glass | cross-check | turn / panel ref | box (x0,y0,x1,y1) · size | crop (square) · box share | box in `-crop-marked` (2048²) |
|---|---|---|---|---|---|---|---|
| B3 | mug body 290 tall (y 1507–1797), 225 wide; it stands on the stool ≈1–2 in forward of the glass, so ×0.95 | 73.6 (2.90 px/mm) | pane ≈994 px → 0.42 × 994 = 417 (box 383: −8 %) ✓; box/mug width 1.70 (1.6 at 30°, the mug slightly nearer) ✓ | ≈30°, left side of the glass farther (left jamb visible) → P-34R (right edge nearer) ✓ | (400,1127,783,1495) · 383 × 368. The bottom sits just above the mug rim (2.1 in above the glass bottom at y 1650) so the mug never cuts the panel | (181,720,1001,1540) · 47 % | (547,1017,1504,1936) |
| B4 (provisional, scene rejected) | Ruth crown-to-chin ≈553 px (y 730–1283), nearer the camera: h = 0.47 × 553 | 51.6 | the pane (1020 px) gives 428 px at 0.42, but that assumes the plate's 14 in pane; here the head says the pane is ≈20 in, so the head wins (a person is a true-size anchor; the pane is not) | head-on → P-SCENE | (585,1419,895,1677) · 310 × 258; glass bottom at x 740 ≈ y 1755 | (430,1110,1050,1730) · 50 % | (512,1021,1536,1873) |
| B5a | heads: Ruth 565, him 525 crown-to-chin (mean 545); h = 0.50 × 545 (they lean close to the glass) | 54.4 | none on the glass plane (the pane's left edge is off frame); glass visible x 0–370, below the cabinet (y > 1300) | near head-on (≈20°) → **P-SCENE** (prompt changed: "nearly square to the camera") | (40,1341,344,1613) · 304 × 272; glass bottom ≈ y 1695 | (0,1041,800,1841) · 38 % (taller crop so the cup at y 1069 is inside) | (102,768,881,1464) |
| B6 | mug body 240 tall (y 1890–2130), 180 wide; it stands on the deep ledge, forward of the glass, so ×0.9 | 57.8 | pane x 172–965 = 793 → 0.42 × 793 = 333 (box 347: +4 %) ✓; box/mug width 1.93 (target 1.85, the mug nearer) ✓ | the pane reads nearly head-on (the box at 1.2 × h matches the pane) → **P-SCENE** (prompt changed) | (547,1304,894,1593) · 347 × 289, centred over the gap between the mug and the cushion; glass bottom ≈ y 1680 | (340,920,1100,1680) · 46 % | (558,1035,1493,1814) |

Box shares of the full width: B3 25 %, B4 20 %, B5a 20 %, B6 23 %, so all four use the crop method. `FF-B4-place.json` now points at `FF-B4-crop-marked.png` and is set to 1:1.

**What to check after each placement:**
- the panel fills the box edge to edge (re-measure; reject more than +20 %)
- one cup, with the chain an inverted V
- no lettering
- B5a: the cup sits at about y 1069, just right of the cabinet's edge (x > 125)
- B6: the wash on the cushion stays soft and shapeless

## Paste-back and self-check (role 05, 2026-11-30, local, $0)

Ran `k11_plate.py paste FF-B3 FF-B5a FF-B6`. B2 and B4 are on hold (their empty scenes were rejected). Measured on the final files at full resolution, with dark-pixel scans of the frame edges.

| final file | panel as placed | vs anchor | chain / cup | lettering | rings / people | seam | verdict |
|---|---|---|---|---|---|---|---|
| `gatec/ff/FF-B3.png` | x 407–788 (381 px), y 1120–1485 (365 px); box 383 × 368 | height 1.26 × mug height (target 1.27); width 1.69 × mug width (target ≈1.6 at the turn) ✓ | inverted V from both top tabs to one cup at ≈(590, 830) ✓ | none; silhouette solid black, heart, florals, tail, four spirals ✓ | outside the mask, untouched (diff > 30 only along the chain, x 660–755, y 938–1100; her face is unchanged) ✓ | none visible ✓ | **PASS**. S3 watch: the panel's colours read brighter than the cool pre-sun room asks ("muted"); 07 to judge, and the clip's light change starts from it. |
| `gatec/ff/FF-B5a.png` | x 79–338 (≈255 px), frame body y 1325–1615 (≈290 px); box 304 × 272 | height 0.53 × mean head height (target 0.47–0.55) ✓; height +7 % vs the box | V to one cup at ≈(215, 1120), clear of the cabinet ✓ | none; drooping ears, heart, florals, tail ✓ | untouched (max diff 27 outside the panel) ✓ | none ✓ | **PASS**. S3: it reads nearly square (more foreshortened than "nearly square to the camera"), and its right side is a little taller than its left. |
| `gatec/ff/FF-B6.png` | x ≈547–890 (≈340 px), y 1290–1573 (≈283 px); box 347 × 289 | height 1.18 × mug height (target 1.20); width 1.9 × mug width (target 1.85, the mug nearer) ✓ | V to one cup at ≈(700, 1055) ✓ | none; on-model ✓ | untouched (max diff 3 outside) ✓ | see note | **PASS after a mask fix.** Seedream drew a second window rail under the panel plus a mottled colour patch on it (y ≈1580–1640). The default mask cut that patch with a straight edge. `BOXES["FF-B6"]` now ends the mask at y 1582 with an 8 px feather, so the invented rail and patch are gone. A faint grey line under the panel's bottom edge remains (S3). There is no colour wash on the cushion; the clip brings the light, as planned. |
