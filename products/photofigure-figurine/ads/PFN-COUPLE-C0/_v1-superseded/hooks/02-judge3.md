# PFN-COUPLE-C0 · Hook Critic · judge 3 (blind run 3 order)

Inputs: `hooks/02-blind-run3.md` (20 cards, author and rationale removed), `BRIEF.md` (arms, fact sheet F1-F6, product lock, banned list), body beat sheet from the run header (hook 0-3 · stakes 3-6.5 · turn 6.5-9.5 · proof 9.5-12.5 · connection 12.5-16 · CTA 16-18), spec `role-research/01-03-hooks.md` §1d/§2, `hook-framework.md` §5/§7, timing authority `video-team/README.md` §2a. No frame-1 stills exist yet: every frame was judged from its description (treat as MOCK). No other 01-* or 02-* file was opened.

**Calibration: uncalibrated (advisory).** `marketing/facebook-ads/_ledgers/hooks.csv` holds 12 shipped MJ4U-003 hooks with no measured hook or hold rate (no rate column; `tests.csv` status `building`). No known-high / known-low pair could be mixed in, so this block is advisory under the calibration rule.

**How G3 was applied.** The spec says the paying beat must land ≤3 s after the hook ends, so with a 0-3 s hook the limit is paid_by ≤ 6.0 s. Cards whose own `paid_by` is later fail G3 on timing. Because the S4 rubric also has a "paid later than 3 s" anchor (=3) and README §2a treats payoff between the 7.2 s target and the 10.8 s backstop as "reported, not a defect", those timing-only fails carry **advisory** Stage B scores (marked `adv`) so the Producer can override the reading as a panel. Substantive gate fails (G1, G2) get no score.

## Summary table

