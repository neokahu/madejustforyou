# MJ4U ads database

Supabase project **mj4u-ads** (ref `bjplojqovxetmbchzzms`, ap-southeast-1, **PostgreSQL 17.12**).
Purpose: link every Meta ad's results to how it was built (hook format/trigger/mechanism, concept, script, length) to find the winning formula.
Canonical build data = git CSVs (`products/_registry/*.csv`, `marketing/facebook-ads/_ledgers/*.csv`); the DB adds daily Meta metrics.
Sync: `engine/db_sync.py seed|media|pull|all` (`media` = Meta preview link, post, reel, thumbnail per ad; thumbnails are signed URLs that expire, so the daily job refreshes them; it also links newly launched ads to their Meta id via the ad_key in the ad name). Migrations: `migrations/` (001–016).
**Dashboard (Hook Lab):** https://mj4u-hook-lab.vercel.app (Vercel project `mj4u-hook-lab`, account neokahu). Source `hook-lab-web/`: `login.html` (/login, email code) → `index.html` (/, dashboard; redirects to /login when signed out) and `codes.html` (/codes, what every code means: ad-key parts, rounds, the codebook read live, our ads decoded), shared `styles.css` + `sb.js`, `vercel.json`; deploy with `cd hook-lab-web && vercel deploy --prod`.
It reads Supabase **live** with the publishable key. Login = Supabase email one-time code (`signInWithOtp` with `shouldCreateUser:false`, then `verifyOtp`).
**Access:** RLS on every table allows `select` only to signed-in users whose email is in `dashboard_viewers` (checked by `private.is_dashboard_viewer()`). Anonymous reads return nothing.
Auth config (set 2026-11-18 via the Management API, token `SUPABASE_ACCESS_TOKEN` in `~/.global-keys.env`): Magic-link template shows `{{ .Token }}`, 6-digit codes valid 1h, Site URL = the Vercel URL, custom SMTP = Gmail (namvu47@gmail.com) with a 50 emails/hour limit.
To add a viewer: insert the email into `dashboard_viewers` AND create the auth user (admin API, `email_confirm: true`) — strangers can't request codes.
Superseded: the claude.ai artifact snapshot (`dashboard/`, `engine/export_dashboard.py`) and the Cloudflare worker `mj4u-hook-lab.namvu47.workers.dev` (empty page).
**Daily job:** launchd `~/Library/LaunchAgents/com.mj4u.ads-daily-sync.plist` runs `engine/daily_sync.sh` at 15:00 Mac time (UTC+7) = 00:00 PST, after the ad account's day closes. It re-pulls the last 7 days (Meta revises recent days); the dashboard reads the result live. Log: `reports/daily-sync.log` (gitignored). It runs from this worktree path; move the plist if the repo moves.
**Pipeline:** extract (3pm launchd, last 7 days) → load raw (`ad_metrics_daily.raw` = all 84 insight fields, `ads.meta_raw` = full ad object) → transform on load (`typed_from_raw()` in db_sync.py, the ONE place counting rules live) → model (views) → serve (Hook Lab).
Change a counting rule: edit `typed_from_raw()`, then `db_sync.py rebuild` re-derives every stored day from `raw` (no Meta calls; Meta only keeps ~37 months).
**Monitoring:** every run writes `sync_runs` (ok/failed + message). Hook Lab shows "Last sync failed" or "Data is N days old" (>36h); a failed 3pm run also pops a macOS notification.
Only ads registered in the creative log are stored; others are skipped and listed in the log.
**Meta action aliases:** one event is reported under several names (add_to_cart / offsite_conversion.fb_pixel_add_to_cart / omni_add_to_cart…). Take the first present; never sum (fixed 2026-11-18).

