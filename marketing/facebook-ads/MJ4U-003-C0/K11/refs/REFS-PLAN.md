# MJ4U-003-K11 · reference plan (role 05, O2) · GATE B

> 2026-11-29 · planning pass. Nothing below is generated yet. **Gate B locks views 1–3 per person and the product's scale plate** (MJ4U-133 pattern). 07 shot mode checks the set, then the owner signs. No first frame or clip is made before sign-off. Views 4–8 come after Gate B.
> Media go to `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K11/refs/` (gitignored). Briefs: `K11/briefs/REF-cast.md`, `K11/briefs/REF-product-set.md`.

## 1. Product set
| id | file | role | status | cost |
|---|---|---|---|---|
| **P-HERO** | `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/designs/K11.png` (2048², real personalizer export: Cavalier King Charles Spaniel "Daisy", red-flower meadow + sunrise background, black frame with spiral corners, black chain) | the real artwork: HA1, HB2, end card, thumbnail. **Never fed to a generator for a scene** (it carries the name) | exists | $0 |
| **P-SCENE** | `…/K11/refs/P-SCENE.png`: P-HERO with the white "Daisy" letter pixels filled with the silhouette's black (bbox x 1005–1180, y 1145–1230 only); heart, florals, frame, chain untouched | the front product reference for every generation | make locally (PIL) | $0 |
| **P-34L** | `…/K11/refs/P-34L.png`: the panel at ≈30° turned left, plain warm-grey background, chain and suction cup attached | product body at an angle (shots with the window frame-right: none planned; kept for a re-stage) | make (image edit from P-SCENE) | $0.09 |
| **P-34R** | `…/K11/refs/P-34R.png`: the same, ≈30° turned right | product body at the angle of B2, B3, B5a, B6 | make | $0.09 |
| **SCALE-SILL** | `…/K11/refs/SCALE-SILL.png` (9:16, 2K): Ruth's kitchen window before the sun: the 6 in panel on the glass by its chain and suction cup, a standard white mug (3.2 in wide) and the worn cushion on the deep ledge, no people | **scale anchor** (named: the mug, the pane, the ledge), set reference for every scene, and **HB1's frame 1** (reuse logged) | make (image edit, refs P-SCENE + P-34R) | $0.09 |

**Scale rule (6 in, held in every shot, E45).** Panel 6.0 × 5.0 in. At the same depth: panel width ≈ 1.85 × mug diameter; ≈ 1.05 × Ruth's head width; ≈ 1/4 of the pane width (24 in pane). Suction cup ≈14 in above the ledge, panel bottom ≈4 in above it. 07 rejects anything more than 20 % over, measured on the plate now and on every clip at its last used frame later.

Measured on P-HERO for 06: name ≈175 px wide = 10.8 % of panel width. Name ≥100 px at 1080w needs the panel ≤ ≈1890 px across the crop; the whole-panel framing in HA1 gives ≈110 px.

Not needed: no dog appears alive, in a photo or in memory (E53; Daisy is only the panel and her cushion), so **no dog breed sheet**. The silhouette itself is the breed reference (rear view of a seated Cavalier: long drooping feathered ears, round head, compact spaniel build, small tail at lower right, no muzzle visible).

## 2. Cast (recurring) · matched to the caption pronouns
Caption words: "Ruth" (always by name), "her husband", "her" (= Ruth, in "beside her"), "They" (= Ruth + husband). Daisy never gets a pronoun. Both are on screen together from 3.0 s.

Cross-concept check (scripts read, not edited): K01 Mom 40s + boy 15 · K03 Mom/Dad ~65 + son 35 + daughter 30 · K06 Mom ~65 + son 35 · K09 Grandpa ~75 + girl 15 + boy 8 · K21 man ~70 (grey hair, cardigan) + woman ~40. K11 is the only **married couple in their 60s as the buyers for their own window**. The nearest risk is K03's Mom and Dad (same age band) and K21's man (cardigan). **Owner recast 2026-11-29 (BRIEF "Owner rulings 2026-11-29: role 05 planning pass"):** K11 is the round's **South Asian-American** couple in their 60s (K01 Latina/Latino, K03 Black American, K06 white, K09 East Asian-American, K21 white man + Black woman). Wardrobe, rings, roles and the stable-feature logic are unchanged; only ethnicity, skin and Ruth's hair changed. The name "Ruth" stays (05-NOTES N15).

### C1 · Ruth (the wife, a buyer)
- **label:** `<Ruth>` = *South Asian-American woman in her early 60s, silver-streaked black hair in a low bun at the nape, mustard-yellow ribbed cardigan over a white crew-neck tee*
- **stable features (2–3):** silver-streaked black hair in a low bun · mustard-yellow ribbed cardigan · warm medium-brown skin with fine lines at the eyes
- **must-not-change:** hair black with silver streaks, centre parting, pulled back in a low bun at the nape (never loose, never short, never fully grey; no headscarf, no dupatta) · the same mustard cardigan, open, over a plain white tee (no print), sleeves to the wrist · dark charcoal slacks · **one thin plain gold band on the left ring finger; no other ring, no watch, no bracelet** · small plain gold stud earrings, nothing else · no bindi, no sindoor, no bangles · no glasses · age early 60s (never 40s, never 80s) · no make-up beyond natural
- **views:** 1 front · 2 ¾ left · 3 ¾ right (**Gate B**) · after Gate B: 4 full standing at a kitchen counter · 5 waist-up ¾ profile facing left (B2/B3 angle) · 6 hands: left hand flat and relaxed, ring visible, cardigan cuff · 7 expression: quiet, eyes lifted up and to the left, lips slightly parted (B3/B4) · 8 expression: soft closed-mouth smile, eyes down (B6)

