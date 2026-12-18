# MJ4U-ROSE-C0 · 01 hook candidates, pass C (reserve top-up: K01 arm B, K10 arm A)

> Role 01, top-up, 2026-12-18. Test MJ4U-ROSE-C0, product MJ4U-ROSE (Personalized Everlasting Rose Dome Lamp for Couples).
> Why this pass: `03-selection.md` §2 and §5 Q2 found no valid reserve for **K01 arm B (F6 × T5)** (H33 failed the cold read) or **K10 arm A (F8 × T3)** (H64 carries an unfixable G3 flag). BRIEF Producer ruling 3: 01 writes new reserve cards (H80+), 02/03 score them before those scripts lock.
> Inputs: `03-selection.md` (§1, §2, §4 cold-read lessons, §6 handoff rules, §7 pre-registration), `../BRIEF.md` (Gate 0 and Producer rulings), `01-candidates-A.md` (K01 card format, rules, beat map), `01-candidates-B.md` (K10 card format, rules, beat map), `02-scores.md` (gate flags), `../concepts/00B-scores.md` (K01/K10 notes), `hook-framework.md`, `_ledgers/codebook.csv`.
> **IDs:** MJ4U-ROSE-H80 to H85 (K01 = H80-H82, K10 = H83-H85). Self-rejected ideas carry no ID.
> **For the Producer:** strip "## Rationale (strip before 02)" before these cards go to 02. Each card here is a reserve candidate for its arm only; the picks (H34, H63) stand.

## Rules applied to every card (03 §6, 00B, 02 notes)

