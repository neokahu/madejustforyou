# Keeping the suncatcher at a true, steady size (research, 2026-12-02)

Problem: the owner keeps rejecting frames because the dog suncatcher (6 in or 8 in wide, black metal frame) is too big in close-ups, changes size between shots of one scene, changes size in the same window, or is held like a tray or a baby. Size words in the prompt ("about as wide as his head") drift. An approved frame passed as a size reference helps, but not always, and least when the panel is near the camera.

Labels used below:
- **[E]** evidence: a source says it, or our own logged results show it.
- **[J]** judgement: my recommendation, not yet tested by us.

Context read: `research/reference/video-team/role-research/05-visual-director.md`, `marketing/facebook-ads/MJ4U-133-C0/LESSONS-lamp-vs-ornament.md`, `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md`, CLAUDE.md "Lock the product".

---

## 1. Findings

### 1.1 The models enlarge small products. This is a known, measured bias.
- **[E]** GenScale (NeurIPS 2026 datasets track) tested product + human images with the product photo and its metric size in the prompt. GPT Image 2 drew a plausible size in 78.9 % of cases, Nano Banana 2 in 75.6 %. Errors were lopsided: **products were enlarged far more often than shrunk**. Explicit centimetres helped but did not solve it. On common objects the main error is "mean regression": small things drawn bigger, big things drawn smaller. https://arxiv.org/html/2609.00525v1 , summary https://wirestock.io/gen-ai-resources/ai-image-generation-limitations-product-scale
- **[E]** The same paper adds "Rescale", a post-step that fixes scale locally without regenerating. This confirms a check-then-fix loop beats prompting alone.
- **[E]** Our own log matches: GPT Image 2 on kie held the held-panel size best of all models we tried (K21 B1, S6, K03 B3); Nano Banana Pro drew panels bigger (`PLENX-BATCH-STATUS.md`). The MJ4U-133 ornament passed at 1.1x face width and grew to 1.65x during the clip (`LESSONS-lamp-vs-ornament.md`).
- **[E]** Nano Banana guides say the model renders subjects at "unexpected sizes" without a scale cue, and reviewers note products "way too big" as a world-understanding gap. https://www.pixmind.io/posts/nano-banana-pro-prompting-guide , https://www.youtube.com/watch?v=C_iQeGmS9z8

### 1.2 What practitioners do to hold size
- **[E]** Use a reference image of the product **in a hand** (or next to a person for big items) as a scale sheet; the film-props habit of shooting a prop beside a coin or banana. https://www.youtube.com/watch?v=l8laTEDB29M
- **[E]** Use two independent size cues, and keep the product and the cue **at the same distance from the camera**. A hand or face at a different depth is not a ruler: an object 20 % closer looks 25 % bigger. Generated hands can also be mis-sized themselves. https://nightjar.so/blog/why-ai-product-images-get-scale-wrong-and-how-to-fix-it , https://wirestock.io/gen-ai-resources/ai-image-generation-limitations-product-scale
- **[E]** A close-up that fills the frame says nothing about size in the next wider shot; review two separate questions: "does it look like the product" and "is it the right size in this scene". (wirestock, above)
- **[E]** Keep a dimension library and check every scene against it; multiple angles must show one consistent scale. https://www.rewarx.com/blogs/keep-product-exact-scale-and-proportions-in-ai-lifestyle-scenes
- **[E]** Compositing a cut-out real product into the scene is the standard way to force size. (rewarx, above). **Our owner rule bans this** except names close-ups and end cards, so it is not an option for held or hung shots.
- **[J]** Product LoRA and ControlNet / depth conditioning exist for open models (Flux, SDXL), but none of our routed models (Seedream 5.5, Nano Banana Pro, GPT Image 2) accept them through our APIs. Not worth a new stack for one product. Skip.

