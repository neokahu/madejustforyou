---
name: keyframe-swap
description: Remake a real viral gift-reaction video with our own person, our product (any size) and a new room, keeping the real acting and timing. Draw key frames on PlenxAI Nano Banana Pro, animate between them on BOTSD Seedance 2.5. Use when asked to "swap", "replicate" or "remake" a reference video with our person/figure/room, or when the product is a different size from the prop in the video.
---

# Key-frame swap: remake a real video with our person, product and room

Proven 2026-12-24 (MadeJustForYou): a 51 s TikTok of a grandma receiving a 35 cm doll was remade with our own grandma
and our 12 cm personalised figure for about $2.67, about 25-30 min of generation and 8-12 min of the owner's time.

**Why this method:** video-edit models (Seedance `sd26` edit, Wan VACE) keep the old prop's size and outline, and a small
detailed product melts when the hands move. So we draw the key frames ourselves (the source frame, edited) and let the
model animate between them, with a prompt written from the real person's movement.

## Before you start
- The `plenxai` and `botsd` skills, with their keys (`PLENXAI_API_KEY`, `BOTSDPRO_TOKEN`).
- `ffmpeg`, `yt-dlp`, Python 3 with Pillow. The helper scripts are in this skill's `scripts/` folder.
- **A real, sharp photo of the exact product** (≥1500 px). No real product reference: stop and ask; never invent one.
- One work folder per video, e.g. `work/<name>/` with `refs/`, `frames/`, `clips/`, `cuts/`, `qa/`.

## Models
| Step | Model | Code | Platform |
|---|---|---|---|
| Cast portrait, figure, key frames, frame fixes | **Nano Banana Pro** (Google image model), 4K | `nano-banana-pro`, server `business` | PlenxAI |
| Animate each beat (start frame to end frame) | **Seedance 2.5**, 1080p | `sd25hd` | BOTSD |
| Person swap where the product keeps its size | **Seedance 2.6** video edit | `sd26` | BOTSD |

Tested and not used: `sd26hd` (returns the source video unchanged, still charges), Wan VACE (a small figure melts
when the hands move), Seedream with references (changes the person's look in every frame), GPT Image flare (ignores
side references and size words).

## Preflight guard (blocks rule-breaking jobs before they are paid for)
`scripts/preflight.py` runs before every `plenx.py run` / `botsd.py run` (hook, see INSTALL.md) and refuses a job that
breaks a checkable rule: wrong model, AI-perfect or cinematic words, a held figure not facing its holder, the product
not Image 1, a clip prompt without "Shot 1:", the stillness line or a "no sobbing" boundary, over-acting words,
BOTSD references over 1.5 MB, a beat without a 0.5 s motion read, unsoftened frames, or figure sizes that differ.
Every job file therefore carries these fields:
- all jobs: `"rules_checked": "<one line: which look and staging rules you checked for this job>"`
- image jobs showing the product: `"product_ref": "<the file that is Image 1>"` (or `"no_product": true`)
- key-frame beats: `"beat": [start, end]`, `"motion": "motion.json"`, `"fig_head": [start, end]` (or `"no_product": true`)
Check a job by hand: `python3 $S/preflight.py job.json`. One job file per call; never build a job inline.
The guard cannot see the picture: the owner's gates still judge whether the figure really faces her and looks real.

## The owner approves 4 times; never skip a gate
| Gate | Show | Wait for |
|---|---|---|
| A. Cut | `qa/CUTS-SHEET.jpg` + the clip list | "cut ok" |
| B. Cast | person portrait (+ figure) as one sheet | "approve" |
| C. Frames | all key frames on one sheet, the original above each | "approve" |
| D. Cut | the finished video + side-by-side with the original, by opening the folder | "approve" or fixes |

Generate, show, wait. Don't do extra self-check rounds or self-started retakes: the owner says what to fix. Max 2 retakes
per image or clip, then change the approach.

## Look and staging rules (check every frame and clip against these)
Each rule comes from an owner correction. Put the matching words into every prompt; check them at the frames gate.

