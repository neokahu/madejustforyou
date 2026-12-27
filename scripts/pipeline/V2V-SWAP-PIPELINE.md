# Video-to-video swap: replicate a reference video with our person and our figure

Owner rule: replicate EXACTLY; replace only what the owner names (person, figure, printed photo); add nothing.
Proven 2026-12-23 on the TikTok @figurine_personalizate video (build `products/photofigure-figurine/ads/PFN-TT-V2V`,
owner: "long video even worked better"). Earlier per-shot try: `PFN-DL-V2V` (Download.mp4).

Rewritten 2026-12-24 after a Desktop wipe lost the uncommitted copy; the text below is restored from the session's
reading of it, plus the key-frame method added the same day.

Two methods:
- **Video edit** (sections 1-5): BOTSD `sd26` edits the real video. Two passes per clip: person first, then figure.
  Do not replace both in one pass: the model drops one. Use it when our figure is about the size of the original prop.
- **Key-frame method** (last section): we draw the key frames and the model animates between them. Use it when the
  figure is a different size from the original prop, or person, clothes and room all change.

**The owner approves every step before the next one** (owner 2026-12-23: "each step must have owner approve. cut,
references, pass before putting all together"). The build's shotlist.json has `"v2v": true`; the guard then refuses
any job without the go, and `advance` out of clips needs every joined clip approved. The owner records each go:

| After | Owner records | Unlocks |
|---|---|---|
| 1. Cut (proposed by v2v_cuts.py) | `pipeline.py owner-go <build> "<words>" --key v2v-cut` | `v2v_cuts.py --split`, then any job |
| 2. References | `... --key v2v-refs` | pass 1 video jobs |
| 3. Pass 1 of clip X | `... --key v2v-pass1:X` | pass 2 of clip X |
| 4. Pass 2 of clip X | `... --key v2v-pass2:X` | joining clip X (`"v2v_assemble"` lists the clips) |

Every video job names `"pass": 1` or `2`. Show each result next to the reference, open the folder, and wait.

## 1. Prepare the source (free, ~2 min)
- Download the exact reference (`yt-dlp <url>` into `products/<product>/ads/reference/`); confirm it is the one the owner means.
- Find the cuts with the cut finder, never by hand or by a round number (owner 2026-12-23: "the cut not a fix number
  0 or 4 or 12 or 15. must base on the actual video"):
  `/usr/local/bin/python3 scripts/pipeline/v2v_cuts.py <build>` (free, ~1 s). It finds hard cuts, dissolves (a frame that
  is the blend of its neighbours; handheld motion and whip-pans are not) and stills, writes `_build/CUTS.json` and
  `qa/CUTS-SHEET.jpg` (red = cut, orange = dissolve, blue = still). The guard refuses a swap job whose shot "time" is not
  inside one CUTS.json clip, so no job crosses a cut or a dissolve.
- The owner may join neighbouring clips across a dissolve (one swap job across a dissolve worked on PFN-TT-V2V):
  `v2v_cuts.py <build> --merge C1,C2 "<owner's words>"` rewrites CUTS.json and the sheet with the words recorded.
  The owner may also set the clips directly: `v2v_cuts.py <build> --owner-cuts "0-24,24-end" "<owner's words>"`.
- **Confirm the cut with the owner before cutting** (owner 2026-12-23). Only then split:
  `/usr/local/bin/python3 scripts/pipeline/v2v_cuts.py <build> --split` (refuses without the `v2v-cut` go). It writes
  `refs/video/C<n>.mp4` for each clip.
- One clip per CUTS.json clip, as long as it is (`sd26` takes 4-30 s). A clip under 4 s is slowed to 4 s (`setpts`) and
  sped back at assembly; never pad with a frozen frame (it smears). A clip that is a still = one held frame, no job.
- Use the source as it is: no audio removal, no caption blur (blur leaves ghost bars). Captions go away with the prompt line
  "Remove all on-screen text and captions; restore what is behind them."
- Every input under 1.5 MB (re-encode `-crf 28-29`, 576 px wide for pass-1 results). BOTSD ignores bigger references.
- Log every step's time in `<build>/_build/TIMES.txt` (owner asks for it; image and video steps only, not setup).
- **Owner gate (before any split):** open `qa/CUTS-SHEET.jpg`, list the proposed clips (times, what happens, length); wait for `v2v-cut`, then `--split`.

## 2. References (one-time per concept, ~5 min, owner approves)
- Person: a clear cast portrait, front view, face fully visible, even light (PlenxAI NBP 4K, ~4 credits). Make the
  person clearly different from the original (a look-alike swap keeps the original face: C01 "only hair changes").
- Figure: made FROM that portrait with the store's own style prompt and style image
  (`~/Desktop/projects/photofigure/catalogue/figure-products/style-prompts-5-styles.md`, `style-refs/`), one front view on
  its white base. Keep the prompt under 250 words (guard cap).
- **Match every reference image to the video's quality** (owner 2026-12-23: "the original quality low so image and
  background must have same quality"): `/usr/local/bin/python3 scripts/pipeline/match_quality.py <source clip> <image> <out.jpg>`
  (free): video resolution, same softness, colour pulled toward the frame, grain, phone-upload JPEG. The guard refuses an
  image reference wider than the source clip. Add to the prompt: "the same soft, compressed, low-quality phone-video look as
  @image1, never sharper."
- A background swap is one more pass (pass 3) on the approved pass 2: the new room as one plate from a frame of the
  clip (same camera spot, the light described to match), then quality-matched like every reference. A room reference keeps
  every person present in that scene (an empty-sofa plate made the video lose a seated man).
- **Owner gate:** show the references as one sheet, next to a source frame; wait for `v2v-refs` (a reference added later
  needs a new `v2v-refs`).

## 3. Pass 1: replace the person (BOTSD `sd26`, ~3-4 min per 12 s, ~40 P per 12 s)
- Job: `model: sd26`, `resolution: original`, `seconds` = clip length, `images: [source clip (@image1), portrait (@image2)]`.
- Prompt = the edit template (`【Editing Goal】` ... `Edit the video @image1. Replace only <the person> with the man from @image2 ...`),
  "Keep the figurine ... exactly as in @image1", "Remove all on-screen text and captions", "Add nothing", the shot's staging
  line and the stillness line.
- Never `sd26hd` (returns the source unchanged).
- At most 2 stacked passes on a clip with a visible face (skin burns and blurs after ~4 re-compressed passes); do every
  other change in one pass at 720 px.
- **Owner gate:** side-by-side with the reference; wait for `v2v-pass1:<clip>`.

## 4. Pass 2: replace the figure (same model, ~5 min per 12 s, ~41 P per 12 s)
- Source = the pass-1 result (576-720 px copy under 1.5 MB) as @image1, the figure front view as @image2.
- Prompt: replace the figurine "every moment it is seen" (wrapped, held, on the table); keep the man and everything else.
- A printed photo in the scene: its own pass or its own @image, put first in the Editing Goal.
- `sd26` keeps the replaced prop's size and outline: a figure much smaller than the original prop needs the key-frame method.
- **Owner gate:** side-by-side original / pass 1 / pass 2; wait for `v2v-pass2:<clip>`. Only then put it together.

## 5. Put it together (free, ~1 min)
- Trim ghost frames at a dissolve (a clip that starts inside a dissolve shows the old video: cut from the first clean frame).
- A still end card in the reference = one frame of the swapped clip, held for the same time (no generation).
- Join at the reference's own cut points and dissolves, add the original audio, make a side-by-side with the reference,
  open the cuts folder. Captions: ask the owner for the text (the swap removes the originals).
- Log every job in `marketing/facebook-ads/media-cost-ledger.csv` (botsd.py does not log there: add the row).

## Measured (PFN-TT-V2V, 16.2 s video)
| Step | Time | Cost |
|---|---|---|
| Prepare + gates | ~3 min | 0 |
| Portrait + figure (incl. owner checks) | ~6 min | ~8 PlenxAI credits |
| Pass 1 man, 0-12 s | 203 s | 40 P (~$0.70) |
| Pass 2 figure, 0-12 s | 314 s | 41 P (~$0.72) |
| End still + assembly | ~1 min | 0 |

Per-shot 4 s clips cost 14-15 P per pass and showed dissolve ghosts; the long clip was better and cheaper per second.

## Key-frame method: new person, figure and room, animated by us (owner-approved 2026-12-24)
Use it when the swap changes more than a video edit can hold: our figure is a different size from the original prop
(C01: a 35 cm doll became our 12 cm figure), or the person, clothes and room all change (PFN-TT-V2V laughing man test).
The video edits (`sd26`, VACE with mask and key frames) keep the old prop's outline, or let a small figure melt as the
hands move. Here we draw the key frames ourselves and let the model animate between them, following the real acting.
Owner 2026-12-24: "test the same method using for grandma, apply to laughing man, like generate frame, different man and
clothes, different background then animate it ourselves". Then: "Build this into official pipeline".

| Step | What | Time (measured 2026-12-24) | Cost |
|---|---|---|---|
| 1. Cut | `v2v_cuts.py`, owner approves the cut (`v2v-cut`) | ~1 min | free |
| 2. Cast | portrait (and the figure made from it), owner approves (`v2v-refs`) | ~2 min each | 4 credits each |
| 3. Read the motion | source frames every 0.5 s; split into 4-8 s beats at natural pauses, never inside a dissolve | ~3 min | free |
| 4. Key frames | one frame per beat edge: the source frame with our person, figure and room; run in parallel | ~3-4 min | 4 credits each |
| 4b. Frame checks | figure size against the head, ordinary home look, `match_quality.py` to the source | ~1 min (+3 min per fix) | free |
| 5. Frame gate | all frames as one sheet, owner approves (`frames-go`) | owner | |
| 6. Animate | BOTSD `sd25hd`, start frame `@image1`, end frame `@image2`, one job per beat | ~3-4 min per beat; submit all beats together, BOTSD renders them in parallel (5 beats ~6 min) | ~10 P per 4 s, 20 P per 8 s |
| 7. Assemble | retime each beat to its slot, join, original audio, side-by-side | ~1-2 min | free |
| 8. Review | open the cuts folder, owner checks | owner | |

Measured: C01 (51 s: clip 1 by video edit, clip 2 = 27 s in 5 beats) ~$2.67 for its keepers (146 P + 40 credits), about
5 cents a second; clip 2 ~25-30 min of generation. The 4 s man test ~12 min, ~$0.24. Owner hands-on ~8-12 min per video
(4 approvals) plus ~2-3 min per fix round.

Rules for each step (the guard checks the ones marked *):
- **Read the motion every 0.5 s and write the prompt from it.*** Where she looks, what each hand does, the emotion at
  each moment, the camera. Store it on the shot/test as `"motion_read": [{"t": 24.0, "does": "..."}, ...]`; the guard
  refuses the animate job without a read covering the beat at 0.5 s steps. Why: the generic prompt was "mediocre"; the
  one written from the motion read: "good. Much better" (owner 2026-12-24).
- **Beat edges are shared frames.** Beat N ends on the frame beat N+1 starts from, so the cut is invisible. Pick edge
  frames on clean moments: no motion blur, nothing half done, never inside a dissolve. Each key frame is the source frame
  edited (NBP 4K, recipe `held-figure-in-scene`), so pose and framing follow the real video.
- **Each key frame is built on the take's own frame at that time.*** Image 1 is the source frame (or an approved earlier
  swap of it, such as the last approved version's key frame) at the beat edge, marked `"source_t"` on its refs entry; the
  look frame (new person, chair, room) goes as Image 2 and the figure views after it. The guard refuses a swap key frame
  whose Image 1 is not at the shot's `source_time`. Size wording "two thirds of her head/face" is refused at plan. Why:
  owner 2026-12-27 (PFN-C02-GM-EVERYDAY), frames built on the approved look frame copied its composition, lost the real
  poses and drew the figure about twice v1's size: "the figure size drifting across frames", "the size was correct already".
- **The figure is the same size in every key frame.*** Measure figure height against head height in each frame side
  by side and record it on the frame's refs entry as `"fig_head"`; the guard refuses a beat whose start and end differ
  by more than 15 %. Fix an off frame as an edit, with a correct frame as the size reference. A held 12 cm figure sits at
  about 0.65-0.75x the head height. Why: owner 2026-12-24, "sometimes the figure grow in size" (frames at 0.65x and 1.0x
  the head; the video grew it between them).
- **The room is an ordinary home as a phone films it.*** Plain walls, everyday clutter, flat ceiling light, neutral white
  balance. Never "warm cosy", lamp-lit, moody or cinematic; the guard refuses those words in swap image prompts. Why: owner
  2026-12-24, "the scene, color looking too cinematic, no normal home looking like that".
- **Nothing sharper than the source.*** Ask for the cheap-phone look in the frame edit (soft focus, motion blur on hands,
  noise, worn furniture, uneven skin; the whole frame, not only the face), then run every frame through `match_quality.py` and animate its output; the guard
  refuses a frame wider than the source video. Why: owner 2026-12-24, "the face looking too perfect, AI flags", then
  "Every thing looking to crispy clear, like furniture, wrinkles, face, hand, clothes".
- **Prompt format:** `Shot 1: handheld phone, slight natural drift.` + the staging line + the beat-by-beat motion +
  a negative boundary (`No sobbing, no open mouth beyond speaking.`) + the stillness line + `Her face, the room and the
  soft phone-video look remain exactly as in @image1.` About 110-130 words passes the prompt guard with the `Shot 1:` label.
  Small emotion words only ("eyes wet", "lips pressed"); "shoulders shaking" is refused as over-acting.
- **Retime at assembly, never pad:** BOTSD renders whole seconds; stretch or squeeze each beat (`setpts`) to its slot.
- **No colour grade on a phone-video swap.** `realism_pass.py` adds a warm grade; use grain and shake only, or nothing.
- **Time already covered by an approved clip** needs the owner's words on the test: `"redo": "owner-request: <words>"`.