| # | hook_id | format/trigger | gates (G1 G2 G3 G4 G5 G6 G7 G8 G9) | S1 | S2 | S3 | S4 | S5 | total | kill | one-line evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PFN-FIGURE-H12 | F13 T3 | P P P P P P – P P* | 5 | 3 | 5 | 5 | 3 | 86 | no | Face tight + figure lifted beside it at 0.3; "She says this photo of us is her favorite" = relationship only, 9 words |
| 2 | PFN-FIGURE-H03 | F6 T2 | P P P P P P P – P* | 5 | 3 | 5 | 5 | 3 | 86 | no | Photo drops at 0.4, figure in the same pose; truth 0.5; "her favorite photo of them" = relationship only, 9 words |
| 3 | PFN-FIGURE-H23 | F8 T1 | P P **F(timing 7.5)** P P P – – P | 3 | 5 | 5 | 3 | 5 | 80 adv | gate | Hallway POV, box rises into light (drift-like onset); "about to show her their first date"; paid at 7.5 s (turn) |
| 4 | PFN-FIGURE-H25 | F5 T1 | P P P P P P – – P | 5 | 3 | 3 | 5 | 5 | 86 | no | Tissue lifts at 0.4 to two figures; "He wouldn't say what was under the tissue": loop closes in-hook, remainder vague |
| 5 | PFN-FIGURE-H37 | F10 T7 | **F** P **F(7.0)** P P P – – P | – | – | – | – | – | – | **yes** | "She is in the soft foreground… her hands holding the figure" = product out of focus and <1/3 width; nothing by 3 s names the gift |
| 6 | PFN-FIGURE-H01 | F11 T7 | P **F** P ? P P ? – P | – | – | – | – | – | – | **yes** | "clear amber gel block… thumbs crack the gel" shows a production step not in F1-F6; figure inside gel is not the real product as it looks |
| 7 | PFN-FIGURE-H05 | F5 T7 | P P P P P P – – P* | 3 | 5 | 5 | 3 | 3 | 74 | no | Closed box in a medium two-shot (figure small, VS0 till 0.3); "Their first photo together, now something she can hold" 9 words; likeness proof at 9.5 |
| 8 | PFN-FIGURE-H30 | F2 T5 | P P P P P P* – – P | 3 | 5 | 5 | 5 | 5 | 90 | no | Dresser still life, hand lifts figure at 0.3 (medium, VS1); "Her mirror still holds their first-date photo" 7 words; arm-A fit by juxtaposition only |
| 9 | PFN-FIGURE-H21 | F6 T2 | P P **F(timing 7.0)** P P P P – P* | 5 | 5 | 5 | 3 | 5 | 90 adv | gate | Photo slides out at 0.4, figure same pose and size; "Their first-date photo, now standing in his hand"; paid 7.0 s |
| 10 | PFN-FIGURE-H07 | F4 T4 | P P P P P P* P – P* | 3 | 3 | 3 | 5 | 3 | 70 | no | Wide composite, tiny couple at distance, onset 0.4 is a settle, real cut at 1.0; "that hug" vague; 9 words |
| 11 | PFN-FIGURE-H17 | F5 T2 | P P P P P P P – P | 3 | 3 | 5 | 5 | 5 | 82 | no | Figure hero on a palm, pull-back (camera move only, ON1) to the real couple by 0.8; "about five inches tall" = F3 |
| 12 | PFN-FIGURE-H04 | F9 T1 | P P P P P P – – P* | 3 | 3 | 3 | 5 | 5 | 76 | no | Medium two-shot mid-unwrap, she turns the figure at 0.3; "Wait… is that us?" 4 words, question with thin detail |
| 13 | PFN-FIGURE-H27 | F11 T7 | P P **F(timing 8.0)** P* P P – – P | 3 | 5 | 5 | 3 | 5 | 80 adv | gate | Desk, fingers turn the figure "a few degrees" (lock: front view only); "checked it against their first-date photo again"; paid 8.0 s |
| 14 | PFN-FIGURE-H11 | F7 T3 | P P P P P P* P – P | 3 | 3 | 5 | 5 | 3 | 76 | no | Split: generic statue dims at 0.3, theirs pushes in; "Most couple statues look alike. This one is them." 9 words, relationship only |
| 15 | PFN-FIGURE-H26 | F9 T9 | P P **F(timing 10.5)** P P P* – – P | 3 | 3 | 5 | 3 | 5 | 72 adv | gate | Kitchen, he copies the pose at 0.3 (medium); "She made him redo the pose to check"; paid 10.5 s, at the §2a backstop |
| 16 | PFN-FIGURE-H24 | F10 T5 | P P P P P P – – P | 5 | 3 | 5 | 5 | 5 | 92 | no | Close on her, hand to mouth, laugh with wet eyes at 0.3; "One look took her back to that pier" 8 words; pier photo at 4.5 |
| 17 | PFN-FIGURE-H08 | F14 T1 | P P P P P P – P P | 5 | 3 | 5 | 3 | 5 | 82 | no | Phone in hand, "Don't open the box till I'm home!!" readable, rack to figure at 0.3; "will he catch her" has no body beat |
| 18 | PFN-FIGURE-H33 | F8 T4 | P P **F(13.0, past backstop)** P P P – – P | 5 | 3 | 3 | 1 | 5 | 66 adv | **yes** | "She looked at it, then up at him" asks "what passes between them next", paid by the hug at 13.0 s; S4 = 1 |
| 19 | PFN-FIGURE-H29 | F4 T4 | P P P P P P* P – P* | 5 | 5 | 5 | 5 | 5 | 100 | no | Tiny living couple on the white base beside a mug (impossibility legible at once), real figure at 1.0; "Their first date, small enough to hold" 7 words |
| 20 | PFN-FIGURE-H02 | F10 T7 | P P P P P P – – P | 5 | 5 | 5 | 5 | 5 | 100 | no | Close on her disbelieving laugh, eyes flick to him at 0.2; "All he wanted for Valentine's was that look" = relationship + occasion, 8 words |

Legend: P pass · F fail · – not applicable · ? doubtful (noted below) · P* pass with a flag (re-tag or arm-fit note, not a quality fail) · `adv` = advisory score behind a timing-only G3 fail.

Kill rules applied: gate fail (5 substantive or timing), total <70 (none among passed cards; H07 sits exactly at 70), any criterion = 1 (H33 only), S4 ≤2 (H33 only).

## Per-card detail (gate evidence, then criterion quote and score)

