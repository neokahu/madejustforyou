# 2026-11-30 (b): K06 built end to end, Muse test, video-ads worktree split

## Done
- **K06 end to end** with one-pass NBP frames → H3 clips. Every held shot worked first take except 5c (take 2: SP2-door as Image 5 made NBP copy the hung panel and draw a second one; swapped for SP1-hands-v6). The H04/5d v2 Seedream placements (wider crops, no SP2) worked. 5a re-made (v2) to match card 5a, with Mom lifting the collar off the hook.
- **06 rough cuts** A + B (`products/.../K06/gatec/cuts/`, recipe `marketing/.../K06/gatec/ROUGH-CUT.md`). Open: the 5b caption covers the panel (E65), H04 has no door swing, the music is a placeholder, 768P upscaled, no 4:5 cut, 07 not run. **Owner review pending.**
- **Muse test** (by hand in the app), on K06 H50: Muse Image ≈ NBP. Muse Video v1 redrew the product at 4 s; v2 held it but cried; v3 (product ref attached, exact product description, locked camera, positive face wording) holds the product for 10 s and does the action; the collar drifts to brown leather. Results, usage and the next plan: `products/.../K06/gatec/muse-test/RESULTS.md`.
- **Worktree split** (owner): `video-ads` = all ad production; `product-research` = product finding/vetting. Branch `video-ads` from `product-research`; 2,503 untracked media files moved, secrets and caches copied; CLAUDE.md and memory updated.
- **Daily ads sync LaunchAgent** repointed to video-ads. It had failed since 2026-11-18 (macOS blocked Desktop access). Fixed: /bin/bash has Full Disk Access, launchd stderr goes to `~/Library/Logs/mj4u-ads-daily-sync.err`, and a stray "(14 words)" was removed from the K23 reason line in `_ledgers/concepts.csv`. The run exits 0 but synced 0 ads / 0 ad-days (16 ads on 2026-11-18): check whether any ads are live.
- ffmpeg reinstalled (Homebrew x265 bump broke it); it has no drawtext (no freetype), so use PIL for overlays.
- Spend: $2.13 (15 kie calls, all in the ledger). MJ4U-003 ≈ $29.50 of $80.

## Next
1. Owner reviews the K06 rough cuts and Muse v3.
2. Muse tests: H04, 5b, 5d (plan in RESULTS.md); if they pass, all of K06 arm A on Muse with the cost logged.
3. Then the other 5 MJ4U-003 concepts on the winning route.