### 1.3 Image-to-video and size
- **[E]** Video models re-imagine the camera every few frames: on a turntable job Seedance 2.0 rocked the camera height about ±25° and Kling 3.0 about ±4°. Advice: make several takes, measure, keep the steadiest; a push-in over a still is better done in the edit. https://roughworks.ca/blog/kling-vs-seedance
- **[E]** In a 5-model product test, Kling O3 and Seedance 2.5 tied for product preservation (29/30); Kling O3 alone scored full marks on first-vs-last-frame consistency, at the cost of tamer camera moves. https://getimg.ai/blog/best-image-to-video-model-for-product-ads-test
- **[E]** Prompt pattern that helps: "slow push-in ... preserve exact product geometry ... camera angle and crop. No rotation and no added objects." If all models fail, simplify the motion or fix the source frame, do not add adjectives. https://blyth.ai/blog/seedance-2-vs-veo-3-1-vs-kling-3
- **[E]** First + last frame mode narrows drift, but only if both frames share subject, **scale** and rough composition; a close-up-to-wide jump invites warping. Name the subject to keep ("the same panel"). https://www.seedance.tv/blog/seedance-first-and-last-frame , https://kolbo.ai/blog/first-last-frame-ai-video , https://blyth.ai/blog/first-frame-last-frame-ai-video-guide
- **[E]** Veo 3.1 separates "first frame", "asset references (up to 3)" and "last frame"; they are different jobs, not one reference pack. https://magichour.ai/blog/how-to-keep-products-consistent-in-ai-videos
- **[E]** No model has removed object drift, worst with transparent materials (our glass), reflections and fine detail. https://uselamina.ai/blog/how-to-make-consistent-ai-product-video-ads
- **[E]** Our own: Ref-to-Video with the scale plate in every call kept the MJ4U-111 lamp right; plain i2v (first frame only) let the ornament grow 50 % (`LESSONS-lamp-vs-ornament.md`).
- **[J]** Hand motion (lifting, turning the panel) is where a held object is re-drawn, so it is where size jumps. Keep hands still or slow in held clips; put the motion in the people (faces, eyes, a breath, a small step).

### 1.4 Why "near the camera" fails most
- **[E]** Perspective: apparent size scales with 1 / distance. Held at chest, the panel sits about 25-35 cm in front of the face. With the camera 1 m from the face, the panel is at about 0.7 m and looks ~1.4x bigger relative to the head than it really is. With the camera 3 m away it is only ~1.1x. (pinhole math, see nightjar above)
- **[J]** So "about as wide as his head" is physically wrong in a close shot: the model is told the panel equals the head, then adds its own enlarge bias on top. Size words must be tied to a camera distance, and the check must allow for depth.

### 1.5 How people really hold a small framed gift (convention)
- **[J]** (from gift, wedding and memorial photography habits; no single source found worth citing) The natural holds are:
  1. **Presenting**: both hands at the lower side edges, panel upright at chest or chin height, face of the panel toward camera, elbows bent and relaxed. Thumbs on the front frame edge, fingers behind.
  2. **Looking at it**: panel upright in both hands at lap or waist height, tilted back 20-30° toward the holder's eyes, seen over the shoulder or three-quarter.
  3. **Giving it**: one person holds it out at arm's reach by the sides; the other's hands reach in. Arm's length makes it look smaller, which is good.
  4. **Holding it to the light**: both hands up near a window, panel at eye height, light coming through. This is the most "suncatcher" pose and keeps it in the hung-size context.
- Never: flat on palms like a tray, against the chest like a baby, one hand from the top edge, or near the lens.
- **[J]** Framing rules that keep a small object small:
  - Show the whole holder at least from mid-chest up (medium shot) whenever the panel is held. The head and both hands must be in frame as the scale cue.
  - The panel should cover about **one-tenth to one-sixth of the frame width** in a 9:16 medium shot (see the size check numbers below). If it covers more, the shot is a close-up of the panel and needs no person.
  - Detail of the glass = a separate insert shot (panel alone, or panel in the window). Never combine "big readable glass" and "face" in one frame.
  - Ask for a longer lens from farther away ("85 mm lens, camera about 2.5 m away"). This shrinks the depth gap between panel and face.

---

## 2. Recommended method for our pipeline

