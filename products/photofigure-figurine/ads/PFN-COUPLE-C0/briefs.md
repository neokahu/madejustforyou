**v2 (owner feedback 2026-12-22), replaces v1** (v1 kept in `_v1-superseded/briefs.md`).

# PFN-COUPLE-C0 · generation briefs v2 (role 05, O3) · tool-agnostic · plus O4 plan and budget, O5 frame-1 pack

Written 2026-12-22, text only. Nothing here is sent to any tool. After Gate A, the C1/C7/O-3 rulings and Gate B, each brief goes through the routed tool's adapter and the generation prompt guard; the adapter sets word caps, reference indexing and parameters. Template: `role-research/05-visual-director.md` §4.1. Timing, zones, cut types and acceptance detail: `shotlist.md`. Reference IDs: `refs-needed.md`.

Routing class (applied at adapter time from `adapters/README.md`, not here): frames and stills = the image route (start-frame model with references, 2K); clips = the video route (image-to-video from the passed frame, with the product plate as a second image wherever FIG or BOX is in frame). One generative pass per frame; a separately generated product is never composited back in. Two-stage build: Stage 1 all frames and stills → frame gate (producer, at 2x) → Stage 2 clips from passed frames only.

## Locks (copied word for word into every brief that shows FIG or BOX)

**LOCK-FIG:** "the couple figure from the product reference: a small hand-painted resin statue with a matte painted finish, about 12 cm tall, the two of them standing on one plain smooth white round base, his arm around her shoulders and her right hand flat on his chest, shown whole and front-on, never turning into real people"
**SIZE-HELD:** "held upright on her open right palm at chest height, a little shorter than her hand from wrist to fingertips and about half her head height, never flat like a tray"
**SIZE-FRAME:** "beside the small framed photo, about two-thirds of the frame's height"
**SIZE-BOX:** "standing on the velvet floor of the box, a little over half the box's height, its base nearly as wide as the window"
**LOCK-BOX:** "the deep-red rigid window box from the box reference, about 20 cm tall, as tall as her head from chin to crown, an ivory band with a thin gold border across the top left blank, a front flap hinged on its left side and lined in charcoal velvet, a painted-garden back wall and a charcoal velvet floor"
**BOX-CLOSED add-on:** "flap shut, tied with a deep-red satin ribbon that runs round the box below the window, a soft bow at the lower front corner, the ribbon never crossing the window" (option W: "the figure seen front-on through the clear window in the flap"; option T: "the flap solid, the figure hidden").

