# MJ4U-ROSE-C0 · 02 Hook Critic · judge block, run 3 of 3

Judge: role 02, run 3 (independent session; saw only `02-packet-run3.md`, `BRIEF.md`, `product.json`, the two framework docs and `_ledgers/codebook.csv`; no candidates file, no blind mapping, no other run). Cards judged one at a time in packet order X01 → X50. Scores are 1 / 3 / 5 only; points = weight × score / 5; total /100.

**Input limits recorded**
1. No frame-1 still or labelled MOCK was supplied for any card. S1 and S5 are judged on the `frame1_visual` / `onset_0_5s` text and are provisional until a still exists.
2. No calibration cards are identifiable (every card references one of the six ROSE bodies). See the calibration line at the end.
3. Packet defect: the X03 card table has ten foreign rows appended after its element tags (a self-rejected list, H70–H79). Judged X03 on its own fields only; the overrun is recorded here as a packet formatting defect, not a card defect.

**How I applied the gates**
- G3: PASS when the `paid_by` beat inside the window (≤ 6.0 s) engages the stated promise (answers it, or advances the same question with new information). FAIL when the body leaves the promise idle (cuts to a beat that neither answers nor advances it) until after the window. Partial or late payment that still engages is scored in S4, not failed.
- G6: arm cards must hold the concept's trigger and change format (every arm here is declared `format`); pool / reserve / exploration cards have no arm manipulation to express → recorded n/a.
- G9: a mis-tag is a **RETAG** return to 01, not a quality fail; the card is still scored so the Producer has the number.
- S1 uses the format-specific "5" anchors (F2/F3/F14 line ≤ 8 words readable by 0.5 s; F1/F4/F6 onset legible within 1 s, low clutter; F10/F13 face tight, emotion readable). For other formats: close framing + a legible action onset by 0.5 s = 5; medium framing with drift or small action = 3.
- S4 "5" needs the paying beat to keep the product in frame (anchor text). Bodies whose STAKES beat leaves the product (K21 bin, K01 bus stop, K09 doorway, K10 memory) cap at 3 unless the promise is paid elsewhere inside the window.

---

## Cards

### X01 · K21 · pool
- G1 PASS: frame "the dome in its open gift box (≥1/3 width), an empty dry vase beside it"; caption "William stopped buying Sophia roses this year" → a rose-lamp gift, for a partner.
- G2 PASS: third person; no viewer attribute; no product claim.
- G3 PASS: paid_by 4.0 "the dead stems in the bin, him deflated" answers "why would he stop".
- G4 PASS: "new generation" from the product plate; no legible print or text in frame.
- G5 PASS: "a man's hand lifts the empty vase" = William; Sophia named, not shown.
- G6 n/a (pool). G7 n/a. G8 n/a.
- G9 PASS with note: F2 holds (7-word line is the stimulus, on at 0.2 s). T10 is doubtful: "stopped buying roses" reads to a cold viewer as a surprise fact (T2/T1), not a belief-contradicting claim; 01 to confirm the dissonance intent before the ledger takes T10.
- S1 **5**: "0.3 s: a man's hand lifts the empty vase out of frame"; close, low clutter; line ≤ 8 words by 0.5 s.
- S2 **5**: "stopped buying Sophia roses this year": the Valentine's roses-giver recognises the ritual; non-givers select out.
- S3 **5**: one concrete detail (stopped buying roses) + one closable what-next (why).
- S4 **3**: answered at 4.0 by the bin scene, but the product is absent in that beat.
- S5 **5**: 7 words, on at 0.2 s.
- **Total 90.**

### X02 · K01 · arm B (format)
- G1 PASS: "the dome in Jess's hands, unlit, its curve over the two small printed women (≥1/3 width)"; caption "Four years ago, Maya's umbrella found Jess" → a couple's rose lamp.
- G2 PASS: third person; no claim.
- G3 PASS: 3.5 "the bus stop vignette continues" answers "who were they then".
- G4 PASS: "dome plate + bus-stop set"; print small, not legible.
- G5 PASS: Jess's hands; Maya named.
- G6 PASS: T5 held, F6 vs the A-arm's F9.
- G7 PASS: truth_frame 0.0; "the dissolve acts on the shot, never on what the dome does".
- G8 n/a. G9 PASS: F6 now→then on the same couple; T5 "Four years ago".
- S1 **3**: first event is "her hands tilt it slightly" (drift); the change is a match-dissolve at 0.8 s, smooth, not a still→sudden cut.
- S2 **3**: a couple and a how-we-met, no occasion cue in frame or line.
- S3 **5**: concrete (four years ago, the umbrella) + what happened next.
- S4 **3**: paid at 3.5 by the bus stop, product absent.
- S5 **5**: 7 words.
- **Total 72.**

### X03 · K10 · pool (exploration, F4)
- G1 PASS: "the dome in tissue at true size beside a plate" + "two tiny figures of Paul and Andre ... slow-dance"; caption "Zoe wanted to keep her dads' dance forever" → a gift for her dads.
- G2 PASS: a character's wish, not a product claim; no viewer attribute.
- G3 PASS: 4.0 "young Zoe at the door" shows the dance = "what dance".
- G4 PASS: "the impossible part is only the tiny dancers on the table"; dome from the plate.
- G5 PASS: "her dads" = the two men; Zoe not in frame, named.
- G6 n/a. G7 PASS: FR1 "nothing happens inside or to it"; FR2 fork-tall dancers are obviously impossible; FR3 truth_frame 1.2 s ≤ 1.5. G8 PASS (F4 non-memorial; FR5 n/a). G9 PASS: F4 scale play present; T4 tenderness.
- S1 **5**: "0.3 s: the tiny pair turns in the dance"; impossibility legible well inside 1 s; low clutter (table, plate, dome).
- S2 **5**: "keep her dads' dance": the adult child of long-married parents recognises it; strong self-selection.
- S3 **5**: concrete (the dance) + how she keeps it; surprise resolves to the real dome by 1.2 s.
- S4 **3**: dance shown at 4.0 in the memory, product absent; "how she keeps it" at 8.0.
- S5 **5**: 8 words.
- **Total 90.** (Packet defect noted above.)

### X04 · K21 · arm B (format)
- G1 PASS: "the dome on Sophia's nightstand, unlit (≥1/3 width), three dried red petals"; caption "This year, Sophia's Valentine's rose stayed" → Valentine's rose lamp for a partner.
- G2 PASS: "stayed" is the page's own "everlasting"; no real-rose claim.
- G3 PASS: 4.0 "the dead stems in the bin" answers "stayed, unlike what".
- G4 PASS: "real photo as product reference; new generation".
- G5 PASS: "Sophia's fingers rest on the base at the switch".
- G6 PASS: T2 held; F1 vs the A-arm's F6.
- G7 n/a. G8 n/a. G9 PASS: F1 onset at 0.4 s; T2 via the M5 recipe (framework §4a).
- S1 **5**: "0.4 s: her fingers press the switch, the fairy lights come up softly, the glow catches the dry petals": light onset, close, low clutter.
- S2 **5**: Valentine's + rose + partner's nightstand: the roses-giver recognises it in one line.
- S3 **5**: concrete ("rose stayed") + what-next (unlike what); the surprise is already relevant (petals in frame).
- S4 **3**: paid at 4.0 by the bin, product absent.
- S5 **5**: 6 words.
- **Total 90.**