### Frame stage
1. **One size card per concept, built first.** **[J]** A plate of the cast holding the real panel size, generated on GPT Image 2 (best size hold **[E]**), in pose 1 above, medium shot, 85 mm, head and both hands in frame. Measure it with the size check (section 5). Owner approves it. It becomes the size anchor for every held shot of that concept (today we do this only after the fact with "the first approved held frame").
2. **One window card per concept.** **[J]** The hung panel in its exact pane, shot square-on, with the pane edges fully in frame. Measure panel width ÷ pane width. This is the anchor for every hung shot.
3. **Reference order in every frame call** (few refs, one job each **[E]** from 05-visual-director): (1) size card or window card, labelled in the prompt as "size and hold reference", (2) product cutout for design only, (3) cast views. Drop the old hand-holding scale plate once the concept's size card exists, so two size references never disagree.
4. **Size wording tied to the body and the camera.** **[J]** Write size as a relation to body parts at the same depth plus the camera setup, never one ratio alone. Example for 6 in: "a small 6-inch (15 cm) panel, narrower than his shoulders, about the width of his face from cheek to cheek, held upright at chest height by its two side edges; medium shot from mid-chest up, 85 mm lens, camera about 2.5 m away; same size as in the reference image." For 8 in: "an 8-inch (20 cm) panel, about one and a third times the width of her face, ...". Keep "small" in the sentence; models push the other way **[E]**.
5. **One model per concept for held shots.** **[J]** GPT Image 2 for every held frame; Seedream 5.5 or Nano Banana Pro only for frames with no person or no panel. Mixing models in one scene mixes their size biases.
6. **No near-lens held shots.** **[J]** If the script wants the glass up close, make it an insert (panel alone, hands at most at the edges) and keep the face shots medium.

### Clip stage
7. **Prefer modes that carry the size reference into the clip** **[E]**: reference-to-video with the size card attached (our lamp result), or first + last frame where both frames are approved and measured. Plain i2v only for clips with no camera move and no hand move.
8. **Camera moves on held shots: none, or done in the edit.** **[E]** A push-in or pull-back is a crop in ffmpeg on an approved frame or a static clip (roughworks). The model only animates people.
9. **Clip prompt states what must not change**: "the panel keeps exactly the same size, shape and position in her hands; the camera does not move; no rotation; nothing added" **[E]** (blyth pattern). Hands still or slow.
10. **Make 2 takes of each risky clip** (held + any motion), measure both, keep the steadier **[E]** (roughworks). Budget this up front.

### QA stage
11. **Run the size check on every frame before the owner sees it** (section 5). Reject automatically when outside the band; show the owner only frames that pass, plus a contact sheet with all held frames of a concept side by side at the same face size (the current manual rule, now automatic).
12. **Run it on every clip** at 2 samples per second across the used window **[E]** (lesson 2 of the lamp file). Reject if the ratio moves more than 15 % within the clip or leaves the band.
13. **Log each check** next to the cost ledger row (ratio, verdict), so rejected frames show why.

---

## 3. Proposed wording for the size part of CLAUDE.md "Lock the product"

Replace the size sentences (from "real size anchored to the body" through "compare the panel against the head across all frames side by side, not one frame at a time.") with:

> Size is set by images and checked by numbers, not by words. Per concept, first make and get approval for one **size card** (the cast holding the real-size panel upright at chest height, medium shot, head and both hands in frame) and one **window card** (the hung panel square-on in its exact pane). Pass the matching card as the first reference in every frame and clip call; prompt the size against the face and shoulders together with the camera ("medium shot, 85 mm, about 2.5 m away"), never one ratio alone. Held shots are medium or wider: glass detail is its own insert shot, never a face shot with the panel near the lens. Camera moves on held shots are done in the edit. Before the owner sees any frame or clip, run `scripts/size_check.py`: panel width ÷ face width must sit in the concept's band (6 in: 0.9-1.25; 8 in: 1.2-1.65) and within 12 % of the size card; hung panels within 8 % of the window card's panel ÷ pane ratio. Why: models enlarge small products (GenScale 2026) and text sizes drift per frame; owner 2026-12-02 rejected panels as "weirdly big" and "very inconsistent".

(The hold and chain sentences stay as they are.) Note: `scripts/size_check.py` does not exist yet; this wording assumes it gets built (section 5).

---

**Model note (owner 2026-12-02: "why only research on gpt, not seedream?"):** the shortlist below leaned on GPT Image 2 because published benchmarks cover GPT Image 2 and Nano Banana, and our early tests (K21 B1, S6, K03 B3) favoured it. The later K03 1B 3-model test went the other way: Seedream 5.5 held a real 6 in size; GPT Image 2 and Nano Banana Pro oversized it (`K03/gatec/plenx-build/COMPARE-1B-3models.jpg`). No model wins every shot. **Run every size test on both Seedream 5.5 and GPT Image 2** (same prompt and refs), pick per shot, and check whether GenScale or any other published test covers Seedream.

