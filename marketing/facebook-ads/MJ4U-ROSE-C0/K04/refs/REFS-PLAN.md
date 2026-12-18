# MJ4U-ROSE-K04 · reference plan (role 05, O2) · GATE B

> 2026-12-18 · planning pass; nothing generated. **Gate B locks:** views 1-3 of Nina and Tom, the two locations, the K04 text-free product reference and its unlit version, and the three size cards. 07 checks in shot mode, then the owner signs. Views 4-6 and every first frame come after Gate B. No scene asset before sign-off.
> **Gate B cannot start until the owner's "Nina & Tom" preview arrives** (`designs/EXPORTS-NEEDED.md`): the cast is matched to the printed couple, not the other way round.
> Media goes to `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K04/refs/` (gitignored). Briefs: `K04/briefs/REF-*.md`. Costs: `K04/asset-plan.md`.

## 1. Product set (shared items from `../../PRODUCT-LOCK.md` §5, K04 items from §9.3)

| id | what | role in briefs | status |
|---|---|---|---|
| `ART-K04` | owner's "Nina & Tom" preview (Ruby Red, M&W sample pose, sample note) | real artwork: shot 4 and end card only; never sent to a generator | **waits on owner** |
| `P-HERO`, `P-NF` (shared) | sample photo, cropped; text-free version | body reference only (shape, base, acrylic, rose, LEDs) | shared, to make ($0) |
| `P-34L`, `P-34R` (shared) | ¾ views from the orbit | product body at an angle (shot 3 at 25°) | shared, to make |
| **`P-NF-K04`** | `ART-K04` with the note and names blurred locally (same blur step as `P-NF`, boxes measured on the export) | product (front, printed couple with Nina's and Tom's traits) | to make, $0, after the export |
| **`P-UNLIT-K04`** | `P-NF-K04` with the LEDs off, room daylight | product (unlit state: HA-5a) | to make: 1 image edit, 2 takes |

Why K04 needs its own: the sample couple is a blonde woman and a brown-haired man; K04's printed couple is Nina (long black hair, South Asian skin) and Tom (short hair, stubble). Card 3 says "It looked just like them", so any generated dome big enough to show figures must show K04's couple (PRODUCT-LOCK §9.3).

### Size cards (PRODUCT-LOCK §3-§4), each with its anchor
| id | plate | anchor and target | how |
|---|---|---|---|
| **`SC-HELD-K04`** | Nina from mid-chest up holding the unlit dome HELD, both hands and her whole head in frame, LOC-LR daylight | dome height ÷ her head (chin-crown) 0.91, band 0.85-1.15; base ÷ face width 0.79 | frame generation with CORE + HELD + UNLIT + PRINT, run on both NBP and Seedream 5.5 with the same refs (`C1-V1`, `P-NF-K04`, `P-UNLIT-K04`); keep the one inside the band. **Becomes `SIZE-REF-K04`.** |
| **`SC-STAND-K04`** | Tom's nightstand in LOC-BR, top 48 cm fully in frame, a plain white mug beside the lamp, square-on | dome ÷ mug 2.2 (1.9-2.5); dome ÷ nightstand top width 0.44 (0.38-0.50) | empty nightstand plate (crop of LOC-BR), red box at the measured size, Seedream 5.5 image-to-image placement (routing row "scale plate") |
| **`SC-BOX-K04`** | the open plain white box (PROP-BOX) on the sofa cushion with the dome standing in it | dome ÷ box depth 1.75 (1.5-2.0); box ≈ 14 cm square | empty-box plate (NBP), red box, Seedream placement |

## 2. Cast (matched to every caption word and to the printed couple)

Caption words for people: "Tom" (H-A1, H-B1, 1, 4, 6), "him" (H-A2), "he" (H-B2, 7), "his" (2, 5), "Mr. No Gifts" (5), "Nina" (H-A2, 2, 7), "them" (3, 7). No she/her in any card. Pronoun pass: script §Design and cast; nothing here changes it.

### C1 · `<Nina>` (the giver; HA, HB hands, 2a, 2b, 3, 4b, 5a shoulder, 5b-5d)
- **label (2-3 stable features, used in every brief):** *South Asian woman about 32, long straight black hair worn loose past her shoulders, teal ribbed sweater.*
- **must-not-change:** hair black, straight, centre part, loose past the shoulders (never tied) · teal ribbed crewneck sweater with sleeves to the wrists (the teal cuffs identify her hands in HB) · dark-blue jeans · small gold hoop earrings only · **every finger bare: no rings, no watch, no bracelet** · no glasses · age reads 30-35 · the same clothes all day (afternoon to night).
- **Match to the print:** her skin, hair and outfit colour follow the printed woman on `ART-K04`; if the export shows a different outfit colour, the sweater follows it (05-NOTES Q2).
- **Gate B:** V1 front · V2 ¾ left · V3 ¾ right (head and shoulders). **After Gate B:** V4 full standing · V5 laughing, head back · V6 both hands close-up (teal cuffs, bare fingers; HB).