**The product**
1. **It faces the person holding it, never the viewer.** Turned at a side angle, about three-quarters away from the
   camera, its front toward their face, as they look down at it. Nothing is held up or turned to show the camera.
   Prompt: `"turned at a side angle with its front toward her face"`. Why: "figure facing the viewer" read as a staged ad.
2. **Held the way a real person holds it.** A figure cupped in both hands on the lap, fingers around its base; a gift
   box lies flat with the lid open and the person looks down into it. Prompt: `"fingers around its base, same light on hand and figurine"`.
3. **Real size, tied to the body, the same in every frame.** Give cm plus a body anchor (`"about 12 cm tall, a little
   shorter than her hand"`), never cm alone. A held 12 cm figure is about 0.65-0.75x the head height. Why: unanchored
   sizes came out 2-3x too big, and frames at different sizes made the figure grow on screen.
4. **Only where the story gives it a reason** (being unwrapped, held, looked at). No one holds it as a prop.
5. **The exact product, from a real photo.** The real product photo is Image 1 of every edit. Never paste the real
   photo over a generated product, and never invent a product if no real photo exists.
6. **It never changes by itself in a clip.** Every clip prompt carries: `"The figure itself keeps exactly the same shape and size the whole time: no growing, no expanding, no morphing; it never moves by itself, only where the hands move it."`

**The people**
7. **Real skin, not AI-perfect.** Always `"natural skin texture"` plus real detail: visible pores, fine wrinkles, uneven
   tone, faint redness, age spots for older people. Never write "flawless", "perfect skin", "airbrushed", "beautiful
   model", "8k", "ultra sharp", "hyperdetailed", "unreal engine". Why: "the face looking too perfect, AI flags".
