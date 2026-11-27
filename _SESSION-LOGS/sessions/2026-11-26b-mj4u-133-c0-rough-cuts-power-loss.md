# 2026-11-26 (lost session) + 2026-11-27 recovery: MJ4U-133 C0 rough cuts, hand fixes, power loss

The session of 2026-11-26 ended with a power loss and no handoff. This log is reconstructed from its transcript
(`~/.claude/projects/...product-research/f9d7b8f5-….jsonl`), the cost ledger and file timestamps, then
checked against the files on 2026-11-27.

## What the lost session did (times are Vietnam, UTC+7)
1. **Scripts went to 25 s, and all 12 rough cuts were built.** The scripts are `marketing/facebook-ads/MJ4U-133-C0/<K>/script-25s.md`
   (review: `SCRIPTS-25s-REVIEW.md`). The cuts are built from recipes in `<K>/edit/rough-recipe.json` by the
   shared kit `edit-kit/rough.py` (README in the same folder). Output goes to
   `products/MJ4U-133-family-wood-ornament/ads/MJ4U-133-C0/ROUGH-CUTS/`.
2. **Scene-video batch and re-takes:** these are in `media-cost-ledger.csv`, with the last row at 18:36.
   Total AI footage spend is **$46.97**, leaving about $22 on AtlasCloud.
3. **Hand anatomy.** The owner said Mom's outward-facing hold looked inhuman. A QA audit then checked all
   12 ads: 32 hand moments, 24 fine (`HAND-AUDIT-2026-11-26.md`). Fixes the owner approved:
   - K13 B3 re-shot: the ornament rests in cupped palms (`K13-B3-r2v-v6`), with the ring painted out.
   - K04 B5b re-shot: Grandpa holds it by the cord (`K04-B5b-r2v-v2`), so it no longer floats.
   - K04 hook start moved so the hand no longer covers printed Olivia.
   - Kit change: slowed clips now repeat frames instead of blending them (`rough.py`, default
     `interp=repeat`). Frame blending was what made the hands look see-through and smoky.
   All 12 were rebuilt (built 18:44–18:49) and **backed up to Drive**. This is the last good state.
4. **Scale audit:** `SCALE-AUDIT-2026-11-26.md`. Lesson notes: `LESSONS-lamp-vs-ornament.md`.
5. **Test-plan deck:** new slide 14, "Phase A" (MJ4U-003 suncatcher + MJ4U-133 ornament), plus updates to
   the roadmap and products slides. Deployed as version b3f6004f.
6. **Owner Q&A:** the ads dashboard is Hook Lab (mj4u-hook-lab.vercel.app). An ad appears there when it is
   registered in `ad-creatives.csv` and its Meta ad name contains its ad key. It does not have to be active.
7. **Caption re-timing (unfinished).** The owner said "the caption seems to move slower than the scene
   change." The new rule, recorded in BRIEF.md, is that each caption changes on the exact frame of the cut
   to the shot it describes. The editor updated all six `rough-recipe.json` files (still uncommitted at the
   time). During the **parallel** rebuild, macOS revoked the terminal's access to ~/Desktop. The faststart
   step failed, leaving 10 mp4s without an index (unplayable). K10 came out 22.5 s, missing the end card.
   The power loss followed.

## Recovery (2026-11-27)
- I restored all 12 rough cuts from Drive (`gdrive:madejustforyou/repo/…/ROUGH-CUTS`, the hand-fix build).
  Every file decodes cleanly and runs 25.02 s.
- The caption re-time edits are still in the six recipes and are now committed. Rebuilding applies them.
- Desktop access works again.

## Lessons
- **Build one concept at a time, not six in parallel.** The parallel run is where permission was lost.
  The kit command is `for K in K01 K02 K04 K06 K10 K13; do build, check, contact, report; done`.
- **Never back up after a failed build.** `rclone copy` would overwrite the good Drive copies with broken ones.
- **Commit docs and recipes as soon as an owner-approved change lands,** not only at handoff. This session
  had about 17 hours of uncommitted work when the power went.

## Open
- **Owner decision:** with captions on the cut, some cards are under 3.5 s. These are K01 "Cooper…" and
  "Everyone found…" (3.25 s each), K02 "The kids didn't listen" (2.05 s) and "He pulled them in" (3.25 s),
  and possibly others. Options: (a) keep them, (b) move those cuts later, (c) shorten the words.
- After that: rebuild serially, run a per-cut sync check, back up, then final QA, 4:5 Feed versions,
  music licence check, Gate D, upload (target about Nov 30).
- Still open from before: K01 H76 outline vs render (owner flag), K01 B3 nail.
