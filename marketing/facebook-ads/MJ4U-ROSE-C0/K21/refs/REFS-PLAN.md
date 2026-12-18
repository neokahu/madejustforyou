# MJ4U-ROSE-K21 · reference plan (role 05, O2) · GATE B

> 2026-12-18 · planning pass, nothing made. Gate B locks **views 1-3 per person, the locations, the vase prop and the size card**; views 4-10 and first frames come after Gate B (MJ4U-003 pattern). 07 checks in shot mode, then the owner signs. No scene asset before sign-off.
> Product refs are shared: `../../PRODUCT-LOCK.md` §5 (P-HERO, P-NF, P-UNLIT, P-34L/R). **K21 needs no owner export**: its design is the real sample photo.

## 1. Cast (traits read off the printed couple on `P-HERO`; casting = artwork + story role, never demographics)

| ID | Who | Stable features (the label, 2-3) | Must not change | Caption words that point to them |
|---|---|---|---|---|
| C1 `<William>` | the giver, about 36, Sophia's partner | dark-brown hair short at the sides and swept back on top · short full beard · broad shoulders (the printed man: brown hair, beard, dark grey tee, jeans) | light skin; beard length; ring fingers bare, no watch, no jewellery; hair colour | "William's" (H19, C1), "he" (C2, C3), "him" (C5); "W." on the card. The only man |
| C2 `<Sophia>` | the receiver, about 33 | long wavy blonde hair worn loose · light skin with a few freckles · red top on Valentine's night (the printed woman: long wavy blonde, red top) | hair length and colour; ring fingers bare, no jewellery; alive and teasing in beat 2 | "Sophia" (card, C5), "her" (C6). The only woman |

Pronoun and casting check: the only two people in the film; he/him = William, her = Sophia; both match the printed couple at a 2× crop (hair, beard, red top). Couple cues in every shared shot: the look between them (2), touch from 5b on.
**Cross-concept cast check (for the Producer, `05-NOTES.md` P1):** K02's Ben and K04's Tom are also light-skinned men in their 30s with short brown hair and facial hair. William is set apart by age (36), build (broad), a fuller beard and swept-back darker hair. Put the three men's view 1 side by side before Gate B sign-off.

### Wardrobe (one look per story time; views 1-3 in the most-used look)
| Person | W1 | W2 | W3 |
|---|---|---|---|
| William | charcoal crew tee, jeans (beat 2, 3a, 3b, 5b) · **views 1-3** | navy henley (HB, 5c, 5d) · view 9 | |
| Sophia | red knit long-sleeve top (3a-5b) · **views 1-3** | cream waffle robe over a grey tee (beat 2, last year) · view 9 | grey sleep tee (HB, 5c, 5d) · view 10 |

### Views
| View | Gate | Use |
|---|---|---|
| V1 front · V2 ¾ left · V3 ¾ right (plain light-grey background, soft daylight from camera-left, chest up) | **B** | V1 = character reference in every frame; V2-V3 made from V1 |
| V4 full standing · V5 seated/lying · V6 hands (both, palms and backs) · V7-V8 two expressions (Sophia: teasing eye-roll, delighted laugh; William: rueful half-smile, laugh) | after B | from V1-V3 (never chained from V4+) |
| V9-V10 wardrobe views (table above) | after B | front only |

## 2. Product (shared, `PRODUCT-LOCK.md` §5) and K21 size card

