# MJ4U-ROSE-K21 · Gate B · 07 QA, SHOT mode

> 2026-12-18 · independent check (07 did not build these). Judged only against the locked criteria: `K21/refs/REFS-PLAN.md` §5, `K21/briefs/REF-*.md` acceptance lines, `../PRODUCT-LOCK.md` §1-§3 and §6, `BRIEF.md` rulings, project CLAUDE.md (product lock, casting vs printed couple, no generated text).
> Set checked: `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/refs/` (12 assets + sheet). Truth: `designs/K21-william-sophia-sample-photo.png` (714 x 784), `product.json` F1-F12.
> Method: every still at full resolution; product at a 2x crop beside the real photo; text areas brightened 6x and contrast-stretched; all scale numbers measured in px (grids saved in the QA scratchpad), not by eye. The builder's caveats were read only after measuring.

## Verdict: FAIL. Gate B does not pass (0 S1, 4 S2 (one of them carried into SC-STAND), several S3)

| Asset | Verdict | Reason (short) |
|---|---|---|
| C1-William-V1 | **REJECT** | S2: hair is far darker than the printed man's (measured); the brief's acceptance line fails. Needs a user ruling first (the plan contradicts itself) |
| C1-William-V2 | **REJECT (blocked)** | passes its own checks; made from V1, so it is remade if V1 is remade |
| C1-William-V3 | **REJECT (blocked)** | as V2; plus S3 window strip |
| C2-Sophia-V1 | ACCEPT | |
| C2-Sophia-V2 | ACCEPT | |
| C2-Sophia-V3 | ACCEPT | |
| product/P-HERO | ACCEPT | real photo, arrow out; S3 low resolution (Q-P3, owner) |
| product/P-NF | ACCEPT | no readable letter at 6x; couple and hearts intact |
| product/P-UNLIT | **REJECT** | S2: the printed red heart flecks are gone (the prompt asked to keep them) |
| SC-STAND-K21 | **REJECT** | scale **passes**; product look inherits P-UNLIT's missing hearts (S2); S3 paste seam |
| PLATE-nightstand-empty | ACCEPT | |
| PROP-vase | ACCEPT | card blank; S3 mug is a different model |
| LOC-BED-day | **REJECT** | S2: nightstands measure 68-74 cm, not 48 cm, against the bed |
| LOC-KIT | ACCEPT | |
| K21-GATE-B-sheet | n/a (sheet) | its label "dome/mug 2.12" is the raw silhouette ratio; the depth-corrected value is 2.21 (both in band) |

## Measurements

### SC-STAND-K21 (1536 x 2752): scale passes
| Item | px | Note |
|---|---|---|
| Dome top to base bottom | y 1350 → 1948 = **598** | |
| Mug: back rim / rim centre / bottom | y 1615 / ≈1635 / 1897 → silhouette 282, rim-centre height **262** | |
| Nightstand top width: back edge (y≈1745) / front edge (y≈2000) | 1235 / 1425 | perspective 1.154 over 255 px of depth |
| Width at the mug's depth / the dome's depth | 1348 / 1386 | interpolated |
| Base width / dome body width | x 817-1110 = 293 / x 843-1085 = 242 | |

- dome ÷ mug: 2.12 raw silhouette, 2.28 by rim centre, **2.21 depth-corrected** (dome base 51 px nearer, factor 1.03). Band 1.9-2.5 → **PASS**.
- dome ÷ nightstand width at its depth: 598 / 1386 = **0.43**. Band 0.38-0.50 → **PASS**.
- Cross-check in cm (48 cm ruler): mug 9.3 cm (true 9.5), dome **20.7 cm** (true 21), base **10.1 cm** (true 11, -8 %), dome body 8.4 cm (≈9). Consistent.
- Printed front faces camera; base round and black; the couple pose (man carrying woman, kissing) holds at 2x.