## 4. Methods already tested: evidence table

The owner asked: "why not search for all methods been tested already, not just the causes?" This section lists every size, placement, hold and consistency method we have tried (4.1), then methods others tested with published numbers (4.2), then what to try next (4.3).

Verdicts: **works** = owner kept the result; **partial** = kept sometimes, or it fixed one problem and not another; **fails** = rejected or banned. Dates are 2026. Costs as logged in `marketing/facebook-ads/media-cost-ledger.csv`.

### 4.1 Our own tests

| Method | Where / when | Result | Cost | Verdict |
|---|---|---|---|---|
| **Frame stage** | | | | |
| Size words in the prompt (as wide as a mug, bowl, knob, palm, face, share of pane) on Nano Banana Pro | ledger, Gate B, 11-29 | Panel drawn 2.1-3.5x target (SP2 "~2.1x face width ~12 in", SCALE-SILL "~3.5x mug width") | $0.09 / frame | fails |
| Same-plane everyday object as the ruler (mug, bowl, doorknob beside the panel) | `MJ4U-003-C0/GATE-B-MANIFEST.md`, 11-29 | Nano Banana Pro "sizes it correctly next to a same-plane object"; not usable when the panel is held | | partial |
| Empty scene first, then Seedream 5 Pro places the panel in a red box measured in px per cm | `MJ4U-003-C0/_SCALE-TEST/`, `_SCALE-REBUILD/`, 11-29 | K11 sill hit 1.85x mug (about 6 in). Small boxes were ignored (panel filled 57-80 % of the pane); K09 overshot 1.3x | $0.07 / frame | partial |
| Box shrunk to 0.8x, offset, tight crop placement | `MJ4U-003-C0/GATE-B-FIX-PASS-2.md` | Most plates in band after pass 2; K03 and K21 windows waived | about $1.58 the pass | partial |
| Box placement for held and hung shots | `MJ4U-003-C0/GATE-C-STAGE1-BRIEF.md`, 11-30 | Owner: "too fucking fake", fingers both in front and behind; hung looked "like pasting the panel on the wall" | 13 placements | fails, banned |
| Cupped palms instead of a side grip | `GATE-B-FIX-PASS-2.md`, lesson 2 | Grip spacing sets the width (side grip gave a board about 2.4 face widths). Cupped palms put the chain behind 3 of 3 | | works for plates |
| "Chain falls behind" wording; bare panel when held (12-02) | `GATE-B-FIX-PASS-2.md`, `PLENX-BATCH-STATUS.md` | Fixed chain loops, but later "chain floating up" (K03 B4) and "ridiculously long" (K09 S6 v2); v4 gravity wording kept | | partial |
| One-pass Nano Banana Pro frame with refs: scene, cast, product scene, scale plate | `GATE-C-STAGE1-BRIEF.md`, 11-30 | K06 5a frame and clip worked; 5c drew a second panel until the plate ref was swapped | about $0.09 | works (K06) |
| Still edit to turn the panel (Nano Banana Pro) | `MJ4U-003-C0/_ANGLE-TEST/`, 11-29 | Turned 10-30° of the 30-40° asked; one take grew a hinged second panel | 5 takes | fails |
| Seedance 2.0 Mini orbit, pull a still at 2.4-2.8 s | `_ANGLE-TEST/`, routing table in `video-team/adapters/README.md` | About 25° at 2.6 s, clean before 3.2 s; H3 only 5-10° | $0.205 vs $0.20 | works |
| Seedream 5.5 (PlenxAI) frames with size words | ledger, 12-01 / 12-02 | Owner: "ridiculously big", "weirdly big", held "like a tray", "size inconsistent across K21 frames", B6c "3x bigger" | 12 cr | partial |
| Approved frame passed as the size reference (K21 B1-t2, K03 B3-sz, K06 plate) | `PLENX-BATCH-STATUS.md`, ledger 12-02 | K21 retakes, S6 and K03 B3 kept. K03 1B, S2, B4 v4-v6 "still too big (close framing ignored)" | | partial |
| GPT Image 2 vs Nano Banana Pro on kie | `PLENX-BATCH-STATUS.md`, ledger | GPT Image 2 "held product size best", Nano Banana Pro drew bigger; both first tries "far too big" | $0.05 vs 18 cr | partial |
| One hang spot per concept as a position reference | `PLENX-BATCH-STATUS.md` | K11 B2/B4 rejected "position inconsistent"; t2 with the fixed spot kept | | works |
| **Clip stage** | | | | |
| Plain i2v, first frame only (MJ4U-133 ornament) | `MJ4U-133-C0/LESSONS-lamp-vs-ornament.md`, 11-26 | Ornament passed at 1.1x face width and grew to 1.65x in the clip | | fails |
| Seedance Fast Ref-to-Video with the scale ref in every call (MJ4U-111 lamp, K10 retakes) | `LESSONS-lamp-vs-ornament.md` | Lamp held its size; K10 B5/B6 passed QA | | works |
| Seedance Mini push-in from a placed frame | `_SCALE-TEST/` | Size ratio held, but the glass art was redrawn near the camera | $0.205 | partial |
| H3 i2v | `K06/gatec/muse-test/RESULTS.md` | Panel "turns narrow after ~2.3 s" | $0.20 | partial |
| Muse with product image attached, exact description, locked camera | `K06/gatec/muse-test/RESULTS.md`, 11-30 | v3 held the panel all 10 s (v1 failed at 4 s); collar drifted | free tier | works (1 shot) |
| Omni Flash 1.2 with a paced prompt | `MJ4U-003-C0/K06/plenx-build/PLAN.md`, 12-01 | 5a done; H50 rejected (panel pushed onto the hook); it keeps acting after about 4 s | 48 cr | partial |
| **QA stage** | | | | |
| Measured ratio by hand (px ÷ face, palm, mug; reject more than 20 % over) | `LESSONS-lamp-vs-ornament.md`, ledger notes | Caught Gate B oversize; but a frame that passed at 1.1x still grew in the clip | free | partial |
| Side-by-side sheet of all frames of one concept | `PLENX-BATCH-STATUS.md`, 12-02 | Owner rule after the K21 inconsistency (e.g. `K03-SIZE-FIX.jpg`); no outcome logged yet | free | adopted, untested |