- **Hook window 0.0-3.0 s**, the same as the arm's pick. The shared body from 3.0 s is unchanged.
- **Lamp in frame 1** (VS1+) and identifiable as a rose dome lamp by 1.0 s. Every card here keeps the lamp **unlit** in frame 1, so no switch-on is spent; if 05 ever lights one, a hand is at or leaving the switch in that frame (F7), never self-lit.
- **Caption:** ≤8 words, one complete phrase, third person, on by 0.2 s, card 1 of the concept's therefore/but chain. **No VO, no dialogue, no sighs.** Audio is the bed (AU0).
- **K01 (W&W):** names only in captions, never she/her. Every frame that shows the two women shows them as a couple through touch or closeness (cold-read lesson, 03 §4/§7). Warm amber grade in the present (03 §3, kept apart from K21's cool blue night).
- **K10 (M&M parents):** "she" = Zoe only; the dads by name or "her dads". **No claim about a dancing pose on the print** (M&M pose unknown): captions are about the real dance, never about what is printed. The dome sits in gathered tissue, never a closed wrap.
- **Product truth:** clear acrylic dome, never glass; everlasting rose with LED lights, never real or preserved. No legible names or note text in generated frames; personalization is read only in the real-artwork close-up (10-15 s). The love note is a preset: no caption says or implies the giver wrote it.
- `paid_by` is the first second that answers the card's promise (≤6.0 s), then the full payoff second.

## Step 1 · Arm hypotheses (pre-registered, 03 §7)

| Concept · arm | Cell | Hypothesis this arm expresses |
|---|---|---|
| K01 · B | F6 × T5 (T5 held) | With nostalgia held, the couple today match-cut to where they met stops more people than a moment already underway (arm A, H32). Every card below opens on the two of them now, with the lamp, and match-cuts to the rainy bus stop by 0.8 s. |
| K10 · A | F8 × T3 (T3 held) | With recognition held, seeing the dance through Zoe's own eyes, gift with her, stops more people than a line about the dance over the dancers (arm B, H65). Every card below is Zoe's point of view, the lamp with her, her dads dancing. |

## Step 2 · What the body can pay (unchanged beat maps)

- **K01:** 3.5 s vignette 1, past grade: rainy bus stop, Maya tilts her umbrella over Jess · 7-10 s first dinner, Jess laughing; present, Jess looks up at Maya, the lines fit them · 10-15 s names close-up "Forever Yours / Jess & Maya", four lines legible · 15-32 s first apartment; tonight Jess switches the lamp on and pulls Maya down beside her (peak 25-30). Chain hand-off: the hook card leads into the bus stop ("That day, Maya tilted the umbrella toward Jess", 04 writes it).
- **K10:** 4.0 s past grade, young Zoe in pajamas at the same door, watching · 8.0 s Valentine's dinner, she slides the box between their plates, Andre lifts out the dome · 10-15 s names close-up "Paul & Andre", Ruby Red · 16 s Paul realizes she always saw; Andre pulls Paul up to dance, then pulls Zoe in (peak 24-28) · 28-32 s the lamp on their nightstand. Chain hand-off: "**but** they thought she never noticed, **so** this year she gave them the two of them on a lamp".
- **No body can pay:** glass, a real or preserved rose, a design from a photo, a lamp that lights itself, a giver-written note, a printed dancing pose, run time, price, arrival.

---

## Step 3 · Hook cards

### K01 · Four lines, four years (MJ4U-ROSE-K01 · K01-X1) · arm B reserve candidates
CEP for all K01 cards: Maya (BY1) gives Jess (RC3) a rose lamp of the two of them on their fourth anniversary (OC7). Cast: Jess, woman, early 30s, long dark hair · Maya, woman, early 30s, short blonde hair, glasses. Lamp: Woman & Woman, Ruby Red, sample note. **Names only in captions.** Past grade: same cast, a little younger, cooler and softer.

| id | arm · axis | format | trigger | trigger_2 | primitives | truth_frame | mechanism | frame1_visual | onset_0_5s | caption | audio_cue | promise | paid_by | asset_source | policy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MJ4U-ROSE-H80 | B · format | F6 now → then, gesture match (a tilt toward Jess) | T5 | T4 | P1 · P2 · P4 | 0.0 s | — | Medium, their kitchen table tonight, warm amber: Jess seated, the dome just out of its open gift box on the table in front of her (unlit, about 1/3 width, rose and dome sharp); Maya stands behind Jess's chair, arms wrapped over Jess's shoulders, both looking at the lamp. | 0.3 s: Maya tilts her head down to rest her cheek on Jess's hair; 0.8 s match-cut on the same tilt, past grade: at a rainy bus stop, Maya tilts her umbrella over Jess, a stranger sheltering at the edge of the roof | Maya has leaned toward Jess since day one. | bed only | What was day one? | 3.5 (the bus-stop vignette continues: Maya keeps the umbrella over Jess); full 10.0-15.0 (the four lines fit them) | new generation (2 cast, present + past grade, W&W dome plate) | names only · couple read through the embrace at 0.0 s · lamp unlit, no switch-on spent · the dome is there because it was just unwrapped |
| MJ4U-ROSE-H81 | B · format | F6 now → then, same composition (together → apart) | T5 | T1 | P1 · P2 · P4 | 0.0 s | — | Straight-on, eye level, their living room tonight, warm amber: in the sharp foreground on a low table, the dome in its open gift box (unlit, ≥1/3 width); behind it, readable but softer, Jess and Maya sit pressed together on the sofa, Jess's head on Maya's shoulder, Maya's arm around her. | 0.3 s: Maya's thumb moves along Jess's arm; 0.8 s match-cut, same straight-on framing, past grade: a rainy bus-stop bench, Jess and Maya as strangers a seat apart, Maya's umbrella starting to tilt toward Jess | Four years ago, Jess and Maya sat apart. | bed only | How did the gap close? | 3.5 (Maya tilts her umbrella over Jess); full 10.0-15.0 | new generation (2 cast, present + past grade; both frames composed to one framing guide) | names only · couple read through head-on-shoulder and arm at 0.0 s · lamp unlit · a seat-apart bench is a framing detail of the 3.5 s beat, not a new beat |
| MJ4U-ROSE-H82 | B · format | F6 now → then, eyeline match (Jess looks up at Maya) | T5 | T4 | P1 · P2 · P4 | 0.0 s | — | Over Jess's shoulder, their bedroom tonight, warm amber: Jess sits on the edge of the bed, the dome just out of its open box in her cupped hands at chest height (unlit, ≥1/3 width); Maya stands in front of her, leaning in, her hand on Jess's cheek, looking down at her. | 0.3 s: Jess tilts her face up to Maya; 0.8 s match-cut on the same upward look, past grade, reverse angle: Jess, wet hair, looks up from under the bus-stop roof edge as an umbrella tilts over her, Maya holding it | Jess first saw Maya from under an umbrella. | bed only | Who were they then, and what happened next? | 3.5 (the bus-stop vignette continues); full 10.0-15.0 | new generation (2 cast, present + past grade) | names only · couple read through Maya's hand on Jess's cheek at 0.0 s · lamp unlit · 04 frames the 7-10 s "Jess looks up at Maya" beat differently (not over the shoulder) so the body does not replay the hook |

### Hook element tags, K01 (concept-framework §4a, codes from `_ledgers/codebook.csv`)

| id | concept | f1_subject | shot_size | onset | onset_s | caption_type | caption_words | caption_on_s | audio_cue_type | product_vis | people_f1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| H80 | K01 | SU6 | SZ3 | ON2 | 0.3 | CT1 | 8 | 0.2 | AU0 | VS2 | PC2 |
| H81 | K01 | SU1 | SZ3 | ON2 | 0.3 | CT1 | 8 | 0.2 | AU0 | VS2 | PC2 |
| H82 | K01 | SU4 | SZ3 | ON2 | 0.3 | CT1 | 8 | 0.2 | AU0 | VS2 | PC2 |

For comparison, the pick H34 is SU2 · SZ2 · VS1 (faces at a lit nightstand). No card here shares F, T and frame-1 subject with H34 or with each other.

---

### K10 · "Her dads still slow-dance" · K10-X1 · arm A reserve candidates · cast: Paul (man, late 50s, white, grey hair, glasses), Andre (man, late 50s, Black, shaved head, salt-and-pepper beard), Zoe (woman, ~25, their daughter, "she") · design: Man & Man, traits as Paul and Andre, Ruby Red, sample note, "Paul & Andre" · M&M printed pose unknown: no pose claim, print kept small

#### MJ4U-ROSE-H83 · arm A reserve candidate
| Field | Value |
|---|---|
| concept_id · execution_id | MJ4U-ROSE-K10 · MJ4U-ROSE-K10-X1 |
| arm · axis | A · format (T3 held) |
| format | F8 POV, Zoe outside the kitchen window on arrival |
| trigger · trigger_2 | T3 · T4 |
| primitives | P1 · P2 · P4 |
| truth_frame | — |
| mechanism | — |
| cep | Valentine's Day × grown daughter gives her dads |
| frame1_visual | Zoe's POV on the back porch at night, cool blue outside: close, her gloved hands hold the dome upright in gathered tissue against her coat (unlit, ≥1/3 width, rose and dome clear, warm window light on the acrylic). Beyond, through the lit kitchen window, small and warm: Paul and Andre slow-dancing by the stove. |
| onset_0_5s | 0.3 s: the dads turn slowly in the dance; Zoe's hands draw the dome a little closer to her coat. |
| caption | Zoe's dads were dancing again when she arrived. |
| audio_cue | Bed only (AU0) |
| promise | Since when, and do they know she sees? |
| paid_by | 4.0 s (young Zoe at the door, watching: she always has); full 8.0 s (she gives them the lamp) and 16 s (Paul realizes she always saw) |
| asset_source | New generated scene shot (POV, exterior night + lit interior); no readable names. |
| policy | R6 pass · "she" = Zoe, "her dads" only · lamp unlit, window light is a reflection only, no glow of its own · tissue, never a closed wrap · no pose claim · FR n/a |
| element tags | SU4 · SZ2 · ON2 @0.3 · CT1 · 8 w · cap 0.2 · AU0 · VS2 · PC2 |

#### MJ4U-ROSE-H84 · arm A reserve candidate
| Field | Value |
|---|---|
| concept_id · execution_id | MJ4U-ROSE-K10 · MJ4U-ROSE-K10-X1 |
| arm · axis | A · format (T3 held) |
| format | F8 POV, Zoe pushing the kitchen door open, caught by Andre's look |
| trigger · trigger_2 | T3 · T4 |
| primitives | P1 · P2 · P4 |
| truth_frame | — |
| mechanism | — |
| cep | Valentine's Day × grown daughter gives her dads |
| frame1_visual | Zoe's POV in the half-open kitchen doorway, the door edge at frame left: close on Andre's face over Paul's shoulder mid-dance, looking straight into the lens, eyebrows up; Paul's back to camera. At the bottom of frame, Zoe's hands hold the dome in gathered tissue at chest height (unlit, about 1/4 width, rose and dome clear). |
| onset_0_5s | 0.3 s: the door finishes swinging open under her shoulder; Andre's look turns into a slow smile and he keeps dancing, turning Paul a half step. |
| caption | Zoe walked in on her dads dancing again. |
| audio_cue | Bed only (AU0) |
| promise | How many times has she seen this? |
| paid_by | 4.0 s (young Zoe at the same door: since childhood); full 8.0 s (the gift) and 16 s (Paul realizes she always saw) |
| asset_source | New generated scene shot (POV, 2 cast + Zoe's hands); no readable names. |
| policy | R6 pass · "she" = Zoe only · Andre smiles and dances on, so no reaction is left hanging past 3 s · Paul does not see her yet (his realization stays at 16 s) · tissue, never a closed wrap · no pose claim · FR n/a |
| element tags | SU2 · SZ2 · ON2 @0.3 · CT1 · 8 w · cap 0.2 · AU0 · VS1 · PC2 |

#### MJ4U-ROSE-H85 · arm A reserve candidate
| Field | Value |
|---|---|
| concept_id · execution_id | MJ4U-ROSE-K10 · MJ4U-ROSE-K10-X1 |
| arm · axis | A · format (T3 held) |
| format | F8 POV, Zoe on the stairs, the gift on the step beside her |
| trigger · trigger_2 | T3 · T5 |
| primitives | P1 · P4 |
| truth_frame | — |
| mechanism | — |
| cep | Valentine's Day × grown daughter gives her dads |
| frame1_visual | Zoe's POV sitting halfway down the dim staircase: in the sharp foreground on the step beside her knee (her sleeve at the frame edge), the dome stands in gathered tissue (unlit, ≥1/3 width). Below, between the banister rails, the lit kitchen doorway: Paul and Andre slow-dancing, small and softer. |
| onset_0_5s | 0.3 s: the dads turn into the doorway light; from 1.2 s focus eases from the dome to the dancers. |
| caption | Zoe still sneaks peeks at her dads dancing. |
| audio_cue | Bed only (AU0) |
| promise | Since when, and why the gift tonight? |
| paid_by | 4.0 s (young Zoe watching them, as a child); full 8.0 s (she gives them the lamp at dinner) |
| asset_source | New generated scene shot (POV, interior night); no readable names. |
| policy | R6 pass · "she" = Zoe, "her dads" · caption names no place, so the 4.0 s memory at the door still pays it · lamp sharp until 1.2 s (identifiable by 1.0 s) · tissue, never a closed wrap · no pose claim · FR n/a |
| element tags | SU1 · SZ2 · ON2 @0.3 · CT1 · 8 w · cap 0.2 · AU0 · VS2 · PC2 |

For comparison, the pick H63 is SU6 · SZ3 · VS1 (dark hallway, hand on the doorframe, dancers through a narrow gap). No card here shares F, T and frame-1 subject with H63 or with each other.

---

## Self-rejected (no IDs used)

| concept · cell | line (and frame) | reason |
|---|---|---|
| K01 · F6 × T5 | "Jess's hand first touched Maya's in the rain." (close: laced hands beside the dome → hands on one umbrella handle) | Frame 1 is a near copy of arm A's pick H32 (close hands touching on or beside the dome); it would blur the F9 vs F6 contrast and Meta may group the two. |
| K01 · F6 × T5 | "Four years on, they still share one umbrella." (Maya holds the dome under the umbrella, match to the bus stop) | The lamp out in the rain (product kept away from water, F12), "they" alone gave the cold reader no couple cue, and it echoes H34's caption. |
| K01 · F6 × T5 | the dome's curve dissolving into Maya's umbrella, Maya now hugging Jess from behind | H33's device with a couple fix: a rewrite of a failed card, not a new card. |
| K01 · F6 × T5 | "Jess kept the bus ticket from that day." (a ticket stub at the dome's base → the same ticket in the rain) | Adds a prop the body never pays and drifts into F14; H38 already holds the "kept artefact" idea. |
| K01 · F6 × T5 | "Jess switched it on, and remembered the rain." (hand at the switch, glow → bus stop) | Spends the 25 s switch-on and the bedside light look (K21 arm B, 00C flag); H34 already opens lit. |
| K10 · F8 × T3 | "Zoe set the table while her dads danced." (POV seated at the dinner table, dome between plates) | Converges on arm B's reserve H66 (dome between two plates, dads behind): breaks A/B distinctness. |
| K10 · F8 × T3 | "Zoe almost knocked, then just watched them." (POV, knuckles raised at the doorframe) | Too close to H63 (hand on the doorframe at the door gap). |
| K10 · F8 × T3 | "Zoe put their slow dance on a lamp." | Claims a dancing pose on the print (unknown) and says the giver made the design. |
| K10 · F8 × T3 | "Zoe's dads have no idea she's watching." (POV at the door gap) | Same picture as H63, and the promise "will they find out" idles until 16 s (H64's G3 problem). |
| K10 · F8 × T3 | "POV: your dads still slow-dance." | Second person describes the viewer's family (R6), and "POV:" label over a named-character story breaks third person. |

## Coverage (top-up, 6 cards)

- All six sit in their arm's pre-registered cell (F6 × T5 and F8 × T3, both S★), as reserve candidates must. Formats and triggers are fixed by the arms, so the pool coverage rules (§6b) do not apply to a top-up; the self-reject rules do.
- Inside each arm the three cards differ in frame-1 subject (K01: SU6, SU1, SU4; K10: SU4, SU2, SU1) and in setting, and none matches its pick's SU (H34 SU2, H63 SU6).
- Cross-arm: K01 cards all open on the couple today with an unlit lamp and cut to the past by 0.8 s, kept apart from arm A's rain-window hands (H32). K10 cards stay Zoe's POV with the lamp with her, kept apart from arm B's inside-kitchen line over the dancers (H65) and the plates (H66).
- Captions: all six are 8 words, on at 0.2 s. That is inside the ≤8-word cap but about 2.9 words/s over 2.8 s, a little above README §2a's 2.5 words/s guide (H34's 7 words run at 2.5). 02 should check readability at phone size.

---

## Rationale (strip before 02)

- **H80:** the tilt is the gesture the body's first vignette already uses (Maya tilting the umbrella), so the match-cut lands on the exact 3.5 s beat and the caption's "leaned toward" reads twice: today's hug and that first day. The kitchen table keeps it away from H31's sofa and H34's nightstand.
- **H81:** the strongest pure F6 card: same composition, opposite state. Together now, a seat apart then, so the viewer asks how the gap closed, and 3.5 s answers with the umbrella. Product hero in the foreground fixes H33's cold-read failure, since the couple is in the same frame and visibly close.
- **H82:** an eyeline match carries recognition of "the look" across four years. Over-the-shoulder framing makes it hands + product rather than a face frame, so it is not a tag duplicate of H34. It borrows the 7-10 s "Jess looks up" beat, hence the 04 note.
- **H83:** the only exterior K10 frame: cool blue porch against a warm window reads instantly as "outside looking in on family", which is the recognition trigger in its plainest form; the gift in gloved hands says she is arriving for Valentine's.
- **H84:** the only card where a dad looks into the lens: a direct gaze is the strongest face primitive. Andre smiling and dancing on closes the moment inside the hook, so the promise is "how many times", which 4.0 s pays, avoiding H64's G3 failure.
- **H85:** the stairs are the classic child's vantage, so the frame itself says "she has always watched" before 4.0 s confirms it. Product hero in the foreground gives the best frame-1 product read of the three.
- Suggested promotion order if 02/03 agree: K01 H81 > H80 > H82; K10 H84 > H83 > H85. Each needs a muted cold read before promotion (03 §4 rule).
