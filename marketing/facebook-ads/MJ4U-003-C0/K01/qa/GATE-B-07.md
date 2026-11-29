# MJ4U-003-K01 · Gate B · 07 QA (shot mode)

2026-11-29 · role 07, independent of the builder. Judged only against the locked sheets: `K01/refs/REFS-PLAN.md` (§1 scale, §2 cast must-not-change, §5 checklist), `K01/script.md` (caption pronouns), `CRITERIA.md` E39–E55, `BRIEF.md` owner rulings 2026-11-29 (black frame, name-free scene reference, casting, orbit angle views).
Method: every candidate read at full resolution, with crops via PIL for heads, ears, earrings, the silhouette, chain tabs and the floor. Measurements were taken before reading `GATE-B-MANIFEST.md`. Files in `refs/_rejected/` were not judged.

**Verdict: FAIL. 0 S1 · 3 S2 · 6 S3.** The Gate B set is incomplete (SP1 door and SP2 hands are missing) and two candidates fail plan items.

## Per-file results

| file | result | measured evidence |
|---|---|---|
| C1-V1.png (Mom front, 1856×2304) | **REJECT** | Face, age (fine eye lines, reads 42–48), rust ribbed crewneck, small gold ball studs, no glasses: all match the label. **Hair: her RIGHT ear is tucked, her LEFT ear is covered by hair** (the stud only peeks out under the hair, crop x 350–1600, y 200–1150). Must-not-change says "tucked behind the left ear". V2 shows the left ear tucked, so the front view contradicts the set. Side part is on her right ✓. Hands not in frame: rings/watch unverifiable here |
| C1-V2.png (Mom ¾, 1696×2528) | ACCEPT | Same face, hairline, wave pattern and studs as V1. Left ear tucked ✓ (crop x 450–1450, y 180–1050). Sweater the same ✓. Hands are cut off at the bottom edge: bare fingers unverifiable |
| C1-V3.png (Mom ¾ other side, 1696×2528) | ACCEPT-WITH-NOTE | Same face and studs. Right ear tucked (it agrees with V1, and it does not contradict the "left ear tucked" rule, since the left ear is not visible). Hands are out of frame |
| C2-V1.png (Sam front) | ACCEPT-WITH-NOTE | Reads as a teen boy of about 14–16, no facial hair, no jewellery or glasses, plain heather-grey crewneck with no logo or text ✓. Note: the hair reads **near-black**, not dark brown, and the fringe falls to the brows, not mid-forehead (S3) |
| C2-V2.png (Sam ¾) | ACCEPT | Same face, fringe, ear shape and cheek mole as V1. Sweatshirt identical |
| C2-V3.png (Sam ¾ other side) | ACCEPT | Same identity. Hands are at the frame edge with no jewellery |
| D1.png (Maple breed sheet) | ACCEPT | Three seated views of one Golden. Coat mean colour per view: rear (185,135,95), ¾ (180,136,97), side (181,137,98), hue 27–28°, so one dog and medium gold, not red or cream ✓. Rear view vs the printed silhouette (side by side): seated from behind, head turned to its right, drop ears, broad head, tail curled to the right on the ground ✓ (E48) |
| LOC-K.png (kitchen) | ACCEPT-WITH-NOTE | Oak floor, cream cabinets, oak back door with one tall pane, lever handle, kettle at left, interior doorway at right, steel bowl at the door, sun patch inside the door. Plausible light: the patch is a parallelogram running inward-left from the door base, consistent with sun through the pane (E43). No text, no holiday decor (E54) ✓. Measured: pane ≈383 px, lever ≈103 px → 3.7 : 1 (plan 22 in / 5 in = 4.4 : 1, −16%, inside the band). Note: the bowl sits at the far (door-side) edge of the patch, while the plan says the near-left edge (S3) |
| P-SCENE.png (name-free export) | ACCEPT | Pixel diff vs `designs/K01.png` is confined to the box (996,1147)–(1184,1232), the name only. Letter pixels: the export has 3,495 bright px in the name box, P-SCENE has 682, and all 682 are the leaf and butterfly cut-outs (checked by crop). No letter residue. Black frame, 4 spiral corners, chain from the two top tabs ✓ (BRIEF ruling 3) |
| P-SCENE-crop.png | ACCEPT | Exactly P-SCENE x150–1900, y0–1790 (difference max 0) |
| P-SCENE-check.png | N/A | A QA strip, not a reference |
| P-34L.png (orbit still, 960²) | ACCEPT-WITH-NOTE | No lettering ✓. Artwork layout matches the export (two flat-canopy trees left, one right, sun behind the head, heart, three plants, two butterflies, tail right) ✓. Spiral corners ×4, top tabs, chain to both top corners ✓. The silhouette shows a thin raised edge (≈3–5 px at ≈95 px/in, so ≈1 mm or less), consistent with the 3 mm plywood layer that joins the bottom bar; no invented bevel. Notes: the frame reads dark gunmetal with a slight metallic sheen rather than flat painted black; the head is rounder and the muzzle less defined than the export; the background is a blurred window, not the plan's plain grey (method changed by owner ruling 5) |
| P-34R.png (orbit still, 960²) | ACCEPT | Silhouette head, ear and muzzle closest to the export; artwork and corners ✓; the tan plywood edge shows on the right side, as in the export; no lettering ✓ |
| P-34L-orbit.mp4 / P-34R-orbit.mp4 | N/A (source) | 960×960, 24 fps, 5.04 s. Source clips for the stills, not Gate B refs. Only the stills are locked |
| SP3.png (bowl scale plate) | **REJECT** | Plan: panel standing on its bottom edge, **facing camera**, beside the bowl at the same depth, width = bowl rim. Measured: the panel **leans against the wall, yawed** (left edge 990 px tall vs right edge 880 px, 1.125 : 1). Panel width 905 px vs bowl top rim 755 px = **1.20×** (at the band limit before yaw correction; yaw shrinks the apparent width, so the true ratio is higher) and 1.01× the rubber base flange. The apparent panel aspect is **0.97 : 1 vs the export's 1.19 : 1** (−18%); the panel reads nearly square. Chain lies loose on the floor, not attached to the top tabs (split rings only). Floor is clean at full res; no text; no Christmas |
| GATE-B-sheet.jpg | N/A | Overview only. SP1 and SP2 do not appear on it |

