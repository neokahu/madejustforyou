# K11 · reference briefs: cast (role 05, O3, template §4.1)

Tool-agnostic. The adapter (`research/reference/image-prompt-method.md`) turns each brief into a prompt; the prompt guard checks it. Every view is a separate full-resolution image, never a multi-panel sheet. Views 1–3 are Gate B; views 4–8 are made after sign-off and take views 1–3 as their references (no drift chaining).

---
```
BRIEF  REF-C1-V1  v1                        output: still   regime: stability
PURPOSE      Lock Ruth's identity: front view. Every Ruth shot is built from this set.
START STATE  none (text-to-image; this view defines the character)
SUBJECTS     <Ruth> := South Asian-American woman in her early 60s · silver-streaked black hair in a low bun at the nape · mustard-yellow ribbed cardigan, open, over a plain white crew-neck tee
FRAMING      head and shoulders to mid-chest, front, eye level, 85 mm portrait feel, face centred in the upper half; 9:16, 2K; plain warm light-grey studio background
CAMERA       n/a (still)
ACTION       stands relaxed, shoulders level, both arms down at her sides out of frame; looks straight into the lens with a calm, neutral closed-mouth expression
SECONDARY    n/a
LIGHT        soft daylight from a large source camera-left (off-screen), gentle fill right; no hard shadows
SHOTS        n/a
MUST NOT CHANGE   hair stays black with silver streaks, centre parting, in a low bun · small plain gold stud earrings are her only visible jewellery (no bindi, no bangles) · no glasses · face shows early-60s age (fine lines at the eyes and mouth) · skin warm medium-brown · cardigan mustard-yellow and ribbed, tee plain white
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   reads as a woman in her early 60s (never 40s or 80s); clearly unlike K06's and K01's Moms once their sheets exist; no ring visible (hands out of frame); plain background
```
---
```
BRIEF  REF-C1-V2  v1                        output: still   regime: stability
PURPOSE      Ruth, ¾ left view (B2, B3, B5a, B6 show her ¾ facing the window, frame-left)
START STATE  [REF-C1-V1 → character]
SUBJECTS     <Ruth> (label only; the reference carries her)
FRAMING      head and shoulders to mid-chest, face turned 45° to her right (toward frame-left), eye level, 85 mm feel; 9:16, 2K; the same plain warm light-grey background
CAMERA       n/a
ACTION       stands relaxed, gaze following her face direction, slightly above the horizon; neutral closed mouth
SECONDARY    n/a
LIGHT        same as V1, source camera-left off-screen
SHOTS        n/a
MUST NOT CHANGE   identity, hair, earrings, cardigan and tee exactly as in the reference; no glasses; same age
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   same person as V1 at full resolution (07 compares side by side)
```
---
```
BRIEF  REF-C1-V3  v1                        output: still   regime: stability
PURPOSE      Ruth, ¾ right view
START STATE  [REF-C1-V1 → character]
SUBJECTS     <Ruth>
FRAMING      as V2, face turned 45° to her left (toward frame-right)
CAMERA       n/a
ACTION       as V2
SECONDARY    n/a
LIGHT        as V1
SHOTS        n/a
MUST NOT CHANGE   as V2
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   same person as V1 and V2
```
---
```
BRIEF  REF-C2-V1  v1                        output: still   regime: stability
PURPOSE      Lock her husband's identity: front view. "Her husband" must read as the only man, a 60s husband, never a son or a neighbour.
START STATE  none (text-to-image)
SUBJECTS     <Husband> := South Asian-American man in his mid-60s · short grey hair with a receding hairline and a neatly trimmed grey moustache · navy-blue wool crew-neck sweater over a light-blue collared shirt
FRAMING      head and shoulders to mid-chest, front, eye level, 85 mm feel; 9:16, 2K; plain warm light-grey background
CAMERA       n/a
ACTION       stands relaxed, arms at his sides out of frame; calm gaze into the lens, a faint kind closed-mouth expression
SECONDARY    n/a
LIGHT        soft daylight camera-left off-screen, gentle fill
SHOTS        n/a
MUST NOT CHANGE   moustache grey and trimmed, cheeks and chin clean-shaven · hair short, grey, receding · skin warm medium-brown · no glasses · no jewellery visible · shirt collar points light blue above the navy crew-neck · mid-60s age
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   reads mid-60s, a plausible husband for Ruth (similar age); distinct from the Phase-1 "owner" (no beard, no glasses, no flannel)
```
---
```
BRIEF  REF-C2-V2  v1                        output: still   regime: stability
PURPOSE      Husband, ¾ left view
START STATE  [REF-C2-V1 → character]
SUBJECTS     <Husband>
FRAMING      as C2-V1, face turned 45° to his right (toward frame-left)
CAMERA       n/a
ACTION       relaxed, gaze following the face, slightly upward
SECONDARY    n/a
LIGHT        as C2-V1
SHOTS        n/a
MUST NOT CHANGE   identity, moustache, hair, sweater and collar exactly as the reference; no glasses
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   same man as C2-V1
```
---
```
BRIEF  REF-C2-V3  v1                        output: still   regime: stability
PURPOSE      Husband, ¾ right view
START STATE  [REF-C2-V1 → character]
SUBJECTS     <Husband>
FRAMING      as C2-V2, face turned 45° to his left (toward frame-right)
CAMERA       n/a
ACTION       as C2-V2
SECONDARY    n/a
LIGHT        as C2-V1
SHOTS        n/a
MUST NOT CHANGE   as C2-V2
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 2 · 2K · 2K · first version
ACCEPTANCE   same man as C2-V1 and C2-V2
```