8. **Casting:** clearly different from the person in the original; age, gender and role match the story and captions;
   gift ads show family connection (the giver's hand or the family is in the scene), never the receiver alone.
9. **Small, real emotion that builds.** Start near neutral and build; small words only ("eyes wet", "lips pressed",
   "a slight smile"); always a negative boundary (`"No sobbing, no open mouth beyond speaking."`). Never "sobbing",
   "tears streaming", "shoulders shaking", breaths or sighs: the model over-acts them. Why: "too fake and over reacted".

**The picture**
10. **No crisper than the original video.** The whole frame looks like a cheap handheld phone: slightly soft, motion
    blur on moving hands, noise in the shadows, flat colours, worn furniture, creased clothes. Then `match_quality.py`
    on every frame. Why: "Every thing looking to crispy clear, like furniture, wrinkles, face, hand, clothes".
11. **An ordinary home, normal colours.** Plain walls, everyday clutter, flat ceiling or window light, neutral white
    balance. Never "cosy", "warm lamp light", "moody", "golden hour", "cinematic", and no colour grade at the end.
    Why: "too cinematic, no normal home looking like that".
12. **No text in frames or clips.** `"Remove all on-screen text."` / `"No text."`; captions are added in the edit.

## The 8 steps
`S=~/.claude/skills/keyframe-swap/scripts`

**1. Cut (~1 min, free).** Download the exact video (`yt-dlp -o work/<name>/source.mp4 <url>`), then find its real cuts:
`python3 $S/v2v_cuts.py work/<name>/source.mp4 work/<name>`. It marks hard cuts, dissolves and stills on
`qa/CUTS-SHEET.jpg`. Never cut on a round number. The owner may set the clips: `... --owner-cuts "0-24,24-end" "<words>"`.
→ **Gate A.** Parts where the product is not seen or keeps its size can use a plain video edit (see "Same-size parts").

**2. Cast (~2 min each, ~4 credits).** A portrait of our person, clearly different from the original (a look-alike
swap keeps the original face). If the product is made from the person (a figure), make it from the approved portrait.
PlenxAI job, `nano-banana-pro`, server `business`, `4k`, aspect `3:4`:
`"A clear casting photo of <age, skin, face, hair, clothes>. Staging: tight head and shoulders, front view, face large and fully visible, looking at the camera, a gentle smile. Light: soft even daylight from a window at the front-left, plain light grey backdrop. natural skin texture with visible pores, fine wrinkles and age spots, a real everyday <woman/man>. No text."`
→ **Gate B.**

**3. Read the motion (~3 min, free).** `python3 $S/motion_sheet.py source.mp4 <start> <end> qa/motion.jpg`, then look at
every 0.5 s frame and write down what the person does: where they look, each hand, the emotion, the camera. Save it as
`work/<name>/motion.json`: `[{"t": 24.0, "does": "both hands reaching into the box, smiling"}, ...]`.
Split the clip into **beats of 4-8 s at natural pauses**, never inside a dissolve. Beat edges are shared frames: beat N
ends on the exact frame beat N+1 starts from. Pick edge frames on clean moments (no motion blur, nothing half done).

**4. Key frames (~3-4 min in parallel, ~4 credits each).** For each beat edge, grab the source frame
(`ffmpeg -ss <t> -i source.mp4 -frames:v 1 frames/KF-<t>-base.png`) and edit it. PlenxAI, `nano-banana-pro`, `business`,
`4k`, `9:16`, `reference_images`: [product photo, base frame, person reference, an approved held-product frame for size]:
`"Use Image 1 as the figurine reference, Image 2 as the base photo to edit, Image 3 as the woman to show, and Image 4 as the reference for the figurine's size in her hands. Edit Image 2: the large doll is gone, and she holds the small figurine from Image 1 instead, at the same small size as in Image 4, turned at a side angle with its front toward her face. Image 3 is the woman to show: <her face, hair, clothes> exactly as in Image 3. Size: figure about 12 cm tall, a little shorter than her hand: much of her cardigan and lap shows around it. Staging: <what she does in this frame>. Light: flat light of an ordinary home, as in Image 2. fingers around its base, same light on hand and figurine. Keep her pose, hands, the armchair, the room, the family member's arm and the camera framing exactly as in Image 2, the same soft, grainy phone-video look, never sharper. Remove all on-screen text. natural skin texture. No text."`
For a new room add: `"Replace the room behind <him/her> with an ordinary family home filmed on a cheap phone: plain off-white walls, a beige sofa, a TV cabinet, everyday clutter on the table, flat ceiling light, neutral colours."`

**4b. Frame checks before Gate C (~1 min, free; ~3 min per fix).**
- **Same product size in every frame.** Put all frames side by side and measure product height ÷ head height in each.
  All within 15 %. A held 12 cm figure is about 0.65-0.75x the head. Fix an off frame as an edit: Image 1 = the frame,
  Image 2 = a correct frame, `"The figurine is too big: make it smaller, exactly the size it is in Image 2 compared with her head ... Keep everything else exactly as it is."`
  (Skipping this made the figure visibly grow in the video.)
- **An ordinary home, not a film set.** Never "cosy", "warm lamp light", "moody", "golden hour", "cinematic".
- **Nothing crisper than the source.** If faces, hands, clothes or furniture look too clean, edit the whole frame:
  `"Change only the look so it is a real frame from a cheap handheld phone video: the whole picture slightly soft, moving hands motion-blurred, sensor noise in the shadows, flat colours. Skin uneven with pores and faint redness, wrinkles soft rather than etched; clothes fuzzy and creased; furniture worn, nothing showroom-clean."`
  Then always: `python3 $S/match_quality.py source.mp4 frames/KF-x.png frames/KF-x-lowq.jpg --at <t>` and animate the `-lowq.jpg`.
→ **Gate C** (one sheet: original on top, ours below, labelled by time).

**5. Animate (~3-4 min per beat; ~10 P per 4 s, ~12 P per 5 s, ~20 P per 8 s).** One BOTSD job per beat:
`{"model": "sd25hd", "seconds": <whole seconds nearest the slot>, "ratio": "9:16", "resolution": "original", "prompt": "...", "images": ["@file:<start-lowq.jpg>", "@file:<end-lowq.jpg>"]}`
Prompt, built from the motion read, about 110-130 words:
`"Shot 1: handheld phone, slight natural drift. She sits in the armchair with the figure, looking down at it. <the beat's motion, in order, from motion.json: 'She looks down at the figure, turning it slightly in her hands, lips pressed together, eyes getting wet; then she leans a little to the left and sets it down on the padded arm of the armchair, one hand staying around it.'> No sobbing, no open mouth beyond speaking. The figure itself keeps exactly the same shape and size the whole time: no growing, no expanding, no morphing; it never moves by itself, only where the hands move it. Her face, the room and the soft phone-video look remain exactly as in @image1."`
Small emotion words only ("eyes wet", "lips pressed", "slight smile"); never "sobbing", "tears streaming",
"shoulders shaking", breaths or sighs. Submit all beats at the same time (one call each, started together): BOTSD
renders them in parallel (5 beats in ~6 min). Waiting for each before starting the next took 17 min for 4 beats.

**6. Assemble (~1-2 min, free).**
`python3 $S/assemble_beats.py source.mp4 cuts/<name>_v01.mp4 <clip start> clips/B1.mp4:<slot s> clips/B2.mp4:<slot s> ... --side-by-side cuts/<name>_SIDE-BY-SIDE_v01.mp4`
It stretches each beat to its slot (never pads with frozen frames), drops the shared first frame, adds the original
audio. Add `--before clips/C1.mp4:<slot>` to put an earlier clip in front. No colour grade: a warm "cinematic" grade
makes a phone video look fake.

**7. Show.** Open the `cuts/` folder (not each video). → **Gate D.** Captions: ask the owner for the text.

**8. Log.** Every paid job in your cost ledger (job id, model, cost, keeper or rejected + why), and the time per step.

## Same-size parts (video edit, cheaper per second)
Where the product isn't seen or keeps its size, swap only the person with a BOTSD video edit (`sd26`, never `sd26hd`,
which returns the source unchanged), one job per clip, the clip under 1.5 MB (576-720 px wide):
`{"model": "sd26", "seconds": <clip length>, "ratio": "9:16", "resolution": "original", "images": ["@file:refs/video/C1.mp4", "@file:refs/person-576.jpg"], "prompt": "【Editing Goal】\nEdit the video @image1. Replace only the old woman in the armchair with the woman from @image2: <her look> exactly as in @image2, moving and reacting exactly as the woman in @image1 does. Remove all on-screen text and captions; restore what is behind them. Add nothing.\n\n【Role of the Source Video】\n@image1 is the sole editing master: her pose, hands, expressions, the box, the room, the light, the handheld camera with its shake and the timing.\n\n【Role of the Target Material】\n@image2 is used for the whole woman: face, hair, skin, earrings and clothes.\n\n【Edit Objects and Scope】\n<staging>. Her pose, hands and movement do not change. Everything else in @image1 remains unchanged, with the same soft phone-video look.\n\n【Timeline Inheritance】\nSame timing and camera as @image1. No subtitles."}`
~80 P per 24 s. At most 2 stacked edit passes on a visible face (skin burns after more). Start the key-frame part from
the last frame of this clip so they join.

