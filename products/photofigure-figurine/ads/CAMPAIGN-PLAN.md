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
