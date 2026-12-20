# MJ4U-ROSE-C0 · PRODUCT LOCK (shared by all six concepts)

> Role 05, 2026-12-18, planning pass (no generation). First writer: the K02/K21/K01 director. The K04/K09/K10 director adds only what is missing, in a section marked with their concepts; nobody rewrites the lock lines below without the Producer.
> Adapted from the suncatcher rule in CLAUDE.md "Lock the product before writing frame prompts" to a standing object. Sources: `products/rose-dome-lamp-couples/product.json` (F1-F12, `scale_anchor`), the one real product photo `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/designs/K21-william-sophia-sample-photo.png` (714 × 784, measured below), `research/reference/product-scale-consistency-2026-12.md`, the routing table in `research/reference/video-team/adapters/README.md`.

## 1. What the product is (from the photo and F-IDs; plan to this, not to older wording)

| Part | Truth | Source |
|---|---|---|
| Body | a tall clear **acrylic** dome (a cylinder with a rounded top) on a **round black plastic base**; never glass, no clink | F1, F6, photo |
| Inside | one rose (Ruby Red in the photo) on a short stem, gold-edged dark leaves, a thin strand of tiny LED fairy lights wound around it, a few small red heart flecks | photo, F5 |
| Print (front of the dome) | upper third: the four note lines in white capitals (sample note, a preset, F3); middle: the small printed 3D-cartoon couple (K21 sample: man carrying woman, kissing); bottom: "FOREVER YOURS" + names in white script | photo, F2-F4 |
| Light | battery LEDs inside (3 AAA, not included, F7); when on, a warm glow inside the dome and on the rose | F7, photo |
| Size | **21 cm tall overall, base 11 cm across** | F8 |
| Switch | **location unknown** (not in the photo, not in F-IDs). See Q-P1 | |
| Gift box | "arrives in a gift box" (F9); **look unknown**. See Q-P2 | F9 |

**Measured on the photo (px, 714 × 784):** dome outer x 215-522 (307 px), top y 12; base x 188-550 (362 px), y 635-728. Total height 716 px = 21 cm → **34 px/cm**. Base 362 px = 10.6 cm (F8 says 11, ✓). Dome body ≈ 9 cm wide. Printed couple y 290-590 (≈ 8.8 cm tall). Note lines box x 252-492, y 140-265. "FOREVER YOURS" + names box x 300-452, y 585-675; the names line alone ≈ x 303-440 (137 px ≈ 4 cm wide), y 650-674.
**The photo is a store-gallery screenshot:** a grey carousel arrow sits at x 0-30, y 370-420. Every crop starts at x ≥ 60 (or the arrow is removed locally). It is also low resolution (see Q-P3).

## 2. The lock lines (word for word in every frame and clip prompt)

