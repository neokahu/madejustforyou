# MJ4U-003-K09 · Gate B · 07 QA (shot mode)

2026-11-29 · role 07, independent of the builder (05 / producer). Measured first at full resolution (PIL crops and pixel scans); `GATE-B-MANIFEST.md` producer notes read only afterwards.

**Judged against:** `K09/refs/REFS-PLAN.md` (§1, §2, §6 checklist), `K09/script.md` (cast table, pronoun pass), `CRITERIA.md` E39–E55, `BRIEF.md` owner rulings 2026-11-29 (black frame, name-free scene ref, Mini orbit angle views).
**Media:** `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/refs/` (candidates only; `_rejected/` not reviewed). Real design: `designs/K09.png` (Boxer "Duke", 2048², frame ratio 1.19 : 1).

## Verdict

**Gate B set for K09: FAIL (2 × S1, 1 × S2).** People (9 views) and P-SCENE pass; SCALE-window is the wrong size (≈ 8.0 in vs 6 in) and P-34L shows hardware the product does not have. The plan's SCALE-hands plate is missing.

## Per-file table

| file | verdict | measured evidence |
|---|---|---|
| GR-1.png (1856×2304) | **ACCEPT** | Front head-and-shoulders. East Asian man, reads ≈ 72–78 (deep forehead and neck lines, age spots). White hair, short, swept to one side, not cropped. Clean-shaven, no glasses. Rust-brown V-neck knit vest over light-blue chambray shirt, collar out. Hands out of frame: no ring, watch or bracelet visible (rings and cuffs can only be verified at GR-6). |
| GR-2.png (1856×2304) | **ACCEPT** | ¾ turn to his right (nose tip near the left cheek line, ≈ 40–45°). Same face (mole pattern on left cheek, ear shape, hairline), same vest and shirt, same age. No jewellery or glasses visible. |
| GR-3.png (1840×2304) | **ACCEPT-WITH-NOTE** | Same man, wardrobe identical. Head turn is weak: nose tip ≈ 18 % of face width off centre (≈ 15–20°) and the eyes carry the rest; a ¾ right should be ≈ 35–45°. Identity is still clearly the same, so usable as a third view; a stronger ¾ right would help S1A/S6. Producer note 3 says the same (read after measuring). |
| LI-1.png (1856×2304) | **ACCEPT-WITH-NOTE** | East Asian girl, shoulder-length straight black hair, blunt fringe, worn loose. Coral-pink pullover hoodie, no print/logo/text. Small gold studs both ears (allowed). No rings/bracelets visible (hands out of frame). **Age reads ≈ 13–15**, the low edge of the 14–16 band: keep "teen, a head taller than Max" explicit in views 4–8. No artefacts (neck crop 700–1200 × 900–1250 clean). |
| LI-2.png (1840×2304) | **ACCEPT** | ¾ turn, same face, fringe, length, hoodie, studs. |
| LI-3.png (1856×2304) | **ACCEPT** | ¾ turn other side (≈ 30°), same identity and wardrobe, stud visible. Shoulder crop (200–700 × 1300–1700) checked: seam only, no artefact. |
| MX-1.png (1856×2304) | **ACCEPT** | East Asian boy, reads ≈ 8–10 (not a toddler, not a teen). Short black hair, soft fringe. Teal crewneck sweatshirt, no print/logo. No watch or jewellery. Small mole right of mouth (consistent across MX views). |
| MX-2.png (1856×2304) | **ACCEPT** | ¾ turn (≈ 35°), same face, hair, sweatshirt. |
| MX-3.png (1840×2304) | **ACCEPT** | ¾ turn other side (≈ 25°), same identity and wardrobe. |
| P-SCENE.png (2048²) | **ACCEPT-WITH-NOTE** | Pixel diff vs `designs/K09.png`: the only changed region is x 1014–1174, y 1147–1215 (the "Duke" letters); that box now reads luminance 0–6 (solid black, no ghost letters; `P-SCENE-check.png` agrees). Frame, spirals, tabs, chain, silhouette, heart, florals untouched. Note: the plan's P-iso called for a plain light-grey background; P-SCENE keeps the export's window/sill background, which may leak into scenes. Owner ruling 3 (2026-11-29) only asks for the name fill, so not a defect; adapters should say "ignore background". |
| P-SCENE-check.png (596×414) | n/a (check crop) | Zoom of the filled name area; confirms no residual lettering. |
| P-34L.png (960²) | **REJECT** | Front artwork on-model: 4 spiral corners, double inner border, Boxer silhouette with folded ears, square muzzle, deep chest, heart, florals; no lettering; chain at both top tabs; turn ≈ 25–30° (W/H 1.03 vs 1.19 flat). **But the left edge reads as a silver-grey metal rim with two raised screw heads** (≈ x 122, y 210 and y 745) and a third smaller dot. The product is a black-painted 3 mm ply frame over acrylic (F2, owner ruling 2): no screws, no metal rim. A generator fed this ref will copy the hardware into S4. |
| P-34R.png (960²) | **ACCEPT-WITH-NOTE** | Front on-model (same checks as above; ears and muzzle crop 380–640 × 300–560 match the export). Turn ≈ 23° (W/H 1.09). No lettering. Chain at both top tabs. Edge thickness ≈ 17 px on a ≈ 700 px panel ≈ 3.7 mm (plausible for 5 mm build). **Edge colour is bronze-brown with a metallic sheen and two tiny pin dots**, not black. Not a spurious object at playback size, but adapters must state "black edge" so the bronze is not copied. Heart reads silver here vs see-through in the export (minor). |
| P-34L-orbit.mp4, P-34R-orbit.mp4 | n/a (source) | Mini orbit sources for the stills (owner ruling 5). Not used as references themselves; not graded. |
| SCALE-window.png (1856×2304) | **REJECT** | Physical set-up good: clear suction cup on the glass, hook, chain in a V to the two top tabs, panel flat to the glass, front to room, white mug on the sill, no Christmas items. **Scale fails.** Pixel scan: panel width 588→1286 = **698 px**; mug height (rim 1743 → base 2068) = **325 px** → 698 / 325 × 9.5 cm = **20.4 cm ≈ 8.0 in** (target 6 in; ±15 % plan band 5.1–6.9 in, ±20 % band 4.8–7.2 in: outside both, +34 %). The mug stands on the sill nearer the camera than the glass, so this under-states the panel; true size is ≥ 8 in. Panel height ≈ 1.81 mugs (plan 1.35). Panel ≈ 0.67 of the pane's glass width (1043 px; plan ≈ 0.25), which would imply a far larger panel. Reads as the 8 in product, not the 6 in this ad locked. |
| GATE-B-sheet.jpg | n/a | Overview only; all calls made on the full-res files above. |

