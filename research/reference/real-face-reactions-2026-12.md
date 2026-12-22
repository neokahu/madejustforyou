# Real face reactions: how to stop AI faces over-acting (2026-12)

Why this exists: owner 2026-12-22 on the approved PFN-DL-C0 v06 (jelly peel) and PFN-FS-C0 v08 (water lift): "the emotion looking too fake and over reacted. research for how real human face reaction, all face muscles movement to replicate as real as possible."

Works with: `seedance-prompt-method.md` rule 5 (emotion as physical detail), CLAUDE.md "Emotion varies with the beat; no stock sighs". This doc adds the muscle, timing and intensity layer those rules lack.

Evidence grades: **STRONG** = peer-reviewed measurement or the FACS manual's authors. **MODERATE** = review, textbook summary or reputable practitioner with tests. **WEAK** = blog or vendor guide, untested by us.

---

## (a) Rules

1. **Intensity low, never peak.** Real people receiving a moving gift sit at FACS intensity A-B (trace to slight), rarely D-E. Spontaneous expressions are *smaller* in amplitude than posed ones (Cohn & Schmidt 2004; Schmidt 2006, STRONG). Write "slight", "barely", "a few millimetres", never "deeply", "tears streaming", "sobbing".
2. **Build, do not switch on.** Spontaneous onset is slow and smooth: about 0.5-0.75 s for a smile, longer for tears (Schmidt 2006, Frontiers 2018, STRONG). Posed faces snap on and off. A clip must start at neutral or near-neutral and move toward the emotion; never start a clip at the apex.
3. **Do not freeze the apex.** Real apexes waver: the face partly relaxes, re-tightens, the person looks away, swallows, blinks. Expressions held still for more than about 5 s read as deliberate (Ekman via Frontiers 2018, MODERATE). One frozen crying mask for 3 s is the biggest tell in our cuts.
4. **The fight against the emotion is the emotion.** In public, adults suppress. Moved-but-holding-back looks like: lip press (AU24), chin raise with dimpling (AU17, mentalis), a swallow, blink burst, looking down or away, a small head shake, a breath held. The visible *effort to not cry* reads as more real and more moving than crying itself (suppression literature, Ekman micro-expressions; MODERATE). Let the mouth stay mostly closed.
5. **Upper and lower face must agree, slightly out of step.** In real expressions the eyes and mouth tell the same story, but one side or one region leads by a few frames. Perfect mirror symmetry and perfect synchrony read as animated (Schmidt 2006 STRONG for timing; small asymmetry rated more authentic, MODERATE).
6. **Moved is not sad.** Being moved (kama muta) comes with *more* smiling-muscle activity, slower heart and breathing, warmth in the chest, moist eyes, and stillness (reduced body sway) (Zickfeld 2020 Psychophysiology, STRONG; Kama muta postural sway 2025, MODERATE). A memorial gift reaction is a mix: inner brows up (AU1) + a small smile (AU12, often with AU6) + wet eyes. Not the grief face.
7. **Surprise is brief.** Surprise is the shortest emotion, a second or two at most, then it turns into something else (Ekman Group, STRONG source author). It is small on real faces: brows up, lids up a little, lips part. No jaw drop, no gasp.
8. **One person peaks, the other supports.** Emotion contagion is real but delayed and smaller. The giver (daughter) reacts *to the receiver's* reaction, after a beat, at lower intensity. Two people at full cry in the same frame is theatre.
9. **Hands do one thing, briefly, and come down.** Hand to mouth or fingers to lips is a real covering gesture, held a second or two while the person composes, then lowered or moved to touch the gift. Not held for a whole shot. Forehead clutch is a despair/disbelief gesture: wrong for a gift.
10. **Shot size controls over-acting.** Wide shots push models to exaggerate so the emotion is "visible"; use medium close-up for reactions, or over-the-shoulder / profile for restraint (Naviya guide, WEAK, consistent with H3 guide).
11. **Prompt one change, with a cause, plus a negative boundary.** Model guides agree: name the trigger (she looks down at the figure), one small facial change, then a hold; add "no grimace, no wide-open mouth, no sobbing" (MiniMax H3 microexpression guide, Seedance 2.5 expression guide, WEAK-MODERATE). Repeated intensifiers ("extremely, devastated") cause over-acting.

---

## (b) Per-emotion table

