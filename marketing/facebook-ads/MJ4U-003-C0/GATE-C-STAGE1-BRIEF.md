# Gate C, stage 1: prompts for views 4–8, first frames and generated stills (Producer, 2026-11-29)

Gate B passed on 2026-11-29 (rulings at the end of `GATE-B-FIX-PASS-2.md`). Stage 1 makes the **stills** that every Gate C shot starts from. Stage 2 (video clips) comes after 07 accepts these stills.

**You write prompts only. You never run a paid call** (no kie, Seedream, Seedance, AtlasCloud or any generator; no `kie-cli.mjs run`). The Producer runs every paid call in the main session, in the order you give. Free local work is fine (PIL crops, name-free fills with `scripts/name_free_ref.py`, reading images).

## Read first
- Your concept's `refs/REFS-PLAN.md` (views 4–8 per person; must-not-change lists), `shotlist.md` (first frames and stills per shot), `asset-plan.md` (takes, sizes, sources), `05-NOTES.md`, `script.md` (caption pronouns for casting)
- `BRIEF.md` "Owner rulings 2026-11-29", `05-BRIEF-FOR-VISUAL-DIRECTORS.md` (product truth, method, **chain rule** at the end)
- `GATE-B-FIX-PASS-2.md`: the end sections (owner rulings, falling-chain wording, cupped palms)
- `research/reference/image-prompt-method.md` (Nano Banana Pro structure, LIMB rule, reference roles, positive framing)
- `research/reference/video-team/adapters/README.md` "Model routing by task"

## Accepted Gate B references
Use only files in `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/refs/` (not `_rejected/` or `_build/`). For each image the people views 1–3, the dog sheets, the name-free `P-SCENE*` panels, the angle views `P-34L/R` and the scale plates are accepted. **Pass the matching scale plate in every shot that shows the product** (E45).

## Rules for every prompt
1. **Format:** one JSON file per image in `marketing/facebook-ads/MJ4U-003-C0/<K>/prompts/gatec/<asset>.json`:
   `{"prompt": "...", "image_input": ["@file:<repo-relative path>", ...], "aspect_ratio": "...", "resolution": "2K", "output_format": "png"}` (Nano Banana Pro).
   Write references as `@file:products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/refs/<file>.png`. A view made earlier in this stage may be referenced by the path it will be saved at (`refs/<asset>.png`); the Producer resolves it at run time. Never write a URL.
2. Give every reference a role with the guard's words: character / style / pose / composition / background / texture ("structure and texture reference for the suncatcher").
3. **Views 4–8** take views 1–3 as the character references (never chain from view 4 to 5). Follow the must-not-change list word for word (rings, cuffs, hair, wardrobe).
4. **Product:** never re-describe the printed artwork or the name; the generator never draws lettering. Frame black. The name-free `P-SCENE` is the product reference.
5. **Chain rule (owner):** held or standing panel → "its black chain hangs loose from its two top corner holes and falls down behind the panel under its own weight; no part of the chain rises above the panel's top edge". A chain rising to a cup or hook belongs only in a hanging (window, door) shot.
6. **In hands:** prefer cupped palms (the panel standing on them) or a grip with no hand resting on the top edge. Name and place every limb (LIMB rule).
7. **Size:** Nano Banana Pro draws the panel ≈8–11 in whatever the cue. If a first frame shows the product where its size can be judged, plan it as **empty scene (NBP) → Seedream placement in a red box measured against the named anchor** (`scripts/scale_plate.py`; crop method when the box is under ~30 % of the image width). List the box measurement step for the Producer; you may draw the box yourself once the empty scene exists only if the Producer hands it back to you, so normally write the empty-scene prompt and a placement note with the anchor and target pixels.
8. **Casting** matches the caption pronouns; family connection, never a lonely giftee. No Christmas. No dog photo and panel in the same shot. A dog that has died never moves in the present.
9. Positive framing; aspect ratio from the shot (9:16 for 9:16 shots; check `shotlist.md`).
10. Stay inside the asset plan's take counts: write **one** prompt per still (retakes are re-runs of the same file).

## Deliver
1. The prompt files.
2. `marketing/facebook-ads/MJ4U-003-C0/<K>/gatec/RUNLIST.md`: a table in run order with these columns:
   - `#` · `asset` · `kind` (view / ff / still / empty / place)
   - `model`: `nano-banana-pro` or `seedream/5-pro-image-to-image`
   - `prompt file` · `save to` (`refs/<asset>.png` for views, `gatec/ff/<asset>.png` for first frames and stills)
   - `depends on` (assets that must exist first) · `self-check focus` (one line: what to look at)

   Views come first. Then the empty scenes and first frames that need no placement. Then the placements, each with a note giving the anchor, the px per cm method and the target box size.
3. Count the paid calls and the estimated dollars against the asset plan.

Do not commit and do not touch other concepts' folders. Reply with your run-list path, the number of calls, the estimated cost, and any shot you think should change (as a question, not a change).