## Cross-checks

- **Identity across views 1–3:** holds for all three people (face, hair, wardrobe). Only GR-3's turn is weak.
- **Ages:** Grandpa ≈ 72–78 ✓ · Lily ≈ 13–15 (edge of 14–16) · Max ≈ 8–10 (edge of 7–9). The gap still reads as teen sister + young brother, two generations below Grandpa.
- **Family read:** same skin family and similar eye shape across the three; Lily and Max read as siblings; Grandpa clearly the grandfather. ✓
- **Must-not-change:** no glasses, no beard on Grandpa; Lily studs only; Max no jewellery. **Rings, watches, cuffs, trousers, slippers, jeans, sneakers are not in frame in any of the 9 views**: they are unverified, not passed. They must be checked at GR-4/5/6, LI-4/5/6, MX-4/5/6 (hands views) before any scene.
- **Casting vs every caption pronoun:** "Grandpa / he / his / him" = old man (GR) ✓ · "They" (hook B) and "his grandkids" and "both kids" = LI + MX ✓ · "His granddaughter" = teenage girl (LI) ✓. No caption names Lily or Max.
- **Product vs export (E39, E42, E44):** P-SCENE exact; P-34R on-model with an edge-colour note; P-34L off-model on build (screws, metal rim). No lettering in any product ref ✓ (E41).
- **E54 Christmas:** none in any file. SCALE-window's blurred exterior is pale/whitish and could read as snow; not a Christmas item, noted only.

