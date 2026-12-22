# Topic: photofigure.net figure ads (PFN)

Figure ads for photofigure.net, built in `products/photofigure-figurine/ads/`. Build log (time + cost per stage): `products/photofigure-figurine/ads/BUILD-LOG.md`. Inputs from the other session: `products/photofigure-figurine/ads/inputs/`.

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
- Dashboard global for all sessions: needs the owner's OK (`~/.claude/settings.json` + LaunchAgent).

Sessions: `sessions/2026-12-22-photofigure-replications-pipeline.md`.
