# K11 · reference briefs: product and scale (role 05, O3, template §4.1)

Order of work: P-SCENE (local) → P-34R → P-34L → SCALE-SILL. Adapter: `research/reference/image-prompt-method.md` (image edit with role-labelled references). The product's printed artwork is never re-described in a prompt (REDESCRIBE): the reference carries it.

---
```
BRIEF  P-SCENE  v1                          output: still (local edit, no generator)   regime: stability
PURPOSE      A generation-safe front reference: the real export with the name letters removed, so no generated asset can copy lettering (E41)
START STATE  [P-HERO = designs/K11.png → product]
SUBJECTS     n/a
FRAMING      unchanged 2048² export
CAMERA       n/a
ACTION       fill only the white "Daisy" letter pixels inside bbox x 1005–1180, y 1145–1230 with the silhouette's black (pixels brighter than the surrounding black, dilated 2 px); nothing else changes
SECONDARY    n/a
LIGHT        n/a
SHOTS        n/a
MUST NOT CHANGE   heart, white florals, butterflies, outline, background, frame, chain: byte-identical outside the bbox
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  1 · native · native · n/a
ACCEPTANCE   07 diffs P-SCENE vs P-HERO: changes only inside the bbox; the black there is uniform
```
---
```
BRIEF  P-34R  v1                            output: still   regime: stability
PURPOSE      The panel's body at ≈30° (turned right), for B2, B3, B5a and B6, so the generator draws a rigid flat panel at an angle instead of guessing
START STATE  [P-SCENE → product (shape, artwork, frame, chain)]
SUBJECTS     <Panel> := the suncatcher in Image 1 (label only)
FRAMING      the whole panel and its chain centred, rotated ≈30° about its vertical axis so its right edge recedes; the chain's two legs rise to a clear suction cup at the top; 1:1, 2K; plain warm light-grey background, no window
CAMERA       n/a
ACTION       hangs still from the suction cup, flat and rigid
SECONDARY    n/a
LIGHT        soft even daylight from the front-left, so the front reads clearly; nothing behind it glows
SHOTS        n/a
MUST NOT CHANGE   the panel stays one flat rigid rectangle with its black frame, spiral corner motifs, thin inner border and two hang holes; the dog outline (drooping ears, round head, spaniel build) exactly as Image 1, foreshortened only by the angle; the edge shows a thin dark rim; the panel's face stays plain where Image 1 is plain (no lettering)
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   same object as P-SCENE; ears still read as a dog at 30°; no invented back print; no text; chain black and continuous
```
---
```
BRIEF  P-34L  v1                            output: still   regime: stability
PURPOSE      The same at ≈30° turned left (kept for a re-stage with the window frame-right)
START STATE  [P-SCENE → product]
SUBJECTS     <Panel>
FRAMING      as P-34R, rotated the other way (left edge recedes)
CAMERA       n/a
ACTION       as P-34R
SECONDARY    n/a
LIGHT        as P-34R
SHOTS        n/a
MUST NOT CHANGE   as P-34R
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 1 · 2K · 2K · first version
ACCEPTANCE   as P-34R
```
---
```
BRIEF  SCALE-SILL  v1                       output: still   regime: stability
PURPOSE      The scale-anchored plate: the 6 in panel in Ruth's kitchen window next to a standard mug and the worn cushion, before the sun. Also the set reference for every scene, and arm B's frame 1 (HB1).
START STATE  [P-SCENE → product] [P-34R → product body at an angle, used only for the panel's thickness and chain]
SUBJECTS     <Panel> := the suncatcher in Image 1
FRAMING      9:16, 2K. MS of one wide single-pane kitchen window seen head-on from inside, camera at the height of the ledge's top edge, slightly above, 40 mm feel. The deep white-painted wooden ledge (≈16 in deep) crosses the lower third; the pane fills the upper two thirds. <Panel> hangs centred in the lower part of the pane, its bottom edge just above the ledge, ≈1/4 of the pane's width, at y ≈600–830 of 1920. On the ledge: a small round faded blue-grey linen dog cushion, worn with a flattened dip, on the inner half, centred under the panel; a plain white mug at the ledge's glass side, left of the cushion. Sage-green shaker cabinet edges at both frame sides. Through the glass, a quiet street and the roofline of the house opposite, soft.
CAMERA       n/a (still; the clip briefs add the move)
ACTION       <Panel> hangs still from a clear suction cup on the glass by its black chain (an inverted V, the cup about one panel-height above the panel's top), flat against the glass, facing the room
SECONDARY    n/a
LIGHT        early morning before direct sun: cool blue-grey skylight through the glass, no hard shadows, the panel's colours soft and muted, no colour patch anywhere; the sun itself stays out of frame
SHOTS        n/a
MUST NOT CHANGE   <Panel> exactly as Image 1 (outline, frame, chain), same size relation in every later image: panel width ≈1.85 × the mug's diameter, ≈1/4 of the pane; the cushion is empty; no seasonal decor, no plants in bloom, no people
TEXT         no legible text in frame (mug plain, panel without lettering)
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   07 measures panel px ÷ mug diameter px (target 1.85, reject >2.2 or <1.5); panel flat and facing the room; no invented stained-glass window; band zone (y 285–475) holds only window and sky; usable as HB1 frame 1 (no people, quiet, cool)
```
