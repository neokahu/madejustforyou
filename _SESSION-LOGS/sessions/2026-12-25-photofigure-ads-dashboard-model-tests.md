# 2026-12-24 → 12-26: PhotoFigure ads finished (grandma + laughing man), media recovered, model tests, dashboard

## State at handoff
Two PhotoFigure (photofigure.net, NOT MJ4U) ads are built, captioned, scored and copy-written; **nothing uploaded**.
Index: `products/photofigure-figurine/ads/ADS.md`. Campaign plan (draft): `products/photofigure-figurine/ads/CAMPAIGN-PLAN.md`.

| Ad | Videos (cuts/) | Copy | Link |
|---|---|---|---|
| Grandma (PFN-C01-V2V) | `PFN-C01-grandma-FINAL-9x16-music.mp4`, `-4x5-music.mp4`, 27.8 s | `PFN-C01-V2V/ad-content.json` (FB + `tiktok`) | photofigure.net/products/realistic-family-figurine |
| Laughing man (PFN-TT-V2V) | `PFN-TT-laughing-man-9x16.mp4`, `-4x5.mp4`, 15.1 s | `PFN-TT-V2V/ad-content.json` (FB + `tiktok`) | photofigure.net/products/caricature-personal-figurine |

Build scripts (rerun to rebuild): PFN-C01-V2V `captions.py`, `endcard.py`, `final_build.py`, `add_music.py`;
PFN-TT-V2V `tt_build.py`. Brand: `products/photofigure-figurine/brand/` (live logo, Lora/Inter, colours).

## NEXT
1. Owner to send: FB ad account, page, IG account, pixel, countries, age, $50 daily or lifetime → then show full
   plan for yes → upload PAUSED (`engine/upload_draft.py`). Campaign: 1 CBO $50, 2 ad sets x 1 ad, Purchase.
2. TikTok: owner needs a TikTok Ads account + TikTok pixel (Shopify app); same two ads, Complete Payment.
3. Optional: 15 s grandma cut for TikTok; laughing-man likeness check (figure has fuller hair than him).
4. Media is only on this Mac (owner decides on Drive backup: `scripts/backup-media.sh`).

## What happened
- **Dashboard** (`~/.claude/dashboard/`): "Needs you" section, owner-gate waiting states, agents linked to builds,
  PermissionRequest/Notification hooks added to `~/.claude/settings.json`; config root → projects-restored.
- **Prompt/model tests** (storyboard prompt, 20 s): sd25hd $0.82, Muse 2 $0.88, Kling 4.0 Flash $1.71, Kling 4.0 $3.54,
  Wan 3.0 Prime $5.04 (Atlas prices were per-resolution, my estimate was 2-4x low). `_prompt-tests/2026-12-24-storyboard-20s/`.
- **Image models** (`research/model-tests/2026-12-25-nano-banana-3/`, adapters README): BOTSD Nano Banana 3, Seedream,
  GPT Image lose the cast or product; Nano Banana Pro keeps both. Owner rule now: **images = Nano Banana Pro on
  PlenxAI (business, vip-01), BOTSD nano-banana-pro (2K, 6 P) fallback, kie last** (CLAUDE.md).
- **Recovery after the 12-24 wipe**: all C01/TT clips re-downloaded from BOTSD history; key frames from PlenxAI via task
  ids found in old ledger rows inside `~/.claude/projects` transcripts. `PFN-C01-V2V/_recovered/`, `PFN-TT-V2V/_recovered/`.
- **Video Remake module** briefed to product-lab, moved to Content Lab (session content-automation-f9): realism + size
  rules handed over as admin-editable settings.
- Turnaround of the man-dog-bench figure (sd20minihd 10 P) + transparent cutouts (`turnaround/man-dog-bench/`, `cutout.py`).
- Music: Lyria 3.5 via Atlas ($0.11/track) for both ads. BOTSD Seed Audio Omni is fixed at 10 s (failed at 15, refunded).

## Owner rules learned (memory + docs)
- photofigure ads use PhotoFigure branding, never MJ4U. End on the brand end card, never text over footage.
- Mute clip audio before adding music. Copy is about the emotion, not the product (meta-ad-copy-method).
- Always copy commands for the owner to the clipboard. Seasonal words (Christmas) removed after the season.
- Grandma caption cards 2-3 sit mid-frame: owner chose to leave it.
