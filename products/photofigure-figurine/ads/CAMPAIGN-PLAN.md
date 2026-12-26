# PhotoFigure: first campaign plan (DRAFT, not uploaded)

Owner 2026-12-26: "1 campaign: CBO, budget $50, 2 ad sets, each ad set has 1 ad". CLAUDE.md: confirm every
upload detail with the owner before any Meta write; optimise for Purchase, never Add to Cart.

## Meta (Facebook + Instagram)

| Level | Setting | Value |
|---|---|---|
| Campaign | Name | PFN - C0 - Grandma vs Laughing man |
| | Objective | Sales (OUTCOME_SALES) |
| | Budget | **CBO, $50 / day** (owner to confirm daily, not lifetime) |
| | Bid strategy | Highest volume (lowest cost, no cap) |
| | Status on upload | PAUSED |
| Ad set 1 | Name | Grandma - realistic family figurine |
| | Optimisation | Conversions, event **Purchase**, pixel OWNER-TO-CONFIRM |
| | Audience | OWNER-TO-CONFIRM: countries, age (proposal 25-65+), all genders, broad (no interests) |
| | Placements | Advantage+ placements; 9:16 to Reels and Stories, 4:5 to Feed (asset customisation) |
| | Ad | video `PFN-C01-V2V/cuts/PFN-C01-grandma-FINAL-9x16-music.mp4` + `-4x5-music.mp4`, copy from `PFN-C01-V2V/ad-content.json`, link realistic-family-figurine |
| Ad set 2 | Name | Laughing man - caricature personal figurine |
| | Optimisation / audience / placements | same as ad set 1 |
| | Ad | video `PFN-TT-V2V/cuts/PFN-TT-laughing-man-9x16.mp4` + `-4x5.mp4`, copy from `PFN-TT-V2V/ad-content.json`, link caricature-personal-figurine |
| Both ads | Advantage+ creative enhancements | all off (text, music, enhancements), so the video and copy run as built |
| | Identity | PhotoFigure Facebook page OWNER-TO-CONFIRM, Instagram account OWNER-TO-CONFIRM |

Note on CBO with 2 ad sets: Meta moves the $50 to whichever ad set gets cheaper purchases early, so one ad may get
most of the spend. That is fine for finding a winner; if both must get a fair test, ABO at $25 each is the alternative.

Missing before upload: ad account, page, Instagram account, pixel (on photofigure.net), countries, age, daily vs lifetime.

## TikTok (same two ads, 9:16 only)