## Defects

- `[S2] C1-V1.png · REFS-PLAN §2 must-not-change ("tucked behind the left ear") + §5.1 (three views agree on hair), feeds E50 · left ear covered by hair, right ear tucked; V2 shows the left ear tucked (crop x350–1600 y200–1150) · fix owner 05 shot (re-edit V1 with the left ear tucked), or the User amends the rule and 05 makes all three views agree · re-check all three C1 views together`
- `[S2] SP3.png · REFS-PLAN §1 SP3 relation + §5.4 (panel faces camera flat; px ratio shown) · E45 · yaw 1.125 : 1 edge heights; width/rim 1.20× uncorrected; aspect 0.97 vs 1.19 · fix owner 05 shot (panel square to camera, standing on its edge, same depth as the bowl, with a measurable rim) · re-measure width/rim and aspect`
- `[S2] (missing) SP1 door and SP2 hands · REFS-PLAN §4 Gate B set (3 scale plates) · only SP3 is a candidate; SP1 and SP2 sit in _rejected/ (the producer notes rejected them for size) · fix owner 05 shot, or the User rules that one bowl plate anchors every K01 shot (the hook and 2a are in-hand; 3, 5a and 5b are in the door glass, at a different depth and plane from the bowl, so 07 cannot measure those shots against SP3 alone) · re-check the new plates`
- `[S3] C2-V1/V2/V3 · hair near-black, not dark brown; fringe at the brows, not mid-forehead · opinion/polish; amend the label to match, or keep the label as written · 05`
- `[S3] C1-V1…V3 · hands out of frame: "every finger bare: no rings, no watch" cannot be verified at Gate B · 07 checks it on V4 and V6 (hands close-up) before any hook shot · 05`
- `[S3] LOC-K.png · bowl at the far edge of the sun patch (plan: near-left edge); bowl in LOC-K has no black base ring, while SP3's bowl does (continuity) · 05`
- `[S3] P-34L.png · frame reads gunmetal with a metallic sheen; head rounder than the export · watch generated shots for a metal-looking frame (E44) · 05`
- `[S3] P-34L/P-34R · 960² from 720p video, so low resolution as a product ref; window background may leak into scenes · 05`
- `[S3] SP3.png · chain lying loose on the floor, detached from the tabs; do not let it teach the generator a floor chain · 05`

## Where I disagree with the producer notes (read after measuring)
- The manifest says the K01 bowl plate "sizes correctly". I measured 1.20× the top rim before yaw correction, with an 18% aspect error and the panel not facing camera. It is not a clean anchor.
- The manifest lists only "SP3 bowl" for K01 and flags the missing door and hand plates as gaps. I agree they are gaps, and I grade them S2 against the locked plan, not as notes.

## Missing refs the plan needs before Gate B can pass
1. **SP1 door**: the panel in LOC-K's door glass (anchors: pane width ≈0.36×, lever ≈1.6×).
2. **SP2 hands**: Mom holding the panel (anchors: ≈2.4 palm widths, ≈1.4 face widths).
3. A retaken **SP3**, square to camera.
4. **C1-V1**, corrected so the left ear is tucked.

**Gate B verdict for K01: FAIL (0 S1, 3 S2).** Accepted and lockable now: C1-V2, C1-V3 (with note), C2-V1…V3, D1, LOC-K, P-SCENE, P-SCENE-crop, P-34L (with note), P-34R. Only the user can waive an S2.

---

## Re-check 2026-11-29

Scope: the four replacement files only (`C1-V1-ear.png`, `SP1-door.png`, `SP2-hands.png`, `SP3-bowl.png`). Same criteria and method: full resolution, PIL crops and grids, every anchor measured by 07 before using the producer's box sizes. Old takes in `refs/_rejected/` were used only to diff the V1 edit.

