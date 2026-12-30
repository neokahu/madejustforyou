# 2026-12-28..30: preview mock, reaction library, energetic research, accordions, T3/T4 relay

Session video-ads-5c (coordinator). PhotoFigure work lives in the hub `~/Desktop/projects-restored/photofigure/`.
Parallel sessions this period: video-ads-9b (#02 remakes, T3), video-ads-c6 (#06 remake, T4), photofigure-cf
(store pages), content-automation-f9 (Content Lab).

## ⏸ RESUME HERE
1. **Store copy is with photofigure-cf** (owner answered its confirm list there). Hand-painted wording is LIVE on
   photofigure.net (theme 8ff0eab on anam-theme-1, owner OK 2026-12-30). Help pages, refund/shipping policies and the
   cart lines are built; go-live steps and status in hub `marketing/2026-12-30-help-pages-and-policies.md`.
   The 12 "Verified buyer" reviews are real (owner 2026-12-30, hub KNOWLEDGE.md): keep them.
2. **End cards say "Made from one photo. Full colour."** on T3 (both ads) and T4 while copy says hand-painted: owner
   to decide rebuild + video swap (Meta re-review).
3. **T3 and T4 live from 2026-12-30 00:00 PST**: check both passed Meta review; judge on settled days from 2026-12-31.
4. Daily Meta -> Supabase sync likely failing: `SUPABASE_SERVICE_ROLE_KEY` missing from `~/.global-keys.env` (owner adds it).
5. Owner asked remake naming + registry be "project wise" (PhotoFigure rule in the hub, own DB/schema): proposed by
   video-ads-9b, not answered.
6. Energetic formats (photofigure.io) wait on real figure footage from the sample; P4 "Process / Result" can be
   tested now from store images + the preview mock (owner not yet answered).
7. **Next session: pass2 #12 process video** (dasaqi.studio 7609362449673882897, code TT73882897), our figure replacing
   theirs through every making stage; details and the three owner questions in INDEX item 6. Then #07, #15, #17.
8. `keyframe-swap-generic` updated 2026-12-30 (7d981a4): guard now checks generic jobs (clip angle too), room_copy and
   scene_fix are place-neutral, PlenxAI video fallback only with `owner_model_ok`, step order + key-frame template
   table + lessons + untested cases (live pet swap, >3 people, outdoor, walking giftee, non-figurine gift).

## Achieved
- **PFN-C02 grandma finals approved** (owner "approve"), pipeline done. Stray "chair C" lesson deleted.
- **Energetic unboxing / reveal research**: hub `ads/research/ENERGETIC-UNBOXING-REVEAL-2026-12.md` (26 videos,
  15 transitions, music styles, top 5, templates P1-P6). Owner answers: real figures filmed later from the sample;
  packaging = plain brown shipping box; NO voice-over (text + music); these formats are for photofigure.io;
  pets/people/rooms all AI; Realistic style leads.
- **AI Preview mock (approved)**: hub `photofigure-io/preview-mock/` (`index.html`, `record.mjs`, README).
  Plays the real preview flow with a brand-styled arrow cursor; `?brand=io` (Orange Pop) or `?brand=net`
  (photofigure.com/.net look); uploaded photo shown whole. Clips `out/preview-mock-{io,net}-{pet-portrait,couple,family}.mp4`
  (1080x1920, 16 s). Images = store Realistic product images via Admin API; customer photos straightened from
  `6-photo-to-figure` prints. Open: per-subject prices on the order step.
- **Reaction library**: `scripts/reactions/reactions.py` (build / find / tags), `research/reference/reactions/`
  (`vocab.json` tags, `library.json`, `REACTION-LIBRARY.md`). Real 0.5 s motion reads + the exact prompt of each
  clip + whether it is in an owner-approved cut, by emotion, with the rules from `real-face-reactions-2026-12.md`.
  `pipeline.py` rebuilds it when a build reaches done; CARD.md points to it. 18 shots / 6 builds at commit 1ee46e8.
- **Content Lab review** of their keyframe-swap port: clip words now match v1 (their 182d546); end-frame start
  reference kept as a marked stopgap until their person + size frames land.
- **FireTasks** subtask #12582 under #12515 (energetic video search brief). Owner then asked for a gift-wide version
  pasted in chat only (not written to the site).
- **Meta guidance relayed** to #02/#06 sessions: 4 copies in ONE ad as text options; no formal A/B test yet (too
  little budget for purchases per version); owner: **all Advantage+ on** (creative, audience, placements; memory updated).
  Results: T3 (#02, campaign 120254286813840556) and T4 (#06, campaign 120254286865390556), $20/day per ad set,
  records in hub `ads/tests/2026-12-T3-r02-grandma-bear/README.md` and `ads/tests/2026-12-T4-r06-son-anniversary/README.md`.
- **Product page accordion research**: hub `marketing/research/2026-12-30-product-accordions.md`. Owner picked a
  6-accordion set (look-alike fear first, open by default; arrival; not happy; size + material + care; photo; gift),
  US spelling, inches first, price per subject next to the price. Sent to photofigure-cf with the confirm list and
  the empty pages (FAQ, Shipping, Returns, Photo Guidelines, How It Works, Our Story; refund/shipping policy 404).
- Answered: frames are Nano Banana Pro (Seedream refused with references); what Meta A/B test is; why 2 vs 4 versions.

## Parallel sessions (their own logs and READMEs hold the detail)
- video-ads-9b (#02): two remakes PF-RM-TT08190477-1 (dog) / -2 (grandpa) done; T3 live; `upload_round.py`
  text options (d33b0ae, da92689, 03db9af); hub `ads/music-library/`. Lessons in PIPELINE-LESSONS.md (Meta err
  1885878 / 1885998 with text options, invisible caption cards, BOTSD 5-job cap, moderation on large realistic photos).
- video-ads-c6 (#06): PF-RM-TT87998990-1 done; T4 live; multi-person swap method
  (`research/reference/multi-person-swap-method-2026-12-29.md`); `keyframe-swap-generic` skill clone; remake codes
  PF-RM-<platform+8>-<n> and Supabase tables ref_videos (597) / remakes (`engine/ref_videos.py`, migration 016).

## Memory written
- photofigure-io-energetic-ads (io formats, text + music, plain box, Realistic, all AI around the real figure)
- advantage-placements-always-on (now: all Advantage+ on, no off-control)
- photofigure-us-units-first (US spelling, inches first)

## Cost
Apify ~$1.17 (free plan ~$1 left until 2027-01-12), Firecrawl ~31 credits, no generation spend in this session.

## Suggested skills
- `keyframe-swap` / `keyframe-swap-generic`: before any remake build.
- `claude-in-chrome`: FireTasks or live-store checks.
- `session-handoff`: at the end.