### 1 · PFN-FIGURE-H12 (F13 T3/T7, arm A · mechanism)
- G1 PASS: "the figure just below his chin, front-on, upright on his palm" + "She says this photo of us is her favorite" → a couple figurine, for her. Note: caption says "photo" while he holds a figure; the mismatch is the loop, not a block.
- G2 PASS: character speech, no viewer attribute, no claim.
- G3 PASS: paid_by 4.0 = stakes (the source photo) answers "which photo"; "what she will do" follows at the turn.
- G4 PASS: figure front view + cast sheet; whole figure on a palm, no tighter crop.
- G5 PASS: "She… us" = him on screen + her.
- G6 PASS: giver side before giving (arm A). Mechanism field is "—": re-tag (Hook Card needs one M code).
- G8 PASS: character, silent, "no 'I ordered', no review".
- G9 PASS*: F13 is tagged for a silent to-camera piece (bed only); the brief forbids VO, so F13 here is necessarily subtitled-silent. SU2/SZ2/ON2/CT5/9/AU0/VS1/PC1 match the frame.
- S1 = 5: "Close: him… looking into the lens with a small proud grin"; "0.3 s: he lifts the figure up beside his face" (F10/F13 anchor: face tight, emotion readable).
- S2 = 3: "She… us… her favorite" names a relationship, no occasion.
- S3 = 5: concrete "this photo of us is her favorite" + closable "which photo / what will she do".
- S4 = 5: stakes at 4.0 shows the photo and escalates into her reaction.
- S5 = 3: 9 words (over the 8-word card limit; ~3.5 s on screen by §2a).
- Total 86.

### 2 · PFN-FIGURE-H03 (F6 T2/T7, arm A · mechanism)
- G1 PASS: "the printed 4x6 couple photo… the figure stands directly behind it… 0.4 s: the hand drops the photo" + "He turned her favorite photo of them into this" → figurine from their photo, for her.
- G2 PASS. G3 PASS: 4.5 = stakes answers "why this photo". G4 PASS: "source photo + figure front view", practical drop. G5 PASS: his fingers, "he/her/them". G6 PASS: photo → figure = process/origin (arm A).
- G7 PASS: "truth frame shows the real figure at its true size on the desk" at 0.5; nothing impossible attributed to the product.
- G9 PASS*: F6 state A → B valid; T2 yes. ON4 "hard cut / scale jump" is wrong for a hand dropping a photo (subject action = ON2): re-tag. Mechanism "—": re-tag. VS0 logged for base-edge-only; compare H21, which tags the same situation VS1 (one of the two needs aligning).
- S1 = 5: "the hand drops the photo out of frame; the figure stands in the exact same spot and pose" (F6 anchor: onset legible within 1 s, low clutter).
- S2 = 3: "her favorite photo of them" = relationship, no occasion.
- S3 = 5: concrete "her favorite photo" + "who is it for, why this photo"; surprise resolves to relevance in-hook via the caption.
- S4 = 5: 4.5 stakes answers why this photo, product beside it.
- S5 = 3: 9 words.
- Total 86.

### 3 · PFN-FIGURE-H23 (F8 T1/T7, arm A · format) · G3 FAIL (timing)
- G1 PASS: "the figure upright in the velvet nest, front-on (≥1/3 width)… she sits on the sofa… unaware" + "He's about to show her their first date".
- G2 PASS. G3 **FAIL**: paid_by 7.5 (turn) > 6.0 s limit; the promise "what their first date looks like" could be paid by stakes (3-6.5) but the card declares 7.5. Within the §2a backstop.
- G4 PASS: FIG + BOX + cast; wordmark in edit. G5 PASS: "he" = male POV hands, "her" = woman ahead. G6 PASS: giver about to give. G9 PASS: F8 hands + product, recipient implied; T1 gap present; tags match.
- S1 = 3: "he takes one step toward the doorway and the box rises slightly into the lamp light" is a gentle rise, not a still→sudden change; medium POV with a soft background.
- S2 = 5: "show her their first date" = relationship + a shared moment; non-couples self-select out.
- S3 = 5: concrete "their first date" + "how she will take it".
- S4 = 3: paid at 7.5, later than 3 s after the hook.
- S5 = 5: 8 words, one line.
- Advisory total 80.

