# Camera moves and scene transitions for emotional short ads (2026-12)

> **Fuller rulebook:** `cinematography-for-ai-ads-2026-12.md` (lighting setups, angles, stronger moves such as arc and push-through, transitions tied to camera, model routing per move). Use it first; this doc still sets the move count per ad and the edit-push resolution limits.

Scope: MJ4U-003 C0 style films (Thai-style emotional dog-memorial gift, 25-35 s, 9:16, 8-9 shots, no VO, captions + music).
Problem: every clip came out with a locked camera, edit pushes were capped at 1.08x, and every join was a hard cut, so the films read as static.
Owner, 2026-12-03: "Do not make camera movement dramatic for every single scene. What scene camera moves, what scene not, how to transition between scenes."
Labels: **[E]** = evidence (source or our own measured test). **[J]** = judgement (reasoned, not measured). Nothing here was tested on our own footage yet; the first use should be a one-shot test per the "test one shot before scaling" rule.

---

## (a) Rules

1. **The camera moves only when the feeling changes.** A move says "something is about to matter" or "this is the moment". A still frame says "sit with this". If nothing changes inside the shot, keep the camera still and let the people move. [E: shortfilmcentral, grasp, spielcreative below] [J]
2. **Target 3 moving shots out of 8-9 (range 3-4).** The fixed ones: shot 1 (hook, existing rule), the turn or realisation, and the peak. Optional fourth: the name close-up (edit move on a still, which is already the rule). Everything else holds still with natural subject motion. [J, built on the existing "shot 1 must move" rule and the motion gate]
3. **"Still" means a still camera, not a frozen picture.** People breathe, blink, turn, light shifts. The motion gate (static frames ≤10%) still applies; a locked camera on a living scene passes it, a frozen frame does not. [E: own, `05-visual-director.md` line 163]
4. **One move per shot, one size.** Small: a push travels 6-10% scale over a 2.5-3.5 s shot (2-3% per second). Medium, for the turn or peak only: 10-14%. Above about 15% in 3 s it reads as a punch-in, which is a social-media emphasis move, not an emotional one. [J, anchored on showcasevideos 14.4% Ken Burns travel, edges soft above ~20%]
5. **Ease in and out, and keep it moving to the last frame.** A move that stops and holds looks like a gimbal mistake; the existing editor rule is "every move starts on frame 1 and is still moving on the last frame". [E: own rule, `06-07-edit-qa.md` line 106]
6. **Where the move is made:** the generator only when the move changes parallax or angle (pull-back reveal, tracking a walk, crane, orbit) and the product is not held; route to Seedance 2.0 Mini. Every push-in or pull-back on a held product, a hung panel or a still is done in the edit (crop and scale). H3 shots are generated with a locked camera when the edit will add the move. [E: own, adapters README lines 28-29, product-scale rule 8, PLENX-BATCH-STATUS lines 45, 52]
7. **Hard cut is the default join.** Soft joins are allowed only where they carry meaning: one dissolve for a time jump or memory (≤0.4 s, existing E32; a 0.5-0.8 s one is allowed only into or out of a memory if the owner approves the change), a sound bridge (J or L cut) into and out of the peak, and a match cut when the script has a matching shape or action. [E: CRITERIA E32; clipmasters, creativehut, loopdesk]
8. **Cut on action and on eyelines.** Cut while a hand is moving (the panel being lifted, the box opened), and cut from a look to what is looked at. This hides the cut and makes still shots feel like they flow. [E: loopdesk, cursa]
9. **Hold the reaction.** Give the face beat 6-12 extra frames after the action before cutting. Emotion lands after the expected cut. [E: cursa, unicademy]
10. **Pacing curve:** hook fast (cut by 1.5-2 s), body 2.5-3.5 s per shot, slowest shot at the peak (3.5-5 s), end card held. Vary lengths; even 3 s beats read as a slideshow. [E: own, `ad-video-director-research.md` lines 160-167] [J for the exact seconds]

### Decision table

