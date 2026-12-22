**v2 (owner feedback 2026-12-22), replaces v1** (v1 kept in `_v1-superseded/refs-needed.md`).

# PFN-COUPLE-C0 · reference sheet needed before Gate B v2 (role 05, O2 plan)

Written 2026-12-22, text only. `PFN-COUPLE-C0/inputs/` is empty today; only the wordmark and the dad-and-dog box reference exist.
Gate B passes only when every **[OTHER]** item has arrived, every **[REF]** item is built from them, 07 (shot mode) accepts the sheet, and the owner signs it off. No **[SCENE]** asset is made before that (repo rule: no real product reference, no paid generation).

Legend: **[OTHER]** = from the other session (shopify-live-previewer), product truth we never generate · **[REF]** = we generate for Gate B from the [OTHER] items (logged as purpose `ref`) · **[SCENE]** = after Gate B · **[HAVE]** = already in the repo.
All files go to `PFN-COUPLE-C0/inputs/` ([OTHER]) or `PFN-COUPLE-C0/refs/` ([REF]); media stays out of git. Minimum 1500 px on the short side, 2048 px preferred; plain light even background (cream #EFE6DA or light grey) unless stated; no props, text, watermark or blur.

---

## 1. Product truth from the other session ([OTHER])

| ID | File | What | Used by | Status |
|---|---|---|---|---|
| R-PHOTO | `couple-photo-pier.png` | The pier first-date photo, portrait 2:3, ≥1600x2400. Him viewer-left, her viewer-right; his left arm around her shoulders, her right hand flat on his chest; both laughing to camera, faces unblocked; photo wardrobe per `CAST.md`; no rings, text or date stamp. | 4, 6 (pose), 7, R-FRAME-PHOTO | needed |
| R-FIG-FRONT | `couple-figure-front.png` | The couple figure from R-PHOTO, front view, ≥2048 square, cream backdrop, whole figure and base, camera at mid-figure height. One plain white round base, about 12 cm, painted resin look, no text. | every FIG shot | needed |
| R-FIG-34L / 34R | `couple-figure-34-left/right.png` | Same figure turned 20-25°. **Optional.** Widens the front-on tolerance (A1a, 5, 6) from ~15° to ~25°; does not change the plan (a reverse angle still shows the back, so CPA-1b stays without FIG). | A1a, 5, 6 | optional |
| **R-BOX-OPEN-FIG** | `couple-in-box-open.png` | **The couple figure inside the open window box**: R-FIG-FRONT unchanged, standing on the charcoal velvet floor in front of the painted-garden back wall, flap open to the left showing its charcoal velvet lining, front-on, cream backdrop, ≥2048 on the short side. **Ivory band left blank** (no text, no logo). Figure a little over half the box height, base nearly as wide as the window (as `../PFN-FS-C0/box-options/BOX-C2-garden.png`). | 3b, 7, R-SC-BOX | needed |
| **R-BOX-CLOSED** | `box-closed-ribbon.png` | **The same box closed, tied with the ribbon**: flap shut, a deep-red satin ribbon running round the box below the window, a soft bow at the lower front corner, the ribbon never crossing the window; band hidden under the closed flap (or blank). Front-on, same backdrop and scale. **Variant per the C1 ruling:** W = a clear window cut in the flap with the couple figure seen front-on through it; T = a solid flap, figure hidden. | B1a, B1b, 2 | needed (after C1) |
| **R-BOX-OPEN-EMPTY** | `box-open-empty.png` | **The box open with the empty nest**: flap open to the left, velvet floor and painted garden with no figure, ribbon lying loose beside it, band blank. **Not needed for the end card** (7 shows the figure back in its nest), **but needed for arm A's frame 1** (the open box on her lap just after she lifted the figure out). | A1a | needed |
| R-BOX-BACK | `box-back-three-quarter.png` | The closed, ribboned box from behind at about three-quarter: back and sides **opaque deep red** (no window, figure never visible from the side or back), bow on top. Fewer than 1500 px is acceptable for this plain view. | 3a | needed (text answer acceptable: "back and sides plain opaque red") |
| R-FIG-SIZE | text | Figure height and base diameter in cm (or "not stated by the store"). | scale plates | needed |
| R-FIG-PROMPT | `couple-figure-prompt.txt` | Exact prompt and model for R-FIG-FRONT and the box renders. | re-renders | needed |
| R-BOX-FACTS | text | (1) Does the box front have glass, or is it open behind the flap (C7)? We plan for **open front**. (2) Can the couple product (two people standing on one base) be ordered as shown? (3) Does photofigure.net ship any gift box? (Captions never claim it does.) | C7, casting, copy | needed |
| R-PORTRAITS | `him-front/34l/34r/full.png`, `her-front/34l/34r/full.png`, `her-moved.png`, `him-hopeful.png`, `couple-height.png` | Live wardrobe (him charcoal crew-neck knit, dark jeans; her dusty-pink cardigan over a white top, light blue jeans), faces from R-PHOTO, light grey background, ≥2048. If the other session cannot make them, we build them here (section 3) after Gate A. | cast sheets | requested |

Check on arrival (05, at 2x, before anything else): R-FIG-FRONT matches R-PHOTO (faces, clothes, pose, sides); the figure reads as painted resin, not people; the figure in R-BOX-OPEN-FIG and R-BOX-CLOSED (W) is the same figure at the same scale; bands blank; ring fingers bare everywhere. Product truth that is off goes back to the other session; we never fix it generatively.

**Delta vs `INPUTS-NEEDED.md` §6 (for the producer to forward):** add R-BOX-OPEN-EMPTY, R-BOX-BACK and the R-BOX-FACTS questions; render R-BOX-CLOSED only after the owner picks C1 (W or T).

## 2. Brand and props already in the repo ([HAVE])

| ID | What | File |
|---|---|---|
| R-LOGO | Photo Figure wordmark, #BE0C1D, edit composite only (band in 3b and 7) | `../inputs/photofigure-italianno-red.svg`, `photofigure-italianno-small-red.svg` |
| R-BOX-REF | Window box design reference (dad-and-dog figure inside), text-free twin | `../PFN-FS-C0/box-options/BOX-C2-garden.png` (`OPTION-C2-garden.jpg` has the wordmark). Reused, logged as reuse. |

## 3. Cast sheets ([REF], built from R-PHOTO and R-PORTRAITS)

R-PHOTO is the identity master. Views 1-3 first (or the other session's portraits), then the rest from views 1-3 only, never chained. 2K, light grey background, soft even light, **live wardrobe**.

| ID | Views (8) | Stable features (label) | Must not change | Status |
|---|---|---|---|---|
| R-HIM 1-8 | 1 front head-and-shoulders · 2 ¾ left · 3 ¾ right · 4 full standing · 5 seated on a sofa, turned ¾ · 6 hands, open, both sides · 7 expressions: nervous hopeful half-smile / wide relieved smile · 8 back of head and left shoulder (for CP-5) | short dark brown hair · neat short beard · warm olive skin | beard shape; brown eyes; no glasses, no jewellery; **ring finger bare**; charcoal crew-neck knit | [REF] (1-3 may come from [OTHER]) |
| R-HER 1-8 | 1 front · 2 ¾ left · 3 ¾ right · 4 full standing · 5 seated, turned ¾ · 6 back of head and right shoulder (for A1b, B1b, 3b) · 7 expressions: moved (eyes wet, fingertips at lips) / curious half-smile · 8 hands: palm up holding something small, with dusty-pink cuffs | shoulder-length wavy auburn hair · light freckles · fair skin | wave and length; green eyes; freckles; no jewellery; **ring finger bare**; dusty-pink cardigan, white top | [REF] (1-3, 7 may come from [OTHER]) |
| R-COUPLE-HEIGHT | Both standing side by side, full length: top of her head at his chin | | | [REF] or [OTHER] |

## 4. Scale plates ([REF]; empty scene first, red box at the measured size, place, re-measure; method in `adapters/README.md`)

| ID | What | Anchor and target | Used by |
|---|---|---|---|
| R-SC-HAND | FIG upright on her open right palm at chest height, her face in frame | FIG height 0.45-0.55 of her chin-to-crown; shorter than her hand from wrist to fingertips. Draw small (image models oversize held products 1.2-1.6x), measure | A1a, 5 |
| R-SC-HUG | FIG upright in her right hand flat on his chest, both seated in the embrace pose, both faces in frame | FIG about half her head height; whole and front-on | 6 |
| R-SC-FRAME | FIG on her palm beside the 18 cm photo frame held in her other hand | FIG = 2/3 of the frame height (±10%) | 4 |
| R-SC-BOX | FIG standing in the box nest (from R-BOX-OPEN-FIG) on her knees | FIG a little over half the box height; box as tall as her head chin-to-crown | 3b, 7 |
| R-SC-BOX-HELD | Closed box held upright by its sides at his chest | box height ≈ his chin-to-crown | B1a, B1b, 2, 3a |

## 5. Props and sets ([REF]; references, not shot frames)

| ID | What | Spec |
|---|---|---|
| R-FRAME-PHOTO | R-PHOTO as a 4x6 print in a small tabletop frame about 18 cm tall | thin light-oak frame, white mat, glass, easel back; front-on and ¾; print matches R-PHOTO at 2x |
| R-SET-SOFA-FRONT | Living room, Valentine's evening, from the coffee-table side | sofa, wooden coffee table, two or three small lit pillar candles at the table edge, warm lamp from screen-right off-screen, blue-hour window behind the sofa; no brand items, flowers with cards, screens or text; empty plate |
| R-SET-SOFA-HIS | The same sofa seen from her seat toward his (screen-left) end | for the B1a POV |
| R-SET-SOFA-LAMPSIDE | The same sofa from the front-right (lamp side), slightly wider | for the peak |
| R-SET-TABLE | The coffee table top at table height, candles lit, sofa soft behind | for the end card |

## 6. After Gate B ([SCENE]; listed so nothing is made early)

| What | Count |
|---|---|
| Stage 1 frames (A1a, A1b, B1a, B1b, 2, 3a, 3b, 5, 6) and stills (4, 7), one labelled sheet in shot order | 11 |
| Frame gate (producer at 2x: FIG size vs heads across all frames side by side, on-model, stray objects and limbs, hands, caption content visible) | gate |
| Stage 2 clips from passed frames only | 9 |
| Wordmark composites (3b tracked, 7), captions, edit moves, flicker mask | 06 |

## 7. Gate B acceptance (what 07 checks on this sheet)
- Identity: R-HIM and R-HER match R-PHOTO's faces; views agree; must-not-change lists hold (rings).
- Product: R-FIG-FRONT matches R-PHOTO; resin look; the same figure, same scale, in every box image; bands blank; no text anywhere.
- Box: closed variant matches the C1 ruling; ribbon below the window; sides and back opaque; open front per C7.
- Scale: each plate measured in px against its anchor, within ±10%; held size the same across R-SC-HAND and R-SC-HUG.
- Casting vs captions: he = HIM, she = HER, them = both, "it" (cards 2-3) = the box, in photo, figure and live views.