### 4 · PFN-FIGURE-H25 (F5 T1/T4, arm B · format)
- G1 PASS: "The white round base and the hem of a painted dress show below the tissue edge… 0.4 s: her fingers lift the tissue and the two figures appear" + "He wouldn't say what was under the tissue" → a figurine of the two, for her.
- G2 PASS. G3 PASS: 4.5 stakes answers "why he kept it secret" through the photo. G4 PASS: FIG + BOX + generated hands/tissue. G5 PASS: her hands; "his knee at frame edge" anchors "he". G6 PASS: her opening it = reaction/reveal (arm B). G9 PASS: F5 concealing state shows "what kind of object"; T1; tags match (PC0 defensible, knee only).
- S1 = 5: "her fingers lift the tissue and the two figures appear" at 0.4, close, low clutter.
- S2 = 3: "He wouldn't say…" implies a giver-to-her relationship, no occasion.
- S3 = 3: the concrete loop "what was under the tissue" closes inside the hook at 0.4; what remains ("why he kept it secret") is vague.
- S4 = 5: 4.5 stakes answers why, product in frame.
- S5 = 5: 8 words.
- Total 86.

### 5 · PFN-FIGURE-H37 (F10 T7/T4, arm B · format) · G1 FAIL, G3 FAIL
- G1 **FAIL**: "She is in the soft foreground (back of her shoulder and hair), her hands holding the figure front-on in the lower third (VS1)" → the product sits in the out-of-focus plane at <1/3 width; the onset ("his grin breaks wide as she turns") sharpens nothing; "He'd been nervous about this all day" names no object. A muted cold reader cannot say what gift this is within 3 s.
- G3 **FAIL**: paid_by 7.0 > 6.0 s.
- G2, G4, G5, G6, G9 PASS (no viewer claim; FIG + cast; "he" on screen; giver's reaction is arguably arm-B reaction; F10 face tight).
- No score (substantive gate fail). Kill: yes.

### 6 · PFN-FIGURE-H01 (F11 T7/T1, arm A · mechanism) · G2 FAIL
- G2 **FAIL**: "black-gloved hands grip a clear amber gel block; inside it the whole couple figure… thumbs crack the gel; a slab drops" shows a production step that is not in the closed fact sheet (F2 is cold-cast resin, hand-painted look; "NOT known… materials beyond F2"). The brief allows only F1-F6 to be "stated or shown"; a support-gel unwrap is a visual process claim.
- G4 ?: the figure seen through amber gel is not the real product as it looks; a composite is needed and no `truth_frame` is recorded (G7 would also require one ≤1.5 s).
- G1 PASS ("the whole couple figure stands front-on… both faces visible… the printed couple photo leans on a mug"), G3 PASS (4.0), G5 PASS ("he/her/them"), G6 PASS (maker process = arm A), G9 PASS (F11 hands + act).
- No score. Kill: yes.

### 7 · PFN-FIGURE-H05 (F5 T7/T1, arm B · format)
- G1 PASS (weak): "the closed cream box… 0.3 s: the lid comes up and the figure stands in the charcoal velvet nest" + "Their first photo together, now something she can hold" → a holdable figure from their photo, for her. Frame 1 itself shows only a box with the wordmark; the F5 "concealing state shows what kind of object" spec is met only by the lid text.
- G2 PASS: box shown, not claimed. G3 PASS: 4.5 stakes shows the photo for the comparison; the full likeness answer is the proof beat (9.5). G4 PASS: figure + box ref + cast. G5 PASS: "Their… she" with both on screen. G6 PASS: lid-lift reveal with her (arm B). G9 PASS*: F5 valid; VS0 logged; SU6 "scene, product small" is honest about a 12 cm figure in a medium two-shot.
- S1 = 3: lid lift at 0.3 is a change, but in a "medium two-shot" with box, ribbon and two people the figure's detail is small at phone size.
- S2 = 5: "Their first photo together… she" = relationship + a shared moment.
- S3 = 5: concrete "first photo together" + "does it really look like them".
- S4 = 3: stakes at 4.5 pays only half (the photo); the likeness proof lands at 9.5.
- S5 = 3: 9 words, caption on at 0.4.
- Total 74.

### 8 · PFN-FIGURE-H30 (F2 T5/T3, arm A · format)
- G1 PASS (weak): "PHOTO-1 is tucked into the mirror frame; below it the figure stands front-on (VS1)… 0.3 s: her hand comes in and lifts the figure" + "Her mirror still holds their first-date photo" → a small couple figurine, hers. Figure <1/3 width in a medium shot; likeness not readable at 360 px.
- G2 PASS. G3 PASS: 4.5 stakes answers "why that photo matters". G4 PASS: FIG + PH1 print. G5 PASS: her hand, "their". 
- G6 PASS*: labelled arm A (format = process/giver) but the frame is "Flash-forward (after the gift). Her hand": no making, unwrapping or giving act; the photo→figure origin is carried by juxtaposition only. Selector should check it still reads as the A manipulation against a B card.
- G9 PASS: F2 line legible by 0.5 s over a simple relevant picture; T5 "still holds"; tags match.
- S1 = 3: "her hand comes in and lifts the figure off the dresser" is a small action in a medium still life.
- S2 = 5: "their first-date photo" = relationship + moment.
- S3 = 5: concrete "mirror still holds… first-date photo" + "how it became this".
- S4 = 5: 4.5 stakes pays the photo's meaning; the flashback structure (turn at 6.5) is not a contradiction.
- S5 = 5: 7 words.
- Total 90.

### 9 · PFN-FIGURE-H21 (F6 T2/T3, arm A · format) · G3 FAIL (timing)
- G1 PASS: "a man's hand… holds the printed PHOTO-1 upright… 0.4 s: he slides the photo sideways out of frame, and the figure stands exactly where the couple was" + "Their first-date photo, now standing in his hand" → figurine from their photo; "for whom" is inferred (his hand, their photo), not stated.
- G2 PASS. G3 **FAIL**: paid_by 7.0 > 6.0 s ("who is it for" at the turn). Within backstop.
- G4 PASS: FIG + PH1 print, practical wipe, whole figure. G5 PASS: "his hand" = male forearm. G6 PASS: photo → object transformation (arm A). G7 PASS: truth 0.4, real figure, practical wipe. G9 PASS*: F6/T2/T3 valid; VS1 for base-only at 0 s conflicts with H03's VS0 for the same state (align one); mechanism "—": re-tag; caption on at 0.5 is at the limit.
- S1 = 5: photo slides out at 0.4, figure in the same pose and size (F6 anchor).
- S2 = 5: "Their first-date photo… his hand" = relationship + moment.
- S3 = 5: concrete first-date photo + "is that really them, who is it for"; surprise resolves to relevance via the caption.
- S4 = 3: paid 7.0.
- S5 = 5: 8 words.
- Advisory total 90.

### 10 · PFN-FIGURE-H07 (F4 T4/T2, arm A · mechanism)
- G1 PASS: by "1.0 s hard cut: the real figure, true size, same pose, on the same nightstand beside the framed photo, her hand just setting it down" + "He wanted that hug to last a little longer" → couple figurine, hers from him.
- G2 PASS. G3 PASS: 4.5 stakes answers "why does this hug matter". G4 PASS: composited plate 0-1.0 s, real figure from 1.0.
- G6 PASS*: arm A declared on a "mechanism" axis I cannot verify; on the brief's A/B split there is no making or giving act, only giver intent in the caption and her hand at 1.0.
- G7 PASS: FR1 the figure is never altered (the giant base is a stage metaphor, no buyer expects tiny living people); FR2 obvious; FR3 truth 1.0; FR4 the caption is the metaphor; FR7 "people seen at a distance".
- G9 PASS*: F4/T4/T2 valid. "0.4 s: they settle into the photo pose and hold still" is motion ceasing, not an onset; the real event is the cut at 1.0 (ON4). Flag onset_s.
- S1 = 3: "Wide, warm bedroom… People seen at a distance" with a giant lamp and giant frame: tiny people are small at 360 px and the 0.4 s event is a settle; the stop comes at the 1.0 s cut.
- S2 = 3: "He wanted that hug" = relationship, no occasion; "that hug" is unanchored in frame 1.
- S3 = 3: "Why does this hug matter to them?" is a vague what-next.
- S4 = 5: 4.5 stakes pays the hug's meaning with the photo.
- S5 = 3: 9 words.
- Total 70 (at the floor).

### 11 · PFN-FIGURE-H17 (F5 T2/T3, arm B · mechanism)
- G1 PASS: "the whole figure front-on in the centre of frame, standing on an open palm… both faces readable" + "Their favorite hug, now about five inches tall".
- G2 PASS: "about five inches" ≈ F3 12 cm. G3 PASS: 4.0 stakes answers "was it made from them". G4 PASS: figure front view + cast posed as the photo; whole figure, no tighter crop. G5 PASS: "Their" = both on screen by 0.8. G6 PASS: her palm, reveal of the two (arm B). G7 PASS: truth 0.0, nothing impossible. G9 PASS: F5 pull-back from ECU; T2 (the real couple appear in the pose); ON1 honestly tagged as camera move.
- S1 = 3: "the camera pulls back" is a smooth camera move (ON1 "camera drift / push only"); the content surprise lands by 0.8 but there is no still→sudden event.
- S2 = 3: "Their favorite hug" = relationship, no occasion.
- S3 = 5: concrete "favorite hug… five inches tall" + "was it made from them, how close"; resolves to relevance at 0.8.
- S4 = 5: 4.0 stakes shows the photo.
- S5 = 5: 8 words.
- Total 82.

### 12 · PFN-FIGURE-H04 (F9 T1/T3, arm B · mechanism)
- G1 PASS: "she has just lifted the figure out of the tissue and holds it front-on at chest height; he leans in beside her" + "Wait… is that us?" → a figurine of them, hers.
- G2 PASS. G3 PASS: 4.0 stakes answers "from what". G4 PASS. G5 PASS: "us" = the two on screen. G6 PASS: mid-unwrap reaction (arm B). G9 PASS*: F9 scene underway, product present; T1; CT5 4 words; mechanism "—": re-tag; caption at 0.0 precedes her line at 0.3 (minor).
- S1 = 3: "she turns the figure toward him, eyebrows up" in a medium two-shot; two faces but not tight, small action.
- S2 = 3: relationship only, and only visually; the caption alone is generic.
- S3 = 3: "is that us?" is a question with thin concrete detail (4 words).
- S4 = 5: 4.0 stakes answers "from what".
- S5 = 5: 4 words, instant.
- Total 76.

### 13 · PFN-FIGURE-H27 (F11 T7/T1, arm A · format) · G3 FAIL (timing)
- G1 PASS: "PHOTO-1 printed and propped against a mug; the figure stands in front of it, front-on, both legible side by side (VS3)" + "He checked it against their first-date photo again".
- G2 PASS: "Checks, does not make". G3 **FAIL**: paid_by 8.0 > 6.0 s ("what will she do" at the turn). Within backstop.
- G4 PASS*: frame 1 producible; "his fingers turn the figure a few degrees" must stay inside the delivered front view (product lock: no turn if only a front view exists).
- G5 PASS: male forearms, "He… their". G6 PASS: giver checking = process (arm A). G9 PASS: F11 hands + act; VS3 legible side by side.
- S1 = 3: a few-degree nudge on a quiet desk is minimal motion.
- S2 = 5: "their first-date photo" = relationship + moment.
- S3 = 5: concrete "checked it against… again" + "what will she do".
- S4 = 3: paid 8.0.
- S5 = 5: 8 words.
- Advisory total 80.

### 14 · PFN-FIGURE-H11 (F7 T3/T7, arm A · mechanism)
- G1 PASS: "bottom, their figure upright on her open palm, front-on, both faces readable" + "Most couple statues look alike. This one is them."
- G2 PASS: generic unbranded prop, no competitor; the first sentence is category puffery, not a product claim. G3 PASS: 4.0 stakes shows the photo (how it is them). G4 PASS: real prop + figure. G5 PASS: "them" = the figure's couple; her palm. 
- G6 PASS*: arm A on a "mechanism" axis; no making/giving act, product on her palm (receiver side). Flag for the selector.
- G7 PASS: the "theirs" side is the real product at 0.0. G9 PASS: F7 both halves readable; T3; ON3 dim.
- S1 = 3: "the top half dims; the bottom half pushes in slightly" is a soft change, no sudden event.
- S2 = 3: "couple… them" = relationship, no occasion.
- S3 = 5: concrete contrast + "how is this one them" closable by the photo.
- S4 = 5: 4.0 stakes.
- S5 = 3: 9 words in two sentences.
- Total 76.

### 15 · PFN-FIGURE-H26 (F9 T9/T3, arm B · format) · G3 FAIL (timing)
- G1 PASS (weak on direction): "she holds the figure up at his face height, front-on (≥1/3 width)" + "She made him redo the pose to check" → couple figurine of them; who gave whom is not stated.
- G2 PASS: affectionate humour. G3 **FAIL**: paid_by 10.5 > 6.0 s; it sits at the §2a backstop (10.8 s for 18 s). Also a flash-forward ("later that evening") so the body must jump back.
- G4 PASS. G5 PASS: both on screen. G6 PASS*: post-reveal play, reaction-side but not "her opening it". G9 PASS: F9, T9 (he copies the figure's pose).
- S1 = 3: "he puts his arm around her shoulders and copies the figure's pose" in a medium shot; readable gag, no tight face or sudden change.
- S2 = 3: relationship only.
- S3 = 5: concrete "redo the pose to check" + "does the pose really match".
- S4 = 3: paid 10.5.
- S5 = 5: 8 words.
- Advisory total 72.

### 16 · PFN-FIGURE-H24 (F10 T5/T4, arm B · format)
- G1 PASS: "The open cream box is on her lap with the figure upright in the nest, front-on, in the lower third (VS1)" + "One look took her back to that pier" → a figurine, hers; likeness small at <1/3.
- G2 PASS: "eyes wet" is shown, "she cried" not captioned. G3 PASS: 4.5 stakes = the pier photo. G4 PASS. G5 PASS: "her", his arm present. G6 PASS: reaction cold-open (arm B). G9 PASS: F10 face tight + product in frame; T5 "took her back"; PC2 via his arm/shoulder is borderline but a visible relation.
- S1 = 5: "Close on her… her hand goes to her mouth and she starts to laugh, eyes wet" at 0.3 (F10 anchor).
- S2 = 3: "that pier" is a moment cue; the relationship is only visual (his arm), not in the caption.
- S3 = 5: concrete "that pier" + "which pier, what happened, what she holds".
- S4 = 5: 4.5 stakes pays the pier.
- S5 = 5: 8 words.
- Total 92.

### 17 · PFN-FIGURE-H08 (F14 T1/T9, arm B · mechanism)
- G1 PASS: "'Don't open the box till I'm home!!' from contact 'Jake ❤️'; behind the phone, soft, the open box… 0.3 s: she lowers the phone; focus racks to the figure, front-on and sharp" → a figurine in a gift box from her boyfriend, for her.
- G2 PASS: invented character names, no viewer attribute. G3 PASS: 4.0 stakes answers what it is and why via the photo; "will he catch her" has no body beat (scored in S4). G4 PASS: real phone, screen built in scene, figure front view. G5 PASS: her hand; "Jake" off screen. G6 PASS: receiver side (arm B). G8 PASS: "real phone physically in a hand, open thread, no system notification overlay, no fake buttons… no notification sounds". G9 PASS: F14 artefact in scene; T1; T9 (box already open).
- S1 = 5: artefact line "large and readable" at 0.0 plus a focus rack at 0.3 (F14 anchor: line readable ≤0.5 s, 7 words).
- S2 = 3: boyfriend implied by "Jake ❤️", no occasion; the scene speaks to a receiver more than to the giver-buyer.
- S3 = 5: concrete "don't open the box till I'm home" with the box open + "what is it, will he catch her".
- S4 = 3: the body pays "what/why" at 4.0 but never "will he catch her"; the box is already open at 0 s while the turn beat is "she opens it", so the body needs restructuring.
- S5 = 5: 7 words; the phone sits left of frame, which the 4:5 crop (height only) keeps.
- Total 82.

### 18 · PFN-FIGURE-H33 (F8 T4/T3, arm B · format) · G3 FAIL (past backstop)
- G1 PASS: "her hands hold the figure upright at chest height, front-on (≥1/3 width); her face is above it" + "She looked at it, then up at him".
- G2 PASS. G3 **FAIL**: promise "What passes between them next" is paid, by the card's own line, at "13.0 (the hug)"; the 4.5 "meaning" beat (the photo) does not answer what passes between them. 13.0 s is past the §2a backstop (10.8 s), so this is a payoff defect, not only a window technicality.
- G4, G5 ("him" = POV, must appear in the body), G6 (reaction, arm B), G9 (F8 POV, T4) PASS.
- Advisory: S1 = 5 ("her eyes lift… to the camera (to him) and a smile starts" at 0.3, face tight); S2 = 3 (relationship only); S3 = 3 ("what passes between them" is vague); S4 = 1 (the promise outruns the body to 13.0 s); S5 = 5 (8 words). Advisory total 66. Kill: yes (gate, S4 = 1, <70).

### 19 · PFN-FIGURE-H29 (F4 T4/T2, arm A · format)
- G1 PASS: "at 1.0 s the camera pulls back to show the real, painted figure on the table, her hand lifting it, him across the table" + "Their first date, small enough to hold" → couple figurine, hers, him present.
- G2 PASS. G3 PASS: 4.5 stakes answers "who are the tiny two" with the photo. G4 PASS: generated impossible shot "through 07 shot-QA" + the real figure at the truth frame; the white base is shown at true size.
- G5 PASS: "Their" = the couple. G6 PASS*: arm A on the format axis, but no making or giving act; the origin (the first date made literal, then the figure) is a metaphor of process, not a process. Flag for the selector.
- G7 PASS: FR1 the figure itself is never altered (object-alive is a listed F4 sub-variant and no buyer expects it); FR2 "tiny, living version… ~12 cm" is obviously impossible; FR3 truth 1.0; FR4 the caption is the metaphor in 7 words; FR7 "Faces small in frame" but near-human faces in an impossible shot still need the explicit 07 pass the card names; FR10 hold rate must be read as the secondary gate for any F4 arm.
- G9 PASS*: F4/T4/T2 valid. "0.4 s: they settle still into the pose" is motion ceasing; the event is the 1.0 s pull-back (ON1), so ON2 at 0.4 overstates the onset. "it is the only F4 card in the pool" is false (H07 is F4), fine for FR11 (two per pool) but the note should go.
- S1 = 5: "a tiny, living version of the two of them (figure-sized, ~12 cm)… with a coffee mug towering behind them": impossibility legible at once, close framing, low clutter (F4 anchor).
- S2 = 5: "Their first date" = relationship + moment.
- S3 = 5: concrete "first date, small enough to hold" + "who are the tiny two, what is real"; resolves to relevance at 1.0.
- S4 = 5: 4.5 stakes pays who they are and escalates.
- S5 = 5: 7 words, on at 0.5 (the limit).
- Total 100. Flags carried: G6 arm fit, FR7 face QA, FR10 hold-rate gate, onset_s re-tag.

### 20 · PFN-FIGURE-H02 (F10 T7/T4, arm B · format)
- G1 PASS: "her face… mouth open in a disbelieving laugh, holding the figure upright on both palms at chest height, front-on; him beside her" + "All he wanted for Valentine's was that look" → a figurine, hers from him, Valentine's.
- G2 PASS: "reaction is a character's, never captioned as a real customer". G3 PASS: 4.0 stakes shows the photo (what she holds, is it them). G4 PASS. G5 PASS: she holds, he beside. G6 PASS: reaction (arm B). G9 PASS: F10 face tight + product in frame; T7 (the look the giver buys); tags match.
- S1 = 5: "her eyes flick from the figure up to him and the laugh breaks" at 0.2, close on her face (F10 anchor).
- S2 = 5: "he… for Valentine's… that look" = relationship + occasion; a boyfriend buying for Valentine's recognises it in ≤2 s.
- S3 = 5: concrete "Valentine's… that look" + "what is she holding, is it them".
- S4 = 5: 4.0 stakes.
- S5 = 5: 8 words (two lines on 9:16).
- Total 100.

## Judge-level flags for the Producer
- Re-tag (G9, not quality): H03 ON4→ON2; H03/H21 VS0 vs VS1 for "base edge only"; H07/H29 onset_s (settle, not onset); mechanism "—" on H12, H03, H21, H04, H07, H29; H29 "only F4 card" note.
- Arm-fit flags (G6 passed with note): H30, H07, H11, H29 carry no making/giving act for arm A; H26 is post-reveal for arm B.
- F4 cards (H07, H29): FR10 applies; pre-register hold rate as the secondary gate and scan comments for "AI/fake".
- Calibration line: **not testable**; no past hook in the ledger has a measured rate. Treat this block as advisory.