### C2 · `<Tom>` (the receiver who banned gifts; HA, HB, 2a, 2b, 3, 4b, 5a, 5b-5d)
- **label:** *white man about 34, short sandy-brown hair, short stubble, charcoal crewneck sweater.*
- **must-not-change:** short hair, sandy-brown (follow the export if it differs) · stubble only (never a full beard) · no glasses · charcoal crewneck, grey chinos · fingers bare · age 32-36.
- **Cross-concept:** K02's Ben is "light skin, short brown hair, light beard" and K21's William follows the sample's brown-haired man. Tom is kept apart by sandy hair, stubble (not a beard) and charcoal (not Ben's palette). ⚑ If the owner's preview gives Tom brown hair, the casting still follows the preview and the Producer checks the three men side by side at Gate B.
- **Gate B:** V1 front · V2 ¾ left · V3 ¾ right. **After Gate B:** V4 full standing (arms crossed, 2b; also the carry in 5c) · V5 stern face, brows down (HB, 2a).

### Casting checks
- Roles and pronouns: Tom = the only man; Nina = the only woman; "them" = both, on screen in 3 and on the art in 4. ✓
- Printed couple: man carrying woman (sample pose, script open item 2b). 5c copies this pose; if the export pose differs, card 7 falls back (script) and 5c becomes an embrace.
- Inside the cell: identical cast in both arms. ✓ Across the slate: Nina vs K01's Jess (long dark hair) differ by skin, wardrobe colour and setting; Nina vs K02's Clara and K21's Sophia differ in hair and skin.

## 3. Locations and props

| id | what | must-not-change | brief |
|---|---|---|---|
| `LOC-LR` | living room, Valentine's afternoon, daylight: white walls, oatmeal linen sofa with a wide arm, light-oak floor, a tall plant, big window off-screen camera-left, an open doorway on the back wall to a kitchen (warm wood, plain) | layout, window side, doorway; no hearts or decor, no text | `REF-location.md` |
| `LOC-BR` | their bedroom: sage-green wall, white linen bedding, two walnut nightstands (top 48 cm), Tom's at camera-right seen from the door, window off-screen camera-left, door to a hallway camera-right | layout, nightstand size, door side | `REF-location.md` |
| PROP-BOX | plain matte white lidded gift box, ~14 cm square, ~12 cm deep, no print (PRODUCT-LOCK §8 Q-P2) | | inside frames |
| PROP-book, PROP-charger, PROP-mug | plain paperback (blank cover), white charger, plain white mug | no text | inside frames |

## 4. Gate B set

| set | exists | to make | images |
|---|---|---|---|
| product | `P-HERO` (shared) | `P-NF-K04` (local), `P-UNLIT-K04` | 1 (+1 take) |
| Nina | — | C1 V1-V3 | 3 |
| Tom | — | C2 V1-V3 | 3 |
| locations | — | LOC-LR, LOC-BR | 2 |
| size cards | — | SC-HELD-K04 (NBP + Seedream), SC-STAND-K04 (Seedream), SC-BOX-K04 (NBP empty + Seedream) | 5 |
| **Gate B total** | | | **14 images + up to 5 retakes** (cost in asset-plan) |

**Order:** `P-NF-K04` (local, check the -check.png) → `P-UNLIT-K04` → LOC-LR, LOC-BR → C1 and C2 V1-3 → SC-STAND-K04 and SC-BOX-K04 (need only locations) → SC-HELD-K04 (needs C1). Self-check each (§2.7) before the next depends on it.

## 5. Gate B checklist (07 shot mode, then owner)
1. Each person's three views agree (face, hair, wardrobe, bare fingers); ages read right.
2. Nina and Tom match the printed couple on `ART-K04` (hair, skin, beard/stubble) at a 2× crop.
3. `P-NF-K04`: no letter survives (brightened 6×); the printed couple intact and sharp.
4. `P-UNLIT-K04`: rose, leaves, base and print position identical to `P-NF-K04` at 2×; only the light differs.
5. Size cards inside their bands (07 measures px); the dome front faces camera; no text anywhere.
6. **Owner signs the casting** and answers the product questions (PRODUCT-LOCK §8, 05-NOTES).

## 6. Reuse log
Nothing reused from other products. MJ4U-003 assets do not fit (different product). The shared rose-dome items (`P-NF`, `P-UNLIT`, `P-34L/R`) are built once for the round and logged in PRODUCT-LOCK §5.
