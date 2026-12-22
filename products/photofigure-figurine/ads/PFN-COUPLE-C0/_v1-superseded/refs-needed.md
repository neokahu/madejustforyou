# PFN-COUPLE-C0 · reference sheet needed before Gate B (role 05, O2 plan)

Written 2026-12-22, text only. Nothing here exists yet except the logo and the sibling box reference.
Gate B passes only when every **[OTHER]** item has arrived, every **[REF]** item is built from them, 07 (shot mode) accepts the sheet, and the owner signs it off. No **[SCENE]** asset is made before that.

Legend:
- **[OTHER]** = from the other session (shopify-live-previewer): product truth. We never generate these.
- **[REF]** = we generate it for Gate B, from the [OTHER] items (reference build, logged as purpose `ref`).
- **[SCENE]** = we generate it after Gate B (Stage 1 frames and stills, Stage 2 clips).
- **[HAVE]** = already in the repo.

All files go to `PFN-COUPLE-C0/refs/` (media stays out of git). Minimum resolution for every reference: 1500 px on the short side; 2048 px preferred. Background for product and identity references: plain, light, even (cream or light grey), no props, no text, no watermark, no blur on any detail.

---

## 1. Product truth (from the other session)

| ID | What | Spec | Source | Status |
|---|---|---|---|---|
| R-PHOTO | The pier first-date photo, the master image the figure is made from | Portrait 2:3 (prints as 4x6), ≥1600x2400 px. Wooden pier at dusk, warm golden light, sea and rail behind. Three-quarter length, standing. **HIM on the viewer's left, HER on the viewer's right; his left arm around her shoulders, her right hand flat on his chest**, both laughing toward the camera, heads tilted together, both faces front-on and unblocked. Photo wardrobe: HIM navy overshirt open over a plain white tee, dark jeans; HER cream cable-knit sweater, light blue jeans. Cast exactly as `CAST.md`. No rings, no text, no watermark, no date stamp. | [OTHER] | needed |
| R-FIG-FRONT | The couple figure, front view | ≥2048 px square, plain cream backdrop like `../inputs/figure-front-2048.png`. Made from R-PHOTO: same two people, same pose and sides, same photo wardrobe, both standing on one plain smooth white round base, about 12 cm tall, cold-cast resin, satin-matte hand-painted look. Whole figure in frame, front-on, camera at mid-figure height. No pier, no text on the figure or base. | [OTHER] | needed |
| R-FIG-34L / R-FIG-34R | Three-quarter views, about 20-25° left and right | Same spec as the front. **Optional.** Without them every FIG shot stays front-on (the shot list is built for that). With them, 5a and B1b can sit up to ~25° off axis. A back view is not needed (never shown). | [OTHER] | optional |
| R-FIG-SIZE | Height and base diameter | One line: figure height and base width in cm (the store states only "about 12 cm"; base unknown). | [OTHER] | needed (text) |
| R-FIG-PROMPT | The exact prompt and model used for R-FIG-FRONT | So a re-render or angle view can follow the same recipe (as `../inputs/figure-prompt.txt`). | [OTHER] | needed (text) |

Check on arrival (05, at 2x, before anything else): R-FIG-FRONT's faces, clothes, pose and sides match R-PHOTO; the figure reads as painted resin, not people; both ring fingers bare in both. Casting against every caption pronoun: "he" = the man, "her/she" = the woman, "them" = both, in the photo, the figure and every live shot. If the figure or the photo is off, it goes back to the other session; we do not fix product truth generatively.

## 2. Brand and props already in the repo

