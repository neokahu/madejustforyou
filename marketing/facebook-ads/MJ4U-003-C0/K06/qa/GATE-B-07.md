# MJ4U-003-C0 · K06 · Gate B · 07 QA (SHOT mode), 2026-11-29

**Verdict: FAIL. 2 × S1 (SP1-v3, SP2-v2). Every other candidate passes.** Gate B passes once both scale plates are reshot and re-checked.

- **Judged against:** CRITERIA.md (E39–E55), BRIEF.md owner rulings 2026-11-29 (K06 recast to a white mom ≈65 and son ≈35; hook B back is the artwork mirrored), K06/refs/REFS-PLAN.md and K06/script.md.
- **Method:** every file read at full resolution, with PIL crops and pixel rulers. Product plates were pixel-diffed against `designs/K06.png`.
- **Independence:** I measured first. The producer's notes (GATE-B-MANIFEST.md) and the 05 self-check (REFS-STATUS.md) were read only afterwards.

## Results per file

| File | Verdict | Measured evidence |
|---|---|---|
| C1-V1 (Mom, front) | ACCEPT-WITH-NOTE | **Age:** reads ≈62–66 (fine lines at eyes, mouth and neck). **Hair:** mostly silver with a little ash-blonde, in a low bun at the nape, loose strands at the temples, no fringe. **Face:** light blue-grey eyes, soft oval face. **Wardrobe:** heather-grey long open cardigan, navy crew-neck with no print. **Jewellery:** no earrings (ear crop), no necklace, no glasses, wrists bare. **Note:** the fingers are below the frame edge, so rings cannot be checked here. Lock them in view 6 (hands). |
| C1-V2 (Mom, ¾ left) | ACCEPT-WITH-NOTE | Same face, bun, cardigan and top. Ear crop shows no earring. Wrists bare. Fingers out of frame (same note as V1). |
| C1-V3 (Mom, ¾ right) | ACCEPT-WITH-NOTE | Same identity, bun at the nape, no earring (ear crop). Wrists bare. Fingers out of frame (same note). |
| C2-V1 (son, front) | ACCEPT-WITH-NOTE | **Age:** reads ≈33–37. **Hair:** short sandy-brown, no grey. **Beard:** short, even, trimmed, the same sandy brown (a touch darker at the chin). **Shirt:** slate-blue button-down oxford, sleeves rolled to mid-forearm. **Accessories:** no glasses, forearms and wrists bare (no watch, no bracelet). **Family read:** the same light blue-grey eyes and fair skin as C1; she is visibly a generation older. **Note:** hands below the frame, so rings cannot be checked; lock them in view 6. |
| C2-V2 (son, ¾ left) | ACCEPT-WITH-NOTE | Same face, hair, beard and shirt. Wrists bare. Fingers out of frame. |
| C2-V3 (son, ¾ right) | ACCEPT-WITH-NOTE | Same identity. Wrists bare. Fingers out of frame. |
| D1-A (Bear, ¾ front) | ACCEPT-WITH-NOTE | **Breed:** adult black Labrador, solid black, no white blaze, broad skull, drop ears close to the head, thick otter tail, sturdy build. Matches the printed silhouette's ears, head, neck and hips (E48). **Collar:** faded red nylon with a brass buckle, the same strap and buckle as L1. **Note (S3):** there is no brass tag on the dog's collar, but L1's collar has one. Keep the tag consistent in the 2b snapshot. |
| D1-B (Bear, from behind) | ACCEPT | **Silhouette check:** drop ears, thick neck, deep chest, wide seated hips, and the tail lying along the ground to the right all match the export silhouette. Solid black, red collar. |
| L1 (back hall + collar) | ACCEPT-WITH-NOTE | **Door and pane:** slate-blue door, one clear pane. The pane measures 333 × 497 px (0.67) against the planned 22 × 30 in (0.73); the small gap is the camera angle. **Rest of the hall:** brass knob, pale grey-green side wall, worn dark floorboards, soft overcast light, grey fence and bare shrub outside. **Collar:** on a brass hook at ≈150 cm, faded red, 1 in strap, brass buckle. **No Christmas** (E54 ✓). **No people, no panel** ✓. **Notes (S3):** (a) the round tag faces the camera with faint, illegible engraving marks, but the plan says "turned to the wall". (b) The hook is a double coat hook ≈5 in tall (≈5 strap widths) against the planned ≈3 in. Neither is a criterion failure. See the proposed criterion below. |
| P2-SCENE (name-free front, PIL) | ACCEPT-WITH-NOTE | **Pixel diff vs the export:** the only changed area is x1017–1167, y1147–1240 (2620 px). Bright (name) pixels in the name box: export 1698 → P2-SCENE 0. Heart, florals, frame, spirals and chain are untouched. P2-SCENE-check shows no letter ghost. E41 ✓. **Note (S3):** the plan says "then the window background masked out to plain white", but the blurred window, flower and greenery background is still there. Strip it so a generator does not copy the backdrop. |
| P2-SCENE-check | ACCEPT | A crop of the filled name area: solid black, no ghost strokes. |
| P2-BACK (mirrored, name-free, for H04) | ACCEPT | Pixel-identical (0 px differ) to a left-right mirror of P2-SCENE. Name box (mirrored) has 0 bright px. This meets the owner's rule 4 and E41. |
| P2-BACK-HERO (07 check image) | ACCEPT | Pixel-identical (0 px differ) to a left-right mirror of the export. Never fed to a generator (its stated role). |
| P2-34L | ACCEPT | **On-model:** black frame, 4 spiral corners, both top tabs with the chain at the top holes, Labrador silhouette with heart and florals, no lettering, flat single sheet, plain white backdrop. **Proportions:** the panel's apparent height/width (≈1.05) fits the export's 0.84 seen at a ≈20–25° turn. **Edge:** dark grey/black. |
| P2-34R | ACCEPT | Same as P2-34L, mirrored turn. Chain from both top tabs, no lettering, flat sheet. Turn ≈20–25° against the 35° asked; usable. |
| SP1-v3 (scale, in hand) | **REJECT** | **Scale:** in band. The panel is 728 px wide (x562–1290) and 650 px tall (h/w 0.89 against the export's 0.86). The anchor is his hands: hand length wrist→fingertip ≈950 px (lower hand) / ≈850 px (upper hand) against ≈19 cm, so ≈45–50 px/cm. That makes the panel ≈15 cm ≈ **6.0 in (band 4.8–7.2) ✓**, ≈1.7 palm widths against the planned 1.75 ✓. **Hands:** all visible fingers bare, wrists bare ✓. **Product truth: fails.** The top-left hang tab is empty and the top-right tab is under his palm. The chain comes out from **under the bottom edge** and hangs as a loop below the panel, so it is not attached at the top holes. **Grip (S3):** one palm across the top edge and one hand cradling the bottom, not "by its left and right frame edges, thumbs on the front border" as planned. |
| SP2-v2 (scale, hung in door glass) | **REJECT** | **Scale: fails.** At panel height the pane glass spans x≈255–685 (430 px), and the panel spans x≈518–682 (164 px). That is **38 % of the pane, so ≈8.4 in** (target 27 % = 6 in; band 4.8–7.2 in = 22–33 %). The cross-checks agree: the panel is 4.0 doorknob diameters (knob ≈41 px; a ≈2.25 in knob → ≈9 in). The collar loop is 215 px, so the panel is 0.77 × the loop (target 0.55). The collar anchors sit nearer the camera than the door, so they understate the panel's size. Every anchor says the panel is too big, which is out of band on E45. **Also:** panel h/w ≈0.94 against the export's 0.84. **On-model:** spirals, chain V to one suction cup, no lettering, front to the room. **Notes (S3):** the panel's right edge butts the pane's wooden frame; the collar hangs ≈100 px higher than the panel, not "at the same height". |
| GATE-B-sheet.jpg | n/a | A contact sheet. Its thumbnails are too small to judge mirroring or scale, so every judgement above was made on the source files. |

**Christmas sweep (E54):** no tree, wreath, lights, ornaments or red-and-green decor in any file ✓.

**Casting vs every caption pronoun (E49):**
- "He" / "Her son" / "for Mom": C2 is a man ≈35 and C1 a woman ≈65; they are clearly mother and son ✓.
- "Bear's": a black Labrador that matches the silhouette ✓.
- "They": both are cast ✓.

The views do not test the hands-only risk. The son's hands in SP1 carry his rolled slate-blue sleeves, as planned.

## Defects

- `[S1] SP1-v3.png · E44/E45 + E51 (product as shipped, real hanger; spurious product detail) · the chain is not at the top holes: the top-left tab is visibly empty and the chain comes out from under the bottom edge (x≈1000–1180, y≈1380–2050) and loops below the panel; this plate is the scale reference for H50, 3 and 5b, so the fault would carry into every in-hand shot · fix owner: 05 shot (reshoot SP1) · re-check: the chain at both top tabs, scale vs hands ±20 %, rings/watch, grip per plan`
- `[S1] SP2-v2.png · E45 (scale anchored, same size every shot) · the panel is 164 px against a 430 px pane = 38 % → ≈8.4 in (band 4.8–7.2 in, 22–33 % of the pane); the doorknob gives ≈9 in and the collar loop ratio 0.77 against 0.55; panel h/w 0.94 against 0.84 · fix owner: 05 shot (reshoot SP2, e.g. size it against the doorknob ≈2.7 knob widths, as the producer suggests) · re-check: pane %, knob ratio, strap and loop ratios, chain V, no lettering`
- `[S3] L1.png · plan (tag turned to the wall) · the tag faces the camera with illegible engraving marks · 05 shot · in any close shot the tag must be blank, turned away or read "Bear" exactly`
- `[S3] L1.png · plan (hook ≈3 in) · the hook is ≈5 in (double coat hook) · 05 shot · optional`
- `[S3] D1-A.png · consistency · there is no tag on the dog's collar but L1's collar has one · 05 shot · settle it in the 2b snapshot`
- `[S3] P2-SCENE.png · plan (background masked to white) · the window background is not removed · 05 shot (PIL, $0) · re-diff after masking`
- `[S3] SP1-v3.png · plan (grip by the left and right edges) · the grip is top and bottom · 05 shot · fold into the reshoot`
- `[S3] C1-V1..V3, C2-V1..V3 · must-not-change (rings) · fingers are cropped out of every view 1–3, so rings cannot be verified at Gate B · 05 shot · verify in view 6 (hands) before any hand shot`
- `[S3] REFS-STATUS.md · records · the file is stale (pass 2, says 11 images not made, while all 13 exist) and has a pasted agent hand-off block at its end · 05 / Producer · refresh it`

## Measurement vs the producer's notes (read after measuring)

- **SP2-v2:** the producer estimated ≈34 % of the pane; I measured 38 %. Both are outside the 22–33 % band, so we agree on the outcome.
- **SP1-v3:** the producer estimated ≈1.8 palms and flagged the bottom-edge chain; I measured ≈1.7 palms / ≈6 in, and I grade the chain S1.
- **Producer note 1** says the doorknob sizes correctly, but in SP2-v2 the knob says ≈9 in. So the knob is a good anchor, but this take does not meet it.

## Missing refs

None. All 13 planned Gate-B images plus the three PIL plates exist. Still needed: replacements for SP1 and SP2.

## Proposed criterion (S3, for the user)

Any generated collar tag in a close shot is blank, turned away, or reads the printed name exactly. A tag is not in E41 today, but E48 names "a collar tag".

## Re-check 2026-11-29 (SP1-hands.png, SP2-door.png only)

**New concept verdict: FAIL, 1 × S1 + 1 × S2.**
- The earlier S1 defects are fixed: SP2's scale is now in band, and SP1's chain is now at the top holes.
- Each replacement has a new defect.
- All other Gate-B refs stand as judged above.

**Method:** the same criteria and full-resolution method as the first pass. I measured with pixel profiles and rulers, and diffed SP2-door against L1. The producer's method notes were read after measuring.

| File | Verdict | Measured evidence |
|---|---|---|
| SP2-door.png (replaces SP2-v2) | **REJECT (S2)** | **Scale: in band.** At y=960–1100 the glass spans x≈250–686 (436 px). The panel's outer frame spans x≈545–679 (134 px) and y≈900–1016 (116 px). That is **30.7 % of the pane → ≈6.8 in** (6.35 in on the producer's 464 px pane). Both are inside 4.8–7.2 in. **Other anchors:** panel h/w 0.87 against the export's 0.84 ✓; the panel is 6.1 strap widths (target 6) ✓; panel/loop height 116/215 = 0.54 (target 0.55) ✓; the collar now hangs at the same height ✓. The doorknob says ≈6.5–7.4 in, depending on whether the knob is 2.0 or 2.25 in. **Chain:** V to one suction cup, ≈139 px per strand ≈ 6.2 in → ≈12.4 in total against 11.8 in ✓. **On-model:** 4 spirals, both tabs, silhouette with heart and florals, **no lettering**, front to the room, flat on the glass ✓. **No Christmas** ✓. **Seam: fails.** The diff against L1 is not limited to the panel: the whole pane region x193–755, y572–1348 changed, feathered into the door. On the door paint just right of the pane's wooden frame (x≈735–775, y≈1170–1290) there is a **translucent ghost of a suction cup, hook and loop**. It is a spurious object that is absent in L1 (side-by-side crop). The rest of the feather edge is clean. **Continuity (S3):** the view outside was redrawn: the bare shrub, the dark tree mass at the top right and the fence boards differ from L1. Hall shots built from L1 and from SP2-door will not match through the glass. |
| SP1-hands.png (replaces SP1-v3) | **REJECT (S1)** | **Scale: in band.** The panel's outer frame spans x≈496–1224 (≈728 px) and y≈752–1380 (628 px), so h/w 0.86 ✓. Hand length is ≈860 px = 19 cm (≈45 px/cm), which makes the panel ≈16.1 cm ≈ **6.35 in** (band 4.8–7.2) ✓. **Hands:** fingers and wrists bare ✓. **No lettering** ✓. **Removal of the old panel and chain:** clean, with no remnant below the panel and no visible box seam ✓. **Chain: attached now, but fails.** Both strands now leave the two top tabs through jump rings ✓. But they run **taut, straight up, in front of his beard and off the top of the frame, with no apex in frame**. The left strand runs x 545→680 and the right x 1170→1010 over 700 px of height, still 330 px apart at the frame top. Extrapolated, each strand is ≈1,500 px ≈ 33 cm, so ≈26 in of chain against the real 11.8 in (F6). A taut chain also means the panel hangs from something above or around his neck while both hands hold it. It reads as a worn pendant. |