AU key: 1 inner brow raiser, 2 outer brow raiser, 4 brow lowerer, 5 upper lid raiser, 6 cheek raiser (Duchenne crow's feet), 7 lid tightener, 12 lip corner puller, 14 dimpler, 15 lip corner depressor, 17 chin raiser (mentalis), 24 lip pressor, 25 lips part, 26 jaw drop, 43/45 eye closure/blink. Intensity A (trace) to E (max).

### 1. Quiet moved tears (receiving a memorial of a lost person or pet)

| | |
|---|---|
| Muscles | AU1 (B) + slight AU4 (A) = inner brows lifted and drawn in a touch; AU6+12 (A-B) small smile may appear through it; AU17 (A-B) chin tightens; AU24 lips pressed. Eyes wet, not streaming. |
| Visible signs | Oblique inner brows, glassy eyes with light catching the lower lid water line, rim of lower lid slightly red, lips closed and pressed, chin dimples briefly, one tear may form at the inner corner and may not fall. Body goes still. |
| Timing | Eyes fill over 2-4 s after looking at the object; chin wobble comes in short 0.5-1 s bursts; blinks increase (2-3 quick blinks) as the person fights the tears; swallow once; after 3-5 s a small smile or a look up at the giver breaks the hold. |
| Image frame prompt | `Close-up of a woman in her sixties looking down at the small figure in her hands, inner brows lifted slightly, eyes glassy with water along the lower lids, lips closed and pressed together, chin slightly tight, face otherwise relaxed, natural skin, soft window light.` (42 w) |
| i2v clip prompt | `She looks down at the figure. Her eyes slowly grow wet along the lower lids, she presses her lips together and her chin tightens for a moment, she blinks twice and swallows, then a small closed-mouth smile appears. Head nearly still, no sobbing, no open mouth.` (47 w) |
| Avoid | crying, sobbing, tears streaming, devastated, heartbroken, overwhelmed, breaks down, sigh, breath out, mouth open |

### 2. Surprise turning into being moved

| | |
|---|---|
| Muscles | Phase 1 (0-1 s): AU1+2 (B) + AU5 (A) + AU25 (A). Phase 2: AU2 and AU5 release, AU1 stays (inner brows hold up), AU24/AU17 come in, then AU6+12 (A). |
| Visible signs | Brows lift briefly, lids open a little, lips part a few millimetres, a short stillness; then the outer brows drop while the inner corners stay up, lips close, eyes go soft and wet. |
| Timing | Surprise apex within about 0.25-0.5 s, gone within 1-2 s. The turn into moved takes 1-3 s. Never hold the surprise face. |
| Image frame prompt | `Medium close-up of an older man just lifting the lid of a small box, brows raised a little, eyes slightly wider, lips parted a few millimetres, shoulders still, hands paused on the lid, warm kitchen light.` (36 w) |
| i2v clip prompt | `He lifts the lid and stops. His brows rise a little and his lips part, then his brows settle except the inner corners, his lips close and press together, his eyes become wet, and he slowly brings two fingers to his lips. No gasp, no jaw drop.` (49 w) |
| Avoid | shocked, gasps, jaw drops, stunned, eyes wide, amazed, cannot believe |

### 3. Genuine (Duchenne) smile vs posed smile

| | |
|---|---|
| Muscles | Genuine: AU6 + AU12 together; crow's feet, lower lid pushed up, cheeks lift. Posed: AU12 alone, eyes unchanged. |
| Visible signs | Genuine: eyes narrow from below, bags under eyes lift, small lines at outer corners, smile often closed or slightly open, slightly uneven. Posed: wide symmetric mouth, teeth shown, eyes flat and wide. |
| Timing | Onset about 0.5-0.75 s, smooth; apex lasts with small variation; offset slower than onset. Total about 2-5 s. Posed: faster onset and offset, larger amplitude, too brief (<0.5 s) or held too long (>5 s) (Schmidt 2006, Frontiers 2018, Cohn & Schmidt 2004, STRONG). |
| Image frame prompt | `Close-up of a woman looking at her father, a small uneven smile, cheeks lifted so the lower eyelids rise and fine lines form at the outer eye corners, lips closed, eyes slightly wet.` (34 w) |
| i2v clip prompt | `She watches him, and a smile slowly grows over about a second, cheeks lifting and narrowing her eyes from below, one side of her mouth rising a little before the other. The smile softens slightly and returns. Lips stay mostly closed.` (43 w) |
| Avoid | big smile, beaming, grinning, laughing joyfully, teeth showing, radiant |

### 4. Trying to hold back tears

| | |
|---|---|
| Muscles | AU1 (B-C) + AU4 (A) fighting; AU17 (B-C) chin raise with orange-peel dimpling; AU24 lip press; AU15 (A) corners pull down then are pushed back; AU7 slight; AU45 blink bursts. |
| Visible signs | Chin wobble, lips pressed into a thin line and trembling, nostrils flare slightly, looks up or away to stop tears, rapid blinking, one hand rises to cover mouth or nose then lowers, small head shake, a swallow visible in the throat. |
| Timing | Waves: 1-2 s of control, a 0.5-1 s break (chin wobble, corners drop), recovery. 2-3 waves in a shot. Hand at mouth 1-3 s then down. |
| Image frame prompt | `Close-up of an older man holding a small figure, lips pressed tightly together, chin raised and slightly dimpled, inner brows pulled up, eyes red-rimmed and wet, looking just past the figure, one hand halfway to his mouth.` (40 w) |
| i2v clip prompt | `He keeps looking at the figure. His chin tightens and trembles for a moment, his lips press together, he blinks quickly and looks up toward the ceiling, swallows, then lowers his eyes back to the figure. His mouth stays closed. No sobbing.` (44 w) |
| Avoid | crying hard, sobbing, wailing, tears pouring, face crumples, shaking with sobs, sigh |

### 5. Grief (only for a sad story beat, before the gift)

| | |
|---|---|
| Muscles | AU1 + AU4 (B), AU15 (A-B), AU17 (A), lids heavy (AU43 partial), gaze down. Sadness in FACS is AU1+4+15 (iMotions/Noldus, STRONG via Ekman-Friesen). |
| Visible signs | Inner brows up and together, small vertical crease between them, mouth corners turned down a little, lids lowered, gaze unfocused on the floor or an object, shoulders dropped, slow movement or none. Often no tears at all. |
| Timing | Slow onset (several seconds), long low apex, little movement. Grief is quiet; the stillness is the signal. |
| Image frame prompt | `A widow sitting alone at the end of a sofa, looking at the empty seat beside her, inner brows slightly raised and drawn together, mouth corners turned down a little, eyelids heavy, hands still in her lap, grey morning light.` (40 w) |
| i2v clip prompt | `She keeps looking at the empty seat. Her eyes stay still for a long moment, then she blinks slowly and her gaze drops to her hands. Her thumb rubs her wedding ring once. Face stays still and quiet, no crying.` (41 w) |
| Avoid | crying, sobbing, devastated, grief-stricken, despair, hand on forehead, head in hands |

### 6. Warm joy (family together, after the gift)

| | |
|---|---|
| Muscles | AU6 + AU12 (B-C), AU25 (A) lips may part, head tilts toward the other person; often a short laugh with AU26 (A) only during the laugh. |
| Visible signs | Crow's feet, cheeks up, eyes soft, head leans in, shoulders touch, a hand on the other's arm or back, looking at each other then at the object. |
| Timing | Smiles come and go in 2-5 s waves; a laugh is short (under 1-2 s) and drops back to a smile. |
| Image frame prompt | `A father and adult daughter side by side at a kitchen counter, both looking at the small figure, his cheeks lifted and eyes crinkled at the corners, her head resting against his shoulder with a small smile, warm lamp light.` (40 w) |
| i2v clip prompt | `He turns the figure in his hand and points at the little dog. His daughter laughs softly, a short laugh that settles into a smile, and leans her head on his shoulder. His eyes crinkle and he smiles without showing teeth.` (42 w) |
| Avoid | ecstatic, overjoyed, laughing hysterically, huge smiles, celebrating, cheering |

---

## (c) Checklist to judge a generated face shot

Pass the shot only if every answer is yes.

1. **Start state:** does the clip open at neutral or low intensity, not already at the apex?
2. **Onset speed:** does the main change take at least about half a second (no one-frame snap)?
3. **Intensity:** is the mouth closed or parted only a little? Any jaw drop, square open crying mouth or teeth-baring grimace = fail.
4. **Apex movement:** does the expression waver (blink, swallow, glance away, partial relax) at least once every 2-3 s? A face frozen in one mask for 2 s or more = fail.
5. **Eyes and mouth agree:** if it smiles, do the cheeks lift and the eyes narrow (AU6)? If it cries, are the inner brows up (AU1)? Mouth alone moving = fail.
6. **Symmetry:** is there any small left/right difference? Perfect mirror symmetry = warn.
7. **Tears:** wet eyes or one tear at most for a gift reaction. Shiny tear tracks down both cheeks on both people = fail.
8. **Emotion matches the beat:** gift reaction = moved (brows up + soft smile through wet eyes), not despair. Forehead clutch, head in hands, grimace = fail on a gift beat.
9. **Two people:** does only one person peak, and does the second react after a beat, smaller?
10. **Hands:** is a hand-to-mouth or hand-to-chest gesture under about 3 s, then lowered or moved to the object?
11. **Body:** is the body mostly still (moved people sway less), with no shoulder heaving or rocking?
12. **Blinks:** does the person blink at all? No blinks in 4 s = robotic; constant fluttering = over-acted.

---

## What is fake in our current shots

Frames pulled with ffmpeg every 0.5 s (sheets in session scratchpad, not kept).

### PFN-DL-C0 `cuts/PFN-DL-C0_DL1_916_v06.mp4`

| Time | What we see | Why it reads fake | Fix |
|---|---|---|---|
| 5.0-6.5 s | Dad opens the box, face neutral, looking down. | Fine. This is the right start state. | Keep. |
| 7.0-8.0 s | Hand rises to his chin and then covers his mouth, brows up. | Good gesture, but it goes from neutral to full hand-over-mouth in about 1 s with no glassy-eye stage first. | Eyes fill and lips press first (1-2 s), hand comes after. |
| 8.0 to 9.0 s (cut) | Cut lands straight on both dad and daughter at full crying apex. | Rule 2: no build. The apex is the first frame of the shot. | Start the hug shot one beat earlier, at lower intensity. |
| 9.0-11.5 s | Dad: hand pressed over mouth, brows maximal AU1+4, red eyes, shiny tear line down the cheek. Daughter: full crying face, inner brows maximal, mouth open and pulled down (AU15+25), tear tracks, head on his shoulder. Both hold the same mask for about 3 s. | Three tells at once: (1) frozen apex, no blink, swallow or glance for 3 s; (2) both people at identical peak intensity at the same moment (rule 8); the daughter, who is the giver, cries harder than the receiver; (3) shiny tear tracks on both faces at intensity D-E. Hand held over mouth the whole shot (rule 9). | Dad: lips pressed, chin wobble in waves, hand at mouth then down to touch the figure. Daughter: watches *him*, eyes wet, small smile through it, leans in after a beat. Mouth closed. |

### PFN-FS-C0 `cuts/PFN-FS-C0_FS1_916_v08.mp4`

| Time | What we see | Why it reads fake | Fix |
|---|---|---|---|
| 9.0-10.5 s | Figurine painting shot. | No face issue. | Keep. |
| 11.0-12.5 s | Widow on the sofa, figurine on her lap, palm clutching her forehead, eyes squeezed, brows maximal, mouth pulled down and open, nose red. Same pose for about 2 s. | (1) Forehead clutch is a despair/disbelief gesture, wrong for receiving a loving memorial: reads as bad news, not being moved (rule 9, checklist 8). (2) Full grief face at intensity D-E with an open downturned mouth (rule 1). (3) Starts at apex and does not change (rules 2-3). (4) She barely looks at the figure, so the face has no cause on screen (rule 11). | She looks down at the figure, inner brows lift, eyes go wet, lips press, fingertips touch the little dog, then a small smile. Hand to chest or to lips for 1-2 s at most. |
| 13.0 s | Dissolve to the next shot with the crying mask still on. | No offset: the emotion never resolves. | Let the expression start to soften before the cut. |

Common cause: our prompts and frames name the *result* ("he broke down", "when she saw it") and the frame itself is already at peak, so the i2v model can only hold or exaggerate it. The start frame must be the low-intensity state, and the clip prompt must carry the build.

---

## How to use this in the pipeline

- Image frames (frames stage): generate the reaction start frame at intensity A-B (row prompts above). A start frame already at full cry cannot be fixed by the clip prompt.
- Clip prompts (clips stage): one trigger, one or two physical changes, one release, one negative boundary. Keep 20-50 words for the emotion part.
- The guard and `seedance-prompt-method.md` rule 5 still apply; this table replaces the generic "Sadness" row there for gift-reaction beats (the old row's "shoulders trembling" and "tears welling" are fine at low intensity; "letting out a long breath" conflicts with the no-sigh rule).
- Model note (WEAK, one third-party comparison, not tested by us): Kling 4.0 was judged better than Seedance 2.5 at micro-expressions. Our video route stays BOTSD Seedance per CLAUDE.md; only test another model if the owner asks.

---

## (d) Sources

| Source | Used for | Grade |
|---|---|---|
| Schmidt, Ambadar, Cohn (2006) "Movement differences between deliberate and spontaneous facial expressions" https://sites.pitt.edu/~jeffcohn/biblio/SchmidtAmbadarCohn2006.pdf | Posed onsets/offsets faster and larger | STRONG |
| Cohn & Schmidt (2004) "The timing of facial motion in posed and spontaneous smiles" https://www.ri.cmu.edu/pub_files/pub4/cohn_jeffrey_2004_1/cohn_jeffrey_2004_1.pdf | Spontaneous smaller amplitude, ~0.7 s onset, 93% classification by timing | STRONG |
| Schmidt et al. (2009) eyebrow and smile onsets https://sites.pitt.edu/~kschmidt/schmidtetal2009.pdf | Spontaneous onsets < 0.75 s, slower and smaller | STRONG |
| Guo et al. (2018) "Dynamic features of lip corners in genuine and posed smiles", Frontiers in Psychology https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.00202/full | Genuine ~5 s total vs posed ~3 s; <0.5 s or >5 s suggests deliberate | STRONG |
| Cohn lab (2022) ballistic timing paper https://www.jeffcohn.net/wp-content/uploads/2022/08/ACII2022_Ballistic.pdf | Velocity-amplitude coupling in real smiles | STRONG |
| Dibeklioglu et al. "Eyes do not lie: spontaneous versus posed smiles" https://webspace.science.uu.nl/~salah006/p703-dibeklioglu.pdf | AU6 orbicularis oculi as genuine marker; eyelid dynamics | STRONG |
| Zickfeld et al. (2020) "Tears of joy, aesthetic chills and heartwarming feelings", Psychophysiology https://onlinelibrary.wiley.com/doi/full/10.1111/psyp.13662 | Being moved = more smile-muscle activity, slower breathing/heart | STRONG |
| "From being moved to being still: Kama muta reduces postural sway" (PMC12457727) https://pmc.ncbi.nlm.nih.gov/articles/PMC12457727 | Moved people go still; brief peak | MODERATE |
| Paul Ekman Group, "Surprise" https://www.paulekman.com?p=43266 | Surprise is the briefest emotion; startle 0.25-0.5 s | STRONG (author of FACS) |
| iMotions FACS guide https://imotions.com/blog/learning/research-fundamentals/facial-action-coding-system | Emotion to AU table (sadness 1+4+15, joy 6+12, surprise 1+2+5+26) | MODERATE |
| Noldus FaceReader FACS page https://noldus.com/facereader/facs | AU muscle bases; AU1+4 sadness forehead pattern; AU17 mentalis | MODERATE |
| DFME micro-expression benchmark https://arxiv.org/html/2301.00985v2 ; Microexpression summary | Micro-expressions 0.04-0.2 s, leak during suppression | MODERATE |
| curiousmd "Duchenne smile vs fake smile" https://curiousmd.com/duchenne-smile-vs-fake-smile | Slight dynamic asymmetry rated more authentic; upper/lower face congruence | WEAK |
| Seedance 2.0 prompting guide https://docs.seedance.tv/en/seedance-2-complete-prompting-guide | Micro-movements over exaggerated performance | WEAK |
| MiniMax H3 microexpression prompts https://www.seedance.tv/blog/minimax-h3-microexpression-prompts | Intensifiers cause over-acting; trigger + two cues + negative boundary | WEAK |
| Seedance 2.5 facial expression prompts https://seedance2-5.com/blog/seedance-2-5-facial-expression-prompts | Start neutral, one micro-shift, then hold; head nearly still | WEAK |
| Naviya micro-expression prompts https://www.naviya.chat/en/blog/micro-expression-ai-video-prompts | Models push emotion to max and hold it; give it a cause; shot size | WEAK |
| Viddo micro-expression guide https://viddo.ai/tutorial/ai-video-micro-expression-prompts | Describe muscles, magnitude, duration instead of emotion words | WEAK |
| AIReel Kling 4.0 vs Seedance 2.5 vs H3 https://www.aireel.net/blog/kling-4-0-vs-seedance-2-5-vs-minimax-h3 | "restrained emotional performance, no exaggerated acting" phrasing; Kling better at micro-expressions | WEAK |
| ourbrew "Sadvertising" (Thanonchai Sornsriwichai via CNN) https://www.ourbrew.ph/sadvertising ; whatsonweibo Thai commercials | Thai ads: "we have to present reality", talent "more real than pretty", no in-your-face scoring | MODERATE |

Not confirmed in this pass: exact chin-wobble and blink-rate numbers during crying (the waves and blink counts above are practical guidance from FACS AU definitions and suppression literature, not measured values); a primary study on hand-to-mouth gesture duration.
