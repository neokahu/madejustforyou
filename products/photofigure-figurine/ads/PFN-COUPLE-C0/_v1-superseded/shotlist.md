# PFN-COUPLE-C0 · shot list (role 05, Visual Director) · O1

Test `PFN-COUPLE-C0` · concept `PFN-FIGURE-K01` · written 2026-12-22 · text only, nothing generated, $0.
Inputs: `script.md` (council edits applied; Gate A owner approval still pending), `BRIEF.md`, `CAST.md`, `hooks/03-selection.md`, `council.md`, sibling builds `../PFN-FS-C0/PLAN.md`, `../PFN-DL-C0/PLAN.md`, `../BUILD-LOG.md`, `research/reference/video-team/adapters/README.md` (known model behaviour only).
Companion files: `refs-needed.md` (O2, Gate B list), `briefs.md` (O3).

**Status: BLOCKED at Gate B.** The couple figure (FIG) and the pier photo (PHOTO) do not exist yet; the other session makes them. No frame, still or clip is paid for until FIG and PHOTO exist at ≥1500 px, the reference sheet passes 07 (shot mode) and the owner signs it off. Gate A (script) is also still open.

Shot ids: `CPA-` = arm A only, `CPB-` = arm B only, `CP-` = shared body (frame-identical in both ads from 4.4 s).

---

## 0. Locks used by every shot

### Product lock (FIG), word for word in every frame and clip brief that shows FIG
> **LOCK-FIG:** "the couple figure from the product reference: a small hand-painted resin statue with a matte painted finish, about 12 cm tall, the two of them standing on one plain smooth white round base, his arm around her shoulders and her right hand flat on his chest, shown whole and front-on, never turning into real people"

Plus exactly one size anchor, chosen by context (also word for word):
- **SIZE-HELD:** "held upright on her open palm at chest height, a little shorter than her hand from wrist to fingertips and about half her head height, never flat like a tray"
- **SIZE-FRAME:** "standing beside the framed photo, about two-thirds of the frame's height"
- **SIZE-PRINT:** "standing on the desk, about four-fifths of the height of the upright 4x6 print"

Rules behind it: front view only exists, so every FIG shot is front-on and whole (no orbit, no turn, no shot tighter than the whole figure; the PFN-DL-C0 S1 close-up turned the figure into a real man and dog). No text on the figure or base. Generators draw held products 1.2-1.6x too big, so the held anchor is written small and checked against the head at 2x on every frame.
Size conflict resolved: `BRIEF.md` says "beside an 8x10 frame, about half its height"; the script uses the 4x6 print in a small frame about 18 cm tall at two-thirds. The script wins (the print is 4x6, a 5x7 frame is 17.8 cm, 12/18 = 2/3). Every brief uses SIZE-FRAME.

### Screen geography (keeps FIG front-on without a second view)
- **Coffee table axis:** the camera side is the room entrance. HIM sets FIG facing the entrance (where she will come in). Beats 2a, 2b, 3 shoot from the entrance side, so FIG faces camera. In 4a the camera is on the sofa side (FIG out of frame); in 4b she has turned FIG and the frame around to show HIM, so they face the sofa side camera.
- **Sofa:** HIM always screen-left, HER screen-right (B1a, B1b, 5a, 5b). Same as PHOTO and FIG: HIM viewer-left, HER viewer-right, his left arm around her shoulders, her right hand flat on his chest.
- **Hands from 4b on:** FIG in HER **left** hand (so her right hand is free for his chest in 5b, matching the pose). In 4b her right hand holds the frame.
- **Desk (arm A):** camera on HIM's side of the desk, looking where he looks, so the print and FIG face him and the camera.

### Caption safe zones (1080x1920)
Top strip y 250-470 or lower third y 1300-1520, chosen per shot so no face and no part of FIG (base included) sits under the card. A card that spans two shots keeps one zone, so both shots are composed for it. Every frame brief states the zone and the composition that keeps it clear (FIG base above y 1260 when the card is in the lower third; heads below y 500 when it is in the top strip). 06 confirms by face and figure detection across every frame the card covers.

### Cast (detail in `refs-needed.md`)
HIM (about 28, short dark brown hair, neat short beard, warm olive skin; live: charcoal crew-neck knit sweater) · HER (about 27, shoulder-length wavy auburn hair, light freckles, fair skin; live: dusty-pink cardigan over a white top). Caption pronouns checked: every he/him/his = HIM, she/her = HER, them = both, it = FIG. Both ring fingers bare (they are dating, and the clip model adds wedding rings to couples).

