# GATE: PFN-DL-C0 (scene 1 rebuild: progressive gel break-out)

Scope of this pass: scene 1 only (0-5 s). Owner problem on v01: the hands tear but the figure stays fully coated in gel; nothing is removed. Fix: three stage frames, then two clips cut on action. Scenes 2-5 unchanged from v01.

## 1. Reference and scope
- [x] Reference file confirmed with the owner (path): products/suncatcher-dog-memorial/ads/reference/Download.mp4 (16.2 s), analysis ../ANALYSIS-Download-figurine-memories3d.md (in suncatcher ads/reference/). Owner named it for this build (PLAN.md, 2026-12-22).
- [x] "Replicate" = the reference's shot list 1:1 (CLAUDE.md). Shot list copied below with time, shot, camera move; no shot added, none dropped. Every change forced by a rule is named here: reference shot 1 (0-5 s) = CU, gloved hands break the dad + German Shepherd figure out of an amber support-gel block, chunks fall on a dark table, plant behind, handheld phone push. Forced change: the one 5 s shot is built as two generated clips (A 0-2.5 s, B 2.5-5 s) joined by a cut on action, because one i2v clip kept the gel on the figure (v01, CLIP-S1-t1 and r2). Still one shot in the story: same framing, same hands, same table. No shot added to the ad's beat list.

## 2. Read before writing any prompt (write one line of what applies)
- [x] research/reference/video-team/README.md §2a (caption speed, time on screen, words per ad, peak, end card): onset by 0.5 s (the tear is already moving on frame 1); product clear by 3 s (head and dog bare by ~2.5 s at the A/B cut); caption card 1 unchanged from v01 and checked there.
- [x] research/reference/camera-and-transitions-2026-12.md (a) Rules, Decision table, Never: shot 1 must move (#027 slow push 8-10%, from frame 1); cut on action (rule 8) mid-pull of a gel chunk; no compound moves; no generated move that changes the held product's size: push done in the edit, clips generated with a locked camera.
- [x] research/reference/cinematography-for-ai-ads-2026-12.md 1.1-1.6 (light, angles, moves, transitions, gimmick guard): hook row = insert CU of hands, push-in #027 from frame 1, practical warm light L5, out by hard cut on action; rule 9 plan the pair: A ends mid-pull, B starts from the same pull.
- [x] research/reference/seedance-prompt-method.md + image-to-video-prompt-method.md: 20-50 word motion prompts, constraint words pin the figure unchanged; first + last frame is the most predictable control, so clip A = frame 1 -> frame 2, clip B = frame 2 -> frame 3 (the model interpolates the tear between our two approved stills).
- [x] research/reference/video-team/adapters/README.md (routing + known model behaviour): BOTSD sd25hd reframes the start frame and draws held products 1.2-1.6x big: lock camera, keep "whole block in view" line, measure scale on the clip; text-free product, no composite over the generated figure; images on BOTSD (PlenxAI out of credits): gpt-image-2.5-flare 2k for the edits.
- [x] Skills loaded: motion-prompt (one named #ID move per moving shot), botsd, plenxai: motion-prompt IDs from the seedance doc's Naming section (#027 Dolly in, #175 locked-off); botsd SKILL.md read (image job fields, seconds, 5-job limit, ledger line); plenxai out of credits, not used.

## 3. Plan (one row per shot, filled before any frame)
| Shot | Time | What (from the reference) | Camera move (#ID) or "locked: why" | Light (#ID) | Join in / out | Caption card (words, s, w/s) + zone |
|---|---|---|---|---|---|---|
| S1 frame 1 | - | Figure fully inside a clear amber gel block held by gloved hands, top corner just cracked; slate table, plant behind (reuse FF-S1-t1.png) | - | L5 warm practical | - | - |
| S1 frame 2 | - | Edit of frame 1: gel torn off the top, man's head + shoulders and dog's head bare dry painted resin; gel on the lower half; amber chunks on the table | - | same | - | - |
| S1 frame 3 | - | Edit of frame 1: figure fully free, no gel on it, in the gloved hands; gel pieces scattered | - | same | - | - |
| S1 clip A | 0-2.5 s | frame 1 -> frame 2: hands tear the gel down from the top, chunks drop | Dolly in #027 slow push 8% over the whole shot, done in the edit across A and B; generated locked (#175) because the product is held | L5 | In: frame 1 (moving). Out: cut on action mid-pull of the lower gel | "My dad never stopped missing Henry… ❤️" (7 words, 5.0 s over A+B, 1.4 w/s), top strip y 250-470 (figure is mid/low frame) |
| S1 clip B | 2.5-5 s | frame 2 -> frame 3: hands peel the last gel off the lower half and base, figure free | same push continues (one move across the cut) | L5 | In: cut on action (same pull). Out: hard cut on action to S2 (box lid) as v01 | card continues |
| S2-S5 | 5-16 s | unchanged from v01 | as v01 | as v01 | as v01 | as v01 |

- [x] Every join planned: no hard cut into the last scene or the end card (dissolve 0.4-0.6 s, cut on action, or match cut); one dissolve per time jump only. A/B = cut on action; S1->S2 cut on action; S4->S5 join kept from v01.
- [x] End card / box shot is a lit scene with a named move, never a dead still. S5 unchanged: lit scene, edit push 1.00->1.05.
- [x] Product lock: true size anchored to a hand/head/object, held the way a person holds it (faces the holder), every detail of the product present (e.g. the bench). About 12 cm tall on a white round base, block about 14 cm wide, shorter than the palm plus fingers; front view toward camera (only a front reference exists); bench, white round base, painted resin, never photoreal people.
- [x] Captions pass §2a (≤8 words, ≤2.5 w/s, ≥0.5+0.33 s/word, ≤2.2 words per second of runtime, not over faces/product, not in the bottom 350 px). Card 1: 7 words, 5.0 s (min 0.5+2.3 = 2.8 s), 1.4 w/s, top strip.

## 4. Owner
- [ ] [OWNER-GO] All first frames shown to the owner as one labelled sheet and the owner said go (date, words): 