What this says: every text-only size method failed or half-worked. What held size was always an **image** carrying the size into the call (scale ref in every Ref-to-Video call, a fixed hang spot, a product image in Muse). Box placement worked on numbers but the owner banned it as fake.

Never tested yet: the size card and window card (section 2), size words tied to camera distance ("85 mm, 2.5 m"), Ref-to-Video with a size card on the suncatcher, first + last frame mode (H3 `i2v_fl`) for size, push-ins done in the edit, and `scripts/size_check.py`. Also, the routing table in `video-team/adapters/README.md` still names Seedream box placement for scale plates, though the owner banned it on 11-30.

### 4.2 Methods others tested, with published results

Only items with a reported test or measured number. "Rule" = the owner rule against pasting a flat product render over generated footage.

| Method | Source | What was measured | Fits our stack? |
|---|---|---|---|
| GPT Image 2 with product photo + metric size in prompt | GenScale, https://arxiv.org/html/2609.00525v1 | Product-with-human task: 78.9 % plausible size, 17.7 % too large vs 3.4 % too small | Yes, on kie and PlenxAI. No rule conflict |
| Nano Banana 2, same task | same | 75.6 % plausible, 20.0 % too large, 4.4 % too small | Yes (our nearest: Nano Banana Pro) |
| Seedream 4.5, same task | same | 74.9 % plausible, 16.9 % too large, 8.1 % too small | Partly: we run 5.5, which was not tested |
| Qwen-Image-Edit-2511 / FLUX.1 Kontext-dev / SD3.5 + IP-Adapter | same | 71.0 % / 63.2 % / 52.6 % plausible; all enlarge more than shrink | Weaker than what we use. Skip |
| Explicit resize edit ("make the panel N % smaller relative to her face") | same, Task 3 | Editors fix scale much better when told the target object, the reference object, the direction and the factor than when asked to find the error | Yes: a second edit pass on GPT Image 2, Nano Banana Pro or Seedream. It is a generative edit, not a paste |
| Rescale (diagnose, resize locally, reinsert) | same, section 5.2 | Lowered scale error for every source model; authors say "autonomous scale repair remains imperfect" | Partial: no confirmed code access; its reinsert step may count as compositing |
| Insert Anything (mask-guided in-context insertion) | https://arxiv.org/html/2504.15009 | Object insertion: PSNR 26.40, LPIPS 0.082, FID 28.31 vs AnyDoor 21.39, 0.183, 67.99. No size metric, but the mask sets the size | Not on kie or PlenxAI. It re-renders the object, yet is close to the banned box method |
| ObjectMate (several reference views) | https://research.google/pubs/objectmate-a-recurrence-prior-for-object-insertion-and-subject-driven-generation (numbers via a review) | With 3 refs: identity DINO 0.885, beats AnyDoor and Paint-by-Example. No size metric | No API. Lesson: 2-3 product views beat one |
| Video subject reference (Kling 1.6, Vidu 2.0, Pika 2.1, Hailuo S2V-01) | OpenS2V-Eval, https://www.emergentmind.com/topics/opens2v-eval-benchmark | Kling 1.6 best overall subject consistency (about 54.5 %); Hailuo best on faces. Size not measured | Kling reference mode is on kie. Identity evidence only |

