# MJ4U-003-K11 · Gate B · 07 QA (shot mode)

2026-11-29 · role 07, independent of 05 and the Producer. Judged against `K11/refs/REFS-PLAN.md` §4, `K11/script.md` (caption words: "Ruth", "her husband", "beside her", "They") and the locked `CRITERIA.md` (E39–E55), plus BRIEF owner rulings 2026-11-29 (South Asian-American couple in their 60s, black frame, name-free scene ref, Seedance Mini angle views).

Method: every candidate read at full resolution; crops and measurements with PIL (no numpy). Measured first; `REFS-STATUS.md`, `GATE-B-MANIFEST.md` and `_ANGLE-TEST/ANGLE-TEST-2026-11-29.md` read afterwards. Disagreements with them are listed at the end. Nothing was generated, edited, moved or deleted. `refs/_rejected/` ignored.

Folder: `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K11/refs/`

## Verdict

**Gate B set: FAIL** (2 × S1, 2 × S2). Ruth's three views and the husband's front and left views hold identity; P-SCENE is clean. The scale plate and the angle still both fail, the husband has no ¾-right view, and Ruth's earrings change between views.

## Per file

| file | verdict | measured evidence |
|---|---|---|
| `P-SCENE.png` (2048²) | **ACCEPT** | Pixel diff against `designs/K11.png`: the only changed region is x 1006–1182, y 1136–1232. Every changed pixel is now (0,0,0). Heart, florals, frame, chain and background are byte-identical outside that box. Crop: "Daisy" fully gone, heart intact. (The box starts at y 1136, not the plan's 1145: the top of the "D". Nothing else is touched.) |
| `C1-V1.png` Ruth front (1536×2730) | **ACCEPT-WITH-NOTE** | Reads as a South Asian-American woman of about 60–65. Silver-streaked black hair, centre parting, low bun at the nape. Mustard ribbed cardigan worn open over a plain white crew tee. Warm medium-brown skin with fine lines at the eyes. No glasses, bindi, sindoor or bangles. Small domed gold studs. **Hands out of frame**: the ring cannot be checked here and must be locked at view 6. Note: this file is 2730 px tall and the others 2752 (S3, cosmetic). |
| `C1-V2.png` Ruth ¾ left | **REJECT** (S2) | Face, hair, bun, skin and cardigan match V1 and she faces frame-left. **Earring:** an ornate filigree disc with a beaded rim (crop at x 1000–1120, y 1020–1140), not the plan's "small plain gold stud" and not V1's stud. No hands. |
| `C1-V3.png` Ruth ¾ right | **REJECT** (S2) | Faces frame-right; face, hair, bun and wardrobe match V1. **Earring:** a flower-shaped gold setting with a white stone (crop at x 520–640, y 1000–1120): not plain, and different from both V1 and V2. No hands. |
| `C2-V1.png` husband front | **ACCEPT-WITH-NOTE** | Reads as a South Asian-American man of about 65. Short grey hair, receding with a thin crown; reads as receding, not bald. Trimmed grey moustache, clean chin and cheeks. Navy crew-neck over a light-blue collar. No glasses. **Hands out of frame**: ring unverified, lock at view 6. A white curtain or light strip at the left edge (background only). |
| `C2-V2.png` husband ¾ left | **ACCEPT** | Same face, moustache, hairline and wardrobe as V1. The head turns about 35° toward frame-left. No hands. |
| `C2-V3.png` husband "¾ right" | **REJECT** (S2) | Same identity as V1, but **he faces frame-left again** (nose and eyes point left, his right ear is on the right of the image, turned about 20°). This is a weaker copy of V2's side, so **there is no ¾-right view**. 05's self-check says "PASS … ¾ R"; I disagree. |
| `P-34R-seedance-2.6s.png` (960²) | **REJECT** (S1) | **On-model:** the outline matches P-SCENE (square cut with tabs, four spiral corners, inner bar frame); the chain runs through both top hang tabs to a clear suction cup; one flat rigid panel; black frame; no lettering (heart only); the drooping Cavalier ears, round head, white florals at the base and the tail at lower right are all present. **Edge thickness:** the side band is about 15 px. The panel turns about 36° (front-face width/height 650/670 against the real 6:5 → cos ≈ 0.81), at about 134 px per inch, so t ≈ 15 / sin 36° ≈ 25 px ≈ 0.19 in ≈ **4.8 mm** (±1.5 mm). That matches the real 5 mm build, so the edge passes. **Invented detail:** three small dark pinholes on the receding right edge, at about (800, 218), (797, 473) and (795, 553), confirmed on an auto-contrast crop. The real product has no holes on its edge (F2/F4). Minor S3: the panel looks lit from within against a flat grey wall (it is a reference, not a scene; E43 applies once it is in a scene). |
| `SCALE-SILL-v2.png` (1536×2752) | **REJECT** (S1) | **Mug anchor:** the panel's outer frame spans x 396–760 = **364 px** (row scans at y 1300/1400/1500). The mug body spans x ≈ 491–666 = **≈172 px** (gridded 3× crop). Ratio **2.12×** (target 1.85, so +15%, inside the ±20% band of 1.48–2.22 on the image plane). But **the mug is not at the panel's depth.** Its base is at y ≈ 2075, about ¾ of the way from the glass line (y ≈ 1885) to the ledge front (y ≈ 2147), so it stands nearer the camera than the glass. That makes the mug look bigger, so the true like-for-like ratio is above 2.12; a mug only about 5% nearer pushes it past 2.22. **Pane anchor:** the inner pane spans about 773 px (x ≈ 186–959), so the panel is **0.47 of the pane** (plan ≈ 0.25 ±20%, so +89%: fails plan item 4). **Cushion anchor:** the panel is about 0.59 of the cushion's visible width (≈615 px); at the plan's 15 in that makes the panel ≈ **8.9 in**. **Glass-plane verticals at 6 in** (60.7 px/in): suction cup ≈ 16.4 in above the ledge (plan 14 ±20%) and panel bottom ≈ 4.8 in above it (plan 4): both pass. Net: two of the plan's three size anchors put the panel at about 7–9+ in, so it reads as the 8 in size, not the 6 in (E45). **Everything else passes:** on-model at plate size (outline, heart, florals, black frame, four spirals, chain an inverted V from a suction cup on the glass); flat to the glass and facing the room; no lettering; cool grey before the sun, with no colour patch; the cushion is pale blue-grey, worn, frayed seam and flat dip, empty, on the inner half of the ledge; one plain white mug with no text, on the glass side of the cushion; sage/grey-green cabinets; no people; no Christmas or seasonal decor, inside or on the house opposite. |

### SCALE-SILL-v2 as hook B frame 1 (H-B1)

Apart from the scale fail, the plate suits H-B1 in content: same window, sill and cushion, no people, cool grey before the sun, and the panel in frame. It is weak on the script's dog read. The silhouette is about 55 px wide at 1536w, about **39 px at 1080w**, seen from behind and front-on. The script asks for "side-on enough that the long ears and muzzle read as a dog, never a cat" (council fix 3). At phone size the ears read as a dark blob. If the plate is remade, frame 1 needs the panel larger in frame (a tighter, medium framing), with the mug still in shot as the scale proof.

### Casting vs captions (E49)

Ruth reads as a woman in her early 60s and is named, so "Ruth" and "beside her" (= Ruth) are satisfied. The husband is a man of the same age band and the only man in the set ("her husband"). "They" = the two of them. Nothing in their age gap or look reads as mother and son or as neighbours. Both read as South Asian-American, per the owner's recast. **PASS**, though the pairing is only judged from separate portraits; check it again on the first two-shot.

### Must-not-change: rings and jewellery

There are **no hands in any of the six views**, so neither gold band can be verified at Gate B. Plan item 1 only binds hands that are visible, so this is not a defect, but the ring check moves wholly to views 4–8 (Ruth view 6, husband view 6) and must pass before any first frame. The husband shows no jewellery. Ruth's earrings fail (see C1-V2 and C1-V3).

### Christmas (E54)

No Christmas or holiday item in any candidate. **PASS.**

## Defects

- `[S1] SCALE-SILL-v2.png · E45 scale anchored (plan §4 item 4) · panel 364 px vs mug 172 px = 2.12× on the image plane, with the mug nearer the camera than the glass (base y 2075 vs glass line y 1885), so the like-for-like ratio is above 2.12 and likely above the 2.22 limit; panel = 0.47 of the pane (target 0.25, +89%); ≈ 8.9 in by the 15 in cushion · fix owner: 05 shot. Remake with the mug standing against the glass (same plane as the panel) and the panel about 15% smaller in frame; consider a tighter H-B1 framing so the silhouette is ≥ about 100 px at 1080w · re-check: mug ratio on one depth plane, pane and cushion ratios, verticals, on-model, no lettering, H-B1 dog read`
- `[S1] P-34R-seedance-2.6s.png · E51 no spurious objects on the product / E44 build as shipped · three invented pinholes on the right edge at ≈ (800, 218), (797, 473), (795, 553) of 960²; edge thickness itself ≈ 4.8 mm, which is fine · fix owner: 05 shot. Re-extract an earlier frame from the same Mini orbit clip (≈ 2.2–2.4 s, if it is still ≥ 20°) and re-check; no new generation needed if a clean frame exists · re-check: edge dots, edge thickness, florals at the base, silhouette, angle ≥ 20°, no lettering`
- `[S2] C2-V3.png · plan §2 C2 views (view 3 = ¾ right), E50 · faces frame-left (about 20°), the same side as V2; no ¾-right view of the husband exists · fix owner: 05 shot · re-check: identity against V1/V2, direction, no hands showing a second ring or watch`
- `[S2] C1-V2.png, C1-V3.png · plan §2 C1 must-not-change ("small plain gold stud earrings, nothing else"), E50 · V1 domed plain stud; V2 filigree disc with a beaded rim; V3 flower setting with a white stone; three different earrings across three views · fix owner: 05 shot (re-roll or a local stud fix, which 05 decides) · re-check: earrings in all three views, identity unchanged`
- `[S3] C1-V1.png · consistency · 1536×2730 vs 2752 for the others · fix owner: 05 · cosmetic`
- `[S3] P-34R-seedance-2.6s.png · E43 (watch) · panel looks self-lit against a flat grey wall · fix owner: 05 · watch in scenes only`
- `[S3 · proposed criterion for the user] cross-concept wardrobe (E16 distinctness) · Ruth's mustard cardigan vs K03's daughter's mustard sweater (manifest note 4) · fix owner: User/05`

## Missing or open refs the plan needs

1. **The husband's ¾-right view** (C2 view 3): there is no valid file.
2. **P-34L:** in the plan's Gate B table, but 05 dropped it ("no planned shot uses it"). I found no owner ruling. No current shot needs it; the owner should confirm the drop, or it is owed before any re-stage with the window frame-right.
3. **Ring proof** for both people: deferred to view 6 by the plan, but it is a hard requirement before any first frame (script: both wear wedding bands).
4. A **valid scale plate**: SCALE-SILL-v2 is rejected, and it is also H-B1's frame 1.

## Where I disagree with the builder's and Producer's notes (read after measuring)

- **REFS-STATUS:** "C2-V3 … PASS … ¾ R". Measured: he faces frame-left, so this file fails.
- **REFS-STATUS:** Ruth "gold studs only … PASS". Measured: three different studs, two of them ornate, one with a stone.
- **Manifest note 1:** the K11 mug is a "same-plane everyday object". Measured: the mug stands near the front of the deep ledge, not at the glass, so the mug ratio understates the panel.
- **ANGLE-TEST:** "small invented dots on the edge from ~3.2 s" and "before ~3.2 s … edge clean". Measured: the dots are already there in the 2.6 s still.
- **Manifest note 2:** "edge may read deeper than 5 mm". Measured: about 4.8 mm, which is fine.

Log line: `2026-11-29 · 07 · K11 Gate B · FAIL · S1 ×2 (SCALE-SILL-v2 scale E45; P-34R edge pinholes E51) · S2 ×2 (C2-V3 not ¾ right; C1-V2/V3 earrings) · ACCEPT: P-SCENE, C2-V2 · ACCEPT-WITH-NOTE: C1-V1, C2-V1`

---

## Re-check 2026-11-29

Scope: only the five replacement files, with the same criteria and method as above. I measured first and read `_SCALE-TEST/SCALE-TEST-2026-11-29.md` afterwards. Owner ruling noted: **P-34L stays dropped**, so it is no longer an open item.

### New concept verdict

**Gate B set: FAIL** (1 × S1, 1 × S2). The scale plate, the husband's ¾-right view and Ruth's ¾-right view now pass. The angle still keeps its edge pinholes, and Ruth's ¾-left stud is still not plain.

### Per file

| file | verdict | measured evidence |
|---|---|---|
| `SCALE-SILL-sd.png` (1530×2720) | **ACCEPT-WITH-NOTE** | **Mug anchor:** the panel's outer frame spans x ≈ 431–754 = **323 px** (2× gridded crop). The mug body spans x ≈ 486–662 = **176 px** wide and y ≈ 1845–2082 = **237 px** tall (3× gridded crop). Ratio on the image plane: **1.84×**. The mug still stands forward of the glass (base y ≈ 2082 vs glass line y ≈ 1890), so the like-for-like ratio is higher. The Producer's −10% depth allowance gives ≈ 2.02× (+9%), and even a 20% depth bias gives ≈ 2.2×: **inside 1.85 ±20%** either way. My numbers agree with the Producer's (325 px, 1.85×). **Glass-plane verticals at 6 in** (53.8 px/in): suction cup ≈ 15.4 in above the ledge (plan 14, inside +20%); panel bottom ≈ 3.3–5.7 in above it, depending on where the stool line is read (plan 4: not decisive). **Pane:** panel = 0.42 of a ≈768 px pane, against the plan's 0.25. If the panel is 6 in, the pane is ≈14 in wide. The window is drawn narrow, so this is the set's geometry, not the product's size (S3). **Cushion:** ≈623 px = 3.5 mugs ≈ 11 in, against the plan's ≈15 in (prop size, S3). **Everything else passes:** on-model (Cavalier rear-view outline, heart, white florals at the base, tail, four spiral corners, black frame); the chain runs in an inverted V from one suction cup to both top tabs; flat to the glass and facing the room; **no lettering**; cool grey before the sun, with no colour patch; the cushion is pale blue-grey, worn, with a flat dip, empty; one plain white mug with no text; no people; **no Christmas** inside or on the house opposite. No compositing halo at the panel or chain edges at 2× zoom. |
| `SCALE-SILL-sd.png` as **hook B frame 1** (H-B1) | **ACCEPT-WITH-NOTE** | The content matches the script: same window, sill and cushion, no people, cool grey before the sun, and the panel in frame with no name. The weak point is the dog read. The silhouette is ≈70 px wide at 1530w, so **≈49 px at 1080w**, and the whole panel is ≈228 px at 1080w. It reads as a dog's rear view with drooping ears (no pointed ears, so not a cat), but it is small for council fix 3. Gate C/D watch: the muted cold read must name a dog by 1 s (E27). The Producer's own test shows a Mini push-in **redraws the artwork** as the camera nears (E42), so H-B1 must stay near-still, or pass the product reference. |
| `P-34R-seedance-2.0s.png` (960²) | **REJECT** (S1) | **On-model:** outline, four spirals, chain through both top tabs to a clear suction cup, one flat rigid panel, black frame, no lettering (heart only), drooping ears, white florals and tail all present. The panel turns ≈30° (front 705 × 675 px against the real 6:5). Edge band ≈18 px, so t ≈ 18 / sin 30° ≈ 37 px at ≈135 px/in, i.e. ≈ **5–7 mm**: at the thick end of the real 5 mm, within measuring error, S3 watch. **The pinholes are still there**, fainter, at the same three places: ≈ (830, 227) faint, (836, 473) faint, **(835, 558) clear** (a dark 3 px pit, seen on a 4× nearest-neighbour crop without contrast boost). So the "before the pinholes appear" premise does not hold at 2.0 s either. |
| `C1-V2-studs.png` (1696×2528) | **REJECT** (S2) | Face, hair, bun, skin and cardigan match C1-V1, and she faces frame-left. **Stud:** now a flat disc with a **granulated, beaded surface** (crop at ≈ x 983–1103, y 923–1043). It is smaller than before, but still not the plan's "small plain gold stud", and it does not match V1's smooth dome. Note: the file is 1696×2528 (reframed from 1536×2752); no edit artifacts found. |
| `C1-V3-studs.png` (1684×2528) | **ACCEPT** | Faces frame-right; identity and wardrobe match V1. **Stud:** a smooth, polished plain gold ball, consistent with V1's dome. No edit artifacts on the skin, the tee or the cardigan at full resolution. Hands out of frame (ring at view 6). |
| `C2-V3b.png` (1696×2528) | **ACCEPT** | **Faces frame-right** (nose and eyes to the right, his left ear on the image left, turned ≈35–40°). Same identity as C2-V1/V2: receding short grey hair, trimmed grey moustache, clean chin, warm medium-brown skin, navy crew-neck over a light-blue collar, no glasses, about mid-60s. Hands out of frame (ring at view 6). |

### Defects (re-check)

- `[S1] P-34R-seedance-2.0s.png · E51 no spurious objects on the product / E44 build as shipped · edge pinholes at ≈ (835, 558) clear, (830, 227) and (836, 473) faint, on the 960² still · fix owner: 05 shot. Look for a clean frame earlier in the same orbit (it must still turn ≥ 20°), or another source for the angle view; 07 re-checks the edge on a 4× crop · re-check: edge dots, edge thickness, florals, silhouette, angle, no lettering`
- `[S2] C1-V2-studs.png · plan §2 C1 must-not-change ("small plain gold stud earrings"), E50 · granulated, beaded disc stud vs V1's smooth dome and V3-studs' plain ball · fix owner: 05 shot (stud edit only) · re-check: stud plain and matching V1/V3, identity unchanged`
- `[S3] SCALE-SILL-sd.png · set geometry · pane ≈14 in wide if the panel is 6 in (plan assumes 24 in); cushion ≈11 in (plan ≈15 in) · fix owner: 05 · note for the scene ledger, not product scale`
- `[S3 · Gate C watch] SCALE-SILL-sd.png as H-B1 · E27/E42 · silhouette ≈49 px at 1080w; push-in redraws the artwork (Producer test) · fix owner: 05 shot / Editor`

### Still open before any first frame

- Ring proof for both people at view 6 (no hands in any Gate B view).

Log line: `2026-11-29 · 07 · K11 Gate B re-check · FAIL · S1 ×1 (P-34R-2.0s edge pinholes E51) · S2 ×1 (C1-V2-studs stud not plain) · ACCEPT: C1-V3-studs, C2-V3b · ACCEPT-WITH-NOTE: SCALE-SILL-sd (mug 1.84× image plane, ≈2.0× depth-corrected; also as H-B1)`

---

## Re-check 2 (fix pass 2), 2026-11-29

Scope: `C1-V2b.png` (#10) and `P-34R.png` taken from `P-34R-orbit-grey.mp4` at 2.4 s (#9). Same criteria and method: full resolution, a 2× stud crop, a side-by-side of C1-V1 / V2b / V3-studs, a 1.5× edge crop of P-34R, a silhouette comparison against `P-FRONT-grey.png`; the orbit sampled with ffmpeg at 0.0 / 0.5 / 1.0 / 1.5 / 2.0 / 2.4 / 3.0 / 4.0 / 4.9 s.

| file | result | measured evidence |
|---|---|---|
| C1-V2b.png (1696×2528) | **ACCEPT-WITH-NOTE** | ¾ view facing frame-left. Same face as V1 and V3-studs, silver-streaked black hair pulled back into a low bun at the nape, mustard ribbed cardigan open over a plain white tee, no glasses, no bindi, reads early 60s ✓. **Stud:** a smooth, polished, plain gold dome, no beading or texture (crop centred x 1170, y 1044) ✓, consistent with V1's dome and V3-studs' ball. Note: it reads a little larger than V1's (≈37 px across at this framing; about 7–8 mm against V1's ≈5–6 mm). Hands are out of frame (ring at view 6). |
| P-34R.png (960², = orbit frame 2.4 s, mean diff 0.0) | **ACCEPT-WITH-NOTE** | **Edge clean:** at 1.5× crop of the right edge, a flat black edge band ≈18 px with no pits and no dots at the three old pinhole spots (≈ y 227, 473, 558) ✓ (closes the S1). Edge thickness ≈18 / sin 40° ≈ 28 px at ≈129 px/in ≈ **5.5 mm** (real 5 mm) ✓. Cavalier rear silhouette, drooping feathered ears, red heart, white florals, tail at the right, four spirals, jump rings into both top tabs, one flat rigid panel; **no lettering** ✓. The silhouette is the front artwork compressed by the turn, not redrawn. **Angle:** face width ≈565 px vs mean height ≈650 → aspect 0.87 against 1.2 → **yaw ≈40°** (plan ≈30°, owner ruling ≈25°): more turned than asked. Note: a suction cup with an empty boss sits above while the chain legs run out of frame (angle ref only). Orbit source only: edge-on at ≈4.0 s; never cut from the clip. |

### Defects (re-check 2)
- `[S3] P-34R.png · REFS-PLAN P-34R "≈30° turned right" · yaw ≈40° · 05 · acceptable as an angle reference; if a shot needs ≈30°, an earlier frame of the same orbit (2.0 s) carries less turn, but check its edge for pinholes first`
- `[S3] C1-V2b.png · C1 must-not-change "small plain gold stud" · plain dome ✓ but slightly larger than V1's · 05 · name "small" in every brief`

### Concept verdict after re-check 2
**K11 Gate B: PASS. 0 S1 · 0 S2.** P-34R closes the edge S1 and C1-V2b closes the stud S2. Lockable: C1-V1, C1-V2b, C1-V3-studs, C2-V1, C2-V2, C2-V3b, P-SCENE, P-FRONT-grey (source), P-34R, SCALE-SILL-sd (also as H-B1, with its Gate C watch). P-34L stays dropped by owner ruling. Still open before first frames, not Gate B: the ring proof for both people at view 6.