### X05 · K10 · reserve
- G1 **FAIL**: frame is "close two-shot mid-dance: Paul's forehead resting against Andre's"; the dome is "in its tissue beside the radio (unlit, VS1)" behind them; caption "Paul and Andre have slow-danced here since Zoe was little" names no gift. A cold reader at 3 s sees two men dancing and cannot say what gift is in play.
- G2 PASS. G3 PASS (4.0 young Zoe answers "who Zoe is"). G4 PASS. G5 PASS. G6 n/a. G7 n/a. G8 n/a. G9 PASS.
- **Cut at G1. No score.**

### X06 · K04 · reserve
- G1 PASS: "the dome rises out of tissue, unlit, rose readable" in Nina's hands; caption "Tom banned gifts, but Nina wanted to see his face" → a gift for Tom.
- G2 PASS. G3 PASS: 4.0 "he points at it, mock-stern" = his face doing something.
- G4 PASS: "no readable names". G5 PASS: "Nina's hands (bangles)", "Tom's socked feet", "his" = Tom.
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F11 hands lift the hidden gift; T7 (his face) with T9 colour.
- S1 **5**: "0.2 s: she lifts the dome clear of the tissue and freezes as his feet pass": close hands, legible action onset.
- S2 **5**: "Tom banned gifts": the partner-of-a-gift-banner recognises it instantly.
- S3 **5**: concrete (banned gifts, hidden box) + what-next (his face).
- S4 **5**: next beat (4.0) is his face reacting to the box, product in frame; escalates to the full give-up at 8.0.
- S5 **3**: 10 words; needs about 2.5 s to read.
- **Total 94.**

### X07 · K02 · arm B (format)
- G1 PASS: POV "hands carry the open gift box at chest height, the dome upright inside, Amethyst rose (≥1/3 width)"; Clara "at the kitchen window in her purple scarf"; caption "Ben couldn't wait for Clara to see" → gift for her.
- G2 PASS. G3 PASS: 4.0 "his notes on her glasses, curls and purple" engages "why will it matter to her".
- G4 PASS: Amethyst plate (owner preview pending, Gate 0 ruling 3). G5 PASS: Ben's hands, Clara at distance "by scarf and curls".
- G6 PASS: T7 held; F8 vs the A-arm's F11.
- G7 n/a. G8 n/a. G9 PASS.
- S1 **3**: "a step forward, the box bobs, Clara starts to turn": walking drift, subject at the end of a hallway; no still→sudden change.
- S2 **3**: a couple and a gift, but "couldn't wait for Clara to see" is generic anticipation; no trait or occasion.
- S3 **3**: "see what" is a vague question; no concrete detail in the line.
- S4 **3**: "why it matters" paid at 4.0 with the box on the table; "see what" waits for 12.0.
- S5 **5**: 7 words.
- **Total 66. Kill (< 70).**

### X08 · K09 · arm A (format)
- G1 PASS: "the Holographic dome on the nightstand glows softly, lighting only the sleeping Rae's face"; Kim "in navy scrubs ... fingers still at the lamp's switch"; caption "Kim gets home from night shift just before Rae wakes" → a lamp gift between partners. Marginal: VS1 at medium; the glow carries it.
- G2 PASS. G3 PASS: 4.0 "they pass at the door, one kiss, no time to talk" answers "when these two see each other".
- G4 PASS: Holographic reference pending (ruling 3), stated. G5 PASS: names only.
- G6 PASS: T3 held; F9 vs the B-arm's F2.
- G7 n/a. G8 n/a. G9 PASS: ritual already under way; T3.
- S1 **3**: "Kim straightens and tucks the folded note": small action at medium; glow already on, so no light onset.
- S2 **5**: "home from night shift just before Rae wakes": the opposite-shift couple recognises itself; others select out.
- S3 **5**: concrete (night shift, note) + why the lamp and the note.
- S4 **3**: paid at 4.0 by the doorway pass, product absent.
- S5 **3**: 10 words.
- **Total 74.**

### X09 · K02 · pool
- G1 PASS: "the top of the dome and the Amethyst rose showing (≥1/3 width)" in a gift box; caption "Ben wrote down three things about Clara" → a personalised gift for her.
- G2 PASS. G3 PASS: 4.0 "'red curls' and 'purple' on the note" answers "which three things".
- G4 PASS: "note edit-built". G5 PASS: "a man's hand lifts the lid".
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F5 lid lifts; T1 three things.
- S1 **5**: "0.3 s: a man's hand lifts the lid fully clear": close, legible reveal onset.
- S2 **3**: relationship implied by the names and the gift; no trait or occasion in the line.
- S3 **5**: "three things" is the concrete anchor; which and why is the closable gap.
- S4 **5**: the next beat is the notes themselves with the box on the table; escalates (she turns at 7).
- S5 **5**: 7 words.
- **Total 92.**

### X10 · K02 · arm A (format)
- G1 PASS (marginal): "the open gift box with the dome in front of him (dome <1/3 width)"; Clara "at the window in her purple scarf"; caption "Ben noticed Clara's favorite color first" → a gift about her. The dome is small at medium.
- G2 PASS. G3 PASS: 4.0 "he adds 'red curls'" answers "what else".
- G4 PASS: "note text edit-built". G5 PASS.
- G6 PASS: T7 held; F11 vs the B-arm's F8.
- G7 n/a. G8 n/a. G9 PASS with note: F11 asks for "hands + product ECU, the act legible"; this is a medium with the act small. Still F11 in kind (the personalising act).
- S1 **3**: "Ben glances up at her, then writes one word": medium, small action.
- S2 **5**: "noticed Clara's favorite color first" + her scarf in frame: the noticing partner recognises "my person".
- S3 **5**: concrete (favourite colour) + what else he noticed.
- S4 **5**: next beat adds the next trait, box in frame.
- S5 **5**: 6 words.
- **Total 90.**

### X11 · K04 · arm A (format)
- G1 PASS: Nina "holding the dome upright on her palms at her chest (... unlit, rose and dome clear)"; caption "Tom banned Valentine's gifts, but Nina got him one anyway" → a Valentine's gift for Tom.
- G2 PASS: "got him one" is story, not a purchase/review line.
- G3 PASS: 4.0 "Tom points at it, arms crossed, mock-stern" answers "what happens when Tom sees".
- G4 PASS: "no readable names or note". G5 PASS: "him" = the man in the doorway.
- G6 PASS: T9 held; F13 vs the B-arm's F10.
- G7 n/a. G8 PASS: a story character, no customer endorsement.
- G9 **RETAG check**: F13 is defined as "a person speaks to camera; VO is the carrier; subtitles mandatory". The packet locks "no VO or dialogue"; this is a silent to-camera look. Return to 01 to confirm the tag (an F13-silent sub-variant, or F10/F9 with direct address) so the ledger does not log an F13 that never spoke. Scored below.
- S1 **3**: medium two-shot; "Tom turns his head ... Nina's eyes widen": face not tight at phone size.
- S2 **5**: "banned Valentine's gifts": the gift-banned partner recognises it.
- S3 **5**: concrete (banned, got one anyway) + what happens when he sees.
- S4 **5**: next beat is his reaction with the box in frame, escalating to the grin at 8.0.
- S5 **3**: 10 words.
- **Total 84.**