## Lesson (2026-11-30, after the first empty-scene run)
The 05 checks rejected 12 of 25 empty scenes. In 9 of the 12, details the prompt did not lock drifted:
- trousers (khaki or jeans instead of charcoal)
- rings on bare-fingered people, and a watch
- hair (locs worn loose)
- casting (a different couple in K11 B2)
- a planter drawn instead of the dog bowl

The other 3 failed on framing or staging. **Every empty-scene or first-frame prompt carries, for each person in it, the full must-not-change list (wardrobe, hands, rings, hair, age, ethnicity) and the named props, not only the pose.** Placements run only on empty scenes that passed the check (owner, 2026-11-30).

Status 2026-11-30:
- **Built:** 129 Gate C images (views, locations, stills, empty scenes, 13 placements), ≈$11.4.
- **Placements:** 13 run (K01 HA, HB; K06 H50, H04, 3, 5a, 5b, 5d; K11 B3, B5a, B6; K21 A1, B1).
- **Re-run prompts written, not run:** K01 2a, 3, 5a, 5b; K06 5c; K11 B2, B4; K21 B2, S2, S3, S5b, S6.
- **On hold for owner rulings:** K03 1A; K21 S5a.

## Owner verdict 2026-11-30: in-hand placements look fake
Owner: "the placing on hand looking too fucking fake, the k01 ff-hb even have finger in front and behind the panel."
The Seedream box placement gets the size right but not the contact: the fingers don't wrap the panel, the lighting doesn't match, and in K01 HB the fingers sit both in front of and behind it. **All in-hand placements are stopped.** Hanging (window or door) placements are not affected. In-hand first frames need a new method, chosen by the owner, before any more spend.

## METHOD DECISION (owner, 2026-11-30): one-pass first frames, as with MJ4U-133
- **Held or in-hand shots:** one Nano Banana Pro call draws the person already holding the panel. References: the empty scene or location (background and composition), the cast views (character), `P-SCENE` (structure and texture), and the scale plate (style). Use at most 2 takes. Size is judged only by eye ("they only look at the panel"). Rings and props in other hands don't matter.
  - Proven on K06 5a: `gatec/ff/FF-5a-onepass.png` → H3 clip `gatec/clips/CLIP-5a-test.mp4`. The owner said "clip worked". Prompts: `K06/prompts/gatec/FF-5a-onepass.json`, `CLIP-5a-test.json`.
  - A natural hold, such as raising it by the chain with the other hand under it, beats any staged "cupped palms" pose.
- **Seedream box placement and the blend edit are rejected for held shots** ("too fake… no one ever holds a panel like that"). Placement stays only for hanging (window or door) shots, where it worked: K06 H04/5d and K11 B3/B5a/B6.
- **H3 clip prompt** (passes the guard): ≤100 words. One camera move and one action, plus a mood line. The constraint sentence uses "remain exactly as in the first frame". `ACK-SHOTS` is used for a single continuous beat.
- **Rule:** new methods are tested on one shot through to video before any batch (memory `test-one-shot-before-scaling`).

## Owner rulings 2026-11-30 (held shots unblocked)
- **K21 S5a:** use the script's alternative. The picket fence runs along her street front, matching the accepted PS2 window plate; the hedge between the yards stays, so both hooks agree. Rewrite `K21/prompts/gatec/S5a.json` to the `briefs/K21-S5a.md` alternative before running it.
- **K03 1A:** frame 1 shows Lady's head **and the tips of Buster's ears** through the torn corner, so the second dog reads by 1.0 s whatever the tear speed.

## K06 end to end with the one-pass method (2026-11-30, waiting for owner review)
- **Frames:** one-pass NBP for H50, 3, 5a-v2, 5b, 5c (5c needed take 2: with `SP2-door` as Image 5, NBP copied the hung panel and drew a second one; swapping in `SP1-hands-v6` fixed it, prompt `FF-5c-onepass-t2.json`). Hanging frames H04 and 5d come from the v2 Seedream placements (wider crops, no SP2), pasted back.
- **Clips:** all 7 on H3, 768P, one take each. No Seedance Mini comparison was needed. Run list `K06/gatec/RUNLIST-ONEPASS.md`.
- **5a re-made (v2):** the proven 5a test didn't match card 5a ("Mom finally took the collar down"). In v2, Mom lifts the collar off the hook.
- **Rough cuts (06):** `products/.../K06/gatec/cuts/K06-A-rough.mp4`, `K06-B-rough.mp4`; recipe `K06/gatec/ROUGH-CUT.md`. Open items: the 5b caption covers the panel base (E65); H04 has no door swing; music is a placeholder; 768P upscaled (review only); no 4:5 yet; 07 QA not run.
- **Spend this pass:** $2.13 (15 calls, all in the ledger). MJ4U-003 total ≈$29.50 of $80.

## Owner ruling 2026-11-30: hanging placements look fake too
Owner on the K06 H04 and 5d frames: "looking too fake, like pasting the panel on the wall, not natural." This overrules "placement stays only for hanging shots" above. **Seedream box placement is now rejected for every shot, hanging included.** Hanging frames come from a one-pass generation with the product reference attached (being tested on Muse Image: `products/.../K06/gatec/muse-test/RUN-SHEET.md`). The K06 rough cuts' H04 and 5d shots use the rejected frames and need new ones.