**GenScale check: verified.** The arXiv page exists, is titled "GenScale: A Benchmark for Relative Object Scale in Image Generation and Editing", and shows the 78.9 % and 75.6 % figures, the enlarge-more-than-shrink pattern and Rescale. "Plausible" means within about 20 % of true size, scored by an automated judge calibrated against 9 human raters. On common objects the best score is only 56.5 %, with "mean regression" as the main error. The Wirestock summary page also opened and matches. The "NeurIPS 2026 datasets track" label in 1.1 was not confirmed.

No published measured result was found for: IC-Light relight compositing, Flux Redux product refs, Seedance reference mode, Runway references, Pika ingredients alone, Omni Flash or H3 subject reference, or AI ad-studio compositing pipelines. No benchmark measures product **size** in any video model. T2I-CompBench, GenEval and LayoutGPT size metrics were not checked.

### 4.3 Shortlist: best evidence, not yet tried

1. **Second resize pass with explicit numbers** (GenScale Task 3). Take 5 frames the owner rejected as too big; edit on GPT Image 2: "shrink the suncatcher to 70 % of its current size, about the width of her face; change nothing else". Measure before and after. About $0.25.
2. **GPT Image 2 for every held frame, with metric size plus a body cue** (best plausible rate, lowest too-large rate, and our own best result). Same held shot, 3 seeds each, "6-inch (15 cm)" alone vs "6-inch (15 cm), about the width of her face, medium shot". Measure the ratio. About $0.30.
3. **Ref-to-Video with the approved frame or size card in every call**, vs plain i2v. Our lamp result says it works; it was never run on the suncatcher. One K21 held clip, two modes, measured at 2 fps. Cost of 2 clips.
4. **2-3 product views as refs instead of one** (ObjectMate). One frame with 1 product ref vs 3 views (front, three-quarter, in hand), same seed idea. Judge identity and size. About $0.10.
5. **Kling reference mode for a held clip** (best subject consistency in OpenS2V; identity only, not size). Only if test 3 still drifts: one clip on Kling with the size card as the element, measured like test 3.

Test 1 is cheapest and fixes frames we already paid for, so run it first.

---

## 5. Automatic size check (outline)

### What it measures
- **Held frames:** `R = panel_width_px / face_width_px`. Real ratio for an adult face (cheek to cheek ≈ 5.9 in, the figure our lamp audit used) is 6 in → 1.02, 8 in → 1.36. Held 25-35 cm in front of the face at 2-3 m, perspective adds about 10-15 %. **[J]**
- **Hung frames:** `W = panel_width_px / pane_width_px` (pane = the glass area between bars), compared with the window card.
- **Consistency:** each frame's R (or W) against the concept's card, and the spread across all frames of the concept.

