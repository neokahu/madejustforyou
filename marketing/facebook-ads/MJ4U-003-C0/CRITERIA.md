# MJ4U-003-C0: criteria sheet (edit + final QA)

> **Status: LOCKED 2026-11-28 (product facts confirmed by the owner; caption rule added; timing and caption numbers from the 25 s timing research applied by the owner the same day)** (`products/suncatcher-dog-memorial/product.json`). Test MJ4U-003-C0: 6 concepts × 2 hooks = 12 ads, each in 9:16 and 4:5 = 24 files, plus 2 route-pair copies run outside the 12.
> **Changes after lock = S3 proposals only.** A new concern found by 06 or 07 is filed as an S3 "proposed criterion" for the user. It never turns into a fail after the fact. Only the user changes this sheet or waives an S2.
> **Users:** role 06 (Editor) builds to this sheet; role 07 (QA, final mode) judges every delivered file against it. Every line is a pass condition checkable on the delivered files (or, for the U group, on the upload package).
> **Sources (precedence top to bottom when they disagree):**
> 1. `marketing/facebook-ads/MJ4U-003-C0/BRIEF.md` (locked with the user 2026-11-27; "Rules carried" corrected the same day) and the user rulings in `research/reference/video-team/README.md` §6. **Product rendering follows the owner's rule** (memory `no-flat-render-over-generated-product`, 2026-11-25), which the corrected brief carries: it governs section F
> 2. `CLAUDE.md` hard rules (family connection, casting matches caption, ad-copy line breaks, media out of git)
> 3. `research/reference/video-team/concept-framework.md` §4 (hook elements) and §6 (C0 fixed list, test integrity)
> 4. `research/reference/video-team/README.md` §2 (rules) and §3 roles 06/07; `role-research/06-07-edit-qa.md` §2–§3
> 5. `research/reference/video-team/hook-framework.md` §5 (FR1–FR11) and §6c (arm distinctness)
> 6. `research/reference/script-method.md` R1–R24
> 7. Previous round sheet: `marketing/facebook-ads/MJ4U-133-C0/CRITERIA.md` (structure and round-generic rules)
> 8. Original template and house caption style for this same product: `marketing/facebook-ads/suncatcher-phase1/EDIT-CRITERIA.md`, `CAPTION-SHEET.md`
>
> **Product facts: CONFIRMED 2026-11-28** from the owner's product-page text: `products/suncatcher-dog-memorial/product.json` (F1–F12 + `not_claimed`). Placeholders mapped: F-LIGHT→F3, F-MATERIAL→F2, F-PRINT→F3, F-SIZE→F5, F-HANG→F6, F-PERSONALIZE→F7–F10. No price is stated anywhere (offer: none).
> Hero artwork: the real personalizer render of the breed silhouette + printed name (file path to be recorded with product.json; Phase-1 used `products/suncatcher-dog-memorial/assets/product-alex-german-shepherd.png`).

**How to read the "Lock" column.**
- **FIXED** = on the C0 fixed list (BRIEF "FIXED in every ad" + concept-framework §6). **Identical in every one of the 12 ads** (test integrity): a difference between ads is a broken test, not a style choice.
- **BRIEF** = a rule carried in BRIEF.md or ruled by the user.
- **HARD** = a policy, legal or production-correctness rule. Breaking it ships a wrong or rejected ad regardless of performance.
- **TEAM** = a video-team rule (README §2/§3, role specs).
- **report** = research or opinion grade. 07 measures and reports it as S3; it never blocks.

**Severity** (07): S1 blocker · S2 major · S3 minor. **PASS = zero S1 and zero S2.** S1 policy and rights items are never waived. A concept whose 2 ads (× 2 formats) don't all pass does not ship.
Strength labels are copied from each source: script-method STRONG / MODERATE / WEAK / HARD; 06-07 research [STRONG]/[MODERATE]/[WEAK]; decomposition [DATA]/[OPINION].

---

## (a) The criteria (77)

### A. Fixed list: identical in every ad (test integrity)