**Defects:**
- `[S1] SP1-hands.png · E44/E45 (product as shipped; its real hanger is an 11.8 in chain) · both chain strands run taut from the top tabs (y≈700) up past his beard and off the frame (y=0) with no apex; ≈720 px (≈6.3 in) visible per strand and still 330 px apart, so ≈26 in in all; it reads as hung around his neck while he holds it in both hands · fix owner: 05 shot (let the chain fall slack behind the panel or in a short loop over his fingers, apex ≤≈5 in above the tabs; or remove the chain past the tabs) · re-check: chain length/slack, both tabs, scale vs hands, rings/watch`
- `[S2] SP2-door.png · E51 (no spurious objects; it is on the door, not the product, face or dog) · a translucent ghost suction cup/hook/loop on the door paint at x≈735–775, y≈1170–1290, absent in L1: a feather/seam artefact of the paste · fix owner: 05 shot (restore L1 pixels outside the glass opening, x>≈690 and x<≈245; restrict the mask to the glass) · re-check: diff vs L1 confined to the glass, scale numbers above`
- `[S3] SP2-door.png · continuity · the outside view through the glass was redrawn and differs from L1 · 05 shot · ideally keep L1's glass pixels and change only the panel, cup and chain area`

**Producer notes, read after measuring:**
- **SP2-door:** they record the pane as ≈464 px. I measured 436 px of clear glass at the panel's height; they likely included the glass rebate. Both readings put the panel in band.
- **SP1-hands:** they record hand length ≈860 px. I agree, and my scale result matches.
- **Missed by the build:** neither note mentions the ghost object or the chain length.

