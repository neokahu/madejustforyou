---
name: keyframe-swap-generic
description: Generic clone of keyframe-swap (owner 2026-12-28). Remake any real gift-reaction video as a 20-30 s PhotoFigure ad (Open, React, Showcase, End card) with new people (one or several), our figure and any room, keeping the real acting. Prompts come from scripts/pipeline/kf_templates_generic.json through scripts/pipeline/kf_job_generic.py. The official keyframe-swap skill is the reference and stays unchanged. Use for remakes that do not fit v1's one-woman-in-an-armchair setup.
---

# Key-frame swap, generic clone

Owner 2026-12-28 (PFN-C06, son surprises mom): "need some update to skill to be more generic. Only use it as
refenreces. Also need to test multiple peopel swapping. research for it, make a copy of skill and if anything change
change to cloned one. do not change the official one".

**Read `.claude/skills/keyframe-swap/SKILL.md` first.** Its three hard rules, its 12 steps, its v1 facts and its
"What went wrong" table all apply here. This file lists only what is different. Never edit the official skill,
`kf_templates.json` or `kf_job.py` from a remake: changes go into this clone and its files.

## What is different from the official skill
| Official (v1) | Generic clone |
|---|---|
| `kf_job.py` + `kf_templates.json` | `kf_job_generic.py` + `kf_templates_generic.json` (jobs carry `"template_book": "generic"`) |
| shotlist `"keyframe_swap": true` (the pipeline guard re-renders from the official book) | shotlist `"keyframe_swap_generic": true`. The pipeline guard does not know this book: `kf_job_generic.py` checks image order, roles and `owner_ok` itself. Never write a job by hand |
| Full source length, beats 1:1 | **Open, React, Showcase, End card, 20-30 s** (owner 2026-12-28: "Our template is: Open -reacct - showcase product (figure next to image plust simple camera action (pan/ zoom/ etc.) - endcard. total like 20-30s"). Pick source moments for Open and React only; propose the timed beat list before any spend |
| One person (one cast, one person_edit, one `person` image) | Up to 3 people: one cast portrait per person, `noun2`/`look2`, `noun3`/`look3` blanks and images `person2`, `person3` (roles in shotlist refs). Multi-person method: see "Several people" below |
| "the large doll is gone", "cardigan and lap", "the armchair", "the family member's arm", "an ordinary family home" | Blanks: `old_gift`, `around`, `setting`, `others`, `room_kind` (+ `held` in keyframe_noproduct) |
| Proof shot: hand holds the figure, fixed 15-degree arc (`proof_frame`, `proof_clip`) | `showcase_frame` (figure standing beside the framed photo print on a `surface`, `backdrop`) and `showcase_clip` with `move` from a fixed list (pans, push-in, pull-out, arc, tilt). Pick a different move than the last remakes (owner: "push in or camera pan or other. Keep it various") |

End card: always the shared script `~/Desktop/projects-restored/photofigure/ads/tools/endcard.py <build dir>` (subline
"Made from one photo. Hand-painted.", US spelling). Never copy `endcard.py` from an older build: that carried "Full colour"
forward after the owner's hand-painted ruling (2026-12-30: "do not change already built. Update the script for future
videos only").

All other templates keep v1's text, except:
- `size_fix` swaps "the armchair" for `setting`.
- `cast` takes `age` (adult/child): "fine wrinkles and age spots" for adults only (research: kids age up); `person` may be boy/girl.
- `person_edit` and `person_edit_multi` take optional `room` + `room_kind`: the keyframe room sentence, and "the room" leaves
  the keep list, so the swapped Open clip shows the same new room as the key frames (never a separate room pass).
- `keyframe_offered`: the generic `keyframe` with one change, a family member's hand (`others`) holds the figure out toward
  her and she only looks (PFN-R02, owner 2026-12-28 "keep real action").

## Several people (one-pass method passed its proof test: PFN-C06 T-SWAP, owner 'approve', 2026-12-28)
Tested method and lessons: `research/reference/multi-person-swap-method-2026-12-29.md`. Research: `research/reference/multi-person-swap-research-2026-12-28.md`. Until one proof test is approved by the owner,
treat any multi-person method as untested: one test on a short source part, show the owner, then use.
- Cast: one `cast` portrait per person (`person` may be woman, man, boy, girl; give a child's age in `who`).
- Swap: ONE sd26 pass for all people, template `person_edit_multi`: @image1 the source clip, then the portraits
  (`cast`, `cast2`, `cast3`) in the order each person first appears; each bound in text by position and look; no-twins
  line; `child` keeps a child's size. Fallback (owner's words needed): two passes, adults first, then the child.
- Key frames: the last frame of that swapped clip is the one `person` image (it holds all faces in their real places).
  Extra `person2`/`person3` images only if a face drifts. 6 images or fewer per Nano Banana Pro job.

## Naming: one code per remake (owner 2026-12-28)
Owner: "we should have a way to code these video remakes, the current naming too confusing", "source video should be
unique", "all pass1 and pass2 video should be save to database and matching with what videos based on it".
- **Source code** = platform + last 8 characters of its video id: `TT87998990` (TikTok 7625012189987998990), `IGszRiqTpN`.
  Get it with `python3 marketing/facebook-ads/engine/ref_videos.py code <url or file>`. Never invent one.
- **Remake code** = `<STORE>-RM-<source code>-<n>`: `PF-RM-TT87998990-1`. `n` = the nth remake of that source (another
  figure or story); a rebuild of the same remake adds `v<k>` (`PF-RM-TT71509035-1v2`). Next free code:
  `ref_videos.py next <source code>`. Stores: PF (photofigure.net), PFIO (photofigure.io), MJ (MJ4U).
- **Build folder** = `<remake code>_<short-title>` (`ads/builds/PF-RM-TT87998990-1_son-anniversary/`); cut files
  start with the remake code. The final cut has no version: `cuts/<remake code>_9x16.mp4` and `_4x5.mp4`; every
  draft or versioned cut lives only in `cuts/_drafts/` (owner 2026-12-28: "the final video should not have version,
  like v1 v2 v10"). Meta ad names stay exactly the ad key (`upload_round.py` refuses anything else), so the
  remake code goes at the start of the ad set name and in the database column `ads.remake_code` (video-ads-9b, T3 draft).
- **Register before the first paid job:** add the row to `marketing/facebook-ads/_ledgers/remakes.csv` (source row in
  `ref_videos.csv`; new downloads: `ref_videos.py build`), then `ref_videos.py load` (Supabase `mj4u-ads`, tables `ref_videos` and
  `remakes`; status must be building, approved, live, paused, killed or parked). Old builds are mapped by `legacy_name` there.

## Builds using this clone
- PF-RM-TT08190477-1 and -2 (were PFN-R02-DOG / -GRANDPA, video-ads-9b), 2026-12-28: pass2 #02.
- PF-RM-TT87998990-1 (was PFN-C06-SON-ANNIV; hub `ads/builds/PF-RM-TT87998990-1_son-anniversary/`), 2026-12-28: 3 people (Mom, son in cap, grandson), new restaurant, husband figure.
