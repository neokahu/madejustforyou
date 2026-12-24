# 2026-12-24 (afternoon): key-frame swap method, Desktop wipe, restore, exportable skill

Self-contained: a fresh session can continue from this file alone.

## What happened
1. **New method proven: key-frame swap.** Remake a real viral video with our person, our figure (any size) and a new
   room: edit start/end key frames (PlenxAI Nano Banana Pro 4K), animate between them (BOTSD Seedance 2.5 `sd25hd`) with a
   prompt written from the real person's motion read every 0.5 s. Owner: "Build this into official pipeline".
   - PFN-C01-V2V (TikTok @elle.nic grandma + doll, 51.36 s): clip 1 (0-24 s) = `sd26` person swap (CAST-GMA2); clip 2
     (24-51.36 s) = 5 beats from 6 key frames (24.25 / 29.5 / 33.5 / 38 / 43 / 51.2 s). v02 built; owner approved the
     frames and the size fix. Keepers ~$2.67 (146 P + 40 credits), ~5 c/s; video generation ~10 min (beats in parallel ~6 min).
   - PFN-TT-V2V laughing man test (0-3.75 s): new man (late 60s, brown skin, goatee, glasses, burgundy sweater), his own
     caricature figure, new room; owner approved the man. Then "too cinematic" -> ordinary-home frames made, not yet approved.
2. **Owner corrections (now rules, with exact words):** "the face looking too perfect, AI flags"; "Every thing looking to
   crispy clear, like furniture, wrinkles, face, hand, clothes"; "sometimes the figure grow in size" (key frames at 0.65x vs
   1.0x the head); "the scene, color looking too cinematic, no normal home looking like that".
3. **14:42 Desktop-wide wipe:** every project under `~/Desktop/projects` lost its files (cause not confirmed; iCloud
   "optimize storage" is on). Lost: all uncommitted work from 2026-12-23 evening + 2026-12-24 (both sessions), all
   PFN-C01-V2V / PFN-TT-V2V build folders and media, ledger rows. The owner restored from git to
   **`~/Desktop/projects-restored/`** (commit 136e064). This session's own working dir stayed on the wiped path.
4. **Rewritten into `projects-restored` and pushed** (branch `video-ads`, commits a8f7a46 … 25a54ad):
   - `scripts/pipeline/V2V-SWAP-PIPELINE.md`: video-edit method (restored from reading it) + "Key-frame method" section.
   - `scripts/pipeline/pipeline.py`: `v2v_gate` (restored), `keyframe_gate` (motion_read every 0.5 s, fig_head within
     15 %, frames not wider than source), `CINEMATIC_RE` home check, plates + tests checked like shots,
     `owner-go --key v2v-cut|v2v-refs|v2v-passN:<id>`, stage rules, selftests.
   - New tools (rebuilt from descriptions, tested on C01/TT): `match_quality.py`, `v2v_cuts.py` (also standalone
     `<video> <folder>`), `motion_sheet.py`, `assemble_beats.py`.
   - `CARD.md` line; 5 lessons in `research/reference/PIPELINE-LESSONS.md`.
   - **`exports/keyframe-swap/`** (+ `exports/keyframe-swap.zip`, gitignored, on disk): a standalone Claude skill for
     other people: README, INSTALL (5 steps + guard hook), SKILL.md (models, 12 look/staging rules, ~30 testing rules,
     4 owner gates, 8 steps with job templates, costs), scripts + `preflight.py` guard (blocks rule-breaking PlenxAI/BOTSD
     jobs; tested). Send the zip; the receiver follows INSTALL.md.
5. Reference videos re-downloaded (C01-C10, L11-L23, TT; C01 = 51.361 s, TT = 16.182 s, unchanged) and copied into
   `projects-restored/.../products/photofigure-figurine/ads/reference/`. `CANDIDATES.md` (ranking) and 4 long-list
   videos were not recoverable.

## Corrections made this session
- BOTSD renders beats **in parallel** (5 beats in ~6 min). An earlier "one at a time" claim was wrong (my calls were
  sequential); fixed in the skill and the guide.
- I first said the background PlenxAI runs cost nothing; 4 of them were charged (~$0.05).

## Open / next
1. **Move `projects-restored` back to `~/Desktop/projects`** (then `git worktree repair` in `madejustforyou`), or start
   sessions in `projects-restored`. `/security-review` failed because this session's dir has no `.git`.
2. PFN-C01-V2V and PFN-TT-V2V builds are gone (media + build folders). If wanted, rebuild with the key-frame method;
   known open items: C01 51.2 s frame overshot (0.53x vs 0.65x head, beat 5 shrinks); TT ordinary-home frames awaited
   the owner's go, then a 4 s `sd25hd` clip (~10 P).
3. Still open from 2026-12-23: PFN-FS-C0 v09 and PFN-COUPLE-C0 cuts awaiting owner review (their media may also be
   gone: check); rose dome lamp K04/K02 size-card rework not started.
4. Lost and not rebuilt: session log 2026-12-23b, the morning 2026-12-24 log's file (content summarised in memory),
   `CANDIDATES.md`, PFN-TT-V2V room-swap history.

## Where things are
- Method: `scripts/pipeline/V2V-SWAP-PIPELINE.md` ("Key-frame method"); skill: `exports/keyframe-swap/`.
- Memory note (outside Desktop): `~/.claude/projects/-Users-neovh34-Desktop-projects-madejustforyou/memory/keyframe-swap-method.md`.