| ID | Status | Note |
|---|---|---|
| P-HERO | ready (real photo, crop x ≥ 60) | the names close-up (4b) and end card (6) source; never sent to a generator with readable lettering |
| P-NF | to make (local blur, $0) | the only product reference any generator sees for the lit look |
| P-UNLIT | to make (2 edits, shared) | every unlit frame (HA, 3a, 3b, FF-HB, FF-5a) |
| P-34L / P-34R | to make (2 orbit clips, shared) | 5c start frame (the dome seen from the nightstand side at ≈ 30°) and 3a (box behind his back) |
| **SC-STAND-K21** | to make | `LOC-BED` nightstand top square-on, pale oak 48 cm wide, a plain white mug at the back-left; the dome standing centre-right at true size: **height = 2.2 × mug height = 0.44 × nightstand width**. Method: empty nightstand plate (Nano Banana Pro), then Seedream image-to-image red-box placement (routing table "Scale plate"; crop so the box is ~50 % of the crop width). This card is the first reference in every K21 frame that shows the dome. |
| SC-BOX-K21 | to make after Q-P2 | the dome standing in the open plain gift box on a plain surface, box depth 12 cm (assumed), dome height 1.75 × box depth. Used by 3a. |

No `SC-HELD` for K21 (nobody holds it at the chest; 3b's hands lower it at nightstand depth, so SC-STAND is the anchor).

## 3. Locations and props

| ID | What | Must not change |
|---|---|---|
| `LOC-KIT` | last year's kitchen, grey overcast morning: white cabinets, pale grey counter, a brushed-steel pedal bin at the counter end, a hall doorway in the back-left wall; soft cool daylight from a window at camera-left, 3:1, slightly flat | no lettering anywhere (bin, appliances, mugs); no Valentine's decor |
| `LOC-BED` | their bedroom: white linen, grey-blue walls, low upholstered headboard, two pale-oak nightstands 48 cm wide; window with a sheer curtain on the right wall; small brass reading lamp on William's nightstand (frame-left); hallway door with a white painted frame. Two light states fixed in the plate brief: **day** (soft window daylight from camera-right, HA) and **night** (cool blue moonlight through the sheer, the reading lamp on in 3a-3b, off from 5a) | nightstand size; layout (Sophia's side frame-right); no lettering (book spines plain, no clock digits); different from K01's rainy amber bedroom and K02's warm cream-and-purple bedroom |
| `PROP-vase` | clear glass cylinder vase, a dozen red roses cut short (arrangement ~35 cm tall), a **blank** cream card on a clear plastic pick | the card is blank in every generated frame (text added in the edit); same vase in HA, 3a, 3b; gone from 5c |

## 4. Gate B set and cost

| # | Asset | Model (routed) | Prompt words | Takes | Cost |
|---|---|---|---|---|---|
| 1-3 | C1 William V1-V3 | Nano Banana Pro (V2-V3 take V1 as character ref) | ≈ 110 / 70 / 70 | 3 | 3 × $0.0085 |
| 4-6 | C2 Sophia V1-V3 | Nano Banana Pro | ≈ 110 / 70 / 70 | 3 | 3 × $0.0085 |
| 7 | LOC-KIT | Nano Banana Pro | ≈ 130 | 1 | $0.0085 |
| 8 | LOC-BED (day plate; the night state is set per frame) | Nano Banana Pro | ≈ 150 | 1 | $0.0085 |
| 9 | PROP-vase on the LOC-BED nightstand | Nano Banana Pro (LOC-BED as background ref) | ≈ 90 | 1 | $0.0085 |
| 10 | empty nightstand plate for SC-STAND | Nano Banana Pro | ≈ 80 | 1 | $0.0085 |
| 11 | SC-STAND-K21 red-box placement | Seedream image-to-image (P-NF as the product reference, the plate with the red box) | ≈ 70 | 1 (+1 reserve) | $0.034 (+$0.034) |
| | retake reserve | Nano Banana Pro | | 3 | 3 × $0.0085 |
| | **K21 Gate B line** | | | | **≈ $0.19** |

SC-BOX-K21 (≈ $0.04) is made after the owner answers Q-P2, still before any 3a frame.

## 5. What 07 checks at Gate B
Identity hold V1 → V3 (hair, beard, freckles); ring fingers bare; casting vs the printed couple at 2× (hair colour, beard, Sophia's red top in W1); SC-STAND ratios inside `PRODUCT-LOCK.md` §3 bands; P-NF has no readable letter when brightened 6×; the vase card blank; locations free of lettering.