Fill `{ROSE}` once per concept and never change it inside a concept: **K21, K01, K04, K10 → "a ruby red"** · **K02 → "an amethyst purple"** · **K09 → "a holographic"** (the last two are provisional until the owner's preview shows the real rose; EXPORTS-NEEDED.md).

**CORE (every prompt that shows the lamp, 34 words with a two-word rose):**
> The rose dome lamp from the reference: a small clear dome on a round black base, {ROSE} rose inside, 21 cm tall, just under head height, its base narrower than a face.

Plus exactly **one** STATE line:
- **HELD (25 words):** "Held upright and level, its base resting on two cupped palms at the chest, its top below the chin, a little shorter than the forearm."
- **HELD-OUT (19 words)**, for "holds it at arm's length / holds it up to look" (K02 3b; K04 may need it): "Held upright and level in both hands around its base, at arm's length in front of the chest."
- **STANDING (13 words):** "Standing upright on the {surface}, the same size as in the size reference." (`{surface}` = nightstand / counter / coffee table, fixed per shot)
- **IN-BOX (15 words):** "Standing upright in the open plain white gift box, its upper half above the rim."

Plus exactly **one** LIGHT line:
- **UNLIT (11 words):** "Its lights are off; the rose shows in the room light."
- **LIT (20 words):** "Its tiny LED lights glow warm inside the dome; the glow stays a small soft pool on nearby skin and surfaces."

Plus, whenever the dome's front is ≥ 1/6 of the frame width, the **PRINT line (17 words):**
> "The printed couple stays small on the front; the printed lettering stays a soft, unreadable white blur."

Why these words:
- "just under head height" / "base narrower than a face": the body is the ruler in every people shot (21 cm vs a 23 cm chin-to-crown head; 11 cm vs a ~14 cm face). "a little shorter than the forearm" replaces the brief's "about the length of a forearm": a wrist-to-elbow forearm is 25-28 cm, so "about the length" would oversize it by ~20 %; it appears only in HELD, where the forearm is in frame.
- "small" stays in the sentence: models push small products bigger (`product-scale-consistency-2026-12.md` §1).
- The hold is positive ("upright and level", "resting on two cupped palms"): no "never tilted" phrasing (guard NEGFRAME). It is never tilted, carried flat or swung; a script line that tilts it (K01 3b "tilts it toward the window") is re-staged as a lean of the face (K01 05-NOTES).
- The print line asks for blur, not for any text, so it never re-describes the printed lettering (guard REDESCRIBE).

Word budget: CORE + one STATE + one LIGHT = 58-79 words; + PRINT = 75-96. A clip prompt also needs the move, one action per subject and the constraint line, so **product clips land at 85-110 words**. Each brief lists its planned count; any job over 100 words names its `ACK-LENGTH` reason in its own brief (the lock is fixed text the owner requires; never a blanket ACK for a batch).

## 3. Size bands (checked by numbers on every frame and clip, not by eye)

| Situation | Anchor and ratio | True | Pass band | Hard reject |
|---|---|---|---|---|
| Held at chest, medium shot, ~85 mm feel, camera ~2.5 m | dome height ÷ head height (chin to crown) | 0.91 | 0.85-1.15 (perspective adds 10-15 %) | > 1.25 or < 0.75 |
| same | base width ÷ face width (cheek to cheek) | 0.79 | 0.70-1.00 | > 1.10 |
| Standing on a nightstand / table, same depth as the anchor | dome height ÷ plain mug height (9.5 cm) | 2.2 | 1.9-2.5 | > 2.8 |
| same | dome height ÷ nightstand top width (48 cm, fixed in every bedroom location brief) | 0.44 | 0.38-0.50 | > 0.56 |
| In the open gift box | dome height ÷ box depth (assumed 12 cm, Q-P2) | 1.75 | 1.5-2.0 | |
| Any clip | ratio drift across the used window, sampled 2×/s | 0 | ≤ 15 % | > 20 % |
| Any frame vs the concept's approved size card | same ratio | | within 12 % | > 20 % |

**Side-by-side rule:** before any frame batch of a concept goes to 07, put every frame that shows the dome and a person on one sheet at the same face height and compare dome vs head across all of them (CLAUDE.md). One frame at a time is not a check. `scripts/size_check.py` does not exist yet; measure by hand (px) until it does.

## 4. Size cards (Gate B, one set per concept; the first approved one is passed as the size reference to every later frame)

| Card | What | How (routed) | Used by |
|---|---|---|---|
| `SC-STAND` | the lamp standing on that concept's nightstand beside a plain white mug, square-on, nightstand top fully in frame | empty nightstand plate (Nano Banana Pro), then **Seedream image-to-image red-box placement** at the measured size (routing table "Scale plate"; box = 2.2 × mug height, shrink ~10 % if behind the mug; crop so the box is ~50 % of the crop width, `scripts/scale_plate.py` steps) | every nightstand shot |
| `SC-HELD` | that concept's receiver holding the lamp in the HELD pose, medium shot from mid-chest up, head and both hands in frame | frame generation with the CORE + HELD lines, run on **both** Nano Banana Pro and Seedream 5.5 with the same refs; keep the one inside the band (scale doc: no model wins every held shot; red-box placement is banned for held shots) | every held shot |
| `SC-BOX` | the lamp standing in the open gift box on the surface the concept uses (counter, lap, table) | Seedream red-box placement into the empty box plate | every box shot |

## 5. Shared product references (built once for all six concepts)

| ID | What | How | Cost | Status |
|---|---|---|---|---|
| `P-HERO` | the real photo, cropped x ≥ 60 (arrow out) | local crop, no generator | $0 | ready |
| `P-NF` | **text-free reference**: P-HERO with the note-lines box (252,140)-(492,265) and the names box (300,585)-(452,675) blurred to an unreadable smear (Gaussian σ ≈ 6 px, inside the boxes only; the printed couple left sharp) | local PIL, no generator. `scripts/name_free_ref.py` does not fit (it fills black inside a suncatcher silhouette); write a 10-line blur step | $0 | to make |
| `P-UNLIT` | P-NF with the LED strand off and soft room daylight, nothing else changed | one image edit (Nano Banana Pro, P-NF as the only reference), 2 takes; checked at 2× against P-HERO (rose shape, leaves, base, print position) | 2 × $0.0085 | to make |
| `P-34L`, `P-34R` | three-quarter views of the dome (the print curving away, the back of the rose) | routing table row "Product angle views": one slow orbit clip per direction from P-NF, take the first clean frame at 20-30°, sampled every 0.3 s; never mirror. ⚑ The row's evidence is Seedance 2.0 Mini on kie; the platform rule sends video to Seedance 2.5 on PlenxAI nova. Run on nova; if it turns < 20° by 3 s, log it and update the routing row. `ACK-SHOTS` (one-move utility clip, not an ad shot) | 2 × 4 s × 15 cr = 120 cr ≈ $0.34 | to make |
| `P-NF-AMETHYST`, `P-NF-HOLO` | the rose recoloured only (K02, K09) | image edit of P-NF, rose colour only, checked against the owner's preview colour; **only if the preview does not show the real rose**. If the owner sends a real or supplier photo, that replaces it | 2 × 2 × $0.0085 | waits on owner |
| per-concept `ART-<K>` | the owner's personalizer preview (real artwork, names) | no generator; used only for the names close-up and the end card | $0 | K21 = P-HERO; others wait on EXPORTS-NEEDED.md |

Shared Gate B product cost: **≈ $0.40** (P-UNLIT 2 takes + 2 orbits), plus up to $0.07 for colour variants. Each concept's asset plan carries one sixth ($0.07).

## 6. Where the real artwork may appear (CLAUDE.md, owner rule)

- Only in the **names close-up** and the **end card**, as a still with a camera move added in the edit. Never pasted over a generated dome. An off-model generated dome (wrong rose colour, wrong printed pose, a legible word, wrong shape) is fixed generatively: a new start frame from the references, then a new clip.
- **Plate layout for real-artwork shots (both 9:16 and 4:5):** the photo fills the frame width and sits **below the top caption zone** (top edge at y ≈ 560 on 1080 × 1920); the band above is a soft, darkened, blurred enlargement of the same photo (no legible text in it). This keeps captions in the top strip (y 250-470) off the product, keeps the upscale to 1.51× instead of 2.45× (full-height crop), and makes the 137 px names ≈ 207 px wide at 1080 w (≥ 100 px ✓). Edit push inside the plate 1.00 → 1.15 max. 06 checks sharpness at 1080 w.
- Every generated dome: the printed couple must match the concept's real printed pose at a 2× crop (K21: man carrying woman, kissing); the lettering must be an unreadable blur on every frame of the used window. A take where any word becomes readable (including the preset "I LOVE YOU") is rejected (generated text, CRITERIA E41 carried).

## 7. Behaviour rules for every concept

- **Product only where the story gives it a reason** (given, unwrapped, held up to look at, set down, switched on, glowing beside them). No one holds it as a prop during a beat about something else.
- **Held = HELD pose only.** Handing over = the box changes hands, or the lamp passes upright from palms to palms; never swung, never carried by the dome top.
- **Lights:** the lamp never lights itself. The first lit moment in every ad shows a hand at the switch (F7). The glow is a small warm pool on faces and the nightstand, never a room light, never beams. Batteries are never shown.
- **Camera on held or handled domes:** generated camera locked; any push is made in the edit (1.00-1.06) (`seedance-prompt-method.md` "Pushes on held panels", 2026-12-05). Generated moves go to shots where the dome stands on a surface or is out of frame.
- **No light source named into frame:** "LED lights" are inside the product in the start frame; prompts never ask for a lamp, candles or fairy lights elsewhere that a model could merge with the product.
- **Couples read as couples:** a touch or closeness in every shot of the two (BRIEF hook ruling 5).

## 8. Owner questions (product; asked once for the round)

- **Q-P1 · Where is the on/off switch?** Five K02/K21/K01 shots (and K04 5b, K09 3, K10 5d) show "a hand pressing the switch on the base". If it is under the base, the lamp would have to be tipped, which the lock forbids; those shots would then show the hand at the base's back edge with the light already coming up. One phone photo of the base answers it. **Planned until answered: a small button on the back of the base, pressed with one fingertip.**
- **Q-P2 · What does the gift box look like** (colour, print, size, lid or tray)? Planned: plain matte white lidded box, no print or logo, ~14 cm square, ~12 cm deep. A real photo replaces this before any box frame is made.
- **Q-P3 · A full-resolution product photo.** The only photo is 714 × 784 (a gallery screenshot). The names close-up and end card work at 1.51× upscale with the plate layout above, but a ≥ 1500 px original (the store's own image file or the supplier's) would make every real-artwork shot sharper and allow K21's craft macro (4a). ⚑ Reading the store's image list needs owner permission in this session (the read was blocked).
- **Q-P4 · Rose colours.** Previews for Amethyst (K02) and Holographic (K09) may show only the flat print. A real or supplier photo of each rose colour would replace the recoloured references.

---

## 9. Additions for K04, K09, K10 (second director, 2026-12-18; nothing above is changed)

Only what §1-§8 do not cover. Lock lines above stay word for word.

### 9.1 Two extra STATE lines (K10 only: the dome is given in tissue)
Used instead of HELD / STANDING (still exactly one STATE line per prompt). Built from the HELD and STANDING wording so the size anchors stay.
- **HELD-IN-TISSUE (28 words):** "Held upright and level in gathered plain ivory tissue, its base resting on two cupped palms at the chest, its top below the chin, the top half bare."
- **STANDING-IN-TISSUE (22 words):** "Standing upright on the {surface} in gathered plain ivory tissue, its top half bare, the same size as in the size reference."
Tissue is always open (never a closed wrap); the dome's top half and the rose read in every frame. `PROP-TISSUE`: plain ivory tissue paper, no print.

### 9.2 Never the back of the dome
The print is on the front face only; from behind it reads mirrored through the clear acrylic. Every nightstand, counter and hand pose keeps **the printed front within ±40° of the camera axis**. A nightstand lamp is stood facing into the room at an angle that also faces the bed. Any frame that shows the back (mirrored lettering or a reversed couple) is rejected.

### 9.3 Per-concept text-free reference for the printed couple
`P-NF` (§5) is built from the sample photo, whose printed couple is the K21 man and woman. It may be the **body** reference for every concept, but it is never the reference for the printed couple of a different ad: the sample couple has the wrong hair and skin for K04's Nina and Tom and the wrong pairing for K09 (W&W) and K10 (M&M). Each of those concepts builds **`P-NF-<K>` from its own preview** (same local blur step as `P-NF`, boxes measured on that preview) and **`P-UNLIT-<K>`** (one image edit, 2 takes, $0.017). Until the preview arrives, no K04, K09 or K10 frame that shows the dome ≥ 1/6 of the frame width is made.

### 9.4 Kitchen-counter size band (K10)
The counter uses the §3 mug band (dome height ÷ plain mug 9.5 cm = 2.2, pass 1.9-2.5). ⚑ K10's script note says the dome is "about wine-bottle height": a wine bottle is about 30 cm, so the dome is **0.7 × a wine bottle**. Never write "wine-bottle height" in a prompt; no wine bottle stands next to the lamp in any K10 frame.

### 9.5 First switch-on: first + last frame (one method for every concept)
Every "hand presses the switch, the lights come up" shot (K04 5b, K09 3 and 5a, K10 5d; also K02 5b and K21 H19/5a) is made the same way:
1. Start frame `FF-<shot>`: unlit, one fingertip at the back of the base (Q-P1 default), people in their start poses.
2. End frame `FF-<shot>-LIT`: an image edit of that same start frame (Nano Banana Pro): LEDs on, the warm pool on the nearest faces, the hand lifted 2-3 cm off the base; nothing else changed.
3. One clip on the video route in first + last frame mode (PlenxAI Seedance 2.5 nova lists `end_frame`), camera locked; any push in the edit (§7).
Both ends of the clip are approved stills, so the dome is pinned at both ends and only the light and the hand move. Routing: `cinematography-for-ai-ads-2026-12.md` §1.7 has "first+last-frame in-shot move" and "light change inside a shot" as **test** rows, so **K09 shot 3 is the one test** for this method; every other switch-on shot in the round waits on its result.

### 9.6 Word budget: a problem for the Producer (not changed here)
With §2's lines, a held or in-box clip that also needs the PRINT line spends **87 words on the lock alone** (CORE 34 + HELD 25 + UNLIT 11 + PRINT 17) before the move, the action and the constraint line. Counted per job in the K04, K09 and K10 briefs: about two thirds of their product clips land at **105-130 words**, over the guard's 100 (`LENGTH`) and past the 80-100 words where the i2v method says quality fragments. Each such job carries its own `ACK-LENGTH` reason in its brief, as §2 asks. Proposal for the Producer and owner (not applied): a **clip form** of the lock for image-to-video only, where the start frame already carries size and look, e.g. CORE reduced to "The rose dome lamp keeps its exact size, just under head height, its base narrower than a face." (17 words) plus the state and light lines; frame prompts keep the full lock.

### 9.7 Names-card zone on the real-artwork plate
§6's plate puts the photo below y ≈ 560 so captions sit in the top strip. The K04, K09 and K10 scripts mark their names card (card 3) "lower", which on this plate would cover the printed couple and "Forever Yours" (photo y 585-675 × 1.51 + 560 ≈ y 1443-1580). These three concepts follow §6: **card 3 goes in the top strip** over the darkened band. This is a zone choice (06 confirms by detection), not a word or timing change.

### 9.8 Documented change (K21 test shot 3b, producer ruling 2026-12-18): clean text-free plates replace the blurred P-NF
- **Why:** on the 3b test the video model reproduced P-NF's blur bands literally: two smeary blobs on the dome in every frame, which reads as a censored or broken product (producer QA, S1).
- **New references:** `P-CLEAN-LIT` (Nano Banana Pro edit of P-HERO) and `P-CLEAN-UNLIT` (edit of P-UNLIT) with the lettering **removed**, the rose petals, glass and background continued where the letters were; couple, hearts, leaves, LED wire and base unchanged. Checked at 2× and contrast-equalized: no letters, no haze. Files: `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/refs/product/`. `SC-STAND-K21` rebuilt from P-CLEAN-UNLIT with the same red box (dome 601 px, 2.13 × the mug, 0.43 of the top).
- **Changed lock line:** the PRINT line becomes **"The printed couple stays small on the front; no lettering appears on the dome."** (14 words), in frame and clip prompts alike. Everything else in §2 is unchanged. P-NF and P-UNLIT stay only as history; no generator sees them again.
- **Frame method:** the dome in a people frame is placed in one generative pass (red box + hands in the same edit), never layered in from another frame: a composite dome read as pasted-in (flat light, no matching contact shadow).
- Other concepts (K04, K09, K10) build their `P-CLEAN-<K>` the same way from their previews.

### 9.9 Red-box sizing for Nano Banana Pro placement (K21 batch, producer ruling 2026-12-18)
- **NBP places the dome 1.2-1.3x larger than the red box.** K21 evidence: boxes drawn at 0.43 of the visible nightstand top came back at 0.53 (5a) and 0.58 (5d); redrawn ~15-20 % smaller they landed at 0.41 and 0.39. **Draw the box at ~0.36 of the visible top width** (height), ratio 0.52 w/h, to land inside 0.38-0.50.
- **Small boxes are ignored.** A box under ~12 % of the frame width (K21 HB-r5) came back at ~2x. Keep the box ≥ ~18 % of frame width; if the shot needs a smaller dome, frame the shot tighter instead.
- **Measure "scale as read", side by side.** A dome in the near foreground can pass the nightstand ratio and still read taller than a face (K21 5a-t1, producer QA). In people shots stand the dome at the **same depth as the nearest face** (beside her on the nightstand, not between her and the lens) and check dome height ≈ 0.85-1.15 of that head (chin to crown) as seen.
- **Switch wording:** never write "button" in a frame prompt; NBP draws a separate black puck on the surface. Write "her fingertip on the rear rim of the black base".

### 9.10 Held-out on one palm (producer ruling 2026-12-18, K04 2a)
- **Ruling:** an upright one-palm hold while holding the dome OUT toward someone is a natural hold, not a tray carry. The two-palm HELD rule applies to holding it at the chest.
- **Extra STATE line (HELD-OUT-ONE, 15 words):** "Held upright and level on one open palm, held out toward him at arm's length." Used instead of HELD or HELD-OUT, still exactly one STATE line per prompt. First used on K04 CLIP-2a.

### 9.11 SUPERSEDES 9.8 (owner 2026-12-20): the lamp carries its real text
Text-free plates made the lamp look unlike the product (owner on K21: "the product in video has no text and look a bit different"). From now on every concept uses the owner's real product image (with text) as the product reference for first frames and as @image2 for BOTSD clips, plus the size card as a separate reference. Pass rule: note lines and "FOREVER YOURS" spelled right at 2x; the small names line may be soft script but must never read as other words at 1x. Method and evidence: `research/reference/video-team/adapters/README.md` § Known model behaviour; `K21/gatec/qa/K21-TEXT-TEST-3.jpg`. P-CLEAN-* plates are retired.