### C2 · her husband (a buyer)
- **label:** `<Husband>` = *South Asian-American man in his mid-60s, short grey hair with a receding hairline, neatly trimmed grey moustache, navy-blue crew-neck sweater*
- **stable features:** grey moustache (no beard) · receding short grey hair · navy crew-neck sweater with light-blue shirt collar points showing
- **must-not-change:** moustache trimmed, grey; cheeks and chin clean-shaven · hair short, grey, receding (never full, never bald) · warm medium-brown skin · navy wool crew-neck over a light-blue collared shirt · khaki trousers · **one plain gold band on the left ring finger; no other ring, no watch** · no glasses · age mid-60s
- **views:** 1 front · 2 ¾ left · 3 ¾ right (**Gate B**) · after Gate B: 4 full standing · 5 seated at a small round table, forearms on it, hand round a mug (B2) · 6 hands: right hand resting on a shoulder-height surface, fingers relaxed; left hand with ring · 7 expression: looking up and to the left, soft (B2/B5a) · 8 expression: eyes closed, cheek tilted to the side, faint smile (B6)

**Reuse considered and declined:** the Phase-1 "owner" turntable (`products/suncatcher-dog-memorial/assets/turntable-owner/`, grey beard, glasses, plaid flannel) fits the age but has **no wedding ring** (owner-hands.png shows bare fingers; the script needs both rings) and was the face of the archived Phase-1 suncatcher ads. Reusing it would need a ring edit and would blur K11 into the old ads. Logged; cost of making C2 new: $0.27 at Gate B.

## 3. Set and props (carried in SCALE-SILL and the first frames)
| id | what | must-not-change |
|---|---|---|
| LOC-kitchen | An older-house kitchen: sage-green painted shaker cabinets, white square tile, one wide single-pane window over the counter with a **deep white-painted wooden ledge (≈16 in deep)** at counter height; outside, across a quiet street, the roofline of the house opposite (soft); behind, a small round wooden table with two chairs | window frame-left in B2, B3, B5a, B6; no seasonal or holiday decor of any kind (E54); no plants in bloom; no text on anything |
| PROP-cushion | small round dog cushion ≈15 in across, faded pale blue-grey linen, worn, a flattened dip in the middle, no print, no paw motif, no dog hair clumps | on the inner half of the ledge, always empty |
| PROP-mugs | two plain white ceramic mugs, no text or logo | after B2, one mug stays on the ledge at the glass side of the cushion |
| PROP-hanger | the product's own black chain and a clear suction cup on the glass | cup ≈14 in above the ledge, chain an inverted V |

Named light sources stay off-screen: the sun disc is never in frame; there is no lamp.

## 4. Gate B checklist (07 shot mode, then the owner)
1. Ruth and her husband, views 1–3 each, agree on face, hair, wardrobe and age at full resolution; hands visible in any view show one thin gold band on the left ring finger and nothing else.
2. Casting vs captions: a woman in her 60s called Ruth and the only man, her husband, also 60s; nothing reads as mother and son or as neighbours.
3. P-34R and P-34L: the panel is the same object as P-SCENE (outline, black frame with spiral corners, two hang holes, black chain); the drooping ears still read at 30°; one flat rigid panel; nothing printed on the back; **no lettering anywhere**.
4. SCALE-SILL: panel ≈1.85 × the mug's diameter and ≈1/4 of the pane (±20 %), hanging by its chain from the suction cup, flat against the glass, facing the room; no sun yet, no colour patch; cushion empty and worn.
5. P-SCENE: only the name pixels changed (07 diffs it against P-HERO).
6. Casting reads as a South Asian-American couple in their 60s (owner recast 2026-11-29). The nameless scene reference is approved round-wide (owner 2026-11-29), so 07 only checks item 5.

## 5. Status
| set | exists | to make at Gate B | images | after Gate B |
|---|---|---|---|---|
| P-HERO | ✓ | — | 0 | — |
| P-SCENE | — | local | 0 ($0) | — |
| P-34L, P-34R | — | image edit | 2 | — |
| SCALE-SILL | — | image edit | 1 | reused as HB1 frame 1 |
| Ruth | — | views 1–3 | 3 | views 4–8 (5) |
| husband | — | views 1–3 | 3 | views 4–8 (5) |
| **Gate B total** | | | **9 images = $0.81** (+ ≈3 re-rolls = $0.27) | 10 images = $0.90 |
