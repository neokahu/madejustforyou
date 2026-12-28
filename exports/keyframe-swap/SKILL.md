---
name: keyframe-swap
description: Remake a real gift-reaction video with our person, our product (any size) and a new room, keeping the real acting, by copying the approved v1 grandma build (PFN-C01-V2V, 2026-12-24) step by step. Every prompt comes from v1's fixed templates through scripts/pipeline/kf_job.py; the guard refuses anything else. Use for "swap", "replicate", "remake", "rebuild" of a reference video with a new person, figure or room.
---

# Key-frame swap: copy v1, invent nothing

Owner 2026-12-27, after 23 invented steps on the grandma rebuild (PFN-C02-GM-EVERYDAY): "do exactly what was done in v1,
do not fucking invent any fucking thing", "build it to official skills with check gate ... so your ass cannot invent no
shit over and over again". The list of what went wrong is at the end; every item now has a check.

## The three hard rules
1. **Never write a prompt by hand.** Every job is written by
   `python3 scripts/pipeline/kf_job.py <build> <template> <shot> <out.json> --slot k=v ... --image <ref> ...`
   from `scripts/pipeline/kf_templates.json` (v1's prompts word for word). Only the named blanks change. Locked blanks
   (size, staging, light) are filled from the shot's own lines. Blanks refuse instructions ("keep", "change", "turn it",
   "Image 2"...). `kf_job.py list` shows every template, its blanks and its image order.
2. **Images go in v1's order and roles.** Each refs entry in shotlist.json has a `role`: `product`, `source_frame`,
   `person`, `keyframe` (as first made), `keyframe_fixed` (after a size fix), `keyframe_lowq` (source quality),
   `source_clip`, `cast`. A size reference also needs `owner_ok: "<owner's words>"`. Key frames carry `figure_angle`
   (e.g. "man-right": which side the person on the figure kneels) and `fig_head`.
3. **The owner checks every step's result before the next one** (cut, cast, person clip, key frames, clips, cut).
   No self-started retakes; max 2 retakes, then report and change the approach only with the owner's words.

Set `"keyframe_swap": true` (and `"v2v": true`) in shotlist.json. The guard (`pipeline.py`, PIPELINE-TEMPLATE) then
re-renders every job's prompt from `template` + `slots` and refuses: any changed word, a wrong model, a locked blank
that differs from the shot's line, images in the wrong number, order or role, a size reference without the owner's
words, and a clip whose start and end frames show the figure at different angles.

## v1's steps, in order (all through the video pipeline: `pipeline.py status <build>` first)
| # | Step | Template / tool | Images (in order) | Owner gate |
|---|---|---|---|---|
| 1 | Cut: 0-to-product part and the product part | `v2v_cuts.py --owner-cuts` | | cut ok (`v2v-cut`) |
| 2 | Cast portrait, text only | `cast` | none | approve (`v2v-refs`) |
| 3 | Person swap of the part before the product (sd26, ~80 P per 24 s) | `person_edit` | source_clip (<1.5 MB), cast (576 px) | approve (`v2v-pass1:<test>`) |
| 4 | Last frame of that clip = the person reference (role `person`) | ffmpeg `-sseof -0.1` | | |
| 5 | Motion read every 0.5 s of the product part | `motion_sheet.py` → shot `motion_read` | | |
| 6 | Key frames at the beat edges (one pass each, all at once) | `keyframe` (`keyframe_noproduct` before the product is seen) | product (front photo, 1280 px), source_frame, person, size_ref | frames sheet |
| 7 | Measure figure height ÷ head height on every frame, side by side; record `fig_head` and `figure_angle` | | | |
| 8 | Fix only frames the owner calls off: Image 1 = the frame as first made, Image 2 = the frame the owner named right | `size_fix` (keeps "its look, its angle and where it sits") | keyframe, size_ref | frames sheet |
| 9 | Too crisp? whole-frame phone look | `look_pass` | any_keyframe | |
| 10 | Clip frames at 1080 px with light noise only: `ffmpeg -i <4K frame> -vf "scale=1080:1920:flags=lanczos,noise=alls=5:allf=t" -q:v 3 <frame>-1080.jpg` (role `keyframe_lowq`); set shotlist `clip_frame_width` {px: 1080, owner: <words>}. Never `match_quality.py` down to a low-res source: owner 2026-12-27, 576 px frames gave "oddly blur and distorted, quality too low for normal phone camera"; the 1080 px test was "correct already" | | | owner go (`frames-go`) |
| 11 | Animate each beat, start to end frame, all at once (sd25hd, ~10 P / 4 s) | `clip` (motion blank from the motion read) | start_frame, end_frame (same figure_angle) | |
| 12 | Assemble: `assemble_beats.py ... --size 1080:1920` per continuous run; v1's 0.6 s crossfade where a beat is dropped | | | cut in the cuts folder |

