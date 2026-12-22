# 2026-12-22: photofigure.net figure ads, replications + video pipeline

## What was done
- **PFN-DL-C0** (reference `Download.mp4`): v01 built first on a wrong assumption about which reference the owner meant. Cost $1.11, all counted as waste.
- **PFN-FS-C0** (reference: @thefigurinestudio water-lift video): built to **v07, OWNER APPROVED**. Cuts `products/photofigure-figurine/ads/PFN-FS-C0/cuts/PFN-FS-C0_FS1_{916,45}_v07.mp4`, 21.1 s. Cost $2.95, 54% waste. Build log with time and cost per stage: `products/photofigure-figurine/ads/BUILD-LOG.md`.
- **PFN-COUPLE-C0** (couple figure, owner's teammate idea): script v2 approved (hand-over, tears, hug, box end card). Inputs approved: `inputs/couple-photo-pier.png`, `couple-figure-front.png` (made on BOTSD `gpt-image-2.5-flare`, PlenxAI is out of credits). First frames made but **FAILED**: wrong figure in the box (the box ref still held the old figure), Seedream ignored the cast refs so her hair and clothes drifted, the pier photo came out empty, the box was open at the hand-over.
- **New enforcement** (read first next session):
  - `scripts/pipeline/` : `pipeline.py` stages brief → read → plan → frames → frames-go → clips → edit → review → done. A PreToolUse guard blocks every generation route outside the right stage; a SessionStart hook prints the card. `verify.sh` runs `pipeline.py selftest`.
  - `research/reference/PIPELINE-LESSONS.md`.
  - CLAUDE.md rules added: pipeline mandatory; "replicate" = the reference shot list 1:1; generate, then show the owner (no self-QA rounds; replaces the 2026-12-03 "QA is Claude's job" rule).
  - `research/reference/VIDEO-BUILD-GATE.md` (superseded by the pipeline, kept for history).
  - Adapter note: a painted figurine in a generated close-up turns photoreal.
- **Dashboard:** `scripts/dashboard/` (`python3 scripts/dashboard/server.py` → http://localhost:8787, session tabs; hooks in the repo `.claude/settings.json`). Progress board: `products/photofigure-figurine/ads/PROGRESS.html` (`progress_board.py`).

## Owner complaints to carry (do not repeat)
Wrong reference; invented shots; oversized box; still end card; abrupt cuts into the last scene; too much self-checking time; not reading the docs; repeated mistakes. Done right, one ad should take ~15-20 min and ~$1-1.30.

## Next session: build BOTH
1. **PFN-DL-C0 v02** (Download.mp4 replication) with the owner changes in `products/photofigure-figurine/ads/PFN-DL-C0/OWNER-NOTES-2026-12-22.md`: scene 1 gel break-out from the 3 accepted stage frames (`qa/SCENE1-FRAMES-FOR-OWNER.jpg`) → clips A+B cut on action; dad opens the beautiful window gift box (C2), not a shipping box; hand-holding-figure shot with more camera movement; last scene = gift box with logo in a lit scene with a move. PIPELINE.json at stage `read`.
2. **PFN-COUPLE-C0**: redo all frames through the pipeline (PIPELINE.json at stage `brief`): an EMPTY box ref, `gpt-image-2.5-flare`, cast portraits passed in every frame, later frames as edits of one approved frame.

## Open / not done
- Dashboard global for all sessions needs the owner's explicit OK to edit `~/.claude/settings.json` and add a LaunchAgent (the auto-mode check refused it).
- BOTSD balance is shared with other sessions (check `python3 ~/.claude/skills/botsd/scripts/botsd.py balance`); PlenxAI out of credits.
- No media backup (owner asks when wanted). No Meta upload planned yet.