## Real numbers (2026-12-24)
| Step | Time | Cost |
|---|---|---|
| Cut | ~1 min | free |
| Cast (portrait, + figure) | ~2 min each | 4 credits each (~$0.01) |
| Read motion | ~3 min | free |
| Key frames | ~3-4 min (parallel) | 4 credits each |
| Frame checks / fixes | ~1 min, +3 min per fix | 4 credits per fix |
| Animate | ~3-4 min per beat; all beats in parallel ~6 min | ~$0.0175 per P |
| Assemble | ~1-2 min | free |
51 s grandma video, keepers only: clip 1 (24 s video edit) 80 P + clip 2 (27 s, 5 beats) 66 P + 10 images 40 credits
= **~$2.67**, ~5 cents per second. A 4 s single-beat test: ~12 min, ~$0.24.

## Rules learnt in testing (2026-12-22 to 12-24)

**Models**
- Images: PlenxAI `nano-banana-pro`, server `business`, `4k`. Never Seedream with references (it changed her hair and
  clothes in every frame). BOTSD `gpt-image-2.5-flare` ignores side references and size words (drew a box 3.7x a mug).
- Video edit: BOTSD `sd26` only. `sd26hd` returns the source video unchanged (and still charges).
- `sd26` keeps the old prop's size and outline; Wan VACE melts a small figure when hands move. A size change = key frames.
- One video-edit pass changes one thing (person, or figure); asked for both, the model drops one.
- At most 2 stacked edit passes on a clip with a visible face; after ~4 the skin burns and blurs.
- PlenxAI NBP sometimes returns 1K instead of 2K/4K, and the business server sometimes answers "too many requests"
  for one reference file: retry, or re-save that reference smaller.