| ID | What | File | Status |
|---|---|---|---|
| R-LOGO | Photo Figure wordmark, brand red #BE0C1D | `../inputs/photofigure-italianno-red.svg` (lid, large) and `photofigure-italianno-small-red.svg` (small uses). Composited in the edit only, never generated. Clear space ≥ the capital P's height. | [HAVE] |
| R-BOX-REF | The designed gift box, text-free | `../PFN-FS-C0/frames/BOX-REF-t1.png` (rigid two-piece, about 20 cm: cream linen lid #FAF7F0, matte charcoal base #1E2525 with a charcoal velvet nest, wide deep-red satin ribbon). Reused, logged as reuse. | [HAVE] |

## 3. Cast sheets (we build them for Gate B, from R-PHOTO)

R-PHOTO is the identity master: the cast sheets are generated from its faces so the photo, the figure and the live shots are the same two people. Views 1-3 first, then 4-8 from views 1-3 only (never chained from each other). Each view a separate full-resolution image, 2K, plain light-grey background, soft even light, **live wardrobe**.

| ID | Person | Views (8) | Stable features (the label reused in every brief) | Must not change | Status |
|---|---|---|---|---|---|
| R-HIM 1-8 | HIM, about 28, about 1.82 m | 1 front head-and-shoulders · 2 ¾ left · 3 ¾ right · 4 full standing · 5 full seated on a sofa edge · 6 kneeling (for 2a) · 7 hands, open, both sides · 8 expressions: wide easy grin / quiet proud smile | short dark brown hair · neat short beard · warm olive skin | beard length and shape; brown eyes; no glasses; no jewellery; **ring finger bare**; live wardrobe = charcoal crew-neck knit sweater, dark jeans | [REF] |
| R-HER 1-8 | HER, about 27, about 1.65 m (top of her head at his chin) | 1 front head-and-shoulders · 2 ¾ left · 3 ¾ right · 4 full standing · 5 full seated · 6 back of head and shoulders (for 3) · 7 expressions: wide delighted grin / surprised eyebrows-up · 8 hands, one palm up as if holding something small | shoulder-length wavy auburn hair · light freckles · fair skin | hair length (shoulder) and wave; green eyes; freckles present; no jewellery; **ring finger bare**; live wardrobe = dusty-pink cardigan over a white top, light blue jeans | [REF] |
| R-COUPLE-HEIGHT | Both standing side by side, full length | one image: top of her head at his chin | | | [REF] |

## 4. Scale plates (we build them for Gate B; method in the adapter README, red-box placement, then re-measure)

| ID | What | Anchor and target | Used by | Status |
|---|---|---|---|---|
| R-SC-HAND | FIG upright on HER open left palm at chest height, her face in frame | FIG height ≈ 0.5 of her head height (chin to crown) and shorter than her hand from wrist to fingertips. Draw small (the image model oversizes held products 1.2-1.6x), then measure. | B1a, B1b, 4b, 5a, 5b | [REF] |
| R-SC-TABLE | FIG standing beside the framed print on the coffee table, front-on | FIG height = 2/3 of the frame's height (frame 13x18 cm portrait). | 2a, 2b, 3, 4b, 6 | [REF] |
| R-SC-DESK | FIG on the desk with the loose 4x6 print propped upright beside it | FIG height = 0.8 of the print's height (15.2 cm). | A1a, A1b | [REF] |
| R-SC-BOX | FIG standing in the velvet nest of the open box | FIG height ≈ 0.6 of the box's length (box about 20 cm). | (box reference; the end card shows the nest empty) | [REF] |

## 5. Props and sets (we build them for Gate B; they are references, not shot frames)

| ID | What | Spec | Status |
|---|---|---|---|
| R-FRAME-PHOTO | R-PHOTO printed 4x6 in a tabletop frame | Thin light-oak portrait frame, 13x18 cm (5x7), white mat, glass, easel back; standing on a plain wooden coffee table, front-on and ¾. The print inside must match R-PHOTO at 2x (faces, pier, dusk). | [REF] |
| R-PRINT-LOOSE | R-PHOTO as a loose 4x6 glossy print, held upright between thumb and two fingers | Front-on and slightly tilted; the print content matches R-PHOTO at 2x. | [REF] |
| R-BOX-OPEN-EMPTY | The designed box open: base with the empty velvet nest, lid off beside it | From R-BOX-REF, lid face blank. | [REF] |
| R-BOX-LID-UP | Base with empty nest, lid standing upright behind it, blank lid face to camera, ribbon loose | From R-BOX-REF, for the end card; lid face flat and evenly lit for the wordmark. | [REF] |
| R-SET-DESK | HIM's desk corner, evening | Wooden desk, a plain pen cup, warm lamp light from screen-right with the lamp off-screen, dark window. No screens, books with titles, or brand items. Empty plate (no people, no figure). | [REF] |
| R-SET-LIVING | Living room, Valentine's evening | Lamp-lit living room, sofa, wooden coffee table, three small lit pillar candles at the table side, warm lamp from screen-left (off-screen), dark blue window. No brand items, no text, no flowers with cards. Empty plate, from the entrance side and from the sofa side. | [REF] |
| R-SET-SOFA | The same sofa, frontal | Empty plate at the B1a/5b camera position. | [REF] |

## 6. After Gate B (scene assets; listed so nothing is made early)

| What | Count | Status |
|---|---|---|
| Stage 1 first frames (A1a, B1a, B1b, 2a, 3, 4a, 5a, 5b) and stills (A1b, 2b, 4b, 6), one labelled sheet in shot order | 12 | [SCENE] |
| Frame gate (producer, at 2x: FIG size vs heads across all frames side by side, on-model, stray objects and limbs, hands, caption content visible) | - | gate |
| Stage 2 clips from passed frames only | 8 | [SCENE] |
| End-card wordmark composite, CTA, captions, edit moves | - | 06 (edit) |

## 7. Gate B acceptance (what 07 checks on this sheet)
- Identity: R-HIM and R-HER match R-PHOTO's faces; all views of one person agree; must-not-change lists hold (rings!).
- Product: R-FIG-FRONT matches R-PHOTO (faces, clothes, pose, sides); resin look; no text.
- Scale: each scale plate measured in px against its anchor and within ±10% of target; side by side, the held size is the same across R-SC-HAND and the table size across R-SC-TABLE.
- Casting vs captions: he = HIM, she = HER, them = both, in photo, figure and live.
- No generated text anywhere (box lid blank, mugs plain, no labels).