### X12 · K21 · pool
- G1 PASS: bottom half "the dome on the nightstand, lit, Ruby Red rose"; top "wilted bouquet ... in a kitchen bin"; caption "William's roses never lasted. This one stays" → a lasting rose for a partner.
- G2 PASS: "stays" per the page. G3 PASS: 4.0 "Sophia drops the stems in the bin" answers "who keeps throwing his roses away".
- G4 PASS: "real photo for the dome". G5 PASS: no one on screen.
- G6 n/a. G7 PASS: truth_frame 0.0; "lamp already lit (a later time), never lighting by itself".
- G8 n/a. G9 PASS: F7 split; T7 via M7.
- S1 **3**: "a petal falls off the bouquet": a small onset; two half-frames add clutter at 360 px.
- S2 **5**: dead roses vs the one that stays: the roses-giver recognises it.
- S3 **3**: the line answers itself ("This one stays"); what remains ("who throws them away") is weak.
- S4 **3**: bin scene at 4.0, product absent.
- S5 **3**: 7 words, but a top/bottom split loses height in the 4:5 crop; caption placement competes with two pictures.
- **Total 68. Kill (< 70).**

### X13 · K02 · pool
- G1 PASS: "the dome stands in the box below (<1/3 width), Amethyst rose"; notes "round glasses" and "red curls"; caption "Ben hid this list from Clara" → a personalised gift for her.
- G2 PASS. G3 PASS: 4.0 "he hides the note as she turns" continues the exact action.
- G4 PASS: "note text edit-built and tracked". G5 PASS: "a man's hand".
- G6 n/a. G7 n/a. G8 PASS: "physical artefact in scene, no phone UI or notification".
- G9 PASS: post-it artefact (F14 list); T1 (why hide it).
- S1 **5**: close box lid, "a man's hand presses a third note on"; 6-word line by 0.5 s.
- S2 **3**: names and a list; relationship implied, nothing that filters.
- S3 **5**: concrete (a hidden list of her traits) + why hide it.
- S4 **5**: next beat continues the hiding with the box in frame and escalates (she turns).
- S5 **3**: the caption is 6 words, but frame 1 carries three note lines plus the caption (~11 words of reading); needs > 2 s.
- **Total 86.**

