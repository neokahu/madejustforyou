# PFN-COUPLE-C0 · generation briefs (role 05, O3) · tool-agnostic

Written 2026-12-22, text only. Nothing is sent to any tool from this file. Each brief goes through the routed tool's adapter and the generation prompt guard **after Gate B**; the adapter sets word caps, reference indexing and parameters. Template: `research/reference/video-team/role-research/05-visual-director.md` §4.1. Shot timing, zones and acceptance detail: `shotlist.md`. Reference IDs: `refs-needed.md`.

Routing (by the repo's platform rules, applied at adapter time, not here): frames and stills = the image route (start-frame model with references); clips = the video route (image-to-video from the passed frame, FIG front reference as a second image). Every brief is one generative pass; a separately generated product is never composited back in.

## Locks (copied word for word into every brief that shows FIG)

**LOCK-FIG:** "the couple figure from the product reference: a small hand-painted resin statue with a matte painted finish, about 12 cm tall, the two of them standing on one plain smooth white round base, his arm around her shoulders and her right hand flat on his chest, shown whole and front-on, never turning into real people"

**SIZE-HELD:** "held upright on her open palm at chest height, a little shorter than her hand from wrist to fingertips and about half her head height, never flat like a tray"
**SIZE-FRAME:** "standing beside the framed photo, about two-thirds of the frame's height"
**SIZE-PRINT:** "standing on the desk, about four-fifths of the height of the upright 4x6 print"

**HIM** := short dark brown hair · neat short beard · warm olive skin (live: charcoal crew-neck knit sweater). **HER** := shoulder-length wavy auburn hair · light freckles · fair skin (live: dusty-pink cardigan over a white top). Referenced subjects are named by label only; the references carry the rest.
**Standing constraints** (in every brief with people): both ring fingers bare · five fingers on every visible hand · whole heads in frame (no body entering from a frame edge) · no legible text anywhere in frame.
No brief contains sighs, breaths or "breathes out". Silent clips say "silent"; the word "laugh" is replaced by "wide, delighted grin, silent" (the video route's audio moderation trips on "laugh").

---

## CPA-1a · arm A frame 1 · video · energy

**Frame brief (start frame, still)**
- PURPOSE: "He turned her favorite": the pier photo in his hand, the figure it became right behind it. This start frame is the END of the ad shot (the clip is played reversed).
- START STATE: [R-FIG-FRONT → product] · [R-PRINT-LOOSE → composition: the print] · [R-HIM 1-3 → character] · [R-SC-DESK → scale-anchor] · [R-SET-DESK → light/style]
- SUBJECTS: HIM; the print; FIG with LOCK-FIG and SIZE-PRINT.
- FRAMING: CU over HIM's right shoulder, camera just above desk height looking where he looks; back of his head and right shoulder soft in the bottom-left corner, whole head in frame; FIG centred, front-on, in y 600-1250; top strip y 250-470 clear (wall, lamp glow). 9:16, 4:5-safe centre.
- CAMERA: n/a for a still.
- ACTION: his right forearm rests on the desk edge; his right hand holds the 4x6 print low at the desk edge between thumb and two fingers by its bottom edge, the print tilted up toward him, its lower half below frame; FIG stands fully visible behind it.
- SECONDARY: n/a.
- LIGHT: warm desk lamp from screen-right, lamp off-screen; dark window, evening.
- SHOTS: n/a.
- MUST NOT CHANGE: FIG faces the camera, whole, on its white base · the print shows the pier photo (two laughing faces, rail, dusk) · ring finger bare.
- TEXT: no legible text in frame.
- DURATION: n/a.
- DRAFT/FINAL: t1 + up to 2 retakes · 2K · variable changed per retry logged.
- ACCEPTANCE: FIG at SIZE-PRINT at 2x; FIG on-model vs R-FIG-FRONT; print content matches R-PHOTO; no invented second figure.

**Motion brief (clip, generated forward, reversed in the edit)**
- CAMERA: locked tripod; keep the starting framing with the whole figure in view. (The push is added in the edit: 1.00→1.08 ease-out.)
- ACTION: Shot 1: after a short pause, his right hand raises the print straight up and holds it upright about 25 cm in front of the figure, covering it except the white base edge, then holds still. His shoulder stays relaxed; only his forearm and hand move.
- SECONDARY: lamp light steady.
- MUST NOT CHANGE: LOCK-FIG; the figure does not move or turn; the print stays the pier photo; the hand holds the print by its bottom edge only.
- DURATION: generate 5 s; edit window ≈ 2.1 s reversed so the drop lands at 0.4 s.
- DRAFT/FINAL: t1 + up to 2 retakes, one variable per retry.
- ACCEPTANCE: reversed, the lowering reads natural; the opening frame (generated end) shows the pier photo at 2x, else use the frame-1 still fallback; no body invented at the frame edge.

## CPA-1b · arm A · still · stability

**Frame brief (still)**
- PURPOSE: "photo of them into this.": the print and the figure side by side, the same two people in the same pose.
- START STATE: [R-FIG-FRONT → product] · [R-PRINT-LOOSE → composition] · [R-HIM 1-3 → character] · [R-SC-DESK → scale-anchor] · [approved CPA-1a frame → light/style]
- SUBJECTS: HIM; the print; FIG with LOCK-FIG and SIZE-PRINT.
- FRAMING: MS beside HIM at desk height, slightly lower than 1a; the print propped upright against a plain pen cup just left of FIG, both front-on, centred in y 800-1250, base above y 1260; HIM's face upper right y 300-700; lower third clear.
- CAMERA (edit): lateral slide right→left, 4% of width, linear, ending with FIG and print centred.
- ACTION: HIM leans in from the right edge, face in soft three-quarter profile, a private grin, eyes on the figure; his right hand flat on the desk near the pen cup, not touching the figure.
- SECONDARY: n/a.
- LIGHT: same lamp from screen-right, off-screen.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG; figure and print poses match (his arm around her shoulders, her right hand on his chest); ring finger bare; pen cup plain.
- TEXT: no legible text in frame.
- DURATION: edit window 2.3 s.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: likeness at 2x figure vs print; resin look; HIM on-model.

## CPB-1a · arm B frame 1 · video · energy

**Frame brief (start frame)**
- PURPOSE: card "All he wanted for Valentine's was that look": her disbelieving delight, the figure in her hands, him watching her.
- START STATE: [R-FIG-FRONT → product] · [R-HER 1-3, 7 → character] · [R-HIM 1-3 → character] · [R-SC-HAND → scale-anchor] · [R-SET-SOFA → light/style]
- SUBJECTS: HER; HIM; FIG with LOCK-FIG and SIZE-HELD.
- FRAMING: CU two-shot, frontal, eye level; HER screen-right, face dominant; HIM screen-left in three-quarter profile, whole head in frame; faces y 350-800; FIG y 850-1250; lower third clear (her forearms and lap).
- CAMERA: n/a for a still.
- ACTION: HER seated on the sofa, forearms bent, FIG upright on her two open palms a little in front of her chest, turned to face the camera; eyes on the figure, lips just parting. HIM's hands low in his lap, out of frame; he smiles at her face.
- SECONDARY: candles soft in the background.
- LIGHT: warm lamp from screen-left, off-screen; candlelight glow behind.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG, SIZE-HELD; both ring fingers bare; HIM screen-left.
- TEXT: no legible text in frame.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: figure about half her head height, measured; front-on; both faces on-model.

**Motion brief (clip)**
- CAMERA: locked tripod; keep the starting framing with the whole figure in view. (Push 1.00→1.06 ease-out added in the edit.)
- ACTION: Shot 1: right away her eyes lift from the figure to him and her mouth opens into a wide, delighted grin, silent; her palms stay still under the figure. He keeps smiling at her face, a small nod.
- SECONDARY: candle flames flicker.
- MUST NOT CHANGE: LOCK-FIG; the figure stays upright, front-on and the same size; her hands stay open under it; silent.
- DURATION: generate 5 s; edit window 2.4 s from the start.
- DRAFT/FINAL: t1 + up to 2, one variable per retry.
- ACCEPTANCE: expression change lands by 0.5 s; figure size constant on ≥5 frames; no ring.

## CPB-1b · arm B · video · energy

**Frame brief (start frame)**
- PURPOSE: same card, "was that look": he grins back at her.
- START STATE: [approved CPB-1a frame → composition + light] · [R-FIG-FRONT → product] · [R-HER 1-3 → character] · [R-HIM 1-3 → character] · [R-SC-HAND → scale-anchor]
- SUBJECTS: HER; HIM; FIG with LOCK-FIG and SIZE-HELD.
- FRAMING: MS two-shot, frontal, on the same axis as 1a, both waist up; faces y 450-800; FIG y 900-1250; lower third clear.
- CAMERA: n/a for a still.
- ACTION: HER head turned toward HIM, grin held; FIG upright on her open palms at chest height, front-on to camera. HIM turned toward her in three-quarter, grinning back, his right arm along the sofa back behind her shoulders, hand not touching the figure.
- SECONDARY: candles soft behind.
- LIGHT: as 1a.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG, SIZE-HELD (same size relative to her head as 1a); both ring fingers bare; sides as 1a.
- TEXT: no legible text in frame.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: side-by-side with 1a: same figure size, same wardrobe and light.

**Motion brief (clip)**
- CAMERA: locked tripod; keep the starting framing with the whole figure in view. (Pull-back 1.06→1.00 ease-in-out added in the edit.)
- ACTION: Shot 1: they hold each other's gaze; his grin widens and he gives a small happy shake of the head; her shoulders lift once with a silent giggle; her palms stay still under the figure.
- SECONDARY: candle flames flicker.
- MUST NOT CHANGE: LOCK-FIG; figure front-on and still; silent.
- DURATION: generate 5 s; edit window 2.0 s.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: both faces on-model across ≥5 frames; figure unchanged.

## CP-2a · body · video · energy

**Frame brief (start frame)**
- PURPOSE: "He set it by": earlier that evening, he sets the figure out by the framed photo.
- START STATE: [R-SET-LIVING (entrance side) → light/style] · [R-HIM 4-6 → character] · [R-FIG-FRONT → product] · [R-FRAME-PHOTO → prop] · [R-BOX-OPEN-EMPTY → prop] · [R-SC-TABLE → scale-anchor]
- SUBJECTS: HIM; FIG with LOCK-FIG and SIZE-FRAME (once down); the framed print; the open box.
- FRAMING: WS, high angle from standing eye height on the entrance side, looking down at the coffee table; HIM whole body, kneeling on the far side of the table facing camera, head y 650-850; table y 1000-1500; top strip clear.
- CAMERA: n/a for a still.
- ACTION: his right hand holds the figure upright by its base, about 5 cm above the table, just right of the framed print, the figure facing the camera; his left hand rests on his left knee; small smile, eyes on the figure. The open box at the table's left edge, lid off, velvet nest empty.
- SECONDARY: three small candles already lit at the table side.
- LIGHT: warm lamp from screen-left, off-screen; candlelight; window dark blue.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG; the box nest is empty; ring finger bare; no text on box, candles or frame.
- TEXT: no legible text in frame.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: whole body in frame; figure in proportion to the frame (two-thirds once down); empty nest.

**Motion brief (clip)**
- CAMERA: locked tripod; keep the starting framing with the whole figure in view. (Lateral slide added in the edit.)
- ACTION: Shot 1: he lowers the figure the last few centimetres and sets it down beside the framed print, nudges it straight with his fingertips on the base, then takes his hand back to his knee and smiles at it.
- SECONDARY: candle flames flicker.
- MUST NOT CHANGE: LOCK-FIG; the figure stays facing the camera, upright, never lifted again; his hand touches only the base.
- DURATION: generate 5 s; edit window 1.3 s ending as the figure touches down (match cut to 2b).
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: touch-down inside the window; five fingers; no second figure.

## CP-2b · body · still · stability

**Frame brief (still)**
- PURPOSE: "...by their first-date photo.": the pier photo legible, the figure beside it, the same two people.
- START STATE: [R-FRAME-PHOTO → prop] · [R-PHOTO → composition: print content] · [R-FIG-FRONT → product] · [R-SC-TABLE → scale-anchor] · [approved CP-2a frame → light/style]
- SUBJECTS: the framed print; FIG with LOCK-FIG and SIZE-FRAME.
- FRAMING: CU tabletop, camera at table height on the entrance side, frontal; frame and figure in y 600-1300, figure just right of the frame; top strip clear (soft room).
- CAMERA (edit): push-in 1.00→1.06 toward the gap between figure and frame, linear.
- ACTION: none: the placing is over; HIM's knees soft at the far table edge, no hands in frame.
- SECONDARY: candles soft and out of focus behind (the edit adds no flicker here).
- LIGHT: warm lamp from screen-left, off-screen; candle glow.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG; the print shows the pier photo (both faces, rail, dusk); thin light-oak frame, white mat.
- TEXT: no legible text in frame.
- DURATION: edit window 1.7 s.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: print faces match R-PHOTO at 2x (overlay fallback only with owner approval); figure height = 2/3 of the frame, measured.

## CP-3 · body · video · energy

**Frame brief (start frame)**
- PURPOSE: "She reached right past it at first.": she comes in, eyes on him, and misses the figure.
- START STATE: [R-SET-LIVING (entrance side) → light/style] · [R-HER 4, 6 → character] · [R-HIM 1-3 → character] · [approved CP-2b still → composition: figure and frame on the table] · [R-FIG-FRONT → product] · [R-SC-TABLE → scale-anchor]
- SUBJECTS: HER (from behind); HIM; FIG with LOCK-FIG and SIZE-FRAME; the framed print; two plain white mugs.
- FRAMING: MS over HER right shoulder, seated-eye height, entrance side; her head and shoulder at the left edge from y 700; HIM on the sofa screen-right, head y 600-850; table with figure and frame below y 1100; top strip clear.
- CAMERA: n/a for a still.
- ACTION: HER stepping in, a plain white mug in each hand at waist height, head turned toward HIM, mouth mid-word; HIM on the sofa smiling at her face.
- SECONDARY: candles lit.
- LIGHT: as 2a.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG; mugs plain; both ring fingers bare.
- TEXT: no legible text in frame.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: figure front-on, two-thirds of the frame; two mugs, two hands.

**Motion brief (clip)**
- CAMERA: Shot 1: slow handheld follow-in behind her, about half a metre, ending with the figure, the mugs and him all in view; keep the whole figure in view.
- ACTION: chatting toward him (silent), she bends and sets the mug in her right hand on the table just right of the figure, her eyes staying on his face; she straightens and holds the second mug out toward him. He smiles at her, eyes on her face.
- SECONDARY: candle flames flicker.
- MUST NOT CHANGE: LOCK-FIG; the figure stays where it is, untouched, front-on; her eyes never drop to the table; the mug never hides the figure; silent.
- DURATION: generate 5 s; edit window 2.9 s.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: on ≥5 frames her gaze is on him; hands complete; figure unchanged.

## CP-4a · body · video · energy

**Frame brief (start frame)**
- PURPOSE: "But up close,": the double take.
- START STATE: [R-SET-LIVING (sofa side) → light/style] · [R-HER 1-3, 7 → character]
- SUBJECTS: HER.
- FRAMING: MCU on HER from the sofa side, camera slightly low; face y 450-1000 with headroom; lower third over her shoulders and cardigan. No figure in frame.
- CAMERA: n/a for a still.
- ACTION: standing at the far side of the table, upper body turning back toward the table, eyes moving down toward it, hands empty at her sides.
- SECONDARY: candles soft behind her.
- LIGHT: warm lamp from screen-left, off-screen.
- SHOTS: n/a.
- MUST NOT CHANGE: hands empty (mugs already set down); ring finger bare.
- TEXT: no legible text in frame.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: face on-model; no object in her hands.

**Motion brief (clip)**
- CAMERA: locked tripod. (Punch-in 1.00→1.10 over 0.4 s added in the edit.)
- ACTION: Shot 1: she stops, eyes drop to the table just below frame, eyebrows lift, lips part, and she leans forward and down toward it, both hands lowering toward the table below frame.
- SECONDARY: n/a.
- MUST NOT CHANGE: no object enters frame; silent.
- DURATION: generate 5 s; edit window 1.0 s around the stop.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: one clear double take inside 1.0 s.

## CP-4b · body · still · stability

**Frame brief (still)**
- PURPOSE: "it was them.": figure and photo side by side, the likeness readable, held up to him.
- START STATE: [R-FIG-FRONT → product] · [R-FRAME-PHOTO + R-PHOTO → prop + composition] · [R-HER 1-3 → character] · [R-HIM 1-3 → character: shoulder] · [R-SC-HAND → scale-anchor] · [R-SC-TABLE → scale-anchor] · [R-SET-LIVING (sofa side) → light/style]
- SUBJECTS: HER; HIM (shoulder only); FIG with LOCK-FIG and SIZE-HELD; the framed print.
- FRAMING: CU over HIM's left shoulder from the sofa; figure and frame side by side at chest height in y 750-1250, figure right of the frame; her face soft above and behind, y 300-650; HIM's shoulder and jaw edge soft in the bottom-left corner under the lower third.
- CAMERA (edit): push-in 1.00→1.06 centred on figure and frame, linear.
- ACTION: she holds the figure upright on her open left palm and the frame in her right hand, both turned toward him and the camera; her face breaking into a wide, delighted grin, eyes on him.
- SECONDARY: n/a.
- LIGHT: warm lamp from screen-left, off-screen; candle glow behind her.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG, SIZE-HELD; figure two-thirds of the frame's height; print shows the pier photo; both ring fingers bare.
- TEXT: no legible text in frame.
- DURATION: edit window 1.5 s.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: likeness at 2x (faces, his arm, her hand on his chest, navy overshirt, cream sweater); resin look; both scale checks pass.

## CP-5a · body · video · energy

**Frame brief (start frame)**
- PURPOSE: "She pulled him into": she pulls him in.
- START STATE: [approved CPB-1a/1b frames → continuity: sofa, light] · [R-HER 4-5 → character] · [R-HIM 4-5 → character] · [R-FIG-FRONT → product] · [R-SC-HAND → scale-anchor]
- SUBJECTS: HER; HIM; FIG with LOCK-FIG and SIZE-HELD.
- FRAMING: MS two-shot on the sofa, front, 10-15° off axis toward HER side; HIM screen-left, HER screen-right; faces y 450-850; figure y 900-1250; lower third clear.
- CAMERA: n/a for a still.
- ACTION: HER just sitting down beside him, wide delighted grin, figure upright on her open left palm at chest height, front-on; her right hand at his chest, fingers around a gentle handful of his sweater; HIM upright, grinning, his left arm starting to rise.
- SECONDARY: candles soft behind.
- LIGHT: warm lamp from screen-left, off-screen.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG, SIZE-HELD; sides; both ring fingers bare.
- TEXT: no legible text in frame.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: a visibly different angle from B1a and B1b; figure size matches 1a side by side.

**Motion brief (clip)**
- CAMERA: locked tripod; keep the starting framing with the whole figure in view. (Lateral slide right→left added in the edit.)
- ACTION: Shot 1: she tugs his sweater gently toward her; he tips toward her, grinning, and his left arm comes around her shoulders; her left palm stays still under the figure. Silent.
- SECONDARY: candle flames flicker.
- MUST NOT CHANGE: LOCK-FIG; the figure stays upright, front-on, the same size; silent.
- DURATION: generate 5 s; edit window 2.2 s.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: playful tug; hands complete; no ring.

## CP-5b · body · video · energy (peak)

**Frame brief (start frame)**
- PURPOSE: "their first-date pose.", then wordless: the live couple becomes the photo.
- START STATE: [R-PHOTO → composition: the pose] · [R-HIM 4-5 → character] · [R-HER 4-5 → character] · [R-FIG-FRONT → product] · [R-SC-HAND → scale-anchor] · [approved CP-5a frame → light/style]
- SUBJECTS: HIM; HER; FIG with LOCK-FIG and SIZE-HELD.
- FRAMING: MCU two-shot, frontal, eye level, framed like the photo; faces y 400-800, figure y 850-1250; lower third clear.
- CAMERA: n/a for a still.
- ACTION: seated side by side, heads tilted together; his left arm around her shoulders, his hand on her far shoulder; her right hand flat on his chest; the figure upright on her open left palm in front of her left shoulder, front-on; both with wide delighted grins toward each other.
- SECONDARY: candles soft behind.
- LIGHT: warm lamp from screen-left, off-screen; candle glow.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG, SIZE-HELD; the pose matches the photo (his left arm, her right hand); live wardrobe; both ring fingers bare.
- TEXT: no legible text in frame.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: pose vs R-PHOTO side by side at 2x.

**Motion brief (clip)**
- CAMERA: locked tripod; keep the starting framing with the whole figure in view. (Pull-back 1.08→1.00 ease-out added in the edit.)
- ACTION: Shot 1: they hold the pose, grinning at each other, then both turn their faces toward the camera together and hold, as in the photo. Silent.
- SECONDARY: candle flames flicker.
- MUST NOT CHANGE: LOCK-FIG; his arm stays around her shoulders and her right hand stays on his chest; the figure stays still and front-on; silent.
- DURATION: generate 5 s; edit window 2.4 s, at least 1.5 s usable.
- DRAFT/FINAL: t1 + up to 2.
- ACCEPTANCE: pose held through the window; faces on-model on ≥5 frames.

## CP-6 · end card · still + motion graphics · stability

**Frame brief (still)**
- PURPOSE: "Make one from your favorite photo.": the figure, the photo it came from, the gift box.
- START STATE: [approved CP-2b still → composition + light] · [R-FIG-FRONT → product] · [R-FRAME-PHOTO + R-PHOTO → prop] · [R-BOX-LID-UP → prop] · [R-SC-TABLE → scale-anchor]
- SUBJECTS: FIG with LOCK-FIG and SIZE-FRAME; the framed print; the designed box.
- FRAMING: MS still life, table height, frontal; figure just right of the frame in y 800-1250; behind them the box base with the empty velvet nest and the cream linen lid standing upright, blank face to camera, in y 300-750; deep-red ribbon loose beside it; candles soft at both sides; lower third clear.
- CAMERA (edit): push-in 1.00→1.06, linear; candle-flame luminance flicker mask in the edit.
- ACTION: none (no people).
- SECONDARY: n/a (flicker added in the edit).
- LIGHT: warm lamp from screen-left, off-screen; candle glow.
- SHOTS: n/a.
- MUST NOT CHANGE: LOCK-FIG; the lid face is blank, flat and evenly lit; nest empty.
- TEXT: none generated. Composited: Photo Figure wordmark from `../inputs/photofigure-italianno-red.svg`, centred on the lid face, clear space ≥ the capital P's height, multiply-blended, moving with the push; CTA caption by 06 in the lower third.
- DURATION: edit window 2.6 s.
- DRAFT/FINAL: t1 + up to 2 · 2K.
- ACCEPTANCE: figure two-thirds of the frame; lid usable for the wordmark; no generated text anywhere.