### Product look vs the real photo (2x crops side by side)
| Check | Real / P-NF | P-UNLIT | SC-STAND |
|---|---|---|---|
| Red heart flecks | ≥ 7 in the couple-and-leaves region of P-NF (≈9 on the real dome) | **0** | **0** |
| Rose colour (median HSV of red pixels) | real H 17°, S 0.77, V 0.50 (under warm LED) · P-NF H 12°, V 0.57 | H 350°, S 0.62, V 0.33 | H 347°, S 0.63, V 0.31 |
| Right-hand leaf | dark, almost black, gold edge | pale gold | pale gold |
| Other leaves | gold | khaki-gold | khaki-gold |
| Printed couple | man carrying woman, kissing, beard, red top, denim | matches at 2x | matches; the kiss reads a little softer (nose-to-cheek) |
| LED strand | visible | faint wire | not visible |
| Lettering | real text | soft white blur, nothing readable at 6x or contrast-stretched | soft blur; nothing readable |
| Blur shape | | hard-edged frosted rectangles (from P-NF's box blur) | same |

### LOC-BED-day (1536 x 2752): nightstand oversize
| Item | px (full-res) |
|---|---|
| Headboard | x 473-1075 = 602 |
| Mattress top at the pillows (152 cm queen) | x 505-1030 = 525 |
| Right nightstand top / left nightstand top | x 1087-1342 = **255** / x 200-452 = 252 |

Nightstand = 255/525 × 152 = **73.8 cm** (mattress ruler) or 255/602 × ≈160 = **67.8 cm** (headboard ruler). Locked size: 48 cm (nightstand ÷ bed should be 0.32; measured 0.49). Oversize **+41 % to +54 %**. The builder's "~65 cm" understates it.

### People
- William hair, median of hair pixels: V1 RGB (47,39,32), V 0.19; V3 (41,32,25), V 0.16. Printed man, daylight (P-UNLIT print): RGB (136,93,69), V 0.53; lit photo crop: (151,90,48), V 0.59. Same hue family (21-27°), but William's hair is about **3x darker**.
- William V1 → V2 → V3: same beard line, hairline, ears and tee. Eye colour shifts from grey-blue (V1) to green-hazel (V2). The beard reads a little lighter in V3.
- Sophia V1 → V3: same freckle pattern, hairline, golden blonde, mid-back length and red knit top. No jewellery or earrings. Reads about 33.
- Ring fingers: no hands visible in any view (V1 is cut above the wrists). Nothing to check yet; the hands view V6 comes after Gate B.

### Text and lettering
- PROP-vase card: blank at contrast stretch 60-100 % ✓. LOC-KIT: kettle, hob, sockets and bin have no lettering ✓. LOC-BED: wall switch and hall control have no digits ✓. P-NF: nothing readable at 6x ✓. P-UNLIT petal next to the lower blur box: dark streak texture at 3x, no letters (watch it in clips).

### PROP-vase
Vase ≈ 25 cm on the nightstand ruler ✓ (brief ≈ 25). The arrangement is ≈ 33 cm on the mug ruler and ≈ 46 cm on the nightstand ruler (brief ~35): the two rulers disagree because the mug differs (next section). The card faces camera, about 8 cm.

## Defects

`[S#] file · region · criterion · evidence · fix owner · re-check items`

1. **[S2] C1-William-V1.png** · hair · REF-cast acceptance "hair colour matches the printed man at 2x" and CLAUDE.md casting vs printed artwork · William's hair is median V 0.16-0.19 (dark brown) vs the printed man's V 0.53-0.59 (medium chestnut), about 3x darker. The plan contradicts itself: REF-cast SUBJECTS asks for "dark-brown", the acceptance line asks for a match with the print. · **User** (rule: dark brown acceptable, or match the print), then **05 shot** (V1 retake, then V2-V3 from the new V1) · re-check: hair V vs print, beard, identity V1→V3, the Ben/Tom side-by-side.
2. **[S2] product/P-UNLIT.png** · whole dome · product truth: "a few small red heart flecks" (PRODUCT-LOCK §1; task criterion "heart flecks") · 0 hearts vs ≥ 7 in the same region of P-NF; the edit prompt asked to keep them and they were lost. · **05 shot** (P-UNLIT retake from P-NF) · re-check: hearts count, rose colour, leaves, couple pose at 2x, 6x text check.
3. **[S2] SC-STAND-K21.png** · dome · same product-truth criterion, inherited from P-UNLIT (0 hearts; right leaf gold). This card is the first reference in every K21 dome frame, so the error would reach every shot. · **05 shot** (re-place from the corrected P-UNLIT with the **same red box**; the scale passed and must not move) · re-check: dome ÷ mug 1.9-2.5, ÷ top width 0.38-0.50, hearts, seam.
4. **[S2] LOC-BED-day.png** · both nightstands · REF-locations acceptance "nightstand reads ~48 cm against the bed" and the PRODUCT-LOCK §3 nightstand band · measured 67.8-73.8 cm (ratio to the bed 0.49 vs 0.32). Every dome shot in the shot list passes LOC-BED together with SC-STAND. With 48 cm in one reference and ~70 cm in the other, a model can scale the dome to the bigger table: 0.43 × 70 cm ≈ 30 cm, +43 %, past the 20 % hard reject. · **05 shot** (retake LOC-BED with smaller nightstands, or the **User** waives it with that risk named) · re-check: nightstand ÷ bed width, layout, lettering, and the same nightstand design as SC-STAND and PROP-vase.
5. [S3] P-UNLIT.png / SC-STAND-K21.png · rose · ruby red · unlit hue 347-350° at V 0.31-0.33 vs 12-17° at V 0.50-0.57 lit. Partly expected with the LEDs off, but there is no real unlit reference to confirm. **Proposed criterion for the user:** the unlit rose colour is checked against a real daylight photo when the owner can supply one (Q-P3); until then, lit frames take colour from P-NF only. · 05 shot / User.
6. [S3] P-UNLIT.png / SC-STAND-K21.png · right leaf · real: a dark leaf with a gold edge; generated: pale gold. Fold into the P-UNLIT retake. · 05 shot.
7. [S3] P-NF/P-UNLIT/SC-STAND · lettering bands · the box blur leaves hard-edged frosted rectangles, which a video model may render as stuck-on labels. **Proposed criterion:** blur boxes are feathered (soft edge ≥ 10 px). · 05 shot.
8. [S3] SC-STAND-K21.png · x ≈ 800, y ≈ 1348 · paste seam · faint rectangle edge left of and above the dome: a 1-1.5 level luminance ridge at x 798-800 and a ~4-level step over x 800-810. Visible on contrast stretch, faint at normal view. · 05 shot (fold into the retake).
9. [S3] C1-William-V3.png · left edge · "same grey background" · a bright vertical window or wall strip at x ≈ 0-200. Risk: a window carried into the kitchen doorway shot (C1-V3 is that shot's character ref). · 05 shot (on the remake).
10. [S3] C1-William-V1 vs V2 · eyes · identity hold · eye colour shifts from grey-blue to green-hazel. · 05 shot (on the remake).
11. [S3] C1-William-V1.png · framing · brief "chest-up" · delivered waist-up; the face is smaller in the reference. · 05 shot.
12. [S3] PROP-vase.png · mug and composition · its mug is a tapered one with the handle on the right; SC-STAND and PLATE have a straight mug with the handle on the left. The prompt asked to keep Image 1's composition; the output changed the camera angle. **Proposed criterion:** one mug model in every K21 nightstand plate, because the mug is the size ruler. · 05 shot.
13. [S3] product/P-HERO.png · resolution · 714 x 784 source; the names line is 137 px. It works for the §6 plate layout; the craft macro (4a) stays off until the owner answers Q-P3. · User (Q-P3).
14. [S3] LOC-KIT.png · under the wall cabinet · a raw, unfinished wood strip under the right wall cabinet. Polish only. · 05 shot (optional).

## Builder's caveats: 07 rulings
| Caveat | Ruling |
|---|---|
| Unlit rose darker burgundy, most heart flecks missing | Hearts: **S2, reject** (0 found, not "most"). Colour: S3 with a proposed criterion |
| LOC-BED nightstand reads ~65 cm vs SC-STAND 48 cm | **S2, reject**; measured 68-74 cm. Only the user can waive it |
| Faint window strip behind William V3 | S3 |
| Product photo only 714 x 784 | S3, owner question Q-P3; not a Gate B blocker |

## Not checked here (open, not defects)
- Cross-concept cast side-by-side (William vs K02 Ben, K04 Tom; REFS-PLAN §1): Ben and Tom views do not exist yet. 05 and the Producer run it before sign-off.
- Ring fingers: no hands in any Gate B view; checked at V6 after Gate B.

## Re-check scope after fixes
Full re-run of: identity V1→V3 for any remade person; P-UNLIT 2x vs P-NF (hearts, leaves, rose, couple, 6x text); SC-STAND measured ratios (dome ÷ mug, ÷ width, cm cross-check), seam, and the side-by-side with P-NF; LOC-BED nightstand ÷ bed ratio and consistency with the SC-STAND and PROP-vase nightstand. Accepted assets are not re-opened unless a remake changes what they depend on (PROP-vase and PLATE depend on nothing being remade).

---

## Round 2 (re-check of the retakes, 2026-12-18)

> Re-measured with the same method as round 1 (same boxes, masks and rulers; round-1 files re-measured from `refs/_rejected/gateB-r1/` where the method changed). Unchanged files (Sophia V1-V3, P-HERO, PLATE, LOC-KIT) were checked by timestamp only and keep their round-1 verdicts.

### Producer rulings recorded (they change two criteria)
1. **William's hair target:** "the print's hue family (chestnut, about 21-27°), visibly medium brown, clearly lighter than round 1". This replaces the print's V 0.53-0.59. Reason given: the print is a glossy cartoon under warm LED light.
2. **LOC-BED nightstand:** 0.35 of the mattress width (about 54 cm) is accepted inside the 12 % size-card tolerance. SC-STAND stays the only scale anchor, and every dome shot passes it first.

07 note: round 1 routed defect 1 to the **User** (the plan contradicted itself) and said only the user waives the LOC-BED S2. Both rulings come from the Producer, not the user. I judge against them as instructed and record the result under the original criteria too. **The user should confirm both rulings before sign-off.** Nothing else is waived.

### Round 2 verdict: PASS under the Producer rulings (0 S1, 0 S2). Open condition: the user confirms rulings 1 and 2.
Under the original locked criteria, defect 1 would still fail (V 0.28 vs 0.53). LOC-BED would sit at the edge of the 12 % card tolerance (+3 % to +13 % depending on the ruler).

| Asset | Round 2 verdict | Evidence |
|---|---|---|
| C1-William-V1 | **ACCEPT** (Producer ruling 1) | hair median RGB (71,50,36), **H 24°, V 0.28** (p75 V 0.40); round 1 was V 0.19, so 47 % lighter; in the chestnut hue band; reads medium brown at a 1:1 crop. Chest-up framing ✓. Grey-blue eyes, short full beard, light skin, about 33-38 |
| C1-William-V2 | **ACCEPT** | hair H 25°, V 0.22 (the box takes in more shadowed side hair), visibly the same colour as V1; same eyes, beard line, hairline and ears |
| C1-William-V3 | **ACCEPT** | hair H 23°, V 0.28; plain grey background, **no window strip** (round-1 S3 closed); same man |
| product/P-NF | **ACCEPT** | the blur is now feathered (no hard edge); nothing readable at 6x brightness; hearts and couple intact |
| product/P-UNLIT | **ACCEPT** | **9 red heart flecks** (round 1: 0); right leaf dark with a gold edge as on the real dome; the other leaves gold; LED wire visible; couple pose (man carrying woman, kissing, eyes closed, beard, red top, denim) matches at 2x; nothing readable on contrast stretch (top and bottom bands); feathered bands. Rose H 352°, S 0.75, V 0.39 (round 1: V 0.33) |
| SC-STAND-K21 | **ACCEPT** | scale table below; 9 hearts, dark right leaf and gold leaves at 2x; the kiss holds (eyes closed, faces touching); base round and black; front faces camera; same plate and mug as before |
| LOC-BED-day | **ACCEPT** (Producer ruling 2) | nightstands 187 / 186 px vs the mattress at 525 px and the headboard at 605 px: **0.356 of the mattress = 54.1 cm**, or 49.5 cm on the headboard ruler (about 160 cm). The edit is clean (no ghost of the old wide tops, legs and shelves intact); the layout, lamp, window, door and colours are as in round 1 |
| PROP-vase | **ACCEPT** | the mug is now the same model as SC-STAND (straight cylinder, handle left; round-1 S3 closed); the card is blank on contrast stretch; S3 below on the vase height |

**SC-STAND-K21 r3 measurements (full-res px):** dome top y ≈ 1332 to base bottom ≈ 1928 = **596**. Mug unchanged (rim-centre height 262, silhouette 282, bottom y 1897). Depth factor 1.02 (base 31 px nearer than the mug). Top width at the dome's depth 1371.
- dome ÷ mug: 2.11 raw silhouette, **2.23 depth-corrected** (band 1.9-2.5) ✓
- dome ÷ top width: **0.435** (band 0.38-0.50) ✓
- In cm on the 48 cm ruler: dome **20.9** (21), base x 815-1108 = 293 px → **10.3** (11), mug 9.3 (9.5)
- Change from round 1 (598 px): -0.3 %, so the scale was carried over as required

### Residual risk (LOC-BED, as asked)
- LOC-BED's nightstand is 49.5-54.1 cm against SC-STAND's 48 cm (+3 % to +13 %; the mattress ruler puts it just past the 12 % card tolerance, the headboard ruler well inside).
- In any bedroom frame that takes both references, a model that sizes the dome to the location's nightstand gets up to 0.435 × 54.1 ≈ **23.5 cm**, **+12 %** vs 21 cm. That is under the 20 % hard reject but uses most of the 15 % drift budget. Models also push small products bigger (`product-scale-consistency-2026-12.md` §1), and the two errors add.
- Guard for 05/06 and for 07 per shot: measure dome ÷ the visible nightstand top in every wide or medium bedroom frame against **0.44 of 48 cm**, not against LOC-BED's nightstand. Reject above 0.50 of the visible top, or above 2.5 × the mug where a mug is in frame.

### S3 still open
- [S3] SC-STAND-K21.png · x ≈ 787-795, y ≈ 1331 · the paste seam is still faint: column ridge 1.6-1.8 grey levels at x 787-795 (median step 0.17) and row step 1.7 at y 1331 (median 0.10), about the same as round 1. Visible only on contrast stretch. · 05 shot (optional clean-up).
- [S3] PROP-vase.png · vase glass ≈ 19 cm on the card ruler (card 157 px = 8 cm; mug 200 px ≈ 10.2 cm, close to SC-STAND's 9.3) vs the brief's ≈ 25 cm; the whole arrangement ≈ 35 cm ✓. A prop size only, not product truth. · 05 shot (optional).
- [S3] Rose colour unlit (H 351-352°) vs lit (12-17°): the proposed criterion from round 1 stands (check against a real daylight photo when available). · User.
- [S3] P-HERO resolution (Q-P3) and the LOC-KIT cabinet strip: as in round 1.

### Still open (not defects)
- The William vs K02 Ben / K04 Tom side-by-side (REFS-PLAN §1): those views are not built yet.
- Ring fingers: no hands in any Gate B view; checked at V6.