| # | Criterion (pass condition) | Source | Strength | Lock | Enforced (06 step · 07 check · sev) |
|---|---|---|---|---|---|
| E1 | Length **35.00s ±1 frame**, both formats, all 12 ads (owner ruling 2026-12-01; was 25.00 s: scenes changed too fast to follow the text and story) | BRIEF FIXED; CF §6 (15–25s); R10 | user-locked; R10 MODERATE; Meta Feed ≤15s [A] is the counter (see conflicts) | **FIXED** | 06 §2 step 2 · 07 T4, I3 · S1 |
| E2 | Every ad delivered as **9:16 and 4:5**; the 4:5 is **re-framed per shot** (no letterbox, no blind centre crop) | BRIEF FIXED; README §3-06 | [STRONG] Meta | **FIXED** | 06 step 8 · 07 T1, I3 · S1 |
| E3 | **Product visible from frame 1 (0.00s)** at VS1 or higher (HE8: present; ≥1/3 width = VS2; name legible = VS3), and **identifiable as a personalized dog memorial suncatcher by 1.0s** (the panel with the breed silhouette, in a window or in hands) | BRIEF FIXED (VS1+); CF §4a HE8, §6; R1; hook gate G1 | R1 **STRONG** | **FIXED** | 07 V6, C6 (frames 0.00 / 0.5 / 1.0) · S1 |
| E4 | **House caption style, same treatment in all 12 ads:** bold sans (house = Arial Bold), white, sentence case, black outline outside the glyph (10px at 1080w; ≥8px) + soft shadow, ~60px cap height at 1080w (84px font; scale ×1.333 at 1440w), ≤2 lines, centred, hard on/off (no fades) | BRIEF FIXED ("captions, house style"); CAPTION-SHEET final D5; caption-design | outline > shadow: verified 3-0 | **FIXED** | 06 step 5 · 07 C4, I3 · S2 |
| E5 | **Hook caption on screen by 0.5s** (HE6 TM1/TM2) | CF §4b (fix by rule); decomposition "Captions" row | [DATA] / MODERATE | **FIXED** | 07 frames 0.00 / 0.5 · S2 |
| E6 | **One music bed in all 12 ads:** AI-generated on a paid/commercial plan, the **same file hash**, starting on frame 1 at the **same track offset**; audio runs the full 25s | BRIEF FIXED; CF §6; R13 | R13 MODERATE | **FIXED** | 06 step 6 · 07 T3, I2 · S1 |
| E7 | **No VO or dialogue**, unless the concept's locked script declares dialogue because its format needs it; then the same voice and lines in both ads of that concept | BRIEF FIXED; R13; README §5 (voice per concept) | R13 MODERATE | **FIXED** | 07 S1 (vs script) · S1 |
| E8 | CTA button **"Shop Now"** on every ad | BRIEF FIXED; R8 | R8 MODERATE | **FIXED** | upload · 07 I5 · S1 at upload |
| E9 | **End card identical in all 12 ads:** the text **"Personalize yours"** verbatim + the store name lockup, the only CTA in the video, on screen **≥2.0s through the last frame**, over a **moving** plate of the real artwork that shows **that ad's own design** (the same breed silhouette and name as in that ad's story; no frozen card); same text, treatment, position, start time and move in every ad, and the plate frames are pixel-identical between ads that share a design (always between the two ads of a concept, E13) **Start time: 22.50 s, run to 25.00 s, in all 12 ads (Producer ruling 2026-11-28, BRIEF).** | BRIEF FIXED; BRIEF rules carried (end card shows the ad's own design); R8; R12; 06 step 7 | R12 WEAK (moving end); single CTA [STRONG] | **FIXED** | 06 step 7 · 07 B2, I1, I3, S1 · S1 |
| E10 | **Offer: none.** No price, discount, "sale", free shipping, bundle, deadline, "order by", "arrives by" or "in time for" claim anywhere: picture, captions, VO, end card or ad copy | BRIEF FIXED ("no discount, no deadline or arrival claim") | user-locked | **FIXED** | 07 S1, P2 · S1 |
| E11 | **Advantage+ creative enhancements that alter the video OFF** (auto-crop, text, music, overlays, touch-ups); asset customization **9:16 → Stories/Reels, 4:5 → Feed**; settings recorded | BRIEF FIXED; 06-07 I5 | [STRONG] Meta dev docs | **FIXED** | upload · 07 I5 · S1 at upload |
| E12 | **Hook elements fixed by rule** (not C0 variables): hook audio cue = bed only or a sync hit on the onset (AU0/AU1; AU3 only in a declared-dialogue concept); hook caption **≤10 words** | CF §4b (user directive 2026-11-19); hook card spec | MODERATE | **FIXED** | 07 C1, S1 · S2 |

### B. Test integrity inside a concept and across the round

| # | Criterion (pass condition) | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E13 | The two ads of a concept (`K{nn}X{n}-H{a}` and `-H{b}`) are **frame-identical and audio-identical outside the hook window**: zero frame-hash/pixel diff, same music offset and gain, LUFS within 0.2 LU | README §2.8; 06-07 I1/I2 | STRONG (house framework) | TEAM | 06 step 3 (control first, hook swapped) · 07 I1, I2 · S1 |
| E14 | The hook window (0.00 → its declared end, incl. the hook caption, ≤3.2s; **up to 5.0 s when a hook sentence runs onto a second caption card**, owner ruling 2026-11-28; **at 35 s the hook sentence is one card held over the hook shot and the next shot, up to ≈6.6 s**, owner ruling 2026-12-01; a hook card may drop to 70 px when 76 px leaves the side safe zone) is written in the concept's locked script and is the **same declared length in both ads** of the concept, so the body starts on the same frame. Everything inside the window, including the second card, is part of the tested hook | follows from E1 + E13; CAPTION-SHEET D4 precedent | n/a | TEAM | 07 I1 · S1 |
| E15 | The two hooks of a concept **differ in the frame-1 picture** (subject, framing or onset event), never by caption only | hook-framework §6c; README §3-03 | [STRONG] Meta groups same-visual ads | TEAM | 07 frame 0.00 of both ads · S2 |
| E16 | Each concept's frame 1 differs from the frame 1 of every ad of **another** concept, and of every running ad, on ≥2 of setting, cast, framing, colour (scene ledger). A route-pair copy (E18) is exempt against its own original only | README §3-05 scene ledger | [STRONG] Meta grouping; window is house | TEAM | 07 vs `marketing/facebook-ads/_ledgers/scene-ledger.csv` · S2 |
| E17 | **Route lock:** every generated video shot in an ad comes from **one video route** (model + platform), recorded in the ad's recipe; no ad mixes routes. Both ads of a concept use the same route (follows from E13). If a route fails mid-build, the whole concept moves to the next route in the brief's order and is rebuilt; the switch is logged. Stills, real artwork and real photos are not video shots, but their tool is recorded too | BRIEF route lock (owner 2026-11-27, council recommendation) | user-locked | **BRIEF** | 06 recipe · 07 recipe vs per-shot source log · S1 |
| E18 | **Route pairs (2):** each pair copy is **identical to its original except the video route**: same script, shot list, framing, shot in/out timing, captions, name close-up stills, end card plate, music file/offset/gain and end card; only the pixels of the generated video shots differ. Named with VAR `E0` on a separate `v`, logged as a route pair, run outside the 12 ads, and judged against this whole sheet | BRIEF route lock + naming | user-locked | **BRIEF** | 06 (pair built from the original's recipe) · 07 recipe diff (only the route field and generated-shot hashes differ) · S1 |
| E19 | **Naming:** file `MJ4U-003_C0_K{nn}X{n}-H{nn}_E0_{916\|45}_v{NN}.mp4`; Meta ad name = ad key `MJ4U-003_C0_K{nn}X{n}-H{nn}_E0_v{NN}`; codes match `cells.csv` / `hooks.csv`; no delivered version overwritten | BRIEF; README §4a | MODERATE | TEAM | 07 I4 · S2 |
| E20 | **Whole concepts ship:** both hooks × both formats pass, or the concept waits (no concept with 1 ad or 1 format) | 06-07 §3 | STRONG for us | TEAM | 07 verdict · S1 for the concept |

### C. Technical spec (measured on the delivered file)

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E21 | 9:16 ≥1080×1920 (target 1440×2560); 4:5 ≥1080×1350 (target 1440×1800); square pixels; nothing below 1080 upscaled and called 1440 | README §3-06; Meta Ads Guide | [STRONG] | TEAM | 07 T1 · S1 |
| E22 | H.264, progressive, constant fps equal to the recipe fps (same fps in all 12 and in the route pairs), no edit lists | 06-07 T2 | [STRONG] | TEAM | 07 T2 · S1 |
| E23 | Stereo AAC ≥128 kbps | 06-07 T3 | [STRONG] | TEAM | 07 T3 · S1 |
| E24 | Integrated **−16 LUFS ±1** (−18 ±1 if declared dialogue leads); **true peak ≤ −1 dBTP measured after encoding**; no clipping | README §3-06; AES TD1008 | [STRONG] standard / [MODERATE] applied to Meta | TEAM | 06 step 6 · 07 T5 · S2 |
| E25 | No unplanned black (≥2 frames), freeze (≥0.5s) or silence (≥0.3s) | 06-07 T6 | [STRONG] broadcast QC | TEAM | 07 T6 · S2 |
| E26 | ≤3 flashes in any 1s (sun glints and glass sparkle count); no shock or sensational imagery | WCAG 2.3.1; 06-07 T7, P6 | [STRONG] | HARD | 07 T7, P6 · S1 |

### D. Hook (0–3s)

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E27 | **Muted 0–3s cold read:** someone who did not build the ad says what is sold (a personalized dog memorial suncatcher) and who it is for. **The product and the ad's meaning are clear by 3.0 s** (Meta/Nielsen: 47% of a video ad's value lands in the first 3 s) | G1; 06-07 C6; R7; research `role-research/ad-timing-25s-2026-11.md` (owner applied 2026-11-28) | **STRONG** | TEAM | 07 C6 · S2 |
| E28 | **The opening shot moves:** an onset by 0.5s (ON1–ON5; never a static frame 1). Aim for **a small surprise or unexpected beat inside the first 3 s**, then let the feeling rise (reported, not a gate) | R4; CF §4a HE3; README §3-05; Teixeira et al. 2012 via research `role-research/ad-timing-25s-2026-11.md` (owner applied 2026-11-28) | onset R4 MODERATE · early surprise **STRONG** | TEAM (onset) · report (surprise) | 07 V6 · S2 (onset) / S3 (surprise) |
| E29 | Hook shots are **1.0–2.5s** each | README §3-05 rhythm | MODERATE (front-loaded value) | report | 07 · S3 |
| E30 | The body **pays the hook's promise within 3s of the hook's end**, and the core promise is paid **by about 10 s** (≈40% of runtime). 15.0 s is a backstop only: paid after 15.0 s is S2; between 10 and 15 s is reported (S3). Late emotional payoff is fine; a late reveal of what the product *is* or *means* is not | hook gate G3; README §3-04; research `role-research/ad-timing-25s-2026-11.md` (owner applied 2026-11-28) (Kantar: long ads with late reveals underperform; Baker 2004, Teixeira 2010) | early product + weave **STRONG** · the exact second MODERATE (no study tests it) | TEAM | 07 S2 (watch hook + next 3s) · S2 after 15.0 s, S3 at 10–15 s |
| E31 | **If a hook is fake-reality (F4):** a truth frame (the real suncatcher in a real setting) by ≤1.5s; the impossibility acts on the world around the suncatcher, never on the suncatcher or its light (it never glows by itself, floats, moves, animates its silhouette, changes its print, or throws light without sun); the impossible part is obviously impossible; no fake UI; no "real" / "true story" text | hook-framework FR1–FR3, FR8, FR9 | **HARD** | HARD | 07 S2, P2 · S1 |

### E. Pacing, cuts, camera

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E32 | **Hard cuts by default.** A dissolve (≤0.4s) only at a time/place jump marked in the locked script; never at the hook boundary or inside the hook window | R11; 06 step 4; CAPTION-SHEET D2; suncatcher D2 | R11 MODERATE | TEAM | 06 step 4 · 07 T8 · S2 |
| E33 | **Detected cuts = planned cuts** (scene detection vs the recipe; a missing cut = a mushy dissolve, an extra one = a glitch) | 06-07 T8; director §0 | [STRONG] own measurement | TEAM | 07 T8 · S2 |
| E34 | Non-hook shots **2–5s**, lengths varied; **no two consecutive shots the same length** (equal = within ±1 frame) | R11; README §3-05; script-method pre-flight; suncatcher E15 | R11 MODERATE | TEAM | 07 cut list · S2 |
| E35 | Cut rate reported per ad (gift median 0.22 cuts/s, max 0.50; 05 provisional target ≈0.4; the user asked for slower cutting in emotional ads, suncatcher 2026-10-09) | R11 evidence; README §3-05; suncatcher (c) | directional; n=1 | report | 07 · S3 |
| E36 | Motion gate reported: hook3 ≥8, motion ≥6, cuts/s ≥0.15, onsets/s ≥0.25, static ≤10% | `research/scripts/motion_qa.py` | n=1 benchmark | report | 06 self-check · 07 T8 · S3 |
| E37 | **One camera move per shot**; every still moves from its first frame to its last (never a frozen frame); the **closing frame moves**; Ken Burns on name stills is slow (the suncatcher re-edit cut zoom speed ~40%: ≤1.3× over a body shot) | README §3-05; R12; 06 step 4; suncatcher (f) item 3 | R12 WEAK; TEAM rule | TEAM | 07 V6 · S2 |
| E38 | Only shots accepted by 07 shot mode (Gate C) are used, and only inside their **verified in/out window** | README §3-05/07 | TEAM | TEAM | 07 vs recipe · S1 |

### F. Product truth (MJ4U-003 dog memorial suncatcher)

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E39 | **Scene shots use the product as generated.** In every scene shot the suncatcher is the one the generator drew from the real-product references (scale-anchored plate, artwork file). If it is **on-model** (silhouette, outline, colours and build match the references, E42) it is left alone. If it is off-model, the shot is rejected and regenerated (07 shot mode), never patched. **Never paste a flat render of the artwork over a generated product**, in any shot | Owner rule (memory no-flat-render-over-generated-product, 2026-11-25); BRIEF rules carried (corrected 2026-11-27); README §2.5 | **HARD** (owner) | HARD | 06 (no overlay layer on scene shots in the recipe) · 07 V3 · S1 |
| E40 | **The real artwork appears in exactly two places:** a dedicated **name close-up**, which is a high-res still of the real artwork with the camera move added in the edit (never a generated push-in: rigid panel, letterforms drift), and the **end card** (E9). Nowhere else | Owner rule; BRIEF rules carried; R22; suncatcher E23 | **HARD** | HARD | 07 V3 · S1 |
| E41 | **A generator never writes the dog's name.** No generated scene shot shows a readable name or lettering on the panel (a legible generator-drawn name = reject the shot). The name is read only in the name close-up and the end card, where it is **exact** (character for character vs the artwork file and the caption sheet) and **legible by eye on ≥5 frames**; ≥100px wide at 1080w (≥133px at 1440w) while it is the read | Owner rule; BRIEF rules carried; R2; R23; suncatcher E27; 06-07 V4 | R2 STRONG; R23 HARD | HARD | 07 V4, C1 · S1 |
| E42 | **On-model test for the silhouette:** in generated scene shots, the panel's silhouette reads as the same breed and pose as the artwork file (ears, muzzle, build, tail) at playback size, and is never mixed with another breed; in the name close-up and the end card it is the artwork file itself. Off-model = reject and regenerate (E39) | Owner rule; BRIEF; R21; FR1 | **HARD** | HARD | 07 shot mode + V3 · S1 |
| E43 | **Light and shadow are physically plausible.** Coloured light or a projected shape appears only where direct sun passes through the panel; its direction, angle and length agree with the window and the sun in that shot; no projection in overcast, night or lamp-lit shots; the projection is softer and larger the farther the surface is; it is never brighter, sharper or more saturated than the real product makes (FR1, FR2: "a sharper name on the wall, light without sun" is the worst case). A projection in a scene shot is judged as generated, like the product (E39): it is left alone when plausible and on-model, rejected and regenerated when not, and never replaced by a pasted render. A projection never carries readable lettering (E41) and is **never the name proof**. The panel gives off no light of its own: it looks lit only when real light is behind it. **The real product (F3): UV print on the frosted back of clear acrylic, "light comes through soft"** (product.json). Projecting coloured light or the name onto a wall is in `not_claimed`: no caption, copy or proof beat claims it; a soft coloured glow in a sunlit scene may appear only as plausible generated light, never as a feature | FR1, FR2; R21; suncatcher Phase-1 shots (wall light, window light) | **HARD** | HARD | 07 V3, P2 · S1 |
| E44 | **Shape and build as shipped:** outline, material, finish, and which side(s) carry the print match the real product (F2: 3 mm ash plywood frame over 2 mm clear acrylic; F3: UV printed in reverse on the matte frosted back; F4: cut to the artwork's shape); no raised, embossed or extruded relief unless the product has it; no glass claim: it is "stained-glass style" acrylic, never "real stained glass" or "glass" in picture or copy (product.json `not_claimed`) | R21; FR1; P2 | **HARD** (Meta "accurately represent") | HARD | 07 V3, P2 · S1 |
| E45 | **Scale is anchored:** the panel's size agrees with one of the real sizes (F5: 4 in, 6 in or 8 in across), chosen per ad and held and the scale-anchored plate in every shot (in hands, in a window, against a sill); the same size in every shot of an ad; when hung, it hangs by its real hanger (F6: 6 in and 8 in on an 11.8 in black chain with a suction cup; 4 in on a hanging string) | README §3-05 reference lock; memory ad-style (scale-anchored product ref) | **HARD** | HARD | 07 V3 · S1 |
| E46 | The artwork shown is an **orderable design**: only breeds, name lengths and fields the personalizer offers (F7: up to 6 dogs, each with its own breed and name; F8: 100+ breeds; F9: names up to 12 characters or none; F10: ten stained-glass backgrounds) | P2; MJ4U-133 E42 pattern | **HARD** | HARD | 07 P2 · S1 |
| E47 | **No invented facts:** no stats, counts, ratings, reviews, testimonials, materials, sizes or claims outside product.json (e.g. "handmade", "real glass", "lasts forever", "#1", "10,000 pet parents", shipping speed). Until product.json is confirmed, picture, captions and copy cite no product fact at all | README §2.7; BRIEF; FTC rule 2024 | [STRONG] statute | HARD | 07 P2, P4 · S1 |

### G. Casting, story, connection

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E48 | **The dog in the story matches the artwork:** any dog shown (photos, memories, a collar tag) is the breed of the printed silhouette (ears, muzzle, build) and is the same dog in every shot; the name in captions, tags or dialogue matches the printed name | R19; BRIEF; README §2.6 | **HARD** | HARD | 07 V1 · S1 |
| E49 | **Casting matches the caption:** every pronoun, role word and name in captions or dialogue matches the person on screen (gender, age, role); no hands-only hand-off where it matters who gives and who receives | CLAUDE.md hard rule; memory casting-matches-caption; 06-07 V1 | **HARD** (house) | HARD | 06 step 1 · 07 V1 · S1 |
| E50 | **Same identity in every shot** (face, hair, clothes, the cast sheet's must-not-change list) | 06-07 V1 | TEAM | TEAM | 07 V1 · S1 |
| E51 | **No morphs** (hands, fingers, faces, the dog) and no spurious objects | 06-07 V2 | TEAM | TEAM | 07 V2 · S1 on the product, a face or the dog, else S2 |
| E52 | **Connection, never a lonely mourner:** at least one shot shows another person with the mourner or with the suncatcher (giving it, hanging it together, a hand on a shoulder); the mourner is never shown alone with the product as the payoff | BRIEF; CLAUDE.md hard rule; R17; README §2.6 | R17 WEAK, kept as a house rule | HARD (house) | 07 S3 · S2 |
| E53 | **Memorial truth:** the deceased dog never moves, returns, speaks or "visits" in the present; memories only in a clearly past grade; a real customer photo of the dog is never animated; the silhouette and its light stay inanimate. Every person on screen is alive and present-tense | FR5; R18 | **HARD** | HARD | 07 S3, P6 · S1 |
| E54 | **No Christmas.** No Christmas tree, ornaments, stockings, wreaths, Santa, red-and-green holiday wrap, holiday lights as decor, "holiday" or "first Christmas without him" copy, or any dated occasion. Evergreen memorial only | BRIEF Season (owner 2026-11-27) | user-locked | **BRIEF** | 07 S1, P2 · S1 |
| E55 | **Each shot shows what its line says** (picture matches caption) | README §3-05; 06-07 S2 | TEAM | TEAM | 07 S2 · S2 |
| E56 | **Beat map, hook caption, every caption and the end-card text match the locked script and caption sheet verbatim** (spelling, the name, punctuation) | 06-07 S1, C1 | plan | TEAM | 06 step 1 (diff) · 07 S1, C1 · S1 for the name/hook/CTA, else S2 |
| E57 | **Peak late, end on the peak:** the main emotional peak lands late (about 17–23 s of 25) **with the product in frame**, and the ad ends on or right after it, not after a long tail. Any mid-story turn is separate from the peak. The old 55–65% pivot rule is dropped (no evidence for any percentage) | research `role-research/ad-timing-25s-2026-11.md` (owner applied 2026-11-28) (peak-end rule in ads: Baumgartner 1997; Unruly/Affectiva) | rule **STRONG** · the 17–23 s window WEAK (our translation) | report | 07 S3 · S3 |
| E58 | Personalization as the hero visual: report the seconds in which the silhouette and the name are legible | R2 | STRONG, but no number given | report | 07 · S3 |

### H. Captions and text policy

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E59 | **Captions carry the story muted:** the cold reader (E27) can retell the story at the end, sound off | R7; 06-07 C6 | R7 **STRONG** | TEAM | 07 C6 · S2 |
| E60 | **Reading budget:** each caption ≤2.5 words/s **and ≤17 characters/s**; on screen at least **0.5 s + 0.33 s per word, never under 1.5 s**; ≤2 lines, **≤25–30 characters per line on 9:16, ≤8 words per caption card**; ≤55 caption words per ad as the hard cap. 35–45 words is a guide, not a limit. **Owner rule (2026-11-28): captions tell the storyline in connected, complete phrases; never short, curt fragments.** A sentence may run across two caption cards; use the words the story needs, without padding | README §3-04; CAPTION-SHEET D3; research `role-research/ad-timing-25s-2026-11.md` (owner applied 2026-11-28) (Netflix, BBC subtitle guidelines; System1: heavy on-screen text lowers emotion 7–12%) | reading speed **STRONG** · per-card limits MODERATE | TEAM | 07 C2 · S2 |
| E61 | **No flashes or movement:** the next caption starts on the frame the last one ends, or after a clean gap ≥0.5s; no caption moves, reflows, adds lines or changes band while up; no word-by-word pop-in (word highlight only with declared dialogue, inside a stable phrase) | README §3-06; suncatcher E36 | verified (no-lift) / TEAM | TEAM | 07 C2 (caption on/off ±0.1s) · S2 |
| E62 | **Safe zones:** 9:16 keeps all text and the logo out of the top 14%, bottom 35% and 6% each side, and clear of the lower-right action rail; 4:5 keeps ≥10% bottom and ≥6% sides | README §3-06; Meta safe-zone page; suncatcher F9 | [STRONG] (9:16) / [WEAK] (4:5) | TEAM | 07 C3 · S2 (S1 if the CTA or the name is covered) |
| E63 | **One fixed caption band per ad per format** (the end-card text is a separate fixed element, E9) | README §3-06; suncatcher D6 | TEAM | TEAM | 07 C2 · S2 |
| E64 | **Contrast:** each caption is readable at the lowest-contrast frame it crosses (≥3:1, large/bold text), including over bright glass and sunlit walls | caption-design; WCAG 2.2; suncatcher E29 audit | verified 3-0 / [STRONG] | TEAM | 07 C4 · S2 |
| E65 | Captions **never cover a face, the silhouette, the name, the projected light when it is the payoff, or the payoff** | caption-design #5; 06-07 C5; suncatcher E35, F10 | verified checklist | TEAM | 07 C5 · S2 |
| E66 | With declared dialogue: captions match the spoken words, timing within ±0.2s | 06-07 C7 | TEAM | TEAM | 07 C7 · S2 |
| E67 | **Describe the characters, never the viewer.** No caption, VO, end-card line, primary text or headline asserts, asks or implies the viewer's grief or loss, or any other personal attribute (age, family status, health, money, religion). Fails: "your dog died", "are you grieving", "lost your best friend?", "missing him?", "for anyone missing their dog". Third-person character lines pass ("He waited by this window for 11 years"). Second-person *relationship* lines pass only if they imply nothing about the viewer's own loss (user ruling 2026-11-18) | R6; README §2.4; BRIEF (Meta Personal Attributes) | **HARD** | HARD | 07 P1 · S1 |
| E68 | **No fake testimonial:** the story is never framed as a real customer or review; no "real", "true story" or "actual customer" over synthetic footage | FTC rule 2024; FR9; 06-07 P4 | [STRONG] | HARD | 07 P4 · S1 |

### I. Brand, rights, finish

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E69 | **Store name and logo:** correct lockup, spelled correctly, wordmark ≥~40px tall at 1080w, over moving picture, inside the safe zone | 06-07 B1, B3; suncatcher F13 | [STRONG] single CTA / [WEAK] size | TEAM | 07 B1, B3 · S2 (S1 for a misspelling) |
| E70 | **Music licence evidence in the recipe:** service, paid/commercial plan tier, generation date, terms URL; no consumer-library or licensed commercial track | BRIEF FIXED (paid plan); README §6.2; 06-07 P3; Meta Reels guide | [STRONG] (Meta) / gap (AI terms) | HARD | 06 input 6 · 07 P3 · S1 |
| E71 | **AI-performer disclosure: none**, by user ruling 2026-11-18 (NY GBL §396-b known). Identical across all 12 ads and the route pairs | README §6.1 | user ruling | BRIEF | 07 P5 · PASS by ruling (S1 if a disclosure appears on some ads only) |
| E72 | **4:5:** no face, silhouette, name or payoff light on or past the crop edge in any shot | 06-07 V5; suncatcher F11 | [STRONG] Meta "frame your story" / house | TEAM | 06 step 8 · 07 V5 · S2 |
| E73 | **Grade continuity;** no flicker or temporal shimmer in generated clips at playback speed (glass and light patterns are the usual source) | 06-07 V7 | TEAM | TEAM | 07 V7 (real-time playback) · S2 / S3 |

### U. Delivery and upload package

| # | Criterion | Source | Strength | Lock | Enforced |
|---|---|---|---|---|---|
| E74 | **Build recipe per ad:** every source with its hash and in/out points, the **video route** (E17), per-shot transforms per format, caption-sheet version, music hash + offset + licence, loudness target, render settings, the tool as free text; it re-renders an identical frame hash on a sampled segment | README §3-06; BRIEF route lock | TEAM | TEAM | 06 · 07 I (recipe check) · S2 |
| E75 | **Self-check and contact sheet delivered:** frames at every cut ±1 frame, every caption change, first and last frame, both formats; measured self-check values (07 reads them only after measuring) | 06-07 §2 | TEAM | TEAM | 06 · 07 · S2 |
| E76 | **Media out of git**; Drive backup (`scripts/backup-media.sh`) only when the owner asks; one row per ad × format (route pairs included, marked as such) in `products/_registry/ad-creatives.csv` + Sheet re-pushed, QA status `PENDING` until 07 rules | CLAUDE.md; README §2.9 | house rule | HARD (house) | 06 · 07 I4 · S2 |
| E77 | **Ad copy:** primary text authored as an array of lines in `products/suncatcher-dog-memorial/ads/ad-content.json` (to be created), line-broken (never a paragraph), passing `engine/upload_draft.py --validate-only`; it carries no offer (E10), no viewer-attribute line (E67), no Christmas (E54) and no unconfirmed fact (E47) | CLAUDE.md; memory ad-copy-linebreak-format | house rule | HARD (house) | upload · S2 (S1 if it breaks E10, E47, E54 or E67) |
| E77b | **Ad text lengths (owner adopted 2026-12-05):** primary text line 1 ≤40 chars, product + "breed and name" in the first 125, total 120–250 (cap 300), one fact line, no bullets/emoji/link; headline ≤27; description ≤25; button Shop Now; headline/description/button identical across the round; no element repeats a caption word for word | `research/reference/meta-ad-copy-method-2026-12.md` (Meta Ads Guide specs) | lengths **STRONG**, total WEAK-MODERATE | HARD | `upload_draft.py --validate-only` · S2 |

---

## (b) QA sampling for this round (07 final mode)

Per file: frames at 0.00, 0.5, 1.0 and 3.0s · every planned and detected cut ±1 frame (reconcile the lists) · every caption on/off ±0.1s · each shot's midpoint · the last frame · every name beat on ≥5 frames · every shot with sun or projected light checked against E43 (sun direction, surface distance, no light without sun) · then one real-time viewing on a phone-sized screen muted, and one unmuted.
Per concept: the two ads compared outside the hook window (E13), frame 0.00 of both (E15), and the route field of both recipes (E17).
Per route pair: the recipe diff against its original (only the route and generated-shot hashes differ), captions, music and end card compared frame by frame (E18).
Per round: the end-card window across all 12 ads (E9), the music hash and offset (E6), frame 1 of every concept against the other concepts and the scene ledger (E16), and a Christmas sweep of every shot and the ad copy (E54).
Defect line: `[S#] file · mm:ss.ff–mm:ss.ff · E# · evidence · fix owner (Editor / 05 shot / 04 script / User) · re-check items`. A re-check reruns groups A, B and C plus the failed items.

## (c) Dropped from the source sheets and why

From the MJ4U-133-C0 sheet (ornament-specific):
1. **Turntables of a wooden ornament** and the "3 mm wood edge, blank back" body description (E37/E40 there). Replaced by suncatcher body and artwork rules (E39, E44).
2. **The 4-digit year** in every name/year rule (E38, E39, E53, E60, E67 there). The suncatcher has one name; no year is assumed.
3. **The hanging cord through a hole** (E41 there). Replaced by "its real hanger" (F6, E45).
4. **Christmas framing:** "arrives by Christmas" in the offer rule and gathering "at the tree" in the connection rule (E10, E48 there). Now banned outright (E54).
5. **Santa hats and the snowy ledge** in the shape rule (E40 there).
6. **Family-tree printed names list:** 2–10 members, the character set, names ≤15 characters, pets as personalizer breeds (E42 there), and casting every family member to a printed figure (E44 there). Replaced by "the dog matches the silhouette" (E48) and "orderable design" (F7–F10, E46).
7. **Ornament scale rules** for 4 / 5 / 7 in (E41 there). Replaced by the real sizes (F5, E45).
8. **The 75px multi-name legibility amendment** (2026-11-25, E39 there). It was made for several small names on one ornament; this product has one name, so the template's ≥100px stands (E41).
9. **The 133 rule that the printed face is always the real artwork, composited and tracked, with a generated face as a placeholder** (E37 there): dropped. The owner's rule replaces it: scene shots keep the generated product when on-model, no flat render is pasted over it, and the real artwork appears only in the name close-up and the end card (E39, E40).
10. **Product fact line** (F1–F10 for the ornament) and its hero artwork path.

From the suncatcher Phase-1 template (concept-specific or superseded):
11. The fixed Structure A beat map 0–2 / 2–6 / 6–12 / 12–17 / 17–20, the name reveal at 6–12s, and "~5s per scene" (E2–E4, E13 there): Phase-1 plan page items for a 20s film; C0 concepts set their own beat maps.
12. The two locked hook texts (E12 there) and the CTA "Make one that's only theirs" (E41 there): superseded by the C0 hooks and the brief's "Personalize yours".
13. "Alex" as a fixed name and the breed/name legibility **on the wall shadow**: the name proof now sits on the panel (E41); a projection is never the proof (E43).
14. The window light and grief-to-warmth as a **fixed** arc (E48 there): kept only as a report item (E57).
15. The single 20s music bed `ads/shots/music.mp3` with a lift at 6.0s: a new shared bed is chosen for 25s with licence evidence (E6, E70).
16. The ≤3 words/s and 64px cap rules (E31, E33 there): superseded by the house caption sheet (E4, E60).
17. CTA in the top band (E44 there): replaced by one fixed band plus a fixed end card (E9, E63).
18. Hormozi style (E37 there), match cuts (E22 there), beat-matched cuts (E40 there): opinion grade, never adopted.
19. The IG-Feed 9:16 extra cell (F15 there), the ≤15s Feed cutdown, and all audit, re-audit and fix-list tables: one-off Phase-1 work.

## (d) Conflicts between sources and how they were resolved

1. **Offer.** CF §6 and `/video:new` list "one offer" as fixed; BRIEF says "offer: none". BRIEF (locked with the user) wins: E10.
2. **Length.** CF §6 allows 15–25s and Meta's Feed guidance says ≤15s; BRIEF fixes 25s (Phase-1 and 133 ran 20s). 25s in both formats (E1). Feed ≤15s is a known deviation (waiver precedent 2026-10-09), not a defect.
3. **Numbers scaled to 25s (superseded 2026-11-28 by the timing research; see E27, E28, E30, E57, E60).** The 133 sheet's "promise paid by 12.0s", pivot 11–13s and ≤45 caption words were set for 20s. Scaled by runtime: paid by 15.0s (E30), pivot 13.8–16.3s (E57), ≤55 words (E60). These are compiler choices, flagged for the owner at lock.
4. **CTA wording.** R8 wants a create/customize verb plus "today/now"; BRIEF locks "Personalize yours". BRIEF verbatim (E9). No "today" is added, which also avoids an urgency read in a no-offer round.
5. **End card vs moving close.** R12 says no frozen end card; BRIEF requires an end card with the store name. The text and store name sit over a moving plate of the real suncatcher, ≥2s, identical frames in all 12 ads (E9).
6. **Generated product vs real artwork.** The brief's first wording said the product, silhouette and name were real artwork, composited; the 133 sheet composited the printed face in every frame. The owner's rule (memory `no-flat-render-over-generated-product`, 2026-11-25) says scene shots keep the product as generated from real-product references and leave it alone when on-model, never paste a flat render over it, use the real artwork only in a dedicated name close-up (still + move in the edit) and on the end card with that ad's own design, and never let a generator write the name. **The owner's rule governs**, and the brief was corrected to carry it (2026-11-27): E39 to E43, E9.
22. **End card identical vs the ad's own design.** CF §6 fixes one identical end card; the owner's rule says the end card shows that ad's own design. Both hold: text, lockup, treatment, position, timing and move are identical in all 12 ads; the plate shows the ad's own design, so its pixels match only between ads that share a design (always within a concept) (E9).
7. **Name size.** The template (one name, "Alex") sets ≥100px; the 133 sheet lowered it to ≥75px for several names. One name here, so ≥100px (E41).
8. **Projected light.** Phase-1 ads used the wall projection as name proof; FR1/FR2 call "a sharper name on the wall" the worst case. FR wins: the projection is plausible, judged as generated like the product (never a pasted render), carries no readable lettering, and is never the proof (E43). Resolved 2026-11-28: the product page only says light comes through soft (F3); a wall projection is not claimed.
9. **Route lock vs scene-ledger distinctness.** E16 requires every frame 1 to differ from running ads; a route pair copies its original's frame 1 by design. The brief's route pair wins: the pair is exempt against its own original only (E16, E18).
10. **Route fallback.** The generation stack falls back H3 → Mini → Fast when a route fails; the route lock forbids mixing routes in an ad. Resolved: a fallback moves the whole concept (both ads) to the next route and rebuilds; it never patches single shots (E17).
11. **Frame 1.** R1 says frame 1 shows the gift, not a room; BRIEF/CF HE8 set the floor at VS1 (present, may be under 1/3 width). Floor is VS1 at 0.00 with the suncatcher identifiable by 1.0s (E3). R1's stricter rule is not imposed, because the frame-1 subject is a later H1 test factor.
12. **Transitions.** R11 says no crossfades; 06 and suncatcher D2 allow dissolves at story time jumps. Hard cuts by default; a ≤0.4s dissolve only at a scripted time/place jump, never at or inside the hook window (E32).
13. **Cut rate.** 05 targets ≈0.4 cuts/s (n=1); R11 gives a gift median of 0.22 and the user asked for slower cutting in emotional ads (suncatcher 2026-10-09). Shot-length bounds are enforced (E34); the cut rate is reported only (E35).
14. **Caption fades and band.** The suncatcher re-edit allowed fades ≤0.15s and a top CTA band; the final CAPTION-SHEET uses hard on/off. House style = hard on/off (E4), one fixed band, end card separate (E63, E9).
15. **Reading rate.** Suncatcher E33 allowed ≤3 w/s; the house rule (user test) is ≤2.5 w/s, ≥2.0s (E60).
16. **Hook caption length.** The hook card allows ≤10 words; CF §4b prefers ≤7. ≤10 is enforced (E12); ≤7 is preferred, not checked. HE2 and HE4 are tagged only, as in 133.
17. **Relationship lines vs grief.** The 2026-11-18 ruling allows second-person relationship hooks; the brief bans any line addressing the viewer's grief or loss. Both hold: a relationship line passes only if it implies nothing about the viewer's own loss. The Phase-1 primary-text line "For anyone missing their dog" fails under E67.
18. **Loudness.** −16 LUFS for music-led ads vs −18 when VO leads: the target follows the concept's declared dialogue (E24). Within a concept both ads share one target (E13).
19. **Music licence status.** README §6.2 still says "paid plan to confirm"; BRIEF says paid plan. E70 requires the plan evidence in the recipe before render; without it, S1.
20. **One bed for six concepts** (a tension, not a source conflict): one shared bed (E6) while concepts may differ in register. A clash is a user question (S3 proposal), not an editor choice.
21. **Product facts.** The brief says no concept or script cites a fact until product.json exists; archived Phase-1 copy states "6 in, stained-glass-style, ready to hang". The brief wins: those values are not used, and E43–E46 now cite the owner-confirmed product.json (2026-11-28).


## (e) Amendment 2026-11-28 · timing research applied (owner)
Source: `research/reference/video-team/role-research/ad-timing-25s-2026-11.md`. Changed rows: E27 (meaning clear by 3 s), E28 (early surprise, reported), E30 (promise by about 10 s, 15 s backstop), E57 (peak late, end on the peak; 55–65% rule dropped), E60 (17 chars/s, length-based time on screen, per-card limits, 55-word cap with 35–45 as a guide). Also noted: Meta reports most **Reels** are watched with sound on (Feed mostly muted), so captions still carry the story muted, and the music bed is a real emotional tool, not filler.

## (f) Amendment 2026-11-28 · Gate A (owner)
- **Caption size: 76 px in all 12 ads** (replaces the 84 px house size for this round; safe width unchanged).
- **E12 hook word cap counts per caption card** (≤8 words per card under E60); two-card hook sentences may total more than 10 words.
- K11 uses its hook close-up as its one real-artwork name close-up (E40).
- **Photos (owner 2026-11-29):** a dog photo and the panel never share a shot; a photo may sit in the adjacent shot when a nearby caption says the breed and name were chosen (relaxes the council's "same or next shot" rule).