### Emotion by beat (no sighs or breaths in any brief)
A1 quiet pride · B1 disbelieving delight · 2 playful anticipation · 3 light, unaware, a little comic · 4a surprise · 4b recognition · 5a joy rising · 5b warmth, the peak · 6 warm calm.

---

## 1. Shot list (one row per shot)

Durations: A = 2.1 / 2.3 / 1.3 / 1.7 / 2.9 / 1.0 / 1.5 / 2.2 / 2.4 / 2.6 · B = 2.4 / 2.0 / then the same body. No two adjacent shots share a length or a size. Hard cuts throughout.

| shot_id | tc (s) | serves (caption over it) | regime | size / angle | camera_move (one) | source_type | zone |
|---|---|---|---|---|---|---|---|
| CPA-1a | 0.0-2.1 | "He turned her favorite" (0.2-2.1) | energy | CU, over HIM's right shoulder, desk height | **Edit push-in** 1.00→1.08, ease-out, whole shot (generated camera locked); frame-1 motion = his hand | GEN-VIDEO (start frame with FIG + PHOTO), played reversed | top |
| CPA-1b | 2.1-4.4 | "photo of them into this." (2.1-4.3) | stability | MS, beside HIM at desk height, slightly lower | **Edit lateral slide** right→left, 4% of width, linear, ends with FIG and print centred | STILL+MOVE | lower |
| CPB-1a | 0.0-2.4 | "All he wanted for Valentine's / was that look." (0.2-4.0, card 1/2) | energy | CU two-shot, frontal, eye level | **Edit push-in** 1.00→1.06, ease-out, from frame 1 (generated camera locked, held product); frame-1 motion = her eye flick at 0.2 s | GEN-VIDEO (start frame with FIG + cast) | lower |
| CPB-1b | 2.4-4.4 | same card (2/2) | energy | MS two-shot, frontal, on axis (cut out on her head turn) | **Edit pull-back** 1.06→1.00, ease-in-out (generated camera locked, held product) | GEN-VIDEO | lower |
| CP-2a | 4.4-5.7 | "He set it by / their first-date photo." (4.5-7.4, card 1/2) | energy | WS, high angle (standing eye height looking down), from the entrance side | **Edit lateral slide** left→right, 5% of width, ease-out (generated camera locked, product in hand) | GEN-VIDEO | top |
| CP-2b | 5.7-7.4 | same card (2/2) | stability | CU tabletop, table height, from the entrance side | **Edit push-in** 1.00→1.06 toward the gap between FIG and the frame, linear | STILL+MOVE | top |
| CP-3 | 7.4-10.3 | "She reached right past it / at first." | energy | MS, over HER right shoulder, seated-eye height, from the entrance side | **In-camera slow handheld follow-in** behind her, about half a metre, ends with FIG, mugs and HIM all in view (FIG on the table, not held) | GEN-VIDEO | top |
| CP-4a | 10.3-11.3 | "But up close, / it was them." (10.3-12.8, card 1/2) | energy | MCU on HER, from the sofa side, slightly low | **Edit punch-in** 1.00→1.10 over the first 0.4 s, ease-in-out, then hold (no product in frame) | GEN-VIDEO | lower |
| CP-4b | 11.3-12.8 | same card (2/2) | stability | CU on FIG beside the frame, over HIM's left shoulder | **Edit push-in** 1.00→1.06 centred on FIG and the frame, linear | STILL+MOVE | lower |
| CP-5a | 12.8-15.0 | "She pulled him into / their first-date pose." (13.0-15.9, card 1/2) | energy | MS two-shot on the sofa, front, 10-15° off axis to HER side | **Edit lateral slide** right→left, 5% of width, following her pull, ease-in-out (generated camera locked, held product) | GEN-VIDEO | lower |
| CP-5b | 15.0-17.4 | same card to 15.9, then wordless | energy (peak) | MCU two-shot, frontal, the PHOTO's camera position | **Edit pull-back** 1.08→1.00, ease-out, end state = framing that mirrors PHOTO | GEN-VIDEO | lower |
| CP-6 | 17.4-20.0 | "Make one from / your favorite photo." (17.5-20.0) | stability | MS still life, table height, frontal | **Edit push-in** 1.00→1.06, linear, plus a candle-flame luminance flicker mask in the edit | STILL+MOVE + MOTION-GFX (wordmark, CTA) | lower |