**HIM** := short dark brown hair · neat short beard · warm olive skin (live: charcoal crew-neck knit sweater). **HER** := shoulder-length wavy auburn hair · light freckles · fair skin (live: dusty-pink cardigan over a white top). Referenced subjects are named by label only; the references carry the rest.
**Standing constraints** (every brief with people): both ring fingers bare · five fingers on every visible hand · whole heads in frame (no body entering from a frame edge) · no legible text anywhere in frame · ivory band blank.
Emotion is written only as face and hand detail. Silent clips say "silent"; joy is written "a wide, delighted smile, silent" or "a wide relieved smile, silent" (the video route's audio moderation trips on the laugh verb).
Every brief names one camera move (or "locked" with the reason) and one action per subject. Prompt word counts are set and logged per job at adapter time (rule: per-job move, route and word count written before any batch).

---

## CPA-1a · arm A frame 1 · video · energy
**Frame (start frame, still)**
- PURPOSE: "The moment he'd hoped for since ordering it." Her moved face, the figure just lifted from his gift, him beside her.
- START STATE: [R-FIG-FRONT → product] · [R-BOX-OPEN-EMPTY → product] · [R-HER 1-3, 7 → character] · [R-HIM 2 → character] · [R-SC-HAND → scale-anchor] · [R-SET-SOFA-FRONT → light/style]
- SUBJECTS: HER; HIM; FIG with LOCK-FIG and SIZE-HELD; BOX with LOCK-BOX, open, empty.
- FRAMING: CU two-shot, eye level, camera front-left of the sofa, three-quarter on her, 85 mm feel, shallow depth. Her crown at y ≥ 500, face y 520-980 in the right two-thirds; FIG y 1100-1480; box top edge, loose ribbon and open flap at the bottom edge y 1650+; his head whole at the left edge, face in soft profile. 9:16, 4:5-safe centre.
- CAMERA: n/a for a still (edit push in the clip).
- ACTION: she holds FIG in her right hand at chest height, turned toward him and the camera; her left hand rises at her chin; her eyes on the figure, wet. He sits turned toward her, a nervous smile.
- SECONDARY: n/a.
- LIGHT: L6: soft warm lamp key at three-quarter from screen-right, lamp off-screen; small catchlights; cool blue-hour window soft behind; 2:1.
- SHOTS: n/a.
- MUST NOT CHANGE: FIG whole, front-on, painted statue, about half her head height · box nest empty · ring fingers bare.
- TEXT: no legible text in frame; band out of frame or blank.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K · one variable per retry, logged.
- ACCEPTANCE: FIG 0.45-0.55 of her chin-to-crown at 2x; on-model vs R-FIG-FRONT; his face reads.

**Motion (clip)**
- CAMERA: locked-off, keep the starting framing with the whole figure in view (push 1.00→1.07 ease-out added in the edit).
- ACTION: Shot 1: her left fingertips come to rest on her lips as her eyes lift up to his face, a small tremble at her chin. He stays still, watching her, a nervous smile.
- SECONDARY: soft lamplight steady.
- MUST NOT CHANGE: LOCK-FIG; the figure stays still and upright in her right hand, the same size against her face; she stays seated.
- DURATION: generate 5 s; edit window 1.9 s (the look lands near the out point).
- DRAFT/FINAL: t1 + up to 2, one variable per retry.
- ACCEPTANCE: ≥5 frames: figure size and painted finish constant; no ring appears; no hand entering from an edge.

## CPA-1b · arm A · video · energy
**Frame**
- PURPOSE: the look was for him: his relief.
- START STATE: [R-HIM 1-3, 7 → character] · [R-HER 6 → character] · [approved CPA-1a frame → light/style]
- SUBJECTS: HIM; HER (back of head and right shoulder only).
- FRAMING: MCU single on HIM over HER right shoulder, eye level; her hair and shoulder soft at the right edge below y 500; his face y 560-950. No figure in frame (D-1).
- CAMERA: n/a.
- ACTION: he sits turned toward her, hands on his knees below frame, a nervous smile, eyes on her face.
- SECONDARY: n/a.
- LIGHT: same lamp key, now on his face from camera-right three-quarter; blue-hour window behind him.
- SHOTS: n/a.
- MUST NOT CHANGE: no object in her visible hand; ring fingers bare; beard shape.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: identity vs R-HIM at 2x.

**Motion**
- CAMERA: locked-off, perfectly still (reason: the reaction is the content).
- ACTION: Shot 1: his nervous smile opens into a wide relieved smile, silent, his eyes staying on her.
- SECONDARY: n/a.
- MUST NOT CHANGE: his hands stay on his knees out of frame; her shoulder stays soft and still.
- DURATION: generate 5 s; edit window 1.5 s.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: smile change inside the first second of the window; identity on ≥5 frames.

## CPB-1a · arm B frame 1 (control) · video · energy
**Frame**
- PURPOSE: "He hoped she'd recognize the two of them." He holds his gift out to her, nervous hope.
- START STATE: [R-BOX-CLOSED → product] · [R-FIG-FRONT → product, option W only] · [R-HIM 1, 7 → character] · [R-SC-BOX-HELD → scale-anchor] · [R-SET-SOFA-HIS → light/style]
- SUBJECTS: HIM; BOX with LOCK-BOX + BOX-CLOSED add-on (variant per C1).
- FRAMING: MS, her POV from the sofa, slightly low, 35 mm feel. His face y 540-880 (crown ≥ y 500); box y 900-1500, front square to the lens. 9:16, 4:5-safe centre.
- CAMERA: n/a.
- ACTION: he sits turned toward her, leaning in, holding the box upright by its sides in both hands at his chest; a nervous hopeful half-smile, eyebrows lifted.
- SECONDARY: n/a.
- LIGHT: L5: warm lamp key from camera-right, lamp off-screen; cool blue-hour window behind him.
- SHOTS: n/a.
- MUST NOT CHANGE: box about as tall as his head from chin to crown · ribbon below the window · option W: figure whole and front-on in the window · ring finger bare.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: box scale vs his head; option W: figure on-model at 2x through the window.

**Motion**
- CAMERA: locked-off, keep the starting framing with the whole box in view (push 1.00→1.07 ease-out in the edit).
- ACTION: Shot 1: he extends the box toward the camera by about a forearm's length, holding it level by its sides; then her hands in dusty-pink cuffs rise from the bottom of the frame and take its lower sides.
- SECONDARY: n/a.
- MUST NOT CHANGE: the box keeps its size against his face; option W: the figure stays still inside; her hands only, from the bottom edge.
- DURATION: generate 5 s; edit window 2.1 s.
- DRAFT/FINAL: t1 + up to 2; if a body grows above her forearms, change approach: her fingertips enter only near the end.
- ACCEPTANCE: ≥5 frames: no invented body; ribbon intact; motion from frame 1.

## CPB-1b · arm B · video · energy
**Frame**
- PURPOSE: the hand-over, his thumb lingering: he cares how she takes it.
- START STATE: [R-BOX-CLOSED → product] · [R-FIG-FRONT → product, option W] · [R-HIM 1, 7 → character] · [R-HER 6, 8 → character] · [approved CPB-1a frame → light/style]
- SUBJECTS: HIM; HER (shoulder, hair, hands); BOX closed.
- FRAMING: MCU on the box and four hands, high over HER right shoulder; his face soft beyond, y 520-820; box mid-frame y 900-1400.
- CAMERA: n/a.
- ACTION: box between them at her chest height; her hands on its lower sides, his on its upper sides.
- SECONDARY: n/a.
- LIGHT: as B1a.
- SHOTS: n/a.
- MUST NOT CHANGE: four hands, five fingers each; box front toward her.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: hands anatomy at 2x; box scale matches B1a.

**Motion**
- CAMERA: locked-off, perfectly still (reason: the hand-over is the action).
- ACTION: Shot 1: his hands slide off the box, his right thumb resting on its top edge a moment longer; she draws the box in toward her lap. His eyes stay on her face, a nervous smile.
- SECONDARY: n/a.
- MUST NOT CHANGE: the box keeps its shape and size; fingers never merge with the box.
- DURATION: generate 5 s; edit window 1.3 s.
- DRAFT/FINAL: best-of-N allowed (rule 5), max 2 retakes per approach, then: her hands already holding, only his hands withdrawing.
- ACCEPTANCE: ≥5 frames, hands at full resolution.

## CP-2 · shared · video · stability
**Frame**
- PURPOSE: "But he was nervous handing her the box."
- START STATE: [R-HIM 2, 5 → character] · [R-HER 3, 5 → character] · [R-BOX-CLOSED → product] · [R-FRAME-PHOTO → composition] · [R-SET-SOFA-FRONT → light/style]
- SUBJECTS: HIM; HER; BOX closed on her lap; PHOTO soft on the coffee table.
- FRAMING: MS two-shot in profile, camera at coffee-table height in front of the sofa; him screen-left facing right, her screen-right facing left, heads y 560-900; PHOTO bottom-left foreground, soft; 35 mm feel.
- CAMERA: n/a.
- ACTION: the box rests on her lap, side to camera; his fingertips just leaving its sides.
- SECONDARY: n/a.
- LIGHT: L5 lamp key screen-right off-screen, blue-hour window behind.
- SHOTS: n/a.
- MUST NOT CHANGE: her head reaches his chin height · ring fingers bare · PHOTO soft and illegible.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: both identities at 2x; box size vs her lap.

**Motion**
- CAMERA: locked-off, perfectly still (reason: observation beat).
- ACTION: Shot 1: he draws his hands back to his knee and rubs it once, his eyes on her face, a nervous hopeful smile; she looks from the box up to his face with a curious half-smile.
- SECONDARY: candlelight flickers softly on the table edge.
- MUST NOT CHANGE: the box stays closed on her lap; both stay seated.
- DURATION: generate 5 s; edit window 3.3 s.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: ≥5 frames; no extra hand on the box.

## CP-3a · shared · video · energy
**Frame**
- PURPOSE: "So she opened it slowly, wondering why": the ribbon, and her glance at his nerves.
- START STATE: [R-HER 1-3, 7 → character] · [R-BOX-BACK → product] · [approved CP-2 frame → light/style]
- SUBJECTS: HER; BOX (plain red back, bow on top).
- FRAMING: MCU, low angle from the coffee table, one lit candle soft in the bottom-left foreground; her face y 560-980, warm wall above; box at the bottom of frame.
- CAMERA: n/a.
- ACTION: her right fingers hold one ribbon end; her eyes on the bow.
- SECONDARY: n/a.
- LIGHT: L5; candle glow on her chin from below-left, soft.
- SHOTS: n/a.
- MUST NOT CHANGE: box back plain red, no window, no figure visible.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: box size vs her head; identity.

**Motion**
- CAMERA: locked-off, perfectly still (reason: hands and face move).
- ACTION: Shot 1: she pulls the ribbon end and the bow slides loose; she glances up to her left toward him with a small curious smile, then back down to the box.
- SECONDARY: the candle flame flickers.
- MUST NOT CHANGE: the ribbon moves as soft fabric, separate from her fingers; the box stays closed.
- DURATION: generate 5 s; edit window 1.4 s.
- DRAFT/FINAL: t1 + up to 2, then change approach: bow already loose, she lifts the ribbon away.
- ACCEPTANCE: ≥5 frames; glance direction screen-left.

## CP-3b · shared · video · energy
**Frame**
- PURPOSE: the gift is a small figure of a couple in its garden nest.
- START STATE: [R-BOX-OPEN-FIG → product] · [R-FIG-FRONT → product] · [R-SC-BOX → scale-anchor] · [R-HER 6, 8 → character] · [approved CP-3a frame → light/style]
- SUBJECTS: BOX with LOCK-BOX on her knees; FIG with LOCK-FIG and SIZE-BOX; HER right hand, hair soft at the right edge.
- FRAMING: CU, high over her right shoulder looking down into the box; box about 45% of frame width, y 700-1300, front toward camera; her hair below y 500.
- CAMERA: n/a.
- ACTION: start state: flap about a quarter open, her right fingertips on its right edge.
- SECONDARY: n/a.
- LIGHT: L5 lamp key from the right off-screen; warm light inside the box on the painted garden.
- SHOTS: n/a.
- MUST NOT CHANGE: FIG whole, front-on, still, painted · band blank · flap hinged on the left.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: FIG at SIZE-BOX and on-model at 2x; FIG ≥ ~20% of frame width.

**Motion**
- CAMERA: locked-off, keep the starting framing with the whole box in view (reason: the flap swing is the movement).
- ACTION: Shot 1: her right hand swings the flap open to the left on its hinge until it lies open beside the box, then her hand moves on toward the open front.
- SECONDARY: n/a.
- MUST NOT CHANGE: LOCK-FIG; the figure stays perfectly still in its nest; the flap stays joined at its left hinge; the box stays the same size.
- DURATION: generate 5 s; edit window 1.5 s.
- DRAFT/FINAL: t1 + up to 2 (product plate as the second image); then change approach: flap already half open.
- ACCEPTANCE: ≥5 frames at 2x: figure faces and paint unchanged, never moving; usable window marked before the hand nears the figure.

## CP-4 · shared · still · stability
- PURPOSE: "It was them, from their first-date photo." The likeness, side by side.
- START STATE: [R-FIG-FRONT → product] · [R-FRAME-PHOTO → composition] · [R-SC-FRAME → scale-anchor] · [R-HER 1, 7 → character] · [approved CP-3b frame → light/style]
- SUBJECTS: FIG with LOCK-FIG and SIZE-FRAME; PHOTO (the pier print in its small frame); HER soft behind.
- FRAMING: CU on FIG and PHOTO, square-on at his eyeline, both front-on, y 880-1420; her face soft behind, y 520-840; 85 mm feel, shallow depth on her.
- CAMERA (edit): push-in 1.00→1.09, ease-in-out over 2.9 s; start centre = frame centre; end centre = midpoint of FIG and PHOTO; crop width 1080→991 px.
- ACTION: FIG upright on her open right palm; the frame held upright in her left hand beside it; her lips parted, eyes on the photo.
- SECONDARY: n/a (still).
- LIGHT: L6 soft three-quarter warm key from screen-right, off-screen; catchlight on the frame glass kept off the print's faces.
- SHOTS: n/a.
- MUST NOT CHANGE: figure and photo show the same pose and sides (him left, his arm around her shoulders, her right hand on his chest) · figure reads painted next to the real photo · ring finger bare.
- TEXT: none generated. Fallback composite: real `couple-photo-pier.png` corner-pinned into the frame glass if the print drifts (PHOTO only; FIG never).
- DURATION: edit window 2.9 s.
- DRAFT/FINAL: t1 + up to 2 · 2K (final at native resolution for the push).
- ACCEPTANCE: likeness legible at phone size; FIG two-thirds of the frame height (±10%).

## CP-5 · shared · video · stability
**Frame**
- PURPOSE: "Eyes filling, she looked up at him."
- START STATE: [R-HER 1-3, 7 → character] · [R-HIM 8 → character] · [R-FIG-FRONT → product] · [R-SC-HAND → scale-anchor] · [approved CP-4 still → light/style]
- SUBJECTS: HER; HIM (ear and left shoulder only, soft); FIG with LOCK-FIG and SIZE-HELD.
- FRAMING: MCU on her over his left shoulder, eye level; his shoulder soft at the left edge; her crown ≥ y 500, face y 520-960; FIG y 1080-1480.
- CAMERA: n/a.
- ACTION: her left fingertips at her lips, eyes wet, looking down at the figure; FIG upright on her right palm at chest height, turned toward him.
- SECONDARY: n/a.
- LIGHT: L6 soft three-quarter key from screen-right, bright catchlights, subtle shadow under the cheekbone.
- SHOTS: n/a.
- MUST NOT CHANGE: FIG same size against her head as in CPA-1a (compare side by side) · ring fingers bare.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: size match with CPA-1a; eyes wet but no tear crossing her hand.

**Motion**
- CAMERA: locked-off, perfectly still (reason: hold the reaction).
- ACTION: Shot 1: her eyes lift from the figure to his face and stay there, brimming, a trembling smile behind her fingertips.
- SECONDARY: n/a.
- MUST NOT CHANGE: the figure stays upright and the same size in her right hand; she stays seated; her hand stays at her lips.
- DURATION: generate 5 s; edit window 3.0 s, chosen so the look lands by edit 14.9 s and holds 6-12 frames.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: ≥5 frames; the look lands in the first ~2 s of the clip.

## CP-6 · shared · video · stability · PEAK
**Frame**
- PURPOSE: wordless peak: the two of them, back in their first-date pose, the figure between them.
- START STATE: [R-HIM 1-5 → character] · [R-HER 1-5 → character] · [R-COUPLE-HEIGHT → character] · [R-FIG-FRONT → product] · [R-SC-HUG → scale-anchor] · [R-PHOTO → composition: the pose] · [R-SET-SOFA-LAMPSIDE → light/style]
- SUBJECTS: HIM; HER; FIG with LOCK-FIG and SIZE-HELD.
- FRAMING: MWS two-shot (generated wide so the edit can pull back from 1.12), frontal three-quarter from screen-right, eye level, 35 mm feel; faces y 560-900; FIG y 1050-1350 in the full frame.
- CAMERA: n/a.
- ACTION: start state: seated on the sofa, she has just begun to lean in toward him; his left arm is rising round her back; her right hand holds FIG upright at his chest.
- SECONDARY: n/a.
- LIGHT: L4 warm joy: warm key from camera-left, soft fill, a thin warm rim on both their hair from behind, 2:1.
- SHOTS: n/a.
- MUST NOT CHANGE: FIG whole, front-on to camera, never squeezed or tipped · both faces visible · ring fingers bare.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: pose sides match PHOTO; FIG size matches CP-5 against her hand.

**Motion**
- CAMERA: locked-off, keep the starting wide framing with both of them and the figure in view (pull-back 1.12→1.00 in the edit).
- ACTION: Shot 1: she leans into him, her cheek coming to rest on his chest, eyes closing, smiling; his left arm wraps her shoulders and draws her close, his cheek settling on her hair, a wide relieved smile, silent. Her right hand rests flat on his chest, holding the figure upright, facing the camera.
- SECONDARY: the warm rim light holds steady.
- MUST NOT CHANGE: LOCK-FIG; the figure stays upright, whole and the same size in her hand; both stay seated.
- DURATION: generate 5 s; edit window 4.0 s.
- DRAFT/FINAL: t1 + up to 2; then change approach: start already in the embrace, his cheek settling is the only action.
- ACCEPTANCE: ≥5 frames: both faces on-model; figure visible and unchanged on every frame.

## CP-7 · shared · still · stability · END CARD
- PURPOSE: "Make one from your favorite photo." The figure in its box, beside the photo it came from.
- START STATE: [R-BOX-OPEN-FIG → product] · [R-FRAME-PHOTO → composition] · [R-SET-TABLE → light/style]
- SUBJECTS: BOX with LOCK-BOX, flap open to the left; FIG with LOCK-FIG and SIZE-BOX; PHOTO in its frame leaning at screen-right; two lit candles low at the left.
- FRAMING: MS still life, table height, front-on; box y 320-1220 centred; lower third y 1300-1520 = table front, clear.
- CAMERA (edit): push-in 1.00→1.04, eased, over 2.5 s, centre on the box window; candle-flame luminance flicker mask.
- ACTION: n/a (still).
- SECONDARY: flicker in the edit only.
- LIGHT: warm lamp from screen-right off-screen plus candle glow; dark room behind.
- SHOTS: n/a.
- MUST NOT CHANGE: the box and figure exactly as R-BOX-OPEN-FIG; band flat, evenly lit and blank.
- TEXT: composited: Photo Figure wordmark (`../inputs/photofigure-italianno-red.svg`, #BE0C1D) centred on the band, clear space ≥ capital P height, matched to the band's plane; CTA card by 06.
- DURATION: edit window 2.5 s.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: FIG on-model at 2x; PHOTO matches R-PHOTO at 2x (corner-pin fallback as CP-4).

---

## O4 · Asset plan and budget (estimate; live prices checked at build time)

| Item | Count | Reuse | Expected spend | Cap (all retakes) |
|---|---|---|---|---|
| Product truth (R-PHOTO, R-FIG-FRONT, box items) | from the other session | n/a | $0 here | $0 |
| Cast views not supplied by the other session, scale plates, sets, props (`refs-needed.md` [REF]) | ~20 images | box reference reused (text-free `BOX-C2-garden.png`); wordmark reused | ~$0.20-0.40 (image route ~$0.008-0.09 each) | ~$1.50 |
| Stage 1 frames and stills | 11 (A1a, A1b, B1a, B1b, 2, 3a, 3b, 4, 5, 6, 7) | none | ~$0.15-1.00 | ~$3.00 |
| Stage 2 clips (5 s each) | 9 (A1a, A1b, B1a, B1b, 2, 3a, 3b, 5, 6) | shared body clips used in both ads | ~$1.60-2.40 (video route ~$0.175 per 4 s) | ~$5.50 |
| Edit (pushes, pull-back, wordmark, captions, flicker) | - | - | $0 | $0 |
| **Total** | | | **~$2-4** | **~$10** |

Waste target: below the gated K04 rate (27%). Every paid job is logged in `marketing/facebook-ads/media-cost-ledger.csv` (test_id, concept, purpose ref/frame/still/clip, keeper/rejected + reason); `python3 scripts/waste_report.py PFN-COUPLE-C0` after each stage; stage timestamps in this cell's `BUILD-LOG.md` (wall-clock and owner-waiting kept apart). Highest-risk shots (best-of-N budgeted): CPB-1b (four hands), CP-3a (ribbon), CP-3b (flap), CP-6 (embrace with the figure).

## O5 · Frame-1 pack and thumbnail
- **Arm A frame 1:** the first frame of CPA-1a (her wet-eyed face, FIG front-on in her right hand, his face in soft profile at the left edge, open box rim below). Must already read "he gave her this figure" muted.
- **Arm B frame 1:** the first frame of CPB-1a (his nervous face above the box held toward the lens; option W: FIG through the flap window).
- **Thumbnail still (one, deliberate):** a settled frame from CP-6 at about 3.0 s of the window: both faces, eyes closed and smiling, FIG front-on between them in the photo's pose. Caption-free.
- Both frame-1s differ from the sibling PFN ads in setting, cast, framing and colour (frame-1 ledger rule).

## O6 · Scene ledger
Written when the ads ship (one row per shot: date · ad_id · concept · shot_id · setting · cast · product presentation · size+move · light · frame1? · file · reuse reason). The shared body is logged as a byte-identical controlled reuse across the two arms; tell the media buyer Meta may group the two ads.