## Defects

- `[S1] SCALE-window.png · E45 scale anchored (6 in ±15 %) · panel 698 px vs mug 325 px (9.5 cm) = 20.4 cm ≈ 8.0 in (+34 %); 1.81 mugs tall (plan 1.35); 0.67 of pane width (plan 0.25); mug sits nearer camera, so the panel is ≥ 8 in · fix owner: 05 shot (retake; the panel must be ≈ 0.74 × the current width relative to the mug, ≈ 1.35 mugs tall) · re-check: re-measure against the mug and the pane`
- `[S1] P-34L.png · E44 shape/build as shipped, E51 spurious objects on the product · two raised screw heads on the left edge (≈ x 122, y 210 and y 745) and a silver-grey metal rim; the product is a black-painted ply frame with no hardware · fix owner: 05 shot (new still from the orbit at a frame without the edge hardware, or a new orbit) · re-check: edge crop at full res, front on-model vs export, no lettering`
- `[S2] (missing) SCALE-hands · REFS-PLAN §6 item 4 and E45 (scale anchored in every product shot; S3, S4, S6 hold the panel in hands) · no in-hand plate in the candidate set; both takes are in _rejected/ for size; producer note 1 confirms the gap · fix owner: 05 shot (or User ruling that the window plate alone anchors hand shots) · re-check: ≈ 1.8 palm widths wide vs Grandpa's hand from GR views, chambray cuffs, no ring`
- `[S3] GR-3.png · REFS-PLAN views (¾ right) · head turn ≈ 15–20°, not ¾ · fix owner: 05 shot (optional retake) · re-check: identity vs GR-1/GR-2`
- `[S3] LI-1/2/3.png · REFS-PLAN C2 age 14–16 · reads ≈ 13–15 · fix owner: 05 (keep age and "a head taller than Max" explicit in views 4–8) · re-check: LI-4 full body next to MX-4`
- `[S3] P-34R.png · owner ruling 2 (black frame) · edge bronze-brown with metallic sheen, two pin dots · fix owner: 05 (adapter text "black edge, no metal") · re-check: first scene shot using it`
- `[S3] P-SCENE.png · REFS-PLAN P-iso (grey background) · export window/sill background kept · fix owner: 05 (adapter text, or a local grey-background copy) · re-check: none`
- `[S3] all people refs · must-not-change (rings, watches, cuffs, lower-body wardrobe) · not in frame, unverified · fix owner: 05 · re-check: views 4–8`

## Disagreement with the producer notes (read after measuring)

The manifest says the K09 mug plate sizes the panel correctly. **07 disagrees:** measured against the mug it is ≈ 8.0 in, outside the band, and the mug is not on the panel's plane (it sits on the sill, nearer the camera), so the error is larger, not smaller.

## What the plan still needs before Gate B can pass

1. A new **SCALE-window** at 6 in (≈ 1.35 mugs tall; ideally a same-plane anchor, since the mug is nearer the camera).
2. An **in-hand scale plate (SCALE-hands)**, or an explicit owner ruling that the window plate anchors the hand shots.
3. A clean **P-34L** (no screws, no metal rim).
Then 07 re-checks those three files plus all T-equivalent items for the set (identity across views unchanged).

## Re-check 2026-11-29

Re-judged only the three replaced files, using the same criteria and method: full-res pixel scans and crops first, then the producer's numbers. `_build/` was used only to find the red placement boxes. The earlier per-file results for the 9 people views, P-SCENE and P-34R stand.

