# K21 · size card (Gate B) · template §4.1 · see ../../PRODUCT-LOCK.md §3-4

```
BRIEF  K21-REF-PLATE-nightstand (empty)  v1        output: still   regime: stability
PURPOSE      The empty nightstand plate the dome is placed into at a measured size.
START STATE  [LOC-BED → background]
SUBJECTS     n/a
FRAMING      square-on to Sophia's nightstand at its top height, 9:16, the whole 48 cm top in frame, a plain white
             mug at the back-left
CAMERA       n/a
ACTION       n/a
SECONDARY    n/a
LIGHT        day state
SHOTS        n/a
MUST NOT CHANGE   nightstand width, mug plain and white
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  1 take · 2K
WORDS        ≈ 80
ACCEPTANCE   mug and nightstand edges sharp enough to measure in px
```

```
BRIEF  K21-REF-SC-STAND  v1                        output: still   regime: stability
PURPOSE      Fix the dome's standing size for HA, HB, 3b, 5a-5d. First reference in every K21 dome frame.
START STATE  [PLATE-nightstand with a red box drawn at true size → composition] [P-NF → product]
SUBJECTS     <Lamp> := the lamp in the product reference (not re-described beyond the lock)
FRAMING      as the plate
CAMERA       n/a
ACTION       place the lamp from the product reference exactly inside the red rectangle, standing upright, facing
             camera; remove the red rectangle
SECONDARY    n/a
LIGHT        day state, a soft shadow from the base on the oak toward camera-left
SHOTS        n/a
MUST NOT CHANGE   CORE + STANDING ("on the nightstand") + UNLIT lines, word for word (PRODUCT-LOCK §2)
TEXT         printed lettering a soft unreadable blur (PRINT line)
DURATION     n/a
DRAFT/FINAL  1 take (+1 reserve) · 2K
WORDS        ≈ 70 + lock lines (≈ 145 total, image cap 250)
ACCEPTANCE   dome height ÷ mug height 1.9-2.5; ÷ nightstand width 0.38-0.50; base round and black; rose ruby red;
             printed pose man-carries-woman at 2×; no readable letter
```
Red box: measure the mug in px on the plate, box height = 2.2 × mug height, width = 0.52 × box height (11 ÷ 21),
shrink ~10 % if the box sits behind the mug; crop so the box is ~50 % of the crop width, place, paste back with a 40 px
feather (`scripts/scale_plate.py` steps). SC-BOX-K21 follows the same pattern once Q-P2 is answered.