---
## After Gate B: views 4–8 (one brief per view; shared fields stated once, per-view fields in the table)
```
BRIEF  REF-C{1,2}-V{4..8}  v1               output: still   regime: stability
PURPOSE      Full-body, pose, hand and expression views the scene briefs need (rings and wardrobe locked before any first frame)
START STATE  [REF-C1-V1, V2, V3 → character] for Ruth; [REF-C2-V1, V2, V3 → character] for the husband
SUBJECTS     <Ruth> / <Husband> (labels only)
FRAMING      per table; 9:16, 2K; plain warm light-grey background (no kitchen: sets come later)
CAMERA       n/a
ACTION       per table, every limb placed
SECONDARY    n/a
LIGHT        soft daylight camera-left off-screen
SHOTS        n/a
MUST NOT CHANGE   identity, hair, clothes exactly as views 1–3 · Ruth: one thin plain gold band on the left ring finger, no other ring, no watch, no bracelet · husband: one plain gold band on the left ring finger, no watch · five fingers on every visible hand
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  takes 1 (+1 re-roll if a ring or finger fails) · 2K · 2K · first version
ACCEPTANCE   ring finger and count checked at 100 % on every visible hand; wardrobe identical to views 1–3
```
| id | framing | action |
|---|---|---|
| C1-V4 | full body, standing, ¾ left | stands by an implied counter edge, right hand resting on it, left arm by her side |
| C1-V5 | waist-up, profile-¾ facing frame-left | holds a plain white mug in each hand at waist height, elbows bent, gaze down-left |
| C1-V6 | hands close-up, top-down | left hand flat and relaxed on a pale linen surface, fingers slightly apart, ring visible; cardigan cuff at the wrist; right hand out of frame |
| C1-V7 | head and shoulders, ¾ left | eyes lifted up and to the left, lips slightly parted, brows relaxed |
| C1-V8 | head and shoulders, ¾ left | soft closed-mouth smile, eyes looking down |
| C2-V4 | full body, standing, ¾ left | arms relaxed at his sides |
| C2-V5 | seated at a small round wooden table, ¾ right | both forearms on the table, right hand round a plain white mug, looking up and to the left |
| C2-V6 | hands close-up | right hand resting on a shoulder-height cushioned surface, fingers relaxed; left hand beside it with the ring visible |
| C2-V7 | head and shoulders, ¾ left | looking up and to the left, soft |
| C2-V8 | head and shoulders, ¾ left, head tilted toward frame-left | eyes closed, cheek tilted to the side, faint smile |