| Beat | Move or still | Named move (motion-prompt ID) | Speed / size in a 2-4 s shot | Generated or edit | Transition in / out |
|---|---|---|---|---|---|
| Hook (shot 1) | **Move** (rule: shot 1 must move) | Slow push-in, Dolly in #027; or lateral Tracking #029 if someone walks | 8-10% over 2-2.5 s, starts on frame 1 | Edit push on a locked H3 clip; Mini only if it is a real track with no held product | In: none (frame 1). Out: hard cut by 1.5-2.5 s |
| Stakes / setup (loss, empty bed, old photo) | **Still** | Locked-off; at most a 3-4% drift if the frame is empty | Locked, or ≤4% over the shot | Generated locked | Hard cut in; L-cut out (room tone or music tail carries over) |
| Memory flashback | Still, or very slow drift | Locked; Handheld #034 only for a home-video memory look, very light | ≤4% | Generated | **Cross dissolve #044** in or out (the one dissolve of the ad), ≤0.4 s default |
| Turn / realisation (she sees the gift, the name) | **Move** | Slow push-in Dolly in #027 toward the face | 10-14% over 3 s | Edit push on a locked clip | Cut in on her eyeline (look, then cut); hard cut out |
| Proof / name close-up | **Move** (existing rule) | Slow push or slow Pan #025 across the letters | 6-10%, or a pan of 10-15% of frame width | Edit only, on the real design still (E40) | Hard cut in on the hand's action; hard cut out |
| Laugh / joy (family moment) | **Still** | Locked-off; let the people move | Locked | Generated locked | Hard cut in and out; cut on the laugh's peak, not after it |
| Action (hanging the panel, unboxing) | **Still** camera, action carries it | Locked; if the shot is wide and no hand holds the panel, a slow Tracking #029 may follow the walk to the window | Locked, or tracking at walking pace | Generated locked; tracking on Mini | **Cut on action** in and out (cut mid-lift, mid-reach) |
| Light through the hung panel | Still or tiny move | Locked; light moves, not camera. Optional edit push 4-6% | ≤6% | Generated locked, push in edit | Match cut #042 possible (dog shape in photo -> dog shape in coloured light) |
| Peak hug / tears | **Move** (gentle) | Slow pull-back (reverse of #027) to reveal the family, or slow push in on the faces. Pick one per concept | 8-12% over 4-5 s, the slowest shot | Push in edit; pull-back needs room around the subject, so generate wide and crop out, or Mini if a true reveal | **J-cut in** (music swell or breath starts 0.5-0.7 s before the picture); hold longer out |
| End card | Still frame, slow move | Slow push 3-5% on the design, or none; caption motion only | ≤5% over the card | Edit only (real design) | Hard cut or short fade from the peak (fade only if music resolves) |

Crane up #031 and Tilt #026 (release, looking up to the window or sky) are allowed as an alternative peak or final shot, never with a held product, on Mini.

### Never

- No move on every shot. More than 4 moving shots in a 9-shot ad defeats the point of the move.
- No compound moves (push plus pan, push plus orbit). One move, one direction. [E: Seedance official, own testC]
- No generated move on a held product or a hung panel that changes its apparent size; size jumps are what the owner rejected. Push or pull in the edit instead. [E: own, B6b take 1 "very slow push-in" became ~2x zoom]
- No whip pan (#045), glitch, spin, zoom punch, smash cut (#046) or flash transitions in grief or gift ads.
- No crossfade between ordinary scenes; one dissolve per ad, only at a time or memory jump, never in the hook window (E32).
- No orbit around people (the model re-draws faces as it turns); orbits stay a product angle-view tool.
- No push-in over 15% in 3 s, and no edit crop past what the source resolution supports (see section c4).

---

## (b) What we already had vs what is new

### Already in the repo

| What | Where |
|---|---|
| Storyboards must name one move per shot with speed and direction; without it models default to static | `research/reference/video-team/role-research/05-visual-director.md` line 27 (a5) |
| One camera move and one primary action per shot | same file line 47 (c2); `seedance-prompt-method.md` line 35; `image-to-video-prompt-method.md` lines 15-16 |
| Name close-ups: high-res still plus a camera move in the edit | `05-visual-director.md` line 53 (c8); `MJ4U-003-C0/CRITERIA.md` line 101 (E40) |
| `camera_move` field required; static allowed only after shot 1 with a reason; shot 1 always moves | `05-visual-director.md` lines 117, 194, 273 |
| Opening fixed camera dropped hook3 from 14.68 to 5.87 | `05-visual-director.md` line 35 (b2); `seedance-prompt-method.md` lines 198-201 |
| Editor: hard cuts default, dissolves only at time jumps and never at the hook; every move runs frame 1 to last frame | `role-research/06-07-edit-qa.md` line 106; `CRITERIA.md` lines 88 (E32), 209 |
| Gift ads cut slower: 2-5 s per shot, one shot per beat for emotional story ads | `06-07-edit-qa.md` line 49 |
| Crossfades and uniform beats kill energy; "slideshow" | `ad-video-director-research.md` lines 160-167; `06-07-edit-qa.md` line 53 |
| Move vocabulary and one-restrained-move consensus | `ad-video-director-research.md` lines 174-190 |
| Motion-prompt IDs: camera #025-#037, transitions #041-#048 belong in the edit | `seedance-prompt-method.md` lines 84-99 |
| "Slow dolly-in = intimacy/tension; orbital = reveal; start static, add ONE move" | `ai-emotional-video-ad-playbook.md` line 79 |
| Static phrasing: "locked-off camera, perfectly still"; Hailuo bracket camera commands | `image-to-video-prompt-method.md` lines 25, 53 |
| Routing: H3 default incl. small push-ins; Mini for big moves (orbit, pull-back, dolly-out, crane); name close-up and end card in edit only | `video-team/adapters/README.md` lines 28-32 |
| Camera moves on held-product shots: none, or in the edit (crop on a static clip) | `product-scale-consistency-2026-12.md` lines 30, 70, 85 |
| Held and hung shots now locked, edit adds the push; B6b "very slow push-in" became ~2x zoom; 1.08x reframes | `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md` lines 45, 52, 84 |

### What was missing (new in this doc)

- **Which beats move and which hold**, and a target ratio (3 of 9). The repo only said "every shot names a move" and "shot 1 must move", which, combined with the "locked on held shots" fix, left nothing in between.
- **Move size and speed in numbers** for 2-4 s vertical shots, and the resolution ceiling for edit pushes on 720p/768p sources.
- **Move per emotional function** (push = realisation, pull-back = reveal or release, still = grief and observation, handheld = memory only).
- **Transition grammar beyond "hard cut default"**: cut on action, eyeline cuts, reaction holds, J/L sound bridges at the peak, match-cut opportunity in the light shot, and the pacing curve.
- A clear **"never" list** for grief ads.
- **A conflict to settle:** `05-visual-director.md` line 117 says every shot gets a named move and "static" needs a reason. This doc makes "Locked, reason: grief/observation beat" the normal answer for 5-6 of 9 shots. That is allowed by line 117 as written, but the visual director should state the reason per shot.

---

## (c) Evidence

### c0. Our own test (2026-12-03, n=1)

K09 S6 (Grandpa laughing, panel held up, medium shot): MiniMax H3 on kie, generated slow Dolly in #027, 5 s, $0.20, one take. The push read as calm and smooth (face width +15% by 3.2 s), identity held, and the panel's width against his face stayed within 7%. **[E, OWN n=1]** So on H3 a slow generated push on a *medium* held-product shot can keep the size; close held shots still get their move in the edit. Plan and clip: `marketing/facebook-ads/MJ4U-003-C0/K09/camera-plan.md`.

### c1. Moving vs still in emotional and Thai ads

- [E] Thai Life Insurance "Unsung Hero" (Ogilvy Bangkok, dir. Thanonchai Sornsriwichai, 2014) is described as "naturalistic and observational camerawork, combined with thoughtful framing", with the music doing most of the emotional lift. https://www.selfstorming.com/tools/libraries/campaigns/thai-life-insurance-unsung-hero
- [E] "Silence of Love" (same brand): emotion carried by performance and "dynamic movement during intense scenes" only. https://www.selfstorming.com/tools/libraries/campaigns/thai-life-insurance-silence-of-love
- [E] Thanonchai's Pantene "You Can Shine" is cited for film language that serves the plot, with the music and imagery building to the peak. https://socialbeta.com/t/101470
- [E] Music pauses at the turn in "Unsung Hero" to signal the shift. https://www.studocu.com/en-au/document/the-university-of-adelaide/academic-english-i/unsung-hero-thai-life-insurance/120936752
- [J] No source gives a measured moving-vs-still ratio for these films. From the descriptions above and the genre: the camera mostly observes (tripod or soft handheld), and movement is spent on the turn and the climax. That is the basis for "3 of 9". If we want a number, run `rea-video` on 2-3 Thai ads and count moving shots; this is the cheapest way to turn this [J] into [E].
- [E] Practitioner guides agree on the split: "On an actor's face? A static shot is your best bet"; push-in for intimacy or a decision; pull-out for isolation or finality; tilt-up or boom for awe. https://grasp.study/modules/40faebbc-9793-4a0b-b1bf-c9a121ab2c89/lessons/1e4cf865-3d6f-4813-9299-429aa80d92b6
- [E] "A push-in tells them something is about to matter. A static frame tells them to sit with what they already know ... resist the temptation to stack moves." https://www.shortfilmcentral.com/what-does-camera-movement-convey-in-film
- [E] Commercial pattern: open with a slow push-in, static for key messages, handheld for raw personal moments, return to locked-off for the close "to bring the energy back down and signal completion". https://www.spielcreative.com/blog/static-vs-dynamic-camera-movements

### c2. Move to emotional function

| Move | Function | Source |
|---|---|---|
| Slow push-in (#027) | Intimacy, realisation, "this matters" | clapboard.com/blog/camera-movements-storytelling; shortfilmcentral |
| Pull-back | Isolation, finality, reveal of context, closure | grasp.study; spielcreative |
| Static | Focus on performance, grief, observation, comic timing, the close | grasp.study; spielcreative |
| Handheld (#034) | Raw, personal, also tension; use lightly | spielcreative; clapboard |
| Tilt-up / crane (#026, #031) | Awe, release | grasp.study |
| Tracking (#029) | Following a journey or action | spielcreative ("quick tracking" = urgency, so keep it slow) |
| Rack focus (#033) | Shift attention between two planes | motion-prompt #033 spec; [J] rarely reliable in generators, prefer a cut |

[J] For us, handheld reads as "home video" and fits only a memory insert. Rack focus between panel and face is attractive but generators often redraw both planes; prefer a cut from the panel to the face.

**Size and speed.** [E] Scale change and duration set the feel: "a small scale change over a long duration reads as the classic documentary move; a big change over a short duration reads as emphasis, closer to a social-media punch-in." https://www.styleframe.ai/blog/ken-burns-effect-inshot
[E] One renderer raised its Ken Burns travel from 4% to 12% to 14.4% because smaller moves "read as too flat"; above ~20% a 1080p source goes soft. Note "travel" means 100% to 114.4%, not a start at 112%. https://showcasevideos.ai/blog-post.php?slug=why-photo-slideshows-look-jittery-and-how-pros-get-the-ken-burns-look
[J] Those are 5-8 s photo moves on a large screen. On a phone and a 3 s shot, 6-10% reads as a deliberate, calm push; our 1.08 cap was in range but applied to almost nothing, and never above 8%. Raise the cap to 1.12-1.14 for the turn and the peak only.

### c3. Transitions and pacing

- [E] Hard cut is the default; soft transitions add meaning (dissolve = time passing or memory, fade = ending or chapter). "Social short-form: universally hard cuts." https://clipmasters.io/video-editing-terms/hard-cut
- [E] Dissolves usually run 24-48 frames; short ones 6-12 frames act as a "soft cut". "Long is gentle and dreamy; short is a soft cut." Washes to white suggest memory. https://creativehut.org/library/cuts-and-transitions
- [E] J-cut (audio leads) for entrances and anticipation; L-cut (audio trails) for reaction and emotional beats; cutting on action hides the cut; match cut links two ideas. https://loopdesk.ai/blog/j-cut-and-l-cut-explained , https://loopdesk.ai/blog/types-of-cuts-in-video-editing
- [E] Motion-prompt specs: J/L offset 0.72 s (#047, #048); dissolve 1.5 s (#044); match cut on same position and size (#042). `node ~/.claude/skills/motion-prompt/scripts/motion-prompt.mjs get <id>`
- [E] "Add processing frames: extend a shot 6-12 frames after the key action", "hold on reaction", "let audio lead". https://cursa.app/en/page/pacing-and-structure-making-cuts-feel-invisible-and-intentional
- [E] "Emotion often arrives after the expected cut. Holding on a face ... lets the audience witness the character processing it." https://www.unicademy.site/post/the-art-of-the-cut-editing-techniques-for-pacing-and-storytelling
- [E] Short shots energise, held shots give weight; "let moments breathe". https://filmmakergenius.com/academy/film-editing-workflow/editing-pace-and-rhythm
- [J] With no VO, our J-cut material is music and natural sound (a breath, a door, the dog tag clink). A music swell that starts under the last frame of the turn and lands on the hug is the strongest join we have, and it costs nothing.

### c4. What the video models do with camera moves

- [E] Asked for only a camera move over a still of people, Kling 3.0 and Higgsfield animated the people anyway; "no prompt wording or setting stopped it". Turntable test: Seedance 2.0 rocked camera height about ±25°, Kling 3.0 about ±4°. ffmpeg `zoompan` "steps visibly on slow moves even when oversampled". https://roughworks.ca/blog/kling-vs-seedance
- [E] Own: B6b "very slow push-in" on a hung panel became ~2x zoom and the artwork was redrawn (`PLENX-BATCH-STATUS.md` line 52). H3: pull-backs, dolly-outs and orbits weak or barely move; Mini follows big moves (adapters README line 29). Mini orbit reaches 20-30° in 2-3 s (line 26).
- [E] Community and vendor tests: Seedance 2.0 is easiest to steer with plain cinematography words (push-in, tracking, low-angle reveal) and leads on push-in, pull-out, orbit, tilt-up; Kling 3.0 is smoother on pans and zooms and tends to "default to cinematic slow-motion". https://aivideobootcamp.com/blog/cinematic-ai-video-prompts-2026 , https://vicsee.com/blog/seedance-2-0-vs-kling-3-0 , https://blog.picassoia.com/seedance-2-vs-kling-3-head-to-head
- [E] Kling 3.0 kept product detail sharpest with the smoothest orbit in one product test. https://makeclipai.com/blog/ai-video-model-comparison-kling-seedance-hailuo
- [E] Hailuo/MiniMax: bracket commands (`[Push in]`, `[Static shot]`, `[Tracking shot]`), at most 3 per bracket, 1-2 in practice; `[Static shot]` "reduces unnecessary camera drift". Its strength is body motion, not camera travel. https://minimax-ai.chat/models/minimax-hailuo-director-models , https://vdobloom.com/blog/hailuo-ai-review-2026
- [E] Veo 3.1 has camera controls (move back, zoom in, move up) and first+last frame; the move between two pinned frames comes from the prompt. https://deepmind.google/models/veo , https://www.8frame.co/blog/best-ai-video-generator-with-camera-control-2026
- [J] Omni Flash (PlenxAI): no outside test found. Treat it like H3: people and small action fine, assume big moves are weak until one test says otherwise, and log the result in the adapters routing table.

**When to do the move in the edit (summary).** [E+J]
- Push-in, pull-back, slow pan across a still or a held/hung product: edit. Generators over-do the size and re-animate the subject.
- Parallax moves (tracking a walk, crane, true reveal pull-back, orbit): generator, Seedance 2.0 Mini, never with a held product in frame.
- Edit headroom: our clips are 720p/768p and get upscaled to 1080x1920. A 1.12 crop on a 720-wide source leaves ~640 px of real detail, so 1.12-1.14 is the ceiling for the edit push; above that, generate wider (ask for a medium-wide framing) and push into it. [J, pinhole/resolution arithmetic]
- Smoothness: `zoompan` steps on slow moves (roughworks). Upscale the clip first (for example 4x with `scale=...:flags=lanczos`) then animate `crop` with an eased expression and scale back to 1080x1920, or render the transform subpixel. Check by eye on a phone before showing. [E roughworks; J method]
- To give an edit push to an H3 clip, generate it locked ("locked-off camera, perfectly still", `[Static shot]`); a model drift plus an edit push becomes a compound move.