Room change (when asked): the `room` blank of `keyframe` adds the skill's one sentence ("Replace the room behind her with
an ordinary family home filmed on a cheap phone: ...") and drops "the armchair, the room" from the keep line, as v1's
laughing-man room swap did. Never a separate room pass.

## Running several remakes at once (owner 2026-12-28)
- One Claude terminal session per video, all in the `video-ads` worktree (not `main`: it lags and lacks the lock; not a
  worktree per session: every session must run the same templates and guard). Each session loads this skill first and
  owns one build folder in the hub (`ads/builds/<build>/`); builds never touch each other's folders.
- Remake sessions never edit shared code (`kf_templates.json`, `pipeline.py`, `kf_job.py`, this skill). A template fix is
  done by one session, committed, and the others pick it up on their next job. A session that must change pipeline code
  gets its own branch/worktree and merges back.
- Shared logs (`marketing/facebook-ads/media-cost-ledger.csv`, `research/reference/PIPELINE-LESSONS.md`) are appended by
  every session; commit them once at the end (handoff), not per session. Each session commits only its own paths; no
  `git stash`, no `git add -A`.
- Every session stops at each owner gate (cut, cast, person clip, key frames, clips, cut) and waits for the owner's words
  in its own window. PlenxAI allows about 10 image uploads a minute across all sessions; BOTSD renders in parallel.

## v1 facts the templates encode
- The product photo is Image 1, full resolution (1280 px JPEG). As a side reference the model draws a different product.
- The base of every key frame is the source frame at that time. The person reference is a frame of the person already
  swapped into this video (step 3-4), not a portrait or a crop.
- Size: "figure about 12 cm tall, a little shorter than her hand: much of her cardigan and lap shows around it", plus an
  approved frame as the size reference. v1 frames measured 0.53-0.80 of the head height.
- A size fix never turns the figure ("Keep its look, its angle and where it sits exactly as in Image 1"). A turned end
  frame makes the figure rotate by itself in the clip and melt (PFN-C02 51.2 s: "has 2 heads").
- A fix always edits the frame as first made, never a fix of a fix (each pass shrinks and redraws it).
- No number in the size fix unless the owner's target matches it: "about two thirds of her head height" pulled every
  PFN-C02 frame smaller than the frames the owner approved.
- Clips longer than about 5 s with hands moving on a small figure lose detail; the figure and base are one piece (clip template line).
- Clips: v1's clip text with the stillness line and "No sobbing, no open mouth beyond speaking."; start and end frames
  must be one continuous moment.

Every failed method tested on PFN-C02, with the owner's words: `research/reference/keyframe-swap-lessons-2026-12-27.md`.

## What went wrong on PFN-C02 (2026-12-27), each now blocked
| Invented | Blocked by |
|---|---|
| Person made as a still instead of the v1 person video edit | step 3-4; keyframe Image 3 must have role `person` |
| Look frame or v1's frames as the base; several passes (person, figure, room) | keyframe Image 2 must be a `source_frame`; one template |
| Figure as a side reference (new man, corgi) | keyframe Image 1 must be the `product` |
| Own size words ("two thirds", "as wide as her palm"), own light and staging lines | locked blanks from the shot's lines; size_fix fraction is an enum and optional |
| "a little", "10 percent", "turn it", "change three things", extra passes | prompt must equal the template; blanks refuse instructions |
| Fix of a fix; a size reference the owner never named | size_fix Image 1 must be role `keyframe`; size_ref needs `owner_ok` |
| End frame turned the other way → figure rotates, two-headed dog | clip refuses frames with different `figure_angle` |
| Frames shown before measuring | step 7 before the sheet |

## Costs (PFN-C02, 2026-12-27)
Cast 4 credits · person edit 24 s 80 P · key frame 4 credits each · size fix 4 credits · clip ~10 P per 4 s.