| file | result | measured evidence |
|---|---|---|
| C1-V1-ear.png | **REJECT** | Same face, studs and sweater as V2/V3. But the edit went to the **wrong side**. A pixel diff vs `_rejected/C1-V1-ear-covered.png` (threshold 30), by 232-px column band: 0–232: 7.4k · 232–464: 56.8k · 464–696: 180.1k · 696–928: 64.3k · 928–1160: 40.4k · 1160–1392: 18.9k · 1392–1624: 2.1k changed px. The change sits on the viewer's left, which is **her right** side (already tucked). **Her left ear (x 1100–1600, y 600–1200) is still covered by hair; only the lobe and stud show.** The must-not-change rule "tucked behind the left ear" still fails, and V1 still contradicts V2 |
| SP1-door.png | **ACCEPT** | Pane inner width 396–400 px (rows y 800 and y 1500: x 583/587 → 985/983). Panel frame 142 px wide (3× crop, x 721–863) → **0.359 × pane vs 0.364 planned (−1%)**. Lever ≈103 px → panel 1.38 × lever vs 1.6 planned (−14%, inside the band; the lever's 5 in is an estimate, the pane is the primary anchor). Door 1445 px ≈ 80 in → 18 px/in at the door plane; panel 142/8 = 17.8 px/in ✓. Panel top 1106 px above the threshold ≈ **61 in** (plan ≈60) ✓. Suction cup 82 px ≈ 4.5 in above the top edge ✓. Panel aspect 142 × 124 = 1.15 (export 1.19) ✓. One cup, chain in one inverted V to both top tabs ✓; black frame, 4 spirals, no lettering ✓. **No seam** at 3× zoom: the blurred garden is continuous through the feathered edge. No text and no Christmas |
| SP2-hands.png | **REJECT** | **Scale passes:** panel ≈628 px vs face width ≈430 px (cheekbone to cheekbone) = **1.46× (plan 1.4, +4%)**; palm ≈230 px → 2.7× (plan 2.4, +13%); panel ≈0.45 × shoulder span ✓. Hands on both side edges, rust cuffs, **bare fingers: no rings, no watch, five digits per hand** ✓; no lettering ✓. **Fails:** (1) **wardrobe:** the sweater is a **ribbed mock-neck/turtleneck**, not the locked crewneck (crop x 450–1250, y 750–1300); (2) **hair:** again her left ear is covered and only the stud shows, so the same must-not-change fails; (3) **hanger physics:** both chain strands run taut **up behind her hair and round her neck**, so she reads as wearing the panel as a necklace (a misread of the product, E44/E45); (4) the kitchen has dark-wood cabinets, not LOC-K's cream (S3) |
| SP3-bowl.png | **REJECT** | **Scale passes:** panel 630 px wide (grid, x 145–775) vs bowl top rim ≈605 px (x ≈945–1550) = **1.04×** (plan 1.00; the producer's 693 px box gives 0.91×; inside the band either way). It now faces camera: left/right edge heights 550/530 = 1.04. Panel base at the bowl's depth ✓; floor clean at full res; the panel's reflection in the bowl is plausible. **Fails:** the **chain is fixed to the two bottom spiral corners**, not the top tabs (crop x 100–900, y 1080–1900); the top tabs carry only a ring at top-left. That is not the shipped hanger (E45, §5.4). Note (S3): the panel reads ≈1.0 : 1 (630 × ≈625), not the export's 1.19 : 1 (−15%) |

### Defects (re-check)
- `[S2] C1-V1-ear.png · REFS-PLAN §2 must-not-change "tucked behind the left ear" + §5.1 (views agree), feeds E50 · the edit changed her right side (87% of the changed pixels are in x 232–1160); her left ear is still covered · fix owner 05 shot (edit the viewer-RIGHT side of the frame) · re-check C1-V1 with V2 and V3`
- `[S2] SP2-hands.png · E50 / §2 must-not-change (crewneck; left ear tucked) + E45 hanger · mock-neck sweater; left ear covered; chain loops round her neck · fix owner 05 shot (Mom from C1 views in the crewneck; the chain hangs loose below or behind the panel, or is gathered in a hand; never round the neck) · re-measure face/palm ratios`
- `[S2] SP3-bowl.png · E45 (real hanger) + §5.4 · chain attached at the bottom spiral corners · fix owner 05 shot (chain from the top tabs, or no chain) · re-measure width/rim`
- `[S3] SP2-hands.png · dark-wood kitchen, not LOC-K · 05`
- `[S3] SP3-bowl.png · panel aspect ≈1.0 vs 1.19; generators must take shape from P-SCENE, not SP3 · 05`

### Re-check verdict
**Concept K01 Gate B: FAIL. 0 S1 · 3 S2** (C1-V1-ear, SP2-hands, SP3-bowl). Newly accepted: **SP1-door** (−1% vs the pane, no seam). Both re-shot plates now pass on scale; each fails on identity or hanger build. Still lockable from the first pass: C1-V2, C1-V3, C2-V1…V3, D1, LOC-K, P-SCENE, P-SCENE-crop, P-34L, P-34R. Only the user can waive an S2.
