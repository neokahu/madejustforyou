# Multi-person swap: the tested method (PF-RM-TT87998990-1, 2026-12-28/29)

Proven on one remake: pass2 #06 (TikTok @djchadmansfield 7625012189987998990, son surprises Mom on the late dad's
anniversary). Three people swapped (older woman, man in a cap, boy about 8), room changed, figure added. Owner approved
every step below. Research behind it: `multi-person-swap-research-2026-12-28.md`. Templates:
`scripts/pipeline/kf_templates_generic.json`, written by `scripts/pipeline/kf_job_generic.py`; skill
`.claude/skills/keyframe-swap-generic/SKILL.md`.

## The method, step by step
1. **One cast portrait per person** (Nano Banana Pro, PlenxAI, ~4 credits each), text only, template `cast`.
   Children: `age=child` drops "fine wrinkles and age spots" from the skin line and adds "a young child's face"
   (otherwise kids age up). Show the three portraits as one sheet; owner approves.
2. **One video edit for all people at once** (Seedance 2.6 edit `sd26` on BOTSD, ~3.4 P per second), template
   `person_edit_multi`. @image1 = the source clip (576 px, under 1.5 MB), @image2..@image4 = the portraits **in the order
   the people first appear in that clip** (left to right when all appear at once). Each portrait is bound in text by
   position and look ("@image2 is used for the whole older woman on the left: ..."). Two fixed lines: "Keep only one of
   each person; no twins." and "The boy stays a young child, the same height and build as in @image1." The room can be
   changed in the same pass (optional room sentence; "the room" then leaves the keep list).
   Results: 6 s wide shot, 20 P, 6 min; 4 s opening, 14 P, 5 min. Both approved first time: right face on each body,
   no twins, nobody dropped, boy still a child, new room.
3. **The last frame of an approved swap clip is the person reference** for every key frame: one image that already
   holds all faces in their real places. Crops of single faces from it only when a face drifts (`person2`, `person3`).
   Max 6 images per Nano Banana Pro job.
4. **Key frames, then clips**, as in the one-person method (start and end frame per beat, sd25hd ~10 P per 4 s).

## What went wrong, and the fix now in the templates
| Problem (owner's words) | Cause | Fix |
|---|---|---|
| "the table was empty, but this scene full with food" | the swap clips cleared the table; key frames kept the source's food | `room_copy`: booth, wall and table come from the approved swap frame |
| "the chair behind her changes", "the sofa changing, different in each scene" | the room was described in words, so each frame invented its own booth | room from an image, never words: `room_copy`, then `scene_fix` with a frame that shows the booth clearly (same angle) |
| "the wide shot view also show different restaurant" | two swap passes (wide and close) each invented a room | one room per ad: build every frame from one approved room frame; a wide shot shows more room, so prefer close shots or build the wide from the close |
| "smiling, then suddenly crying" | the cut dropped the moment the smile breaks | end the beat before a cry on the smile breaking (eyes filling, hand rising) |
| "flashing between second 4 and 5" | a crossfade between two framings shows two people and two rooms at once | crossfade only between similar framings; otherwise a clean cut, or drop the shot |

## Rules learnt
- Portrait order = order of first appearance in **that** clip; it changes per clip.
- Never describe the room in words for key frames once a swap clip exists: pass its frame.
- First figure frame of a new figure: `keyframe_first` (no size image yet); the approved one becomes the size reference.
- Figure standing on a table: `keyframe_placed`; size fixes edit the frame as first made, reference = an owner-approved frame.

## Cost of the whole remake
About $2.80 with every retake: ~104 P on BOTSD (casts excluded) and ~90 PlenxAI credits. The swaps themselves cost $0.60.