| Level | Setting | Value |
|---|---|---|
| Campaign | Objective | Sales (Web conversions) |
| | Budget | Campaign Budget Optimisation on, $50 / day (TikTok minimum is $50/day at campaign level) |
| Ad group 1 / 2 | Optimisation event | **Complete Payment** (TikTok's Purchase), TikTok pixel on photofigure.net |
| | Targeting | location + age; otherwise broad (TikTok's algorithm finds buyers from the video) |
| | Placement | TikTok only |
| | Ad | the 9:16 video, ad text from `ad-content.json` "tiktok", display name PhotoFigure, Shop now |

Missing: TikTok ad account, TikTok pixel installed on the Shopify store (TikTok sales channel app), countries, age.

## Meta check 2026-12-26 (token in ~/.global-keys.env works)
Ad account act_725748819027455 "BM TKQC CN5-1 - 01", active, USD, America/Los_Angeles. It has only the MadeJustForYou
pixel (1565119432072485, madejustforyou.net) and only the Madejustforyou page (1238844842646884). **PhotoFigure has no
pixel or page on this account yet**: owner to create a PhotoFigure page + pixel (install on photofigure.net, Shopify
Meta app), or connect existing ones, then fill META_PIXEL_ID_PHOTOFIGURE / META_PAGE_ID_PHOTOFIGURE. Engine scripts still
read marketing/facebook-ads/.env (lost in the wipe): point them at ~/.global-keys.env first. Page assets ready:
brand/photofigure-fb-cover.png, brand/photofigure-avatar-1080.png, bio in brand/README.md.

**Update 2026-12-26 later:** owner added META_PAGE_ID_PHOTOFIGURE=1515508598309905 (page "PhotoFigure", token can use it) and
META_PIXEL_ID_PHOTOFIGURE=1165428922637824 (token gets "#100 Missing perms"; not connected to act_725748819027455).
Fix in Business Settings (business 507093377789606): assign the pixel to the system user + connect it to the ad account.

**Fixed 2026-12-26:** pixel 1165428922637824 ("photofigure") is now readable by the token and connected to
act_725748819027455; last fired 2026-12-24T08:35Z. Page + pixel ready. Remaining before upload: countries, age,
$50 daily vs lifetime, then show the full plan for the owner yes.

## Ready-to-create check 2026-12-26 (read-only)
- **Meta**: token perms include ads_management, ads_read, business_management, pages_manage_ads, pages_read_engagement:
  can create campaigns/ad sets/ads on act_725748819027455 with page 1515508598309905 and pixel 1165428922637824.
- **TikTok**: token valid (code 0). PhotoFigure advertiser **7721984006866354197** ("1046318_photofigure_001_...",
  enabled, USD), pixel **7721988328874704903** ("photofigure.net"). (Other advertiser TOFUAI_ADV_001 is not ours here.)
  Keys in ~/.global-keys.env: TIKTOK_APP_ID / _SECRET / _ACCESS_TOKEN (rotate secret + token: printed in a chat 2026-12-26).
- Still needed from owner: countries, age, $50 daily vs lifetime; then show the full plan for a yes, upload PAUSED.

## UPLOADED to Meta 2026-12-26 (all PAUSED), owner-confirmed: US, 25-65+, CBO $50/day, both ads
- Campaign **120254239940780556** "PFN - C0 - Grandma vs Laughing man" (Sales, CBO $50/day, lowest cost).
- Ad set 120254239940870556 "PFN-001 Grandma - realistic family figurine" -> ad 120254239942950556 `PFN-001_C0_K01X1-H01_E0_v01`.
- Ad set 120254239943690556 "PFN-002 Laughing man - caricature personal figurine" -> ad 120254239947300556 `PFN-002_C0_K01X1-H01_E0_v01`.
- Both: Purchase on pixel 1165428922637824, page 1515508598309905, Instagram = page-backed account 17841470528986080
  (created 2026-12-26; PhotoFigure has no own IG), placements FB+IG feed/stories/reels (9:16 -> stories/reels, 4:5 -> feed),
  all 83 Advantage+ creative features opted out. Laughing-man video has no captions (owner: upload as is).
- Built with `marketing/facebook-ads/engine/upload_round.py products/photofigure-figurine/ads/meta-c0-campaign.json --execute`
  (now supports CBO via campaign.daily_budget_usd and per-ad product_url); ids in `marketing/facebook-ads/reports/PFN-C0-draft-ids.json`.
- Ads Manager: https://adsmanager.facebook.com/adsmanager/manage/ads?act=725748819027455&selected_campaign_ids=120254239940780556

## TikTok: UPLOADED 2026-12-26 (all DISABLED)
Complete Payment appeared on pixel 7721988328874704903 after the owner's test order. Campaign **1885565070770257**
"PFN - C0 - Grandma vs Laughing man" (Smart+ Sales, CBO $50/day). Ad groups (US, 25+, TikTok placement, Complete Payment):
1885602052018306 Grandma -> ad 1885602063223890 `PFN-001_C0_K01X1-H01_E0_v01`; 1885602088808498 Laughing man -> ad
1885602095519826 `PFN-002_C0_K01X1-H01_E0_v01`. Spark (push) under the owner's renamed TikTok account, CTA "Shop now",
auto-add creatives and auto enhancements off. Ids in reports/PFN-C0-tiktok-ids.json. Not yet checked against a TikTok
best-practice doc (none exists in the repo; the FB side follows FB-ADS-PLAYBOOK.md).

## TikTok: DELETED 2026-12-26 (owner: "delete all ads you create on tiktok, since its wrong profile name")
Campaign 1885565070770257 deleted on advertiser 7721984006866354197 (its 2 ad groups and 2 ads went with it). Uploaded videos,
covers and the CTA portfolio stay in that account's library. Owner wants the rebuild on **TOFUAI_ADV_001 (7663414697082339346)**:
SGD, Asia/Singapore, funded from Payment Portfolio 7664150973127983879 (100 SGD cash, budget manager Unlimited); same pixel
7721988328874704903 (Complete Payment present) is shared there. Waiting on: TikTok profile showing the new @username in ads
(API still returns ethanvu739 and the old avatar), and the daily budget in SGD (67 SGD = ~$50, or 50 SGD).

**Identity fixed 2026-12-26:** owner linked the PhotoFigure TikTok account through Business Center 7663414913194131464:
BC_AUTH_TT ccfdc17f-b9d7-5ddb-aac4-b8a8fd5fac75, PhotoFigure (@photofigure.net), logo avatar, can push video, on both
advertisers. Mock preview (no ad made) passed. Campaign file now points at TOFUAI 7663414697082339346 with this identity.
Still open before the rebuild: SGD budget and the playbook changes (TIKTOK-ADS-PLAYBOOK.md gaps).

## TikTok: REBUILT 2026-12-26 on photofigure advertiser 7721984006866354197 (all DISABLED)
Owner: "do items 1-5" of the playbook gaps (break-even CPA skipped: "just testing"), then "setup on account photofigure one,
not tofuai". Campaign **1885603426958466** "PFN - C0 - Grandma vs Laughing man", Smart+ Sales, CBO off.
- Ad group 1885603428089010 Grandma, $25/day -> ad 1885603450595362 `PFN-001_C0_K01X1-H01_E0_v01`: 2 videos
  (grandma TT 27.8 s, grandma TT15 15.5 s), 3 texts.
- Ad group 1885603454476466 Laughing man, $25/day -> ad 1885603465440321 `PFN-002_C0_K01X1-H01_E0_v01`: 1 video
  (laughing man TT 15.1 s), 3 texts.
- Both: US, 25+, TikTok only, Complete Payment on pixel 7721988328874704903, identity PhotoFigure (@photofigure.net,
  BC_AUTH_TT), CTA Shop now, auto-add and enhancements off, UTM utm_source=tiktok&utm_medium=paid&utm_campaign=PFN-C0
  &utm_content=<ad key>.
- TikTok cuts: `PFN-C0-TIKTOK/cuts/` from `PFN-C0-TIKTOK/tiktok_cuts.py` (edit only): captions and end card kept above
  y 1260 and left of the right-side buttons; grandma 15 s = one 3.6 s window per caption beat + end card (no S4 shot).
- The laughing-man Meta cut already had captions (ADS.md note was stale).
- Photofigure advertiser has no balance (owner, 2026-12-26): fund it before enabling.

## Status 2026-12-26: READY, NOT LIVE, waiting for the task owner's approval
TikTok photofigure advertiser funded ($200 USD, ~4 days at $50/day; playbook says judge at 7 days, so top up ~day 3).
Meta campaign 120254239940780556 PAUSED, TikTok campaign 1885603426958466 DISABLED. Owner: "leave it, waiting for task
owner approval". Do not enable either until the owner says so.

## 2026-12-26: UTMs + go-live schedule (owner: "add utm ... ?utm_campaign=c-12572-1, c-12572-2. then schedule to active ads on next day, since they all gmt -8")
- Links: grandma `realistic-family-figurine?utm_campaign=c-12572-1`, laughing man `caricature-personal-figurine?utm_campaign=c-12572-2`.
- **TikTok: LIVE-SCHEDULED.** Start Sat 2026-12-26 00:00 GMT-8 (08:00 UTC). The first ad groups had start "now" and TikTok
  refuses to move a start time that has passed, so they were deleted (never ran) and recreated with the start time,
  created ON: ad group 1885611787141234 Grandma -> ad 1885611790478338; ad group 1885611791861794 Laughing man -> ad
  1885611793040529; campaign 1885603426958466 ENABLED. Ads in TikTok review at creation. $25/day each, $200 balance.
- **Meta: NOT changed.** The system-user token lost access to act_725748819027455 (me/adaccounts empty; "#200 Ad account
  owner has NOT grant ads_management or ads_read"). Owner to re-assign the ad account to the system user (Business
  Settings, business 507093377789606, Full control), then: link swap via `upload_round.py <file> --execute --update-copy`,
  ad set start_time 2026-12-26T00:00:00-0800, set campaign + ad sets + ads ACTIVE.

**Meta ON HOLD (owner 2026-12-26: "sth wrong with account. keep meta on hold").** Do not touch the Meta campaign until the
owner says the account is fixed.

## Meta LIVE-SCHEDULED 2026-12-25 21:15 PST (owner: "check fb account, its ready ... if yes then schedule the ads")
Access restored (token sees act_725748819027455; pixel 1165428922637824 connected, last fired 2026-12-25 23:56 UTC; page
1515508598309905 published). Links swapped to UTM creatives (`upload_round.py --update-copy`). Ad set start times had
passed, so each ad set was deep-copied (`POST /{adset}/copies`, NO_RENAME) with start 2026-12-26T00:00:00-0800 and the
originals deleted (never ran). Campaign 120254239940780556 ACTIVE (CBO $50/day):
- Grandma: ad set 120254244072610556 -> ad 120254244072660556 `PFN-001_C0_K01X1-H01_E0_v01`, ?utm_campaign=c-12572-1
- Laughing man: ad set 120254244075120556 -> ad 120254244075190556 `PFN-002_C0_K01X1-H01_E0_v01`, ?utm_campaign=c-12572-2
Ads IN_PROCESS (Meta review) at activation. Old ad sets 120254239940870556, 120254239943690556 DELETED.
Lesson: on Meta too, set the ad set start_time at creation; it cannot be edited once passed.