| file | verdict | measured evidence |
|---|---|---|
| SCALE-window-sd.png (1728×2304) | **ACCEPT-WITH-NOTE** | Panel width 628→1153 = **525 px**; frame height 1163→1592 = 429 px (W/H 1.22 vs 1.19 export ✓). Mug rim 1718 → base ≈ 2068 = **≈ 350 px** (producer: 354). 525 / 350 × 9.5 cm = **14.3 cm ≈ 5.6 in (−7 %)**, inside ±15 %. The mug is nearer the camera, so the true size is slightly larger, nearer 6 in. Panel 1.23 mugs tall (plan 1.35). It matches the red box (`_build/K09-window-marked.png`, 510 × 430 px) within ≈ 3 %. On-model at full res: 4 spirals, double border, chain V to both top tabs, clear suction cup on glass, folded-ear Boxer, heart, florals, **no lettering**. No Christmas items. **Note (S3):** panel = 0.54 of the pane's glass width (525 / 968 px; plan ≈ 0.25). By the mug scale the pane is only ≈ 26 cm wide, so the window is undersized; the mug is the valid anchor here. LOC-living and the window shots must use a full-size sash, not this one. The pale exterior could still read as wintry (noted only). |
| SCALE-hands-sd.png (1728×2304) | **REJECT** | Hands: chambray cuffs ✓, no ring, watch or bracelet ✓, thumbs on the front and fingers behind (physical) ✓. Front on-model, no lettering. **Size fails.** Panel spans x 282–1434 and y 637→1668: **≈ 1137 × 1031 px**. The red box was **864 × 724 px** (`_build/K09-hands-marked.png`, x 510–1374, y 856–1580; same 2304 height), so Seedream drew the panel ≈ 32 % wider and ≈ 42 % taller than the box. Against the producer's own anchor (hand 1077 px = 19 cm, 56.7 px/cm): 1137 px = **20.1 cm ≈ 7.9 in (+32 %)**, outside ±15 % and ±20 %. Cross-checks agree it is oversized: thumbnail 85 px wide (≈ 1.6–1.8 cm) gives ≈ 8–9 in; thumb tip to wrist crease ≈ 700 px (≈ 11.5 cm) gives ≈ 7.3 in; panel ≈ 2.8 visible hand widths (plan 1.8 palms). Aspect 1.10 vs 1.19: the panel is squarer than the product. |
| P-34L.png (960², 2.1 s still) | **REJECT** | Front on-model (spirals, border, folded ears, heart, florals, no lettering, chain at both tabs, turn ≈ 25°). **The edge still shows the hardware.** Edge crop x 90–250 × 100–860 (2× zoom): two raised screw heads near the top-left (≈ y 215 and 245) and one at the bottom-left (≈ y 755), on a grey metallic rim. Same defect as the 2.4 s frame. |

### Defects (re-check)

- `[S1] SCALE-hands-sd.png · E45 scale anchored (6 in ±15 %), E44 shape (aspect) · panel ≈ 1137 × 1031 px vs placement box 864 × 724; 1137 px at 56.7 px/cm (hand 1077 px = 19 cm) = 20.1 cm ≈ 7.9 in (+32 %); W/H 1.10 vs 1.19 · fix owner: 05 shot (re-place and verify against the box before export, or composite-check the panel bbox after generation) · re-check: bbox vs box, thumbnail and hand-length cross-check, aspect`
- `[S1] P-34L.png · E44 build as shipped, E51 spurious objects on the product · screw heads still on the left edge (≈ y 215, 245, 755) with a grey metal rim; the 2.1 s frame carries the same defect as 2.4 s · fix owner: 05 shot (the orbit itself carries the hardware: new orbit with "black painted edge, no screws, no metal", or derive the left ¾ from another method) · re-check: edge crop at full res`
- `[S3] SCALE-window-sd.png · REFS-PLAN pane relation (≈ 0.25 of pane) · 0.54 of pane; the window is undersized (≈ 26 cm pane by the mug scale) · fix owner: 05 (do not reuse this window as LOC-living; use the mug relation only) · re-check: first window scene`

### New concept verdict

**K09 Gate B: FAIL (2 × S1: SCALE-hands-sd size, P-34L edge hardware).** SCALE-window-sd now passes, which closes the first S1. The missing-plate S2 is closed by a candidate, but that candidate fails on size, so it becomes an S1. Still needed: an in-hand plate at 6 in (≈ 864 px wide on a 1077 px hand, or an owner ruling that the window plate anchors the hand shots) and a P-34L with no screws or metal rim. P-34R can serve the ¾ angle in the meantime only if the owner agrees.