Deviations from `script.md` (05 owns how; each is flagged for 04/06, none changes a caption or its timing):
- **D-1. Arm B hook split 2.4 / 2.0** instead of 2.6 / 1.8: hook shots cap at 2.5 s. The card (0.2-4.0) is unchanged.
- **D-2. B1b is a frontal cut-out, not a reverse angle over her shoulder.** Front view only: a reverse angle shows FIG's back or side. The "what" (he grins back, the look is for him, FIG in frame front-on) is kept; she turns her head to him and he grins back, both faces visible.
- **D-3. Beat 2 split into 2a (he sets it, wide) and 2b (the result, close, pier photo legible).** The council asked for a wide opening and a legible photo; one generated shot cannot do both. 2b carries the legible photo for 1.7 s (script asks about 0.6 s).
- **D-4. Beat 2 candles are already lit, not "being lit".** A lighter or match in hand is an extra mechanical action. The earlier-scene cue in arm B comes from the wide high angle, HIM alone, her absence, and the open empty gift box.
- **D-5. Beat 4 split 1.0 / 1.5** (council allowed it). The pick-up is implied by the cut (source rule 5), never shown.
- **D-6. In 4b she shows FIG and the frame to HIM** (turned toward him and the camera). A front-on view of both with her face behind them is only logical if she is presenting them to someone across the table.
- **D-7. In 5b FIG is in her left hand in front of her left shoulder, not "between them".** Her right hand is on his chest (the pose); her left hand cannot cross to the middle naturally.
- Four body shots are under 2.0 s (2a, 2b, 4a, 4b) from the council-approved splits. Cut rate 0.50 cuts/s in arm A (10 shots), 0.50 in arm B: above the provisional ~0.4 benchmark, acceptable for a 20 s story.

---

## 2. Per-shot detail