**References**
- The product is Image 1 of every image edit, at full resolution. As a side reference (Image 2+) models ignore it and
  draw a different product.
- When the product image goes first, the person may take its clothes ("she wore the figurine's sweater"): name the
  person's own clothes in the prompt.
- Every reference shows only what that frame needs. A reference that still contains an old product or scene leaks it
  into the new frame. A room reference keeps every person who is in that scene (an empty-sofa plate deleted a man).
- BOTSD references under 1.5 MB: ≤1280 px JPEG for images, 576-720 px video. Bigger ones are silently ignored.
- Match every reference and frame to the source's quality (`match_quality.py`) before it goes in.

**Key frames**
- Generate the held product in ONE pass with the person (product as Image 1 + the scene). Never paste or "place" it
  into a red box afterwards: it looks pasted and NBP re-renders the frame 1.4-1.9x bigger.
- Size words alone don't hold. Tie size to the body, pass an approved frame as the size reference, and measure.
- Never run another generation pass over an approved frame to add something: it redraws the product. Edit with the
  approved frame as Image 1 and change one named thing.
- Never take a key frame from inside a dissolve (it shows two images at once).
- No layout instructions like "top sixth plain wall": NBP draws them as a flat band.

**Clips**
- Image-to-video with a start AND end frame: both frames must be one continuous moment. Two separately made stills
  for one action (hands hovering, then the object jumped) look fake.
- No zoom-in or edit push on a held product: it reads as the product growing.
- Clips under 4 s: slow the source to 4 s for the edit and speed back at assembly; never pad with frozen frames (smear).
- One long pass beats many short clips: fewer seams, cheaper per second, no dissolve ghosts ("long video even worked better").
- Remove on-screen captions with the prompt line `"Remove all on-screen text and captions; restore what is behind them."`,
  never by blurring them first (blur leaves ghost bars).
- A printed photo in the scene needs its own reference, named first in the prompt.
- Start a clip near neutral and let the emotion build; never start on the peak.

**Process**
- Replicate means the reference's own shot list 1:1: same shots, order, lengths, cut points. Add nothing.
- Cuts come from the cut finder, never round numbers. Join at the reference's own cuts and dissolves.
- Prove a new method on ONE short sample (4-6 s) and get the owner's OK before the full run.
- Never pay twice for time an approved clip already covers; reuse it.
- Run each paid job so you see its result, and check the output file exists before moving on: jobs run "in the
  background" died silently once, yet PlenxAI still charged for them.
- Log every paid job (id, model, cost, keeper/rejected + reason) and the time per step.
- `insufficient credits` or "server busy, not charged": tell the owner / retry later; don't switch provider silently.
- Save and commit your notes and code at the end of each working block: a disk wipe lost two sessions of uncommitted work.

## Mistakes already made (don't repeat)
- Generic motion prompt → mediocre acting. Prompt from the 0.5 s read → "good. Much better".
- Product drawn at different sizes in different key frames → it grows on screen. Measure against the head first.
- "Warm cosy living room, lamp light" + a warm grade → "too cinematic, no normal home looks like that".
- Clean 4K frames in a soft phone video → "everything too crispy". Edit the whole frame, then `match_quality.py`.
- A cast too similar to the original → the swap kept the original face. Make the person clearly different.
- Re-running time an approved clip already covers → paid twice. Reuse it.