## TikTok (added 2026-12-22)
Results from more than one platform sit in the same tables (migration 014). `ad_metrics_daily` is keyed by (`platform`, `platform_ad_id`, `date`); `platform_ads` holds each non-Meta ad's status, cover and preview (Meta keeps its media on `ads`).
**Hook and hold differ by platform:** `hook_views` = Meta 3-second views / TikTok 2-second views; `hold_views` = Meta ThruPlays / TikTok 6-second views. Never compare the two platforms' rates. Hook Lab shows one platform at a time (Meta / TikTok switch); the kill/advance gates are Meta-only. `ad_performance` sums Meta only.
**Sync:** `engine/tiktok_sync.py pull|media|all|rebuild` (stdlib, TikTok Marketing API v1.3, the same API the TikTok for Business MCP connector wraps). Runs in the 3pm job after Meta. Same rules as Meta: only ads whose name holds a registered ad_key are stored, the full report row is kept in `raw`, `typed_from_raw()` in tiktok_sync.py is the one place the counting rules live, rejected metric names are dropped and logged. Tests: `engine/tests/test_tiktok_sync.py`.
**To switch it on (once):** create an app at business-api.tiktok.com/portal (Marketing API; scopes Ad Account Management + Reporting), put `TIKTOK_APP_ID` / `TIKTOK_APP_SECRET` in `../.env`, open the app's advertiser authorization URL and approve the ad accounts, then `python3 engine/tiktok_sync.py token --auth-code <code from the redirect URL>` and paste the printed `TIKTOK_ACCESS_TOKEN` and `TIKTOK_ADVERTISER_IDS` into `../.env` (the token does not expire). Until then the TikTok step prints "skipped" and exits 0.
**Check on the first real TikTok data:** purchases = `complete_payment`, purchase value = `total_complete_payment_rate`, add to cart = `web_event_add_to_cart`, checkouts = `initiate_checkout` (names valid on 2026-12-22, values not yet seen with real orders). If one is wrong, fix `typed_from_raw()` and run `tiktok_sync.py rebuild`.
**Seed is fail-soft since 2026-12-22:** hooks of a test missing from tests.csv and creatives whose id breaks the naming convention are skipped and named in the log instead of stopping the job (the job failed 2026-12-18..22 on a codebook row with an unquoted comma, then on PFN-COUPLE-C0 hooks without a test row, then on MJ4U-ROSE_ ids). A CSV row with too many columns still stops it, with the file and line.

<!-- DATABASE_ARCHITECTURE:START -->
## Database Architecture Summary (verified 2026-11-18)

### Tables
| Table | Grain | Key | Notes |
|---|---|---|---|
| products | product | `product_id` (MJ4U-NNN or slug) | from product-tracker.csv + engine economics |
| tests | test plan | `test_id` | status check |
| cells | concept × hook arm | `cell_id` | frozen hypothesis |
| hooks | hook card | `hook_id` | format / trigger / primitives / arm_axis tags |
| ads | one Meta ad (both ratios) | `ad_key` | holds `meta_ad_id` (unique); ad name must contain ad_key |
| creatives | one delivered file | `creative_id` | FK ad_key; ratio check 916/45 |
| ad_metrics_daily | platform ad × day | (`platform`, `platform_ad_id`, `date`) | FK ad_key (null = unmapped); non-negative check; `meta_ad_id` renamed in 014 |
| platform_ads | non-Meta platform ad | (`platform`, `platform_ad_id`) | FK ad_key; status, cover, preview, raw |
| ref_videos | reference video (pulled or downloaded) | `ref_code` (TT + last 8 of the id) | from `_ledgers/ref_videos.csv` (`engine/ref_videos.py build`); migration 016 |
| remakes | one remake of a reference video | `remake_code` (`PF-RM-<ref_code>-<n>[v<k>]`) | FK ref_code; `_ledgers/remakes.csv`; `ads.remake_code` links ads |
| view `ad_performance` | ad | — | ads + hook tags + summed metrics + hook/hold rate, CTR, cost/ATC, ROAS |

### Decisions vs the skills (database-architecture, database-design)
- **PG18 features not used** — the project runs PG17.12 (no `uuidv7()`, virtual generated columns, temporal constraints, skip scan). Revisit if Supabase offers PG18.
- **Natural text keys, not UUIDv7** — IDs are human-readable and travel in Meta ad names and CSVs; metrics key on Meta's own ad id + date. Tiny volume, no distributed inserts.
- **No soft-delete column** — rows are never deleted; lifecycle lives in `status` (killed / cut / parked).
- **ON DELETE RESTRICT on every FK** — test history is audit data.
- **No partitioning** — ~100 ads × 365 days ≈ tens of thousands of rows/year.
- Every FK column indexed; (ad_key, date) composite for per-ad time series. timestamptz only; created_at/updated_at + trigger on entity tables.
- RLS on all tables: select for anon/authenticated (dashboard), writes only via service role.

### Pending
- EXPLAIN ANALYZE on `ad_performance` and the dashboard queries once real data is backfilled.
<!-- DATABASE_ARCHITECTURE:END -->