### CPA-1a · 0.0-2.1 · arm A frame 1
- **serves:** "He turned her favorite" (0.2-2.1). Frame 1 interrupt + the one surprise in the first 2 s: the print drops at 0.4 s and the figure stands where the photo was.
- **size/angle:** CU over HIM's right shoulder, camera just above desk height, looking where he looks.
- **camera_move:** edit push-in 1.00→1.08, ease-out across 2.1 s. Generated camera locked (the clip model reframes and overshoots its own pushes). Frame 1 also moves: the hand lowers the print from 0.4 s.
- **subject + action in space:** HIM seated at his desk, back of his head and right shoulder soft in the bottom-left corner (whole head kept in frame so no body is invented at the edge). His right hand, forearm resting on the desk edge, holds the PHOTO print upright by its bottom edge between thumb and two fingers, about 25 cm in front of FIG, covering FIG except the white base edge. At 0.4 s the hand lowers the print straight down out of the bottom of frame; FIG stands whole, front-on, centred. Emotion: quiet pride (his shoulder relaxes, no face visible).
- **build note:** generated as the reverse action (start frame: FIG whole, print low in his hand; action: he raises the print in front of FIG), played backwards in the edit. Why: the frames the viewer judges first (the 0.5 s truth frame) then come from the start of the clip, where FIG is closest to the reference, and the generator never has to invent FIG from behind a print.
- **story reason for FIG:** he is checking his finished gift against the photo it was made from.
- **source_type:** GEN-VIDEO from a start frame containing FIG and PHOTO (rule 2: product in scene, not read closely; the close read comes in 1b and 4b).
- **refs_required:** R-FIG-FRONT (product) · R-PHOTO (composition: the print's content) · R-HIM views 1-3 (character: shoulder, hair, sweater) · R-SC-DESK (scale: FIG vs the 4x6 print) · R-SET-DESK (light/style).
- **text_to_composite:** none. The print is a photo (no text). Caption is added by 06.
- **continuity:** HIM in charcoal knit sweater, ring finger bare. Desk: warm lamp light from screen-right, source off-screen. Evening. FIG faces HIM and the camera. Same desk and print as 1b.
- **takes:** frame t1 + up to 2 retakes; clip t1 + up to 2 retakes, one variable per retry.
- **acceptance:** the print shows the pier photo (two faces, dusk, pier) at 2x on the frame that opens the ad; if it drifts, frame 1 is replaced by a still of the print-covering state (from the same frame family) and the clip takes over on the drop. FIG at SIZE-PRINT. Five fingers, hand holds by the bottom edge only. No body invented at the bottom-left. Usable window marked; reversed motion reads as a natural lowering.
- **cut in/out:** in = ad start · out = hard cut to 1b.
- **zone:** top strip. The print and FIG sit in y 600-1250, his shoulder in the bottom-left; the top strip is wall and lamp glow.

### CPA-1b · 2.1-4.4
- **serves:** "photo of them into this." The match: the print and FIG side by side show the same two people in the same pose.
- **size/angle:** MS, camera beside HIM at desk height, slightly lower than 1a (scale jump CU→MS, new angle).
- **camera_move:** edit lateral slide right→left, 4% of width, linear; ends with FIG and the print centred.
- **subject + action in space:** the PHOTO print propped upright against a plain pen cup, just left of FIG, both front-on to camera, base and print bottom on the desk. HIM leans in from the right frame edge, face in soft three-quarter profile at the upper right, grinning at the pair; his right hand rests flat on the desk near the pen cup, no contact with FIG. Emotion: quiet pride, a private grin.
- **story reason for FIG:** the hook's claim ("into this") needs the figure beside the photo it came from.
- **source_type:** STILL+MOVE (rule 1: the likeness is read here, product as proof).
- **refs_required:** R-FIG-FRONT (product) · R-PHOTO (composition, the print) · R-HIM views 1-3 (character) · R-SC-DESK (scale) · R-SET-DESK (light).
- **text_to_composite:** none.
- **continuity:** same desk, light from screen-right, same print, same sweater. FIG at SIZE-PRINT.
- **takes:** still t1 + up to 2 retakes.
- **acceptance:** at 2x, FIG's two faces, clothes and pose match the print (his arm around her shoulders, her right hand on his chest); FIG reads as painted resin, not people; HIM's face matches R-HIM; no second figure, no text on the pen cup.
- **cut in/out:** hard cut from 1a (match on the figure position) · hard cut to 2a (time and place jump; the wide high angle carries it).
- **zone:** lower third. FIG and print in y 800-1250 with the base above y 1260; HIM's face upper right y 300-700.

### CPB-1a · 0.0-2.4 · arm B frame 1
- **serves:** card "All he wanted for Valentine's / was that look." (0.2-4.0). Frame-1 interrupt: her disbelieving face; the surprise: at 0.2 s her eyes flick from FIG up to him and the grin breaks wide.
- **size/angle:** CU two-shot, frontal, eye level. HER face dominant screen-right, HIM half in frame screen-left in three-quarter profile watching her.
- **camera_move:** edit push-in 1.00→1.06, ease-out (held product: generated camera locked).
- **subject + action in space:** on the sofa, HER seated, both forearms bent, FIG upright on her two open palms at chest height, held a little out in front of her chest and turned to face the camera as if showing it; her eyes start on FIG, flick up and right-to-left to HIM at 0.2 s, mouth opening into a wide, delighted grin, silent. HIM screen-left, shoulder and face in profile, whole head in frame, smiling at her face, hands out of frame low in his lap. Emotion: disbelieving delight (her), quiet satisfaction (him).
- **story reason for FIG:** she has just opened his gift (flash-forward of beats 4-5a).
- **source_type:** GEN-VIDEO from a start frame with FIG and both cast references (rule 2).
- **refs_required:** R-FIG-FRONT (product) · R-HER views 1-3 (character) · R-HIM views 1-3 (character) · R-SC-HAND (scale: FIG on a palm vs a head) · R-SET-SOFA (light/style).
- **text_to_composite:** none in picture (caption by 06).
- **continuity:** live wardrobe; sofa lamp-lit from screen-left, candles soft in the background; HIM screen-left; both ring fingers bare.
- **takes:** frame t1 + 2; clip t1 + 2.
- **acceptance:** FIG at SIZE-HELD (about half her head height, measured at 2x); front-on through the whole window; her expression change lands by 0.5 s; no invented body at HIM's frame edge; no ring.
- **cut in/out:** in = ad start · out = hard cut on her head turn to 1b.
- **zone:** lower third. Faces y 350-800, FIG y 850-1250, card over her forearms and lap.

### CPB-1b · 2.4-4.4
- **serves:** same card, "was that look" lands here: he grins back at her look.
- **size/angle:** MS two-shot, frontal, on axis (cut out from 1a).
- **camera_move:** edit pull-back 1.06→1.00, ease-in-out (held product: generated camera locked).
- **subject + action in space:** same sofa, both visible waist up. HER head turned toward HIM (screen-left), grin held; FIG still upright on her open palms at chest height, front-on to camera. HIM turned toward her in three-quarter, grinning back, his right arm along the sofa back behind her shoulders (hand not touching FIG). Emotion: shared delight.
- **story reason for FIG:** still in her hands from the same moment.
- **source_type:** GEN-VIDEO (rule 2).
- **refs_required:** R-FIG-FRONT · R-HER 1-3 · R-HIM 1-3 · R-SC-HAND · R-SET-SOFA (the 1a approved frame as composition and light reference).
- **text_to_composite:** none.
- **continuity:** matches 1a exactly (palms, wardrobe, light, sides).
- **takes:** frame t1 + 2 (made from the approved 1a frame as composition reference); clip t1 + 2.
- **acceptance:** FIG same size relative to her head as in 1a (side-by-side check); both faces on-model; FIG never turns.
- **cut in/out:** hard cut in on action (her head turn) · hard cut out to 2a (time jump back to earlier that evening).
- **zone:** lower third (same card as 1a).

### CP-2a · 4.4-5.7 · body starts (frame-identical in both arms from here)
- **serves:** "He set it by / their first-date photo." (card 1/2): he is setting it out.
- **size/angle:** WS, high angle from standing eye height on the entrance side, looking down at the coffee table (a clearly new camera height after B1b's eye-level frontal, so arm B reads the cut as an earlier scene).
- **camera_move:** edit lateral slide left→right, 5% of width, ease-out (product in hand: generated camera locked).
- **subject + action in space:** living room, lamp-lit, three small candles already lit on the side of the table. HIM kneels on the sofa side of the coffee table, facing camera, whole body in frame; FIG upright in his right hand, fingers around the base, lowering it onto the table beside the framed PHOTO, FIG front-on to camera (facing the entrance); his left hand rests on his knee. The open gift box sits on the table edge screen-left, lid off, its velvet nest empty. Sofa behind him, empty. Emotion: playful anticipation (a small smile, eyes on the figure).
- **story reason for FIG:** he is setting up the surprise for her to find.
- **source_type:** GEN-VIDEO (rule 2: product in a wide scene, not read closely).
- **refs_required:** R-FIG-FRONT (product) · R-HIM 1-8 (character, kneeling full body) · R-BOX-OPEN-EMPTY (prop) · R-FRAME-PHOTO (prop: the framed print) · R-SC-TABLE (scale: FIG vs the frame) · R-SET-LIVING (light/style).
- **text_to_composite:** none (lid off and out of view; no wordmark in this shot).
- **continuity:** HIM charcoal sweater; candles lit; window behind dark blue (evening); FIG faces the entrance side; frame on FIG's left as seen from camera, as in 2b, 3 and 6.
- **takes:** frame t1 + 2; clip t1 + 2.
- **acceptance:** FIG at SIZE-FRAME once down; hand holds by the base, five fingers; box nest empty (no second figure inside); no text on box, candles or frame.
- **cut in/out:** hard cut in (scene change) · match on action out: FIG touching down → 2b.
- **zone:** top strip. His head at y 650-850; the top strip is wall and lamp.

### CP-2b · 5.7-7.4
- **serves:** "...by their first-date photo." The pier, the dusk and the couple in the framed print read clearly; FIG stands beside it, the same two people.
- **size/angle:** CU tabletop, camera at table height on the entrance side, frontal.
- **camera_move:** edit push-in 1.00→1.06 toward the gap between FIG and the frame, linear.
- **subject + action in space:** the framed PHOTO (thin light-oak portrait frame, white mat, glass) standing on the coffee table, FIG standing just right of it, both front-on, bases on the table; candles soft and out of focus behind; HIM's knees soft at the far edge of the table, no hands in frame (the placing is over).
- **story reason for FIG:** the result of his setup, and the body-pays shot (03): the photo beside the figure answers both hooks.
- **source_type:** STILL+MOVE (rule 1: product as proof, photo legible).
- **refs_required:** R-FIG-FRONT (product) · R-FRAME-PHOTO (prop) · R-PHOTO (composition: print content) · R-SC-TABLE (scale) · R-SET-LIVING (light).
- **text_to_composite:** none. If the print inside the frame drifts (faces not matching R-PHOTO at 2x) after the image route's retakes, the fallback is a corner-pinned composite of the real PHOTO into the frame opening with a glass sheen layer: a flat print behind glass, not the product, but it is an overlay, so it goes to the owner before use.
- **continuity:** same frame, same table, same candle positions as 2a and 6.
- **takes:** still t1 + 2.
- **acceptance:** at 2x the print shows the PHOTO (both faces, pier rail, dusk sky); FIG at two-thirds of the frame's height (measure); FIG's pose matches the print; FIG is painted resin.
- **cut in/out:** match on action in · hard cut out to 3.
- **zone:** top strip. Frame top at about y 600, FIG and frame in y 600-1300; above is soft room.

### CP-3 · 7.4-10.3
- **serves:** "She reached right past it / at first." She comes in, sets a mug down right beside FIG and passes it without a look.
- **size/angle:** MS over HER right shoulder from the entrance side, camera at seated-eye height.
- **camera_move:** in-camera slow handheld follow-in behind her, about half a metre, ends with FIG, the mugs and HIM all in view. FIG is on the table, not held, so the camera may move in the generation.
- **subject + action in space:** HER walks in from camera position carrying two plain white mugs, one in each hand at waist height, head turned toward HIM on the sofa screen-right, chatting (mouth moving, silent). She bends, sets the mug in her right hand on the table just right of FIG, her hand passing right beside the figure, eyes on HIM the whole time; then straightens and holds the second mug out toward him. FIG and the frame in the mid-ground, front-on, untouched. HIM on the sofa, smiling, eyes on her face, not the table (keeping the secret). Emotion: light, unaware, a little comic.
- **story reason for FIG:** it is where he set it; she misses it.
- **source_type:** GEN-VIDEO (rule 2: product in a medium scene, not read closely).
- **refs_required:** R-HER 1-8 (character: back of head, hair, cardigan) · R-HIM 1-3 (character) · R-FIG-FRONT (product) · R-FRAME-PHOTO (prop) · R-SC-TABLE (scale) · R-SET-LIVING (light).
- **text_to_composite:** none (mugs plain).
- **continuity:** her right hand sets the mug down; dusty-pink cardigan; candles lit; FIG faces camera.
- **takes:** frame t1 + 2; clip t1 + 2 (hands with two mugs are high-risk).
- **acceptance:** muted read "she did not notice": her eyes never drop to FIG on any of ≥5 sampled frames; the mug never touches or hides FIG; FIG stays put and front-on; two mugs, two hands, five fingers each.
- **cut in/out:** hard cut in · hard cut out to 4a (on her stop).
- **zone:** top strip. Her head at the left edge from y 700; HIM's head at y 600-850; the table and FIG below y 1100.

### CP-4a · 10.3-11.3
- **serves:** "But up close," (card 1/2): the double take.
- **size/angle:** MCU on HER, from the sofa side, camera slightly low (reverse of 3, the first time we see her face in the body).
- **camera_move:** edit punch-in 1.00→1.10 over the first 0.4 s, ease-in-out, then hold.
- **subject + action in space:** HER standing at the far side of the table, upper body leaning forward toward camera and down, eyes dropping to the table just below frame, eyebrows lifting, lips parting; both hands come down toward the table below frame. FIG out of frame (her eyeline sells it). Emotion: surprise.
- **story reason for FIG:** n/a (not in frame; implied below frame by her eyeline).
- **source_type:** GEN-VIDEO (rule 4: human emotional beat, from the locked cast set).
- **refs_required:** R-HER 1-3, 7-8 (character, expressions) · R-SET-LIVING (light).
- **text_to_composite:** none.
- **continuity:** candle and lamp warm from screen-left; cardigan; hands empty (mugs set down in 3).
- **takes:** frame t1 + 2; clip t1 + 2.
- **acceptance:** one clear double take inside 1.0 s; no product, no invented object in her hands; face on-model.
- **cut in/out:** hard cut in on her stop · hard cut out to 4b (the pick-up is implied by the cut).
- **zone:** lower third (same card as 4b). Face in y 450-1000 with headroom.

### CP-4b · 11.3-12.8
- **serves:** "it was them." The likeness: same faces, clothes and pose in FIG and PHOTO, side by side.
- **size/angle:** CU on FIG and the frame, over HIM's left shoulder from the sofa.
- **camera_move:** edit push-in 1.00→1.06, linear, centred on FIG and the frame.
- **subject + action in space:** HER across the table holding FIG upright on her open left palm and the frame in her right hand, side by side at chest height, both turned toward HIM and the camera, front-on, FIG to the right of the frame as seen from camera. Her face soft above and behind them, wide delighted grin starting, eyes on HIM. HIM's left shoulder and the edge of his jaw soft in the bottom-left corner (whole head kept implied by the shoulder, no hands). Emotion: recognition turning into delight.
- **story reason for FIG:** she is showing him it is the two of them.
- **source_type:** STILL+MOVE (rule 1: the proof shot, likeness read closely).
- **refs_required:** R-FIG-FRONT (product) · R-FRAME-PHOTO + R-PHOTO (prop, composition) · R-HER 1-3 (character) · R-HIM 1-3 (character, shoulder) · R-SC-HAND and R-SC-TABLE (scale) · R-SET-LIVING (light).
- **text_to_composite:** none (same overlay fallback as 2b for the print, owner-approved only).
- **continuity:** FIG now in her left hand (stays there to the end); frame in her right.
- **takes:** still t1 + 2.
- **acceptance:** FIG at two-thirds of the frame height and about half her head height (both checked); at 2x FIG and print match (faces, his arm, her hand on his chest, navy overshirt, cream sweater); FIG reads as resin; her face soft but on-model.
- **cut in/out:** hard cut in · hard cut out to 5a.
- **zone:** lower third. Her face y 300-650, FIG and frame y 750-1250, HIM's shoulder under the card.

### CP-5a · 12.8-15.0
- **serves:** "She pulled him into" (card 1/2).
- **size/angle:** MS two-shot on the sofa, front, 10-15° off axis toward HER side (keeps FIG front-on).
- **camera_move:** edit lateral slide right→left, 5% of width, ease-in-out, following the pull (held product: generated camera locked).
- **subject + action in space:** HER sits down beside HIM (she screen-right), laughing silently, FIG upright on her left palm at chest height, front-on; her right hand takes a gentle handful of his sweater at the chest and tugs him toward her; he tips toward her, grinning, his left arm rising toward her shoulders. Emotion: joy rising (her), happy surrender (him).
- **story reason for FIG:** she still has it in her hand; it is the reason for the pose.
- **source_type:** GEN-VIDEO (rule 2).
- **refs_required:** R-HER 1-8 · R-HIM 1-8 · R-FIG-FRONT · R-SC-HAND · R-SET-SOFA (the 1a/1b frames as continuity reference for the sofa).
- **text_to_composite:** none.
- **continuity:** sides as B1a; FIG in her left hand; candles behind; a different angle from B1a and B1b (wider, off axis), so arm B never sees the same shot twice.
- **takes:** frame t1 + 2; clip t1 + 2.
- **acceptance:** FIG front-on and the same size through the window; the tug reads as playful; hands complete; no ring.
- **cut in/out:** hard cut in · hard cut out on action (his arm settling) to 5b.
- **zone:** lower third (same card as 5b). Faces y 450-850, FIG y 900-1250.

### CP-5b · 15.0-17.4 · the peak
- **serves:** "their first-date pose." (to 15.9), then wordless to 17.4. The live couple recreates the PHOTO.
- **size/angle:** MCU two-shot, frontal, camera where the PHOTO's camera was (eye level, straight on).
- **camera_move:** edit pull-back 1.08→1.00, ease-out; end state = framing that mirrors the PHOTO.
- **subject + action in space:** seated side by side, HIM screen-left, HER screen-right, heads tilted together; his left arm around her shoulders, his hand resting on her far shoulder; her right hand flat on his chest; FIG upright on her left palm in front of her left shoulder at chest height, front-on. Both laughing toward each other, then both look toward camera for a beat, as in the photo. Emotion: warmth, the peak.
- **story reason for FIG:** the photo, the figure and the couple in one frame; the pose is why she pulled him in.
- **source_type:** GEN-VIDEO (rule 2).
- **refs_required:** R-HIM 1-8 · R-HER 1-8 · R-FIG-FRONT · R-PHOTO (composition: the pose) · R-SC-HAND · R-SET-SOFA.
- **text_to_composite:** none.
- **continuity:** pose matches PHOTO and FIG exactly; live wardrobe (not the photo wardrobe).
- **takes:** frame t1 + 2; clip t1 + 2.
- **acceptance:** the pose reads as the PHOTO side by side at 2x (his arm, her right hand); FIG front-on, SIZE-HELD; at least 1.5 s of usable window (the peak must not be cut short).
- **cut in/out:** hard cut in on action · hard cut out to 6.
- **zone:** lower third. Faces y 400-800, FIG y 850-1250.

### CP-6 · 17.4-20.0 · end card
- **serves:** "Make one from / your favorite photo." Wordmark on the lid.
- **size/angle:** MS still life, table height, frontal.
- **camera_move:** edit push-in 1.00→1.06, linear; candle flames get a gentle luminance flicker mask in the edit.
- **subject + action in space:** the coffee table: FIG front-on, just right of the framed PHOTO; behind them the designed gift box, charcoal base with the empty velvet nest, the cream linen lid standing upright behind the base, lid face to camera, blank; the deep-red ribbon loose beside it; three candles soft at the sides. No people.
- **story reason for FIG:** the offer: this figure, from this photo, in this box.
- **source_type:** STILL+MOVE + MOTION-GFX (rule 1 for the plate, rule 8 for the wordmark and CTA).
- **refs_required:** R-FIG-FRONT · R-FRAME-PHOTO + R-PHOTO · R-BOX-LID-UP (prop) · R-SC-TABLE · R-SET-LIVING (the approved 2b still as composition and light reference).
- **text_to_composite:** Photo Figure wordmark `../inputs/photofigure-italianno-red.svg` (thin master, lid), centred on the lid face, clear space ≥ the capital P's height, multiply-blended so the linen grain shows through, moved with the same push; CTA caption by 06. The generated lid is blank.
- **continuity:** same table, frame and candles as 2b.
- **takes:** still t1 + 2.
- **acceptance:** lid face blank and flat enough for the wordmark; FIG two-thirds of the frame; no generated text anywhere; FIG, frame and lid clear of the caption.
- **cut in/out:** hard cut in · out = end of ad (music resolves on the last frame).
- **zone:** lower third. FIG and frame y 800-1250; lid y 300-750 (the wordmark is not under the card).

---

## 3. O4 · Asset plan and budget (estimate; nothing spent)

| Item | New / reuse | Count | Unit (adapter README) | Est. |
|---|---|---|---|---|
| Gate B reference builds (cast 2 x 8 views, scale plates 3, set plates 3, prop plates 4) | new (built from the other session's PHOTO and FIG) | ~26 images | ~$0.0085 per 2K image | ~$0.25 |
| Gift box reference | reuse `../PFN-FS-C0/frames/BOX-REF-t1.png` (text-free, designed box; logged as reuse) | 1 | $0 | $0 |
| Stage 1 frames and stills | new | 12 | ~$0.0085 | ~$0.10 |
| Stage 2 clips (A1a, B1a, B1b, 2a, 3, 4a, 5a, 5b), 5 s each | new | 8 | ~$0.22 per 5 s | ~$1.75 |
| Expected waste at the gated rate (~27%) | | | | ~$0.55 |
| **Total** | | | | **~$2.65** |

Shared body 4.4-20 s is built once and is byte-identical in both ads (logged reuse inside a controlled test). Order of work: Gate B refs → 07 shot mode → owner sign-off → Stage 1 (all 12 frames and stills, one labelled sheet in shot order, self-check at 2x) → frame gate (producer) → Stage 2 clips from passed frames only → 06.

## 4. O5 · Frame-1 pack and thumbnail
- **Arm A frame 1:** CPA-1a first frame: OTS desk, the pier print upright in his fingers filling the centre, white base edge below it, warm lamp light, no face.
- **Arm B frame 1:** CPB-1a first frame: her disbelieving face, FIG front-on on her palms, HIM in profile at the left.
- The two differ in setting (desk vs sofa), cast in frame (his shoulder vs both faces), framing (OTS CU vs frontal CU two-shot) and colour (lamp amber on wood vs pink cardigan and candlelight): passes the two-of-four rule.
- **Thumbnail still:** a frame from CP-5b at the end of the pull-back (the live pose with FIG front-on in her hand), text-free.

## 5. O6 · Scene ledger
`marketing/facebook-ads/_ledgers/scene-ledger.csv` is empty. Running PFN ads (PFN-DL-C0, PFN-FS-C0) use a workshop, a kitchen counter, a widow and a dad: no setting, cast or framing overlap with this cell. Rows are written when the ad ships, not now.

## 6. Known risks (for 06 and 07)
- Front view only: any shot where FIG turns, or a camera angle more than ~15° off its front, fails. Optional ¾ views from the other session would loosen 5a and B1b.
- Held FIG oversizing (B1a, B1b, 4b, 5a, 5b): measure against her head on every frame, side by side across shots.
- Generated close-ups turning FIG photoreal: no shot is tighter than the whole figure.
- The print inside the frame drifting (2b, 4b, 6): 2x face check; overlay fallback only with owner approval.
- Clip model adds wedding rings: ring fingers bare in every brief; a small ring is S3, a prominent one fails.
- Arm A frame 1 is the most-drifted frame of a reversed clip: frame-1 still fallback planned.
- Arm B flash-forward (C9) and card-2 "it" (C8) are script issues, unchanged here.