### X14 · K10 · arm A (format)
- G1 PASS: "the dome stands in gathered tissue paper ... unlit, rose and dome clearly visible (about 1/4 width)"; dads "slow-dance by the stove"; caption "Every Valentine's, Zoe catches her dads slow-dancing by the stove" → a Valentine's gift for her dads.
- G2 PASS. G3 PASS: 4.0 "memory: young Zoe at the same door" advances "she has always seen them".
- G4 PASS. G5 PASS: "her dads", "she" = Zoe.
- G6 PASS: T3 held; F8 vs the B-arm's F2.
- G7 n/a. G8 n/a. G9 PASS.
- S1 **3**: "the dads turn slowly in the dance; Andre's face comes round into the light": slow drift, subjects at distance through a door gap.
- S2 **5**: the adult child who has watched their parents' private tenderness recognises it; "her dads" filters.
- S3 **5**: concrete (catches them every Valentine's) + do they know / what is the gift for.
- S4 **3**: memory at 4.0, product absent; the gift at 8.0.
- S5 **3**: 10 words.
- **Total 74.**

### X15 · K09 · pool (exploration)
- G1 PASS: "the unlit Holographic dome outlined by window light on the nightstand, Rae asleep beside it; Kim's scrub-sleeved hand at the switch"; glow at 0.3; caption "Kim switches this on for Rae after every night shift" → a lamp for her partner.
- G2 PASS. G3 PASS: 4.0 doorway pass answers "why every night shift ends like this".
- G4 PASS. G5 PASS.
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F1 light onset at 0.3; T4 tenderness.
- S1 **5**: "0.3 s: the click; a soft glow blooms across Rae's sleeping face": light onset, low clutter.
- S2 **5**: night shift + switching the lamp on for the sleeper: the opposite-shift partner recognises it.
- S3 **5**: concrete (every night shift) + why.
- S4 **3**: doorway at 4.0, product absent.
- S5 **3**: 10 words.
- **Total 84.**

### X16 · K01 · arm B (format)
- G1 PASS: "Jess and Maya, foreheads together beside the lit dome on the nightstand (<1/3 width)"; caption "Jess and Maya started under one umbrella" → a couple's rose lamp.
- G2 PASS. G3 PASS: 3.5 bus stop answers "how did they start".
- G4 PASS. G5 PASS: names only; two women on screen.
- G6 PASS: T5 held; F6 vs the A-arm's F9.
- G7 PASS: truth_frame 0.0; "lamp already lit (switched on in the body at 25 s), never self-lit".
- G8 n/a. G9 PASS: F6 now→then match-cut; T5.
- S1 **5**: faces tight in the glow, "0.8 s match-cut, same framing" = a hard change inside 1 s.
- S2 **3**: couple + how-we-met; no occasion in frame or line.
- S3 **5**: concrete (one umbrella) + how.
- S4 **3**: bus stop at 3.5, product absent.
- S5 **5**: 7 words.
- **Total 82.**

### X17 · K01 · pool
- G1 PASS: bottom "the dome on today's nightstand, the two printed women under its curve"; top "two women under one umbrella"; caption "Jess and Maya still share one umbrella" → a couple's lamp.
- G2 PASS. G3 PASS: 3.5 bus stop. G4 PASS. G5 PASS.
- G6 n/a. G7 PASS: truth_frame 0.0; "metaphor, no product claim". G8 n/a. G9 PASS.
- S1 **3**: "Maya tilts the umbrella over Jess": a modest action in one half of a split; two pictures compete.
- S2 **3**: couple, no occasion.
- S3 **3**: "still share one umbrella" is a metaphor with a vague question behind it.
- S4 **3**: bus stop, product absent.
- S5 **3**: 7 words, but a top/bottom split in 4:5 shrinks both halves.
- **Total 60. Kill (< 70).**

### X18 · K21 · pool
- G1 PASS: "a man's hand sets the dome down on a nightstand among fallen red petals, next to a vase of limp roses (dome ≥1/3 width)"; caption "What to give when roses never last?" → a rose-lamp gift for a partner.
- G2 PASS: question to the giver role, no viewer attribute.
- G3 PASS: 4.0 "Sophia bins the stems, William watches" answers "whose roses".
- G4 PASS. G5 PASS. G6 n/a. G7 n/a. G8 n/a. G9 PASS: F3 question; T3 recognises the giver's situation.
- S1 **5**: "the dome touches down, a petal skitters": close action onset; 7-word line by 0.5 s.
- S2 **5**: "when roses never last": the roses-giver recognises it; non-givers select out.
- S3 **3**: the answer (the dome) is already in frame, so the question closes at once; "whose roses" is vague.
- S4 **3**: bin scene, product absent.
- S5 **5**: 7 words.
- **Total 84.**

### X19 · K21 · arm B (format)
- G1 PASS: "Sophia sits up in bed reaching to the dome on her nightstand (<1/3 width); William beside her"; glow at 0.4; caption "William finally found a rose that stays" → a rose for his partner.
- G2 PASS: "stays" per the page ("everlasting").
- G3 PASS: 4.0 "years of dead roses binned" answers "why finally".
- G4 PASS. G5 PASS: both partners in frame, named.
- G6 PASS: T2 held; F1 vs the A-arm's F6.
- G7 n/a. G8 n/a. G9 PASS: F1 onset at 0.4; T2 via M5.
- S1 **5**: "her hand switches it on; the glow comes up on both faces": light onset legible inside 1 s; dark room, low clutter.
- S2 **5**: "a rose that stays" + the couple in bed: the roses-giver recognises it.
- S3 **5**: concrete ("finally found") + why finally; relevance is immediate (the glowing rose).
- S4 **3**: bin scene at 4.0, product absent.
- S5 **5**: 7 words.
- **Total 90.**

### X20 · K02 · pool
- G1 PASS (marginal): "the dome's top and Amethyst rose still showing above the towel (<1/3 width)"; Ben hiding a box from Clara; caption "Clara walked in at the worst moment" → a gift hidden from her.
- G2 PASS. G3 PASS: 4.0 "he hides the note as she turns; the list is about her" answers "worst moment for what".
- G4 PASS. G5 PASS: "Clara" = the woman walking in.
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F9 mid-scene; T9 affectionate comedy.
- S1 **3**: "the towel lands half over the box; Ben freezes": a real action, but the frame is already in motion (no still→change) and both faces are at medium.
- S2 **5**: being caught hiding a partner's gift: every giver recognises it.
- S3 **5**: concrete (walked in) + for what.
- S4 **5**: next beat continues the hiding with the box in frame.
- S5 **5**: 7 words.
- **Total 90.**

### X21 · K04 · arm B (format)
- G1 PASS: "Nina beside him holds the dome out toward him on both palms (unlit, rose clear)"; caption "Tom said no gifts, so he refused to even look" → a gift for Tom.
- G2 PASS. G3 PASS: 4.0 "he points at the box, the ban restated" advances the same standoff (engages the promise; closes at 8.0).
- G4 PASS. G5 PASS: "he" = Tom on screen.
- G6 PASS: T9 held; F10 vs the A-arm's F13.
- G7 n/a. G8 n/a. G9 PASS: F10 face mid-emotion (stubborn refusal); T9.
- S1 **3**: medium two-shot; "Tom's eyes slide sideways to the dome, then snap away": a micro-action hard to read at 360 px; face not tight.
- S2 **5**: "said no gifts": the gift-banned partner recognises it.
- S3 **5**: concrete (refused to look) + will he give in.
- S4 **3**: paid at 8.0 (he gives up), later than the window; 4.0 only escalates.
- S5 **3**: 10 words.
- **Total 74.**

### X22 · K01 · pool
- G1 PASS: "the open gift box on a table, the dome inside (≥1/3 width)"; caption "What do you give at four years?" → an anniversary gift for a partner.
- G2 PASS: "you" is the giver role; asks, asserts nothing about the viewer.
- G3 PASS: 3.5 "the bus stop: their story starts" engages "why".
- G4 PASS. G5 PASS: "a woman's hand".
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F3 question; T3 occasion recognition.
- S1 **5**: "a woman's hand pulls the ribbon loose": close action onset; 7-word question by 0.5 s.
- S2 **5**: "at four years": the anniversary-giver recognises the moment; others select out.
- S3 **3**: the answer is in frame already; "why this" is vague.
- S4 **3**: bus stop, product absent.
- S5 **5**: 7 words.
- **Total 84.**

### X23 · K01 · pool
- G1 PASS: POV "hands ... hold the open gift box out, the dome inside (≥1/3 width); Jess across the table"; caption "Maya chose this for their fourth anniversary" → anniversary gift for a partner.
- G2 PASS: "chose" is honest for a preset. G3 PASS: 3.5 line one = the bus stop.
- G4 PASS. G5 PASS: "glasses frame edge" matches Maya's cast sheet; names only.
- G6 n/a. G7 n/a. G8 n/a. G9 PASS.
- S1 **3**: "Jess's hands reach in" at medium (SZ3); no still→sudden change.
- S2 **5**: relationship + occasion ("fourth anniversary") stated and shown.
- S3 **3**: "why this" is a weak gap; nothing concrete beyond the occasion.
- S4 **3**: bus stop, product absent.
- S5 **5**: 7 words.
- **Total 74.**

### X24 · K01 · arm A (format)
- G1 PASS: "Jess holds the dome just out of its open gift box ... Maya beside her"; dome ≥1/3; caption "One line took Jess back four years" → a couple's lamp with lines on it.
- G2 PASS: "took her back", not "written for her" (ruling 4).
- G3 PASS: 3.5 bus stop answers "back to what".
- G4 PASS: "no generated legible note text". G5 PASS.
- G6 PASS: T5 held; F9 vs the B-arm's F6.
- G7 n/a. G8 n/a. G9 PASS.
- S1 **3**: "Jess's thumb moves to the first line and stops": a small action at medium.
- S2 **3**: a couple and "four years", no explicit occasion word; weak filter.
- S3 **5**: concrete (one line, four years) + back to what.
- S4 **3**: bus stop, product absent.
- S5 **5**: 7 words.
- **Total 72.**

### X25 · K01 · pool
- G1 PASS (marginal): phone photo "two women squeezed under one umbrella"; "behind the phone, the dome on the nightstand (<1/3 width), unlit"; caption "Jess kept the photo from that day" → a couple's rose lamp. The dome is secondary to the phone.
- G2 PASS. G3 PASS: 3.5 bus stop answers "what day".
- G4 PASS: "screen image edit-built". G5 PASS.
- G6 n/a. G7 n/a. G8 PASS: "physical phone, no notification, badge or app chrome".
- G9 PASS: a familiar artefact in hand; T1.
- S1 **3**: "her thumb steadies the phone and she lowers it toward the dome": smooth movement; the artefact is a picture, not a line that lands by 0.5 s.
- S2 **3**: couple implied by the photo; no occasion; "for whom" is soft.
- S3 **5**: concrete (kept the photo) + what day.
- S4 **3**: bus stop, product absent.
- S5 **5**: 7 words.
- **Total 72.**

### X26 · K02 · arm A (format)
- G1 PASS: "the dome stands in its open gift box (lid off, ≥1/3 width), Amethyst rose, two small printed figures"; "Clara's real round glasses lie folded"; caption "Ben had been noticing things about Clara" → a personalised gift for her.
- G2 PASS. G3 PASS: 4.0 "he adds 'red curls' and 'purple' while watching her" answers "what has he noticed".
- G4 PASS: "note text edit-built (writing-hand overlay proved on one shot first)". G5 PASS: "a man's hand ... his cuff matches the body".
- G6 PASS: T7 held; F11 vs the B-arm's F8.
- G7 n/a. G8 n/a. G9 PASS: F11 hands personalising; T7.
- S1 **5**: "0.3 s: the pen starts writing 'round glasses'": close, legible action onset.
- S2 **3**: names + glasses, no occasion; the filter is soft at this second.
- S3 **5**: concrete (noticing things, the glasses in frame) + what for.
- S4 **5**: next beat adds the next traits with the box in frame; escalates (she turns).
- S5 **5**: 7 words.
- **Total 92.**

### X27 · K02 · arm B (format)
- G1 PASS: POV "hands hold the open gift box out (lid off), the dome inside with its Amethyst rose (≥1/3 width); Clara sits opposite"; caption "Ben had noticed more than Clara knew" → a gift for her.
- G2 PASS. G3 PASS: 4.0 "his list" answers "what had he noticed" (body jumps back to STAKES; the chain holds).
- G4 PASS. G5 PASS.
- G6 PASS: T7 held; F8 vs the A-arm's F11.
- G7 n/a. G8 n/a. G9 PASS.
- S1 **3**: "Clara's hands reach into the box" at medium; no sudden change.
- S2 **3**: couple + a gift; "noticed more than she knew" is generic.
- S3 **3**: the question ("what had he noticed") is vague; no concrete anchor in frame or line.
- S4 **5**: the next beat is the list itself with the box present.
- S5 **5**: 7 words.
- **Total 76.**

### X28 · K21 · arm A (format)
- G1 PASS: "a vase of fresh red roses and the dome (unlit) side by side, both ≥1/3 width"; roses droop over 2.5 s; caption "By Friday, only one rose still stood" → a lasting rose (romantic gift) for a partner. "For whom" inferred from the roses; marginal.
- G2 PASS: "never says real or preserved".
- G3 PASS: 4.0 bin scene engages "why do his roses never make it".
- G4 PASS: "real-photo product plate; time-lapse built in the edit". G5 PASS: no people.
- G6 PASS: T2 held; F6 vs the B-arm's F1.
- G7 PASS: truth_frame 0.0; "the dome's rose stays as it is, nothing added to it": the unchanged rose is what the real product does.
- G8 n/a. G9 PASS: F6 before→after; T2 novelty of the compressed week.
- S1 **5**: "from 0.2 s: a week passes in 2.5 s; daylight swings ... the vase roses droop": the change is legible inside 1 s; two objects, low clutter.
- S2 **3**: roses imply romance, but no relationship or occasion named.
- S3 **5**: concrete (only one still stood by Friday) + why; the surprise resolves to relevance in frame.
- S4 **3**: bin scene, product absent.
- S5 **5**: 7 words.
- **Total 82.**

### X29 · K10 · pool (exploration)
- G1 PASS: "Andre's hands hold the dome, its top and rose already showing above the tissue; Paul leans in"; caption "Zoe's dads found the two of them on this lamp" → a lamp with the couple on it, for her dads.
- G2 PASS. 
- G3 **FAIL**: promise "How her dads react to seeing themselves"; paid_by 4.0 is "why: the dance they thought nobody saw" (the young-Zoe memory), which leaves the reaction idle; the reaction arrives at 10–16 s, well past the ≤ 3 s window.
- G4 PASS. G5 PASS. G6 n/a. G7 n/a. G8 n/a. G9 PASS.
- **Cut at G3. No score.**

### X30 · K09 · arm A (format)
- G1 PASS: ECU "the lit Holographic dome; the dome fills about half the frame; Rae's sleeping face soft behind it"; "navy scrub cuff, hospital ID badge"; caption "After every night shift, Kim leaves Rae a note here" → a lamp between partners.
- G2 PASS: "no claim on how long it stays lit".
- G3 PASS: 4.0 doorway pass answers "why they need them".
- G4 PASS. G5 PASS. G6 PASS: T3 held; F9 vs the B-arm's F2. G7 n/a. G8 n/a. G9 PASS.
- S1 **5**: "the note touches the base and the badge swings out of frame": ECU action onset, product half the frame.
- S2 **5**: night shift + a note at the lamp: the opposite-shift couple recognises it.
- S3 **5**: concrete (every night shift, a note here) + what the notes say.
- S4 **3**: doorway at 4.0, product absent.
- S5 **3**: 10 words.
- **Total 84.**

### X31 · K04 · arm A (format)
- G1 PASS: "the Ruby Red dome stands half out of it, rose and clear acrylic dome readable, unlit (about 1/3 width)" on Nina's lap; caption "Tom made Nina promise no gifts this Valentine's" → a Valentine's gift for Tom, against the promise.
- G2 PASS: "no speech, no first-person or purchase line".
- G3 PASS: 4.0 "Tom behind her points at the box, arms crossed: the ban is real and she is defying it" answers "how will Tom take it".
- G4 PASS: "the real red M&W photo matches rose, dome and pose". G5 PASS: "woman to camera, man behind".
- G6 PASS: T9 held; F13 vs the B-arm's F10.
- G7 n/a. G8 PASS: a story character; no endorsement.
- G9 **RETAG check**: same as X11: F13 requires speech to camera; this is silent direct address with a finger to the lips. Return to 01 to confirm the tag. Scored below.
- S1 **5**: "close-medium ... sly grin, one finger to her lips": the face is the subject and the gesture reads at phone size; glance-and-back at 0.3 s.
- S2 **5**: "promise no gifts this Valentine's": the gift-banned partner recognises it.
- S3 **5**: concrete (the promise, the box on her lap) + how Tom takes it.
- S4 **5**: next beat is Tom's reaction with the box in frame; escalates to the grin at 8.0.
- S5 **5**: 8 words.
- **Total 100.**

### X32 · K09 · reserve
- G1 PASS: "one folded note propped against the lit dome's base ... The Holographic rose glows above it; Rae's sleeping shoulder"; note "Coffee's made. See you Saturday? K"; caption "Kim and Rae haven't been awake together all week" → a lamp between partners.
- G2 PASS: "the note is Kim's own words, not the printed love note".
- G3 PASS: 4.0 doorway pass answers "why notes" and shows who K is.
- G4 PASS: "note text added in the edit". G5 PASS.
- G6 n/a. G7 n/a. G8 PASS: "physical note in scene, no UI".
- G9 PASS: handwritten artefact; T1.
- S1 **5**: ECU lit dome with a 6-word legible note at 0.0; "Kim's fingers let go and the note settles".
- S2 **5**: "haven't been awake together all week": the opposite-shift couple recognises it.
- S3 **5**: concrete (coffee, Saturday, K) + who K is and what happens Saturday.
- S4 **3**: doorway at 4.0, product absent; Saturday at 16–24.
- S5 **3**: 6 words of note at 0.0 plus a 9-word caption at 1.2 s: about 15 words to read before 3 s.
- **Total 84.**

### X33 · K04 · arm B (format)
- G1 PASS: "Nina's hands hold the open box up to him; the dome rises out of it, unlit, rose readable (about 1/3 width)"; caption "Tom said no gifts this year, and he meant it" → a gift for Tom against his ban.
- G2 PASS. G3 PASS: 4.0 "the standoff: he points at the box, she holds it out anyway" advances the same question (closes at 8.0).
- G4 PASS. G5 PASS: "he" = Tom on screen; "Nina's hands are a woman's".
- G6 PASS: T9 held; F10 vs the A-arm's F13.
- G7 n/a. G8 n/a. G9 PASS: F10 close face mid-emotion.
- S1 **5**: "Close on Tom, arms crossed, brows down"; "the corner of his mouth twitches toward a smile and he presses his lips flat": tight face, readable emotion.
- S2 **5**: "said no gifts": the gift-banned partner recognises it.
- S3 **5**: concrete (he meant it, box held up) + will he crack.
- S4 **3**: paid at 8.0, later than the window.
- S5 **3**: 10 words.
- **Total 84.**

### X34 · K09 · arm B (format)
- G1 PASS: top-down "the lit Holographic dome, a small pile of folded notes at its base, Rae's glasses"; caption "On opposite shifts, Kim and Rae talk through notes here" → a lamp between partners on opposite shifts.
- G2 PASS. G3 PASS: 4.0 doorway pass answers "why the notes" (what they say comes at 18–24; engaged, partial).
- G4 PASS. G5 PASS: "a scrub-sleeved hand enters at the frame edge" at 0.5 s.
- G6 PASS: T3 held; F2 vs the A-arm's F9.
- G7 n/a. G8 n/a. G9 PASS: text-led over a still life.
- S1 **3**: F2 anchor needs ≤ 8 words legible by 0.5 s; this is 10 words; the picture is a still life with a push-in until the hand at 0.5.
- S2 **5**: "opposite shifts": recognition and self-selection in one phrase.
- S3 **5**: concrete (a pile of notes) + what they say.
- S4 **3**: doorway at 4.0, product absent; notes read at 18–24.
- S5 **3**: 10 words.
- **Total 74.**

### X35 · K01 · reserve
- G1 PASS: "Jess's hands lift the dome out of its open gift box (≥1/3 width)"; caption "Maya found lines that fit their story" → a couple's lamp with lines.
- G2 PASS: "found lines that fit = a chosen preset" (ruling 4).
- G3 PASS: 3.5 "line one is how they met".
- G4 PASS. G5 PASS. G6 n/a. G7 n/a. G8 n/a. G9 PASS: F5 lift-out; T7.
- S1 **5**: "the dome rises clear of the box": close reveal onset.
- S2 **3**: a couple ("their story"); no occasion.
- S3 **3**: "what story" is vague; no concrete anchor.
- S4 **3**: bus stop, product absent.
- S5 **5**: 7 words.
- **Total 76.**

### X36 · K09 · arm B (format)
- G1 **FAIL**: "Wide from the bedroom door ... the lit dome a small warm point on the nightstand (VS1)"; caption "Opposite shifts mean Kim and Rae barely see each other" names no gift. At phone size a "small warm point" in a wide shot is not identifiable as a rose dome lamp within 3 s; for whom is clear, what gift is not.
- G2 PASS. G3 PASS. G4 PASS. G5 PASS. G6 PASS (T3 held, F2). G7 n/a. G8 n/a. G9 PASS.
- **Cut at G1. No score.**

### X37 · K02 · reserve
- G1 PASS: ECU "Clara's real round glasses set right beside the dome (unlit) ... (≥1/3 width)"; caption "Clara's glasses made it onto the lamp" → a personalised lamp for her.
- G2 PASS: "trait match, never 'from a photo'".
- G3 PASS: 4.0 "Ben writing 'round glasses' while watching her" answers "who put them there, and how did he know".
- G4 PASS with caveat: the dome comes from the Amethyst plate, but the frame depends on "the small printed woman ... reads as round-glasses-and-red-curls at a glance", a model-drawn print detail at ECU that must match a real F2 option (the card itself flags "00A missing input 5"). Producible once the personalizer preview exists and 07 checks the print at 2x; until then the ECU is the risk.
- G5 PASS: "a man's hand sets the glasses down".
- G6 n/a. G7 PASS: truth_frame 0.0; a real object beside the real product; no impossible element.
- G8 n/a. G9 **RETAG check**: the card tags F7 × T3 but its mechanism is M10 (which the framework maps to F11 × T7); the line "made it onto the lamp" drives desire/curiosity (T7/T1), not recognition. Return to 01 to reconcile F/T with M before the ledger logs it. Scored below.
- S1 **5**: ECU, "a man's hand sets the glasses down next to the dome, lenses facing it": action onset, two objects, no clutter.
- S2 **3**: a partner-with-glasses detail; no occasion; weak self-selection.
- S3 **5**: concrete (her glasses, on the lamp) + how did he know.
- S4 **5**: next beat is Ben writing "round glasses" with the box on the table.
- S5 **5**: 7 words.
- **Total 92.**

### X38 · K10 · arm B (format)
- G1 PASS: "the dome stands in its tissue between two plates (unlit, rose and dome sharp, about 1/3 width); behind it, out of focus, the two dads sway"; caption "Paul and Andre slow-dance every Valentine's, and Zoe noticed" → a Valentine's gift for her dads.
- G2 PASS. G3 PASS: 4.0 young Zoe at the door shows "what Zoe noticed".
- G4 PASS. G5 PASS: dads by name; Zoe named.
- G6 PASS: T3 held; F2 vs the A-arm's F8.
- G7 n/a. G8 n/a. G9 PASS.
- S1 **3**: F2 anchor needs ≤ 8 words; this is 9; the rack focus at 0.3 is a soft change, not a still→sudden one.
- S2 **5**: the adult child of still-in-love parents recognises it; "Paul and Andre" + "her dads" filters.
- S3 **5**: concrete (slow-dance every Valentine's) + what she does with it.
- S4 **3**: memory at 4.0, product absent.
- S5 **3**: 9 words.
- **Total 74.**

### X39 · K01 · arm A (format)
- G1 PASS: "Jess's hands hold the dome (≥1/3 width, unlit)"; "Maya's hand enters and rests over Jess's"; caption "It rained the day Jess met Maya" → a couple's lamp.
- G2 PASS. G3 PASS: 3.5 bus stop answers "how did they meet".
- G4 PASS. G5 PASS: "two women's hands, nails and rings from the cast sheets".
- G6 PASS: T5 held; F9 vs the B-arm's F6.
- G7 n/a. G8 n/a. G9 PASS.
- S1 **5**: close hands on the dome; "0.3 s: Maya's hand enters and rests over Jess's": a legible entrance onset on a near-still frame; rain texture, low clutter.
- S2 **3**: a couple; no occasion.
- S3 **5**: concrete (rain, the day they met) + how.
- S4 **3**: bus stop, product absent.
- S5 **5**: 7 words.
- **Total 82.**

### X40 · K21 · arm A (format)
- G1 PASS: "a vase of red roses gone limp, petals on the wood; the dome stands right beside the vase, unlit, Ruby Red rose upright (<1/3 width)"; caption "William's rose stayed past Friday this year" → a lasting rose for a partner (romance from the roses; marginal on "for whom").
- G2 PASS: "'stayed' = the page's 'everlasting', no real-rose claim".
- G3 PASS: 4.0 bin scene answers "what happened to his roses before".
- G4 PASS. G5 PASS: no people.
- G6 PASS: T2 held; F6 vs the B-arm's F1.
- G7 PASS: truth_frame 0.0; the match-cut removes the vase, nothing is done to the dome.
- G8 n/a. G9 PASS: F6 same-spot before→after; T2.
- S1 **5**: "0.4 s: a petal drops from the vase; 0.8 s match-cut on the same framing: vase and petals gone": a hard change inside 1 s; two objects.
- S2 **3**: roses imply romance; no relationship or occasion named.
- S3 **5**: concrete (stayed past Friday this year) + what happened before.
- S4 **3**: bin scene, product absent.
- S5 **5**: 7 words.
- **Total 82.**

### X41 · K02 · pool
- G1 PASS: "the open gift box with the dome (≥1/3 width)" in the foreground; Clara "in her purple scarf, round glasses pushed up into her red curls"; caption "Clara never takes off her purple scarf" → a gift for her (box where she cannot see it).
- G2 PASS: "a habit of the character, never of the viewer".
- G3 PASS: 4.0 "Ben writes 'purple', glancing at her" answers "who noticed, and what did he do with it".
- G4 PASS. G5 PASS: "she" = Clara only.
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F2 line over a simple relevant picture; T3.
- S1 **5**: 7-word line by 0.5 s; Clara laughing at medium with the box large in the foreground; "pushes her glasses up" at 0.3.
- S2 **5**: "never takes off her purple scarf": the partner who knows their person's one signature thing recognises it at once.
- S3 **3**: a concrete detail, but the line leaves nothing explicitly unresolved; the gap (who noticed) is implied only by the box.
- S4 **5**: next beat is Ben writing "purple" with the box in frame.
- S5 **5**: 7 words.
- **Total 94.**

### X42 · K01 · pool
- G1 PASS (marginal): "the dome on a nightstand (≥1/3 width, unlit); a wet folded umbrella"; caption "Jess and Maya's story fit four lines" → a couple's lamp; the romantic reading rests on the rose.
- G2 PASS: "'fit' = the preset fits". G3 PASS: 3.5 line one = the bus stop.
- G4 PASS. G5 PASS: "a woman's hand".
- G6 n/a. G7 n/a. G8 n/a.
- G9 **RETAG check**: tagged T3 primary, but "story fit four lines" works as curiosity (which lines) with recognition only incidental; T1 (listed secondary) is the driver. Return to 01 to confirm. Scored below.
- S1 **5**: 7-word line by 0.5 s over a two-object still life; "a woman's hand sets the umbrella down; a drip runs off it".
- S2 **3**: a couple by name; no occasion.
- S3 **5**: concrete (four lines) + which lines, what story.
- S4 **3**: bus stop, product absent.
- S5 **5**: 7 words.
- **Total 82.**

### X43 · K09 · pool (exploration)
- G1 PASS (marginal): "Kim and Rae propped on pillows, both awake, faces lit by the dome beside them; Rae holds an open note ... Kim's hand still at the switch"; the lit dome is VS1; caption "For once, Kim and Rae were both home at night" → a lamp between partners.
- G2 PASS. G3 PASS: 4.0 "opposite shifts" answers "why for once".
- G4 PASS. G5 PASS. G6 n/a. G7 n/a. G8 n/a. G9 PASS: F10 reaction (shared laugh); T4.
- S1 **5**: close two-shot, "0.2 s: they burst out laughing at the note at the same moment": faces tight, emotion readable.
- S2 **3**: "both home at night" is a relationship cue without the shift specificity; weaker filter than the other K09 lines.
- S3 **5**: concrete (for once, a note) + why and what the note says.
- S4 **3**: doorway at 4.0, product absent.
- S5 **3**: 10 words.
- **Total 76.**

### X44 · K21 · pool (F4)
- G1 PASS (marginal): "three limp red roses in a vase lean ... toward the unlit dome beside them like they are bowing"; dome ≥1/3; caption "Even the old roses knew they'd lost" → a lasting rose; "for whom" rests on roses = romance.
- G2 PASS: no capability claim; the dome "stays exactly as it is".
- G3 PASS: 4.0 bin scene engages "lost to what, why dying".
- G4 PASS: "truth frame = real-photo-matched plate of the same nightstand".
- G5 PASS: no people.
- G6 n/a. G7 PASS: FR1 "the impossible acts on the old roses only, never on the dome"; FR2 bowing roses are obviously impossible; FR3 truth_frame 1.2 s ≤ 1.5. G8 PASS (non-memorial). G9 PASS: F4 objects alive; T9 comic defeat, T2 violation.
- S1 **5**: "from 0.2 s: the first rose bows": impossibility legible inside 1 s; two objects, low clutter.
- S2 **3**: roses imply romance; no relationship or occasion named.
- S3 **5**: concrete (old roses lost) + lost to what; resolves to the real nightstand at 1.2 s.
- S4 **3**: bin scene, product absent.
- S5 **5**: 7 words.
- **Total 82.**

### X45 · K21 · pool
- G1 PASS (marginal): "Sophia leans over her nightstand, sweeping dried red petals into her palm ... the dome stands on the nightstand beside her hand, unlit (<1/3 width)"; caption "Sophia swept up William's roses every Friday" → a rose on her nightstand from William; what gift reads from the dome beside her hand.
- G2 PASS. G3 PASS: 4.0 bin scene engages "why every Friday".
- G4 PASS. G5 PASS: "Sophia" on screen.
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F9 mid-action; T1.
- S1 **3**: "her hand sweeps the petals off the edge into her palm": a continuing action at medium; no still→sudden change.
- S2 **5**: "swept up William's roses every Friday": the roses-giver recognises the ritual.
- S3 **5**: concrete (every Friday) + why.
- S4 **3**: bin scene, product absent.
- S5 **5**: 7 words.
- **Total 80.**

### X46 · K21 · reserve
- G1 PASS: "the vase of limp red roses, petals on the wood; the dome stands beside it, unlit (<1/3 width), its rose upright"; caption "Every Valentine's, William's roses died by Friday" → a Valentine's rose gift for a partner.
- G2 PASS. G3 PASS: 4.0 "he watches from the doorway, deflated" answers "what did that do to William".
- G4 PASS. G5 PASS: no people. G6 n/a. G7 n/a. G8 n/a. G9 PASS: F2 over a still life; T5 bittersweet.
- S1 **5**: 7-word line by 0.5 s over a close two-object still life; "one more petal falls".
- S2 **5**: Valentine's + roses dead by Friday: the roses-giver recognises it.
- S3 **5**: concrete (died by Friday, every Valentine's) + what then.
- S4 **3**: doorway at 4.0, product absent.
- S5 **5**: 7 words.
- **Total 90.**

### X47 · K10 · arm A (format)
- G1 PASS: POV "two hands hold the dome upright in its gathered tissue (unlit, rose readable, about 1/2 width)"; feet turning through the door gap; caption "Zoe has watched her dads slow-dance every Valentine's since childhood" → a gift for her dads.
- G2 PASS.
- G3 **FAIL**: promise "What she is about to do with what she saw"; paid_by 4.0 is the young-Zoe memory, which repeats what she saw and leaves "what she does" idle until 8.0 (the gift), outside the ≤ 3 s window.
- G4 PASS. G5 PASS. G6 PASS (T3 held, F8). G7 n/a. G8 n/a. G9 PASS with note: tags ON1 (camera drift only) yet lists P1 onset; the onset is a tilt, so P1 is not really present.
- **Cut at G3. No score.**

### X48 · K04 · pool (exploration)
- G1 PASS: right half "the same Tom, grinning, holding the dome upright at his chest (unlit, about 1/3 of the half)"; caption "Tom's face before the gift, and Tom's face after" → a gift for Tom.
- G2 PASS.
- G3 **FAIL**: promise "What changed his face"; paid_by 4.0 "the ban" shows the before-state again and leaves the change idle until 8.0, outside the window. (The caption also answers itself: "the gift".)
- G4 PASS. G5 PASS. G6 n/a. G7 PASS (truth_frame 0.0, no impossible element). G8 n/a. G9 PASS.
- **Cut at G3. No score.**

### X49 · K10 · arm B (format)
- G1 PASS (marginal): "On the counter at frame right, in the foreground, the dome stands in its tissue (unlit, VS1)"; two men dancing; caption "Zoe's dads think she never saw them dance" → a gift waiting for her dads; the tissue says "gift", the foreground placement makes the dome readable.
- G2 PASS. G3 PASS: 4.0 young Zoe watching confirms "she did see".
- G4 PASS. G5 PASS: "she" = Zoe, resolved by "Zoe's dads" with the two men on screen.
- G6 PASS: T3 held; F2 vs the A-arm's F8.
- G7 n/a. G8 n/a. G9 PASS: text-led over a simple picture ("plain cabinets").
- S1 **5**: 8-word line by 0.5 s; the two dancing men are a clear subject; "they turn slowly" at 0.4.
- S2 **5**: the adult child who has seen their parents' private dance recognises it; "Zoe's dads" filters.
- S3 **5**: concrete (they think she never saw) + what she will do.
- S4 **3**: memory at 4.0, product absent.
- S5 **5**: 8 words.
- **Total 90.**

### X50 · K02 · pool
- G1 PASS: "Close on Clara's face ... the dome in her hands in the lower third (<1/3 width), unlit; her round glasses in her other hand"; caption "Clara had to put her glasses on" → a lamp she is being given; close framing keeps the dome readable.
- G2 PASS. G3 PASS: 4.0 "Ben's note: 'round glasses'" answers "why does she need her glasses for a lamp".
- G4 PASS. G5 PASS: "she" = Clara.
- G6 n/a. G7 n/a. G8 n/a. G9 PASS: F10 face mid-emotion ("delighted and puzzled"); T4.
- S1 **5**: tight face, readable emotion; "she slides her glasses on and leans toward the dome" at 0.3.
- S2 **3**: a woman with a gift; relationship and occasion implied only by the rose lamp.
- S3 **5**: concrete (had to put her glasses on) + why.
- S4 **5**: next beat is the "round glasses" note with the box on the table; escalates to the printed glasses at 12.
- S5 **5**: 7 words.
- **Total 92.**

---

## Summary table (this judge)

| Card | Concept · arm | Gates | S1 | S2 | S3 | S4 | S5 | Total | Verdict / flag |
|---|---|---|---|---|---|---|---|---|---|
| X01 | K21 · pool | pass (G9 note: T10 doubtful) | 5 | 5 | 5 | 3 | 5 | 90 | survive |
| X02 | K01 · B | pass | 3 | 3 | 5 | 3 | 5 | 72 | survive |
| X03 | K10 · pool F4 | pass | 5 | 5 | 5 | 3 | 5 | 90 | survive; packet defect |
| X04 | K21 · B | pass | 5 | 5 | 5 | 3 | 5 | 90 | survive |
| X05 | K10 · reserve | **G1 FAIL** | – | – | – | – | – | – | cut |
| X06 | K04 · reserve | pass | 5 | 5 | 5 | 5 | 3 | 94 | survive |
| X07 | K02 · B | pass | 3 | 3 | 3 | 3 | 5 | 66 | **kill < 70** |
| X08 | K09 · A | pass | 3 | 5 | 5 | 3 | 3 | 74 | survive |
| X09 | K02 · pool | pass | 5 | 3 | 5 | 5 | 5 | 92 | survive |
| X10 | K02 · A | pass (G9 note) | 3 | 5 | 5 | 5 | 5 | 90 | survive |
| X11 | K04 · A | pass; **G9 RETAG** (F13 silent) | 3 | 5 | 5 | 5 | 3 | 84 | survive, retag |
| X12 | K21 · pool | pass | 3 | 5 | 3 | 3 | 3 | 68 | **kill < 70** |
| X13 | K02 · pool | pass | 5 | 3 | 5 | 5 | 3 | 86 | survive |
| X14 | K10 · A | pass | 3 | 5 | 5 | 3 | 3 | 74 | survive |
| X15 | K09 · pool | pass | 5 | 5 | 5 | 3 | 3 | 84 | survive |
| X16 | K01 · B | pass | 5 | 3 | 5 | 3 | 5 | 82 | survive |
| X17 | K01 · pool | pass | 3 | 3 | 3 | 3 | 3 | 60 | **kill < 70** |
| X18 | K21 · pool | pass | 5 | 5 | 3 | 3 | 5 | 84 | survive |
| X19 | K21 · B | pass | 5 | 5 | 5 | 3 | 5 | 90 | survive |
| X20 | K02 · pool | pass | 3 | 5 | 5 | 5 | 5 | 90 | survive |
| X21 | K04 · B | pass | 3 | 5 | 5 | 3 | 3 | 74 | survive |
| X22 | K01 · pool | pass | 5 | 5 | 3 | 3 | 5 | 84 | survive |
| X23 | K01 · pool | pass | 3 | 5 | 3 | 3 | 5 | 74 | survive |
| X24 | K01 · A | pass | 3 | 3 | 5 | 3 | 5 | 72 | survive |
| X25 | K01 · pool | pass | 3 | 3 | 5 | 3 | 5 | 72 | survive |
| X26 | K02 · A | pass | 5 | 3 | 5 | 5 | 5 | 92 | survive |
| X27 | K02 · B | pass | 3 | 3 | 3 | 5 | 5 | 76 | survive |
| X28 | K21 · A | pass | 5 | 3 | 5 | 3 | 5 | 82 | survive |
| X29 | K10 · pool | **G3 FAIL** | – | – | – | – | – | – | cut |
| X30 | K09 · A | pass | 5 | 5 | 5 | 3 | 3 | 84 | survive |
| X31 | K04 · A | pass; **G9 RETAG** (F13 silent) | 5 | 5 | 5 | 5 | 5 | 100 | survive, retag |
| X32 | K09 · reserve | pass | 5 | 5 | 5 | 3 | 3 | 84 | survive |
| X33 | K04 · B | pass | 5 | 5 | 5 | 3 | 3 | 84 | survive |
| X34 | K09 · B | pass | 3 | 5 | 5 | 3 | 3 | 74 | survive |
| X35 | K01 · reserve | pass | 5 | 3 | 3 | 3 | 5 | 76 | survive |
| X36 | K09 · B | **G1 FAIL** | – | – | – | – | – | – | cut |
| X37 | K02 · reserve | pass; G4 caveat; **G9 RETAG** (F7×T3 vs M10) | 5 | 3 | 5 | 5 | 5 | 92 | survive, retag |
| X38 | K10 · B | pass | 3 | 5 | 5 | 3 | 3 | 74 | survive |
| X39 | K01 · A | pass | 5 | 3 | 5 | 3 | 5 | 82 | survive |
| X40 | K21 · A | pass | 5 | 3 | 5 | 3 | 5 | 82 | survive |
| X41 | K02 · pool | pass | 5 | 5 | 3 | 5 | 5 | 94 | survive |
| X42 | K01 · pool | pass; **G9 RETAG** (T3 → T1) | 5 | 3 | 5 | 3 | 5 | 82 | survive, retag |
| X43 | K09 · pool | pass | 5 | 3 | 5 | 3 | 3 | 76 | survive |
| X44 | K21 · pool F4 | pass | 5 | 3 | 5 | 3 | 5 | 82 | survive |
| X45 | K21 · pool | pass | 3 | 5 | 5 | 3 | 5 | 80 | survive |
| X46 | K21 · reserve | pass | 5 | 5 | 5 | 3 | 5 | 90 | survive |
| X47 | K10 · A | **G3 FAIL** | – | – | – | – | – | – | cut |
| X48 | K04 · pool | **G3 FAIL** | – | – | – | – | – | – | cut |
| X49 | K10 · B | pass | 5 | 5 | 5 | 3 | 5 | 90 | survive |
| X50 | K02 · pool | pass | 5 | 3 | 5 | 5 | 5 | 92 | survive |

Gate cuts: X05, X36 (G1); X29, X47, X48 (G3). Score kills: X07 (66), X12 (68), X17 (60). No criterion scored 1; no S4 ≤ 2 (S4 = 3 is the floor the bodies allow where the paying beat leaves the product).

**Structural note for the Producer (not a rewrite):** S4 splits by body, not by hook. K02 and K04 STAKES beats keep the gift box on screen, so their hooks can reach S4 = 5; K21 (bin), K01 (bus stop), K09 (doorway) and K10 (memory) leave the product at 3–7 s, so every hook on those bodies caps at S4 = 3 under the anchor text. Compare hooks within a concept, not across concepts, on S4.

**Retag returns to 01 (G9):** X11, X31 (F13 tagged on a silent to-camera look while dialogue is locked out), X37 (F7 × T3 conflicts with its own M10), X42 (T3 primary where T1 drives). X01 and X10 carry notes only.

**Calibration line:** not resolvable by this judge. No card in `02-packet-run3.md` is identifiable as a calibration hook (all 50 reference the six ROSE bodies), and the packet does not say any were mixed in. If the Producer's blind mapping holds 2 known-high and 2 known-low past hooks among X01–X50, check their totals above; if none were included, the calibration rule makes this batch's scores advisory and the Selector should lean on gates plus the cold read.
