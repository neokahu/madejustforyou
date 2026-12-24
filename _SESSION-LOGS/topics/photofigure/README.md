# Topic: photofigure.net figure ads (PFN)

Figure ads for photofigure.net, built in `products/photofigure-figurine/ads/`. Build log (time + cost per stage): `products/photofigure-figurine/ads/BUILD-LOG.md`. Inputs from the other session: `products/photofigure-figurine/ads/inputs/`.

## State (2026-12-24)
- New **key-frame swap method** (owner-approved, built into the pipeline): `scripts/pipeline/V2V-SWAP-PIPELINE.md`; exportable skill `exports/keyframe-swap/`. Proven on PFN-C01-V2V (grandma, 51 s, ~$2.67) and a PFN-TT-V2V laughing-man test. Both build folders were lost in the 2026-12-24 Desktop wipe. Detail: `sessions/2026-12-24b-keyframe-method-wipe-restore.md`.

## State (2026-12-23)
DL v06 and FS v08 APPROVED; COUPLE sample approved, frames next. Detail: `sessions/2026-12-23-photofigure-v2v-rules-couple-sample.md`.

## State (2026-12-22)
| Build | Reference | State |
|---|---|---|
| PFN-FS-C0 | @thefigurinestudio water-lift | **v07 OWNER APPROVED**, `PFN-FS-C0/cuts/PFN-FS-C0_FS1_{916,45}_v07.mp4`, 21.1 s, $2.95 (54% waste) |
| PFN-DL-C0 | `Download.mp4` | v01 was a wrong-reference build ($1.11 waste). v02 NEXT with owner changes: `PFN-DL-C0/OWNER-NOTES-2026-12-22.md` |
| PFN-COUPLE-C0 | own script v2 (approved) | inputs approved; first frames FAILED, redo all through the pipeline |

## Decisions
- Every video build runs through `scripts/pipeline/pipeline.py` (CLAUDE.md). Lessons: `research/reference/PIPELINE-LESSONS.md`.
- "Replicate" = the reference shot list 1:1; add nothing.
- Generate, then show the owner one sheet; no self-QA rounds.
- Images: BOTSD `gpt-image-2.5-flare` while PlenxAI is out of credits; Seedream ignores cast refs for this job.
- Box refs must be EMPTY (a box ref holding a figure puts that figure into every frame).

## Open
- Done 2026-12-22: global dashboard of all Claude sessions and subagents at http://localhost:8787, LaunchAgent `com.neovh34.claude-dashboard` (starts at login, restarts if it stops). Code and docs in `~/.claude/dashboard/`; hook in the global `~/.claude/settings.json`.

Sessions: `sessions/2026-12-22-photofigure-replications-pipeline.md`.