---

## Re-check 2 (fix pass 2), 2026-11-29

Scope: `SP1-hands-v2.png` (#6). I also verified the producer's SP2-door ghost fix in passing, because the concept verdict depends on it. Same criteria and method: full resolution, 10–50 px grids, 3× edge crops, a side-by-side against `_rejected/SP1-hands.png`, and a diff of SP2-door against L1.

| file | result | measured evidence |
|---|---|---|
| SP1-hands-v2.png (1728×2304) | **ACCEPT-WITH-NOTE** | **Chain fixed:** one continuous chain from the top-left tab, up in a slack loop whose apex sits ≈240 px (≈2 in) above the top edge at his shirt placket (well below the beard), then down behind his right fingers to the top-right tab. Not taut, nothing round the neck, no tails ✓. **Scale:** outer frame x ≈ 475–1285 = **810 px** (3× edge crops), against 735 px in the earlier take, which measured 6.35 in on the same body scale (the shirt, collar and buttons sit at the same pixels in both). Same-scale ratio → **≈7.0 in**, inside the plan's 4.8–7.2 in band but at its top. Cross-checks spread: finger length (knuckle to tip ≈450 px ≈ 9 cm) gives ≈6.8 in; shirt placket (≈135 px ≈ 3.5 cm) and button (≈42 px ≈ 11.5 mm) give ≈7.6–8.0 in after a depth correction; the hand-back breadth is not usable in this pose. **Hands:** both bare, no ring, no watch, no bracelet; five digits on the lower hand (thumb up the left edge, four fingers under the bottom edge); slate-blue sleeves rolled to mid-forearm ✓. On-model: black Labrador rear silhouette, drop ears, heart, florals, swirling-tree sky, four spirals, black face with a tan ply edge, as in the export; **no lettering** ✓. No ghost of the old taut chain above the panel or at the beard. Note: his upper hand rests flat over the top edge, not the plan's grip "by its left and right frame edges" (S3, as before). |
| SP2-door.png (verified, not re-judged) | **ACCEPT** | The diff against L1 now sits only inside x 228–691, y 623–1327 (the pane); 0 changed px at x > 700, and 0 in the old ghost box x 735–775, y 1170–1290. The earlier S2 is closed. Scale numbers from the first re-check stand. The S3 about the redrawn view through the glass stands. |

### Defects (re-check 2)
- `[S3] SP1-hands-v2.png · E45 watch · ≈7.0 in by the hands (band top 7.2); the shirt cross-check reads ≈7.6–8.0 in · 05 shot · in every hand shot, measure against this plate and reject anything larger than it`
- `[S3] SP1-hands-v2.png · physics (proposed criterion, cross-concept) · the chain loop stands above the top edge with no support; the panel is vertical in his hands, so a real chain would fall behind it · 05 (prefer "chain falls behind the panel" in scene briefs)`
- `[S3] SP1-hands-v2.png · REFS-PLAN SP1 grip · top hand flat over the top edge, not side-edge grip · 05 / owner at sign-off`

### Concept verdict after re-check 2
**K06 Gate B: PASS. 0 S1 · 0 S2.** SP1-hands-v2 closes the S1, and SP2-door's ghost S2 is verified closed. Lockable: C1-V1…V3, C2-V1…V3, D1-A, D1-B, L1, P2-SCENE, P2-34L, P2-34R, P2-BACK/P2-BACK-HERO as judged in the first pass, SP1-hands-v2, SP2-door. Open S3s go to the owner with the sheet (rings at view 6, the L1 tag, the scale watch above).

---

## Re-check 3 (chain rule), 2026-11-29

Scope: `SP1-hands-v6.png` (new cupped-palms scene `_build/K06-hands-cupped.png`, crop method) only. New criterion applied (owner rule 2026-11-29): when a person holds the panel, the chain falls down under its own weight behind the panel; it never stands up or loops above it. Method: full resolution, 10–20 px grids, 4–6× crops of both tabs, a shirt button and both hands, a diff against the empty scene, my own palm and button measurements before reading the box.

| file | result | measured evidence |
|---|---|---|
| SP1-hands-v6.png (1792×2400) | **ACCEPT-WITH-NOTE** | **Chain rule passes:** at each tab a jump ring and 3–4 links arc inward at tab height (highest link y ≈ 1322–1325, tab tops ≈1335, top edge ≈1362, i.e. ≈0.4 in above the edge and no higher than the tabs) and drop behind the panel; no loop, no strand at his neck or hands. **Scale:** panel outer x ≈ 615–1180 = **≈565 px**, height ≈ 495 px (1.14). Palm: his left cupped hand from the centre seam to the outer palm edge ≈ 330–340 px → **≈1.7 palm widths (plan 1.75, −3 to −5 %)** → ≈5.7–5.9 in. Cross-check: shirt button 37 px across (x 886–923) ≈ 11.5 mm → 3.2 px/mm at the shirt → 6.9 in at the shirt plane, ≈6.3–6.4 in after the hands-forward depth correction. Best estimate **≈6.1 in** (plan 6 in, band 4.8–7.2), closer than v2's ≈7.0 in. **Son vs C2-V1…V3:** sandy-brown short even beard, slate-blue oxford, sleeves rolled to mid-forearm ✓; **both hands bare: no ring band on either ring finger, no watch, no bracelet** (2× crops) ✓; five digits per hand (thumb up each side edge, four fingers curled under) ✓. The scene crops his head at the nose, so face and hair identity are judged only by beard, mouth and wardrobe (the SP1 anchor is his hands, so this is allowed). On-model: black Labrador rear silhouette, drop ears, heart, florals, swirling-tree sky, four spirals, black frame; **no lettering** ✓. **Paste-back:** diff box x 371–1407, y 968–2399; no seam on the placket, buttons, pocket or sleeves at 1:1; buttons and placket continuous through the feather. |

### Defects (re-check 3)
- `[S3] SP1-hands-v6.png · REFS-PLAN SP1 pose "held by its left and right frame edges, thumbs on the front border" · cupped palms, thumbs up the side edges · owner to accept the pose change at sign-off (the plan's anchor relation holds: ≈1.7 vs 1.75 palm widths)`
- `[S3] SP1-hands-v6.png · identity coverage · head cropped at the nose; identity rests on beard, wardrobe and hands · 05 (scene shots of the son take face and hair from C2-V1…V3, never from this plate)`

### Concept verdict after re-check 3
**K06 Gate B: PASS. 0 S1 · 0 S2.** SP1-hands-v6 meets the owner's chain rule and replaces SP1-hands-v2, whose standing loop the rule now fails. Lockable: C1-V1…V3, C2-V1…V3, D1-A, D1-B, L1, P2-SCENE, P2-34L, P2-34R, P2-BACK/P2-BACK-HERO as judged in the first pass, SP1-hands-v6, SP2-door. Open S3s go to the owner with the sheet.
