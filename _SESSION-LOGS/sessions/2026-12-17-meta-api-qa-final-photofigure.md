# 2026-12-17 (session 2026-12-08 to 12-17): Meta API + MCP, MJ4U-003 final QA, photofigure work moved out

## ⏸ RESUME HERE

Nothing in flight in this repo. **Next session: build a video ad for the Valentine's Day product.** Most likely the photofigure.net couple custom figure. That work now lives in `~/Desktop/projects/shopify-live-previewer` (see "photofigure.net" below); confirm with the owner which product and which repo before generating anything.

## 1. Meta API and Meta Ads MCP (MJ4U ad account act_725748819027455)

- **Token location:** `marketing/facebook-ads/.env`, key `META_SYSTEM_USER_TOKEN` (gitignored). On 2026-12-11 the owner replaced it with a token from the **Employee** system user `khanh.artisan` (never expires; has `ads_mcp_management`, `ads_management`, `ads_read`, `business_management`, page and catalog scopes; reaches the ad account). The previous token belonged to the **Admin** system user "Lisa Donovan Five"; it was not revoked.
- **App:** "Advertiser Agent", app id 870397309486973.
- **A colleague's error `(#3) Application does not have the capability`** came from `bid_strategy: LOWEST_COST_WITH_MIN_ROAS` + `bid_constraints.roas_average_floor` on the campaign. Reproduced with our token. A `validate_only` dry run gave the real reason: **"Minimum ROAS isn't available. Ad accounts owned by a new business can use minimum ROAS after several weeks of following our policies. If you don't want to wait, verify your business."** Fix: business verification (likely in the business that owns the rented ad account) or wait. Same payload without Min ROAS creates a campaign fine. Test campaign 120254012525860556 was created then deleted.
- **Meta Ads MCP (`https://mcp.facebook.com/ads`):** needs the app's MCP use case, a token with `ads_mcp_management`, and an **Employee** system user token. Admin system user token -> 403 "Admin system user tokens are not permitted". Token without the scope -> 401 "restricted to certain users". With the khanh.artisan token `tools/list` returns 118 tools. Added to Claude Code at user scope: `claude mcp add --scope user --transport http --client-id 870397309486973 meta-ads https://mcp.facebook.com/ads` (OAuth login still pending; the curl route works with the token). Its write tools fall under the "confirm every upload detail before any Meta write" rule.
- System users cannot be deleted in the current Business Settings UI or by API (Meta forum confirms); khanh.artisan is now in use anyway.

## 2. MJ4U-003 C0 final QA (independent role 07)

- Report: `marketing/facebook-ads/MJ4U-003-C0/QA-FINAL-2026-12-09.md`; evidence (gitignored) `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/_QA-FINAL-2026-12-09/`.
- **All 24 files FAIL** against the locked CRITERIA.md (77 criteria). Viewer-visible: K06 generated panel reads "Bear" (wrong name) and garbled lettering; K09-A grandpa wardrobe and face mismatch in the hook; captions over the panel on K11-B and K21 S4; K03 names under 100 px; 4:5 hook cards jump band on K06-A and K21-B; K06 end card zoom + fade. Owner decisions: music licence for the shared Lyria track (S1 on every file), product not identifiable by 1.0 s on K06-B and K09-B hooks. Paperwork: file names, recipe fields, registry `qa_status`, `upload_settings` still ADD_TO_CART. The ads are PAUSED; nothing fixed yet, waiting on the owner.
- Drive folder "Task 12107" holds all 24 cuts incl. K01-A and K09-A (the repo rclone backup does not hold MJ4U-003 cuts).

## 3. Product score "91%" explained

From the July 2026 competitor scoring (`research/sprints/2026-07-competitor-ad-scoring/`, scorer `research/scripts/score_concepts.py`): points / 45. Suncatcher: A1 313 days =3 (x3), A2 fixed 3 for every product (x3), A4 >=4 creatives =3 (x2), A5 year-round =3 (x2), A6 "memorial" keyword =3 (x3), A7 $26.95 =1 (x2) = 41/45. Only A1 and A4 are evidence; A2 is not measured, A5/A6 are keyword guesses, Trends and the margin gate were never checked. No written "edge" exists for the suncatcher (the newer research flow's G3a would require one).

## 4. photofigure.net (moved to shopify-live-previewer)

All notes are in `~/Desktop/projects/shopify-live-previewer`:
- `docs/sessions/topics/tracking-stape/README.md`: Stape server-side Meta tracking built and live; **open: the checkout custom pixel is saved but not active**, so begin_checkout / purchase do not arrive.
- `docs/personalize-flow/`: the first personalize-flow build on the Papier theme (branch `personalize-flow` in `~/Desktop/projects/papier-shopify-theme`, uncommitted) and the dev store test setup.
- `docs/research/2026-12-16-*`: ad research. Use **`2026-12-16-custom-figure-PROVEN-recent-FIGURES-ONLY.csv`** (7 frame-checked real custom-figure ads, Oct-Nov 2026, EU reach 10k-500k: Dodowish, My 3D Figure, Bobblegifts). Earlier CSVs include old ads and non-figure products (plush, squishy, AI app): do not use them as references. Winning format: the customer's phone photo held next to the finished painted figure, no talking. Couple statues are already pitched for Valentine's since early December.

## Lessons

- Research agents ranked by ad text and brand momentum and returned off-niche products (plush dolls, squishy toys). Always frame-check the videos (download `media_url`, one frame each, contact sheet) before presenting a list as "good videos".
- "Trending" needs a recency filter and a performance number per row; longevity-only ranking returns year-old ads.
- Meta Ad Library has no engagement data and only EU reach; engagement lives on the brand's organic Reels/posts.