### Tools (all local, Mac, free)
- Face: **MediaPipe Face Detector** (`mediapipe` pip, BlazeFace full-range model for faces up to ~5 m). Returns a face box; use its width. Docs: https://ai.google.dev/edge/mediapipe/solutions/vision/face_detector/python **[J]** on fit; the library is standard.
- Panel: **OWLv2** open-vocabulary detector via Hugging Face `transformers` (`google/owlv2-base-patch16-ensemble`), text query "a small framed stained glass panel". Runs on CPU or Apple MPS in a few seconds per image. https://huggingface.co/docs/transformers/model_doc/owlv2 . Alternative: Grounding DINO (`IDEA-Research/grounding-dino-tiny`). **[J]**
- Fallback when the detector is unsure (score < 0.25) or finds two boxes: a tiny click tool (matplotlib `ginput`, two clicks on the panel's left and right frame edges). Takes 5 s per frame and is still far better than eyeballing.
- Panel width, not box width: the panel may be tilted. Use the box's **larger side** for an upright panel facing camera; for a panel tilted back (pose 2) use the width only, since height foreshortens.
- Pane width for hung shots: one-time manual click on the window card and on each hung frame (2 clicks). Windows vary too much for auto detection; it is quick.

### Script shape (`scripts/size_check.py`, ~120 lines)
```
size_check.py --concept K21 --size 6 --card FINAL/FF-B1-t2.png  frames/*.png
size_check.py --concept K21 --clip clips/S2.mp4   # samples 2 fps via ffmpeg
```
1. Load image (or ffmpeg frames at 2 fps for a clip: `ffmpeg -i clip.mp4 -vf fps=2 tmp/%03d.png`).
2. Face: MediaPipe, keep the largest face that is also nearest the panel box (the holder, not a bystander). Several people: pick the face whose box centre is closest above the panel.
3. Panel: OWLv2 top box above 0.25; else ask for 2 clicks.
4. Compute R; compare with the band for the size and with the card's R.
5. Write `size-check.csv` (file, R, card_R, delta %, verdict, method auto/click) and a contact sheet: every frame **scaled so the face is the same width**, panel box drawn, R printed. The owner's side-by-side look, made automatic.
6. Exit code 1 if any frame fails, so it can gate the batch.

### Thresholds (start here, tune after 20 owner-judged frames) [J]
| check | pass | warn (show with flag) | fail |
|---|---|---|---|
| held, 6 in, R | 0.90-1.25 | 1.25-1.35 | > 1.35 or < 0.8 |
| held, 8 in, R | 1.20-1.65 | 1.65-1.80 | > 1.80 or < 1.05 |
| held, vs size card | within 12 % | 12-20 % | > 20 % (lamp file used 20 % as the hard reject **[E]**) |
| hung, vs window card W | within 8 % | 8-15 % | > 15 % |
| clip, change over the used window | < 10 % | 10-15 % | > 15 % |
| spread of R across a concept's held frames | max/min < 1.2 | 1.2-1.3 | > 1.3 |

Calibration step (do first, 10 minutes): run the script on the frames the owner already approved (K21 FF-B1-t2, K03 KIE-GPT2-B3-sz, K06 approved held frames) and on the ones he rejected as "too big". Move the band edges so approved pass and rejected fail. If they overlap, depth is the cause: add a rule that close shots (face box wider than 30 % of frame width) are always flagged for a human look.

### Known limits [J]
- Face box width differs a little by detector and head turn; a profile face reads narrower and inflates R. Skip frames where MediaPipe's eye keypoints show a strong turn (eye distance < 60 % of box width) or use the card from the same angle.
- Depth is assumed similar (panel at chest). Pose 3 (held out at arm's length toward another person) reads small; give it its own band or the "vs card" check only.
- Transparent glass and the dark frame are usually easy for OWLv2 against a face and clothes; a busy window behind may confuse it. The click fallback covers this.

---

## 6. Open questions to test (cheapest first) [J]
1. Calibrate the size check on approved vs rejected frames (free).
2. One A/B on GPT Image 2: same held shot with the old wording vs the section 2 step 4 wording + size card first (2 frames, about $0.10).
3. One held clip on reference-to-video with the size card vs plain i2v, both measured (2 clips).
4. If the check is reliable, add it to the prompt guard flow so a batch cannot be shown without a `size-check.csv`.
