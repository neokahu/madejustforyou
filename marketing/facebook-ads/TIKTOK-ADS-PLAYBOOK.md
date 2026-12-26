# TikTok Ads Playbook: Structure / Kill / Scale

Operating rules for TikTok ads on a small Shopify DTC store testing video concepts. It mirrors
`FB-ADS-PLAYBOOK.md` and `AD-KILL-RULES.md`, so the same questions get TikTok answers.
Researched 2026-12-26.

Same core principle as Facebook: **decide on settled data, compare against break-even CPA, and judge
each campaign at the right stage.**

How to read the tags:
- **[Official]** = TikTok's own help center, guides, playbooks or blog.
- **[Practitioner]** = media buyers, agencies or benchmark reports. Treat as a starting frame, not a rule.
- **[Disagree]** = sources give different numbers. The note says which one we follow and why.

Owner rules that hold on TikTok too (from `CLAUDE.md`):
- Optimize for **purchase only** (TikTok's event is Complete Payment, now also called Purchase). Never Add to Cart.
- Kill or scale **only on settled days**.
- **Confirm every upload detail with the owner** before any write to the ad account.

---

## 0. Foundations (read first)

- **Break-even CPA** = price minus all variable cost per order (product, print, shipping, payment fees).
  Every kill and scale call compares against it. For PhotoFigure: price from $34.99, so break-even CPA is
  the gross margin per order. **Owner to fill the real number** in the "PhotoFigure numbers" box in section 12.
- **Learning phase [Official]:** volatility usually drops after **about 25 results or 7 days**. Pausing, edits
  that re-trigger learning, and unreasonable budgets or creative volumes keep a campaign in learning.
  https://ads.tiktok.com/resources/help/article/learning-phase
  - **[Disagree]** Older TikTok pages say **50 conversions** per ad group per week
    (https://ads.tiktok.com/help/article/scaling-auction-ad-spend-budget-to-bid-ratios). For CBO, TikTok says
    stable after **20 campaign results** for deep-funnel goals
    (https://ads.tiktok.com/resources/help/article/campaign-budget-optimization-faq).
    We follow the current learning-phase page: 25 results or 7 days.
  - **Smart+ learns slower [Official]:** do not draw conclusions before **7 days**, because Smart+ has a
    7-day learning phase versus 3 days for manual campaigns.
    https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf
- **TikTok reports a conversion on the day of the ad impression or click, not the day of the purchase [Official].**
  So yesterday's purchase count keeps growing as late buyers convert inside the attribution window.
  https://ads.tiktok.com/help/article/conversion-discrepancies
  This makes the "settled days only" rule even more important on TikTok than on Meta (section 9).
- **Leading metrics first, lagging later:** 2-second view rate (hook), 6-second view rate (hold), CTR, CPC,
  then cost per purchase.

---

## 1. Account, pixel and tracking setup

| Rule | Why | Source |
|---|---|---|
| Send events both from the browser pixel and server-side (Events API); PhotoFigure does this through its server-side GTM container (owner setup, 2026-12-26). Turn on Advanced Matching. | Pixel-only tracking loses purchases to ad blockers. The server-side Events API and Advanced Matching recover them. | [Official] Smart+ Web best practices: "Set up TikTok Pixel and Events API" https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-web-campaigns ; [Practitioner] Shopify data-sharing levels: https://www.endframe.io/blog/tiktok-pixel-shopify-setup |
| One pixel only. No second TikTok pixel in the theme or GTM. | Two pixels without a shared event ID double-count purchases. | [Practitioner] https://www.endframe.io/blog/tiktok-pixel-shopify-setup |
| Check Complete Payment (Purchase) fires with value and currency in Events Manager before launch. | The campaign optimizes on this event. TikTok renamed CompletePayment to Purchase and maps old names. | [Practitioner] https://marpany.com/en/blog/tiktok-events-api-setup |
| Add **UTM parameters** to every ad URL. | Lets Shopify and GA4 cross-check TikTok's numbers. TikTok's Smart+ setup sheet says UTMs must be added. | [Official] https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf |
| Keep the **default attribution window: 7-day click, 1-day view** for web. | TikTok's default for Pixel and Events API advertisers; also the setting in TikTok's Smart+ Web setup sheet. Same as our Meta setting, so the two platforms compare fairly. | [Official] https://ads.tiktok.com/help/article/attribution-manager ; https://ads.tiktok.com/business/en-US/blog/flexible-attribution-windows-campaign-measurement |
| Use a **TikTok Business Account** for the brand identity. | Needed for Spark Ads and for the Commercial Music Library. | [Official] https://ads.tiktok.com/business/en-US/blog/audio-library-royalty-free-music |

---

## 2. Campaign structure for testing

**2.1 The platform has changed [Official].** From **1 January 2027** the API can no longer create legacy manual
Sales campaigns. New Sales campaigns are **Upgraded Smart+**. In Ads Manager, manual and Smart+ are one flow, where
each module (budget, targeting, placement, creative) can be automatic or manual.
https://business-api.tiktok.com/portal/docs/breaking-changes-and-deprecation-timeline/v1.3 ;
https://ads.tiktok.com/resources/help/article/about-updates-to-smart-plus?lang=en

**2.2 The four levels in Upgraded Smart+ [Official]:** campaign > ad group > ad > creative. Each **ad** works like an
asset group: up to **50 creatives and 5 ad texts**, and up to **30 ads per ad group**. Smart+ mixes videos and texts
inside an ad and delivers the best combinations, and reports per creative.
https://ads.tiktok.com/resources/help/article/about-asset-groups-for-smart-plus-campaigns

**2.3 Creatives per ad group:**
- **[Official]** Smart+ Web: add **at least 6 creative assets** at campaign creation, and 2-5 ad texts.
  https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-web-campaigns ;
  https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf
- **[Official]** Manual guidance: 3-5 different creatives per ad group, 3-5 ad groups per campaign. One ad alone
  "will limit the ad delivery of the ad group". https://ads.tiktok.com/business/library/TikTok_LeadGeneration_AgencySMB.pdf
- **[Official]** CBO: at least 3-5 active ad groups per campaign and 2-3 unique creatives per group.
  https://ads.tiktok.com/resources/help/article/campaign-budget-optimization-best-practices?redirected=2
- **[Disagree]** TikTok gives 3-5, 5-10 and "at least 6" in different pages
  (https://www.rocketshiphq.com/creatives-per-tiktok-ad-group). We follow: **3-6 creatives per ad group**.

**2.4 Does "one concept per ad group, one ad each" work in Smart+?**
- It runs, but it fights the system. TikTok's whole design assumes several creatives per ad group, and it warns
  that a single creative limits delivery (sources in 2.3).
- **Recommended pattern [Practitioner]:** keep **one concept per ad group** (so the concept is still the test
  unit), but give that ad group **3-5 executions of the same concept** (different hooks, a short cut, a long cut).
  "Within each creative direction, give it several ads across angles, hooks and formats, not one file per idea."
  https://www.rocketshiphq.com/tiktok-smart-performance-campaign-app-installs
- **Clean A/B [Official]:** TikTok's Split Test tool does not support CBO campaigns. For a strict concept test,
  use two campaigns, or ad-group budgets.
  https://ads.tiktok.com/resources/help/article/campaign-budget-optimization-best-practices?redirected=2

**2.5 Test lane and scale lane [Practitioner]:** run new concepts in a test campaign with ad-group budgets, then
move winners into the main (CBO or fully automatic) campaign. This keeps the test read clean and protects the
main campaign's learning. https://wevion.ai/en/blog/tiktok-ads-campaign-structure-guide

---

## 3. Budget

**3.1 Hard minimums [Official]:** campaign daily budget **must exceed $50**; ad group daily budget **must exceed $20**.
The campaign budget must not be lower than an ad group budget. You cannot switch daily and lifetime once live.
https://ads.tiktok.com/help/article/budget

**3.2 Recommended budget versus CPA [Official], and where TikTok disagrees with itself:**

| Source | Daily budget for a purchase-optimized campaign or ad group |
|---|---|
| Budget best practices | **10x current CPA**, or **$200** with no CPA history https://ads.tiktok.com/resources/help/article/budget-best-practices |
| Smart+ Web best practices | **At least 10x** historical CPA; **ideally 30x** with a target CPA bid https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-web-campaigns |
| Smart+ setup sheet | **10-20x** historical CPA for Complete Payment https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf |
| CBO best practices | each ad group budget covers **at least 20x** target CPA https://ads.tiktok.com/resources/help/article/campaign-budget-optimization-best-practices?redirected=2 |
| Test and learn blog | split tests: **at least 20x CPA**, run **14 days** https://ads.tiktok.com/business/en/blog/test-learn-performance-marketing |
| Older web auction guide | **50x** target CPA per ad group (2022 era) https://ads.tiktok.com/business/library/Web_Auction_Best_Practices_Guide.pdf |

**What we follow:** 10x break-even CPA per ad group per day is the "proper" level. A small store usually cannot
afford it. Below it, accept that the test will not exit learning, and judge on leading metrics plus CPA after a
fair-shot spend (section 7). Say this plainly to the owner when the plan is set.

**3.3 Daily budgets can flex [Official].** With a dynamic daily budget, TikTok may spend more one day and less the
next; the weekly total stays at or under 7x the daily budget. https://ads.tiktok.com/resources/help/article/about-dynamic-daily-budget?lang=es

**3.4 CBO versus ad-group budgets for testing:**
- **[Official]** With a campaign budget, TikTok "automatically allocates it to the best opportunities", and "it is
  normal to see most of the campaign spending coming from 1 or 2 ad groups". Judge CBO at campaign level, not ad
  group level. https://ads.tiktok.com/help/article/about-budget-strategy-for-your-upgraded-smart-experience ;
  https://ads.tiktok.com/resources/help/article/campaign-budget-optimization-faq
- **[Official]** In a fully automated CBO campaign you can set an optional **spend target per ad group**; TikTok
  aims to spend at least that, but does not guarantee it.
  https://ads.tiktok.com/resources/help/article/how-to-create-a-campaign-in-the-upgraded-smart-experience
- **[Practitioner]** For creative tests use ad-group budgets (ABO), equal per cell, then graduate winners to
  CBO or Smart+. CBO "concentrates delivery on predicted winners, which corrupts your test data".
  https://npprteam.shop/en/articles/tiktok/tiktok-ads-creative-testing-framework-velocity-2026
- **Rule:** to compare concepts fairly, use **ad-group budgets (equal)** or **CBO with a spend target per ad
  group**. Plain CBO finds a winner fast but may starve the other concept. Same trade-off as on Meta (ABO test,
  CBO scale).

---

## 4. Bidding

- **New pixel, no CPA history: use Maximum Delivery / Maximum Results (no bid) [Official].** TikTok: with no data,
  run Maximum Delivery until about 50 conversions, then use that as the CPA benchmark for a Cost Cap.
  https://ads.tiktok.com/help/article/scaling-auction-ad-spend-budget-to-bid-ratios
- **Target CPA (Cost Cap) later [Official]:** set it from the last 7 days' CPA, keep budget at least 10x the bid,
  and after the first 7 days change the bid by **at most 15% every 2 days**.
  https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-web-campaigns ;
  https://ads.tiktok.com/resources/help/article/best-practices-for-bidding-strategies
- Do not cut a bid right away if CPA misses target; it makes spend drop sharply [Official] (same bidding page).

---

## 5. Targeting and placement

- **Broad by default [Official].** Smart+ Web setup sheet: input **location and exclusions only**. TikTok's
  Performance Fundamentals: start with a broad audience.
  https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf ;
  https://ads.tiktok.com/business/en-US/blog/tiktok-fundamentals-unlock-full-potential-tiktok-advertising
- **Age [Official]:** Upgraded Smart+ has hard "audience controls" (location, **minimum age 18 or 25**, language,
  exclusions) and soft "audience suggestions" (age 25-55+, gender, interests) that only guide the system.
  https://ads.tiktok.com/help/article/about-targeting-for-your-upgraded-smart-experience
  A 25+ minimum age is a hard limit, not a hint.
- **[Practitioner]** A broad audience with location, language and an age floor works for most DTC brands once the
  pixel has purchases. https://wevion.ai/en/blog/tiktok-ads-campaign-structure-guide
- **Placement [Disagree]:** TikTok recommends **Automatic placement** (TikTok plus the Global App Bundle / Pangle)
  https://ads.tiktok.com/business/library/TikTok_Smart_Plus_Playbook_US.pdf . Practitioners selling on a website
  often keep **TikTok only**, because app-network clicks are lower quality. We follow **TikTok only** for purchase
  tests; test Automatic later as its own cell.

---

## 6. Creative: specs and style

**6.1 Specs [Official]** (https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?redirected=1):
- 9:16 vertical, at least 540x960 (export 1080x1920), .mp4 or .mov, up to 500 MB, bitrate at least 516 kbps.
- Sound on is part of the format. Shoot or export at 720p or more.
  https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en

**6.2 Length [Disagree]:**
- **21-34 s** "performs best" (TikTok video advertising guide for small businesses)
  https://ads.tiktok.com/business/en/guides/video-advertising-guide
- **9-15 s** "tend to perform better" (TikTok SMB Creative Playbook 2025)
  https://ads.tiktok.com/business/library/TikTok_SMB_Creative_Playbook_2025.pdf
- **More than 10 s** (Smart+ setup sheet) https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf
- **[Practitioner]** under 22 s, ideally under 12 s for Spark creative https://www.webtonic.io/blog/plumbing-tiktok-ads-statistics
- **What we follow:** a story ad can run 20-30 s, but always cut a **15 s version** too and let both run in the
  same ad group. Length is then a variant, not a guess.

**6.3 Hook timing [Official]:**
- Put the hook in the **first 3-6 seconds**; introduce what the ad is about in the **first 3 seconds**.
  https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en
- "90% of ad recall impact is captured within the first six seconds." Show the product on screen: +65% brand
  affinity. End on a CTA card. https://ads.tiktok.com/business/en/blog/creative-best-practices-top-performing-ads

**6.4 Native style [Official]:** feature people, keep it DIY and not over-polished, use trends, and follow
hook > selling points > clear call to action. https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en

**6.5 Captions and text on screen [Official]:** use captions or text overlays for context, about **5-10 words
per second** on screen. https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en

**6.6 Safe zone [Official template, Practitioner pixel numbers]:** TikTok ships safe-zone template files and says
the safe zone shrinks as the ad caption gets longer.
https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?redirected=1
Measured from TikTok's Standard template and scaled to 1080x1920: keep text, logos and the product
**240 px from the top, 660 px from the bottom (so nothing important below y 1260), 120 px from each side**, and
below y 840 keep clear of the **right 180-300 px** (like, comment, share buttons).
https://www.bannersquad.com/tiktok-ad-specs ; https://pixfit.ai/ad-sizes/tiktok-safe-zones
**This is stricter than our Meta zones.** Our Meta lower-third band (y 1300-1520) sits under TikTok's caption
and CTA. TikTok cuts need their own caption positions (top strip y 250-470, or mid band above y 1260 and left
of x 780).

**6.7 Sound and music licensing [Official]:**
- Brands must not use TikTok's general music library. Use the **Commercial Music Library** (pre-cleared, free,
  for organic and paid use on TikTok) or sound you own.
  https://ads.tiktok.com/resources/help/article/commercial-music-library ;
  https://ads.tiktok.com/business/library/TikTok_Music_Legality.pdf
- "Owned Sounds" uploaded by a brand with full usage rights are allowed; you confirm the licence when posting.
  Our AI-generated music counts as owned sound. Its licence check passes by owner ruling (`CLAUDE.md`), but the
  recipe must still record the service, model and job id.
- Other users' "original sounds" are not cleared for commercial use.

**6.8 Spark versus non-Spark [Official]:**
- Spark Ads run as real posts from a TikTok account; likes, comments, shares and follows land on the post.
- TikTok data: Spark Ads have **134% higher completion rate and 157% higher 6-second view-through rate** than
  standard in-feed ads. https://ads.tiktok.com/business/en-US/blog/spark-ads-101-make-tiktoks-into-ads
- Older TikTok data: completion +30%, engagement +142%, CVR +43%, CPM -4%.
  https://ads.tiktok.com/creative/blog/Spark-Ads-Creative-Playbook
- **Push** Spark (upload in Ads Manager to the linked account): after review the video is published **in private
  mode**; you can make it public in the app. The post caption cannot be edited after authorization.
  https://ads.tiktok.com/help/article/how-to-create-spark-ads-for-smart-campaigns-on-tiktok-ads-manager
- **[Disagree]** One TikTok page says Smart+ Web cannot mix Spark and non-Spark in one campaign
  (https://ads.tiktok.com/help/article/about-smart-plus-web-campaigns); the Spark-for-Smart+ page says you can
  combine them in one ad group. Keep one type per campaign to avoid the question.
- **Default: Spark.** Practitioner benchmarks agree (Spark CTR ~1.6% vs ~0.8% for standard in-feed).
  https://www.webtonic.io/blog/plumbing-tiktok-ads-statistics

**6.9 Automatic enhancements and auto-add creatives [Official]:** Smart+ can generate new assets (Recommended
Creatives) and edit yours (Automatic Enhancements: resizing, quality, translation, dubbing).
https://ads.tiktok.com/resources/help/article/about-updates-to-smart-plus?lang=en
Keep both **off** in concept tests, so what runs is what we built and the result is attributable.

---

## 7. Ad copy (ad text)

- **[Official]** Ad text up to **100 characters**; **4-60 characters recommended** so it is not cut off. Display
  name up to 20 characters. https://ads.tiktok.com/standalone-preview/home
- **[Official]** Up to 4 lines show; more gets a "See more". No clickable links, @ mentions or hashtags in
  non-Spark ad text. For Spark Ads the ad text is the post caption.
  https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?redirected=1
- **[Official]** Smart+ takes **2-5 ad texts** per ad and mixes them with the videos.
  https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf
- Unlike Meta, there is **no line-break primary text**. Write one short line that adds to the video, not a story.
- CTA: "Shop now" is fine. TikTok's guide notes a softer CTA ("Tap to see more") often beats "Buy now", and
  CTA cards at the end of the video lift recall 45%.
  https://ads.tiktok.com/business/en/guides/video-advertising-guide ;
  https://ads.tiktok.com/business/en/blog/creative-best-practices-top-performing-ads

---

## 8. Testing method

1. **One variable per test [Official].** Cells identical except the variable; same copy and creative across
   cells when testing anything else; no edits after launch; Pixel plus Events API on.
   https://ads.tiktok.com/business/en/blog/test-learn-performance-marketing
2. **Test unit = concept.** One concept per ad group, 3-5 executions of it inside (section 2.4).
3. **Fair budget split.** Ad-group budgets, or CBO with a spend target per ad group (section 3.4).
4. **Run at least 7 days** before any conclusion (Smart+ learning). TikTok's own split-test advice is 14 days.
5. **Fair-shot spend before "no sales" means anything:** at least **1.5-2x break-even CPA** per concept
   [Practitioner] (https://www.youtube.com/watch?v=_BsbTA48Fw8 ; https://www.sprites.ai/media-buyer/kill-or-scale-rules).
   Our Meta rule is 2-3x; on TikTok we use **2x** as the default because CPMs are lower and the
   impression-day reporting already credits late buyers.
6. Pre-register what "win" means (CPA at or under break-even, plus leading metrics above account median).

---

## 9. Learning phase and settled days

- Do not pause, cut budget, lower bid or change targeting during learning [Official].
  https://ads.tiktok.com/business/library/SmartP_Web_Meta_Guide_EN.pdf
- Creative edits can also reset it. Add creatives in a batch, not one a day.
- **Budget changes [Official]:** during learning, increase **at most 40%** per change; after learning, **at most
  30%**; **no more often than every 2 days**. https://ads.tiktok.com/help/article/budget
- **Settled-day rule for TikTok:** because conversions are dated to the impression, a day's purchase count rises
  for up to 7 days (7-day click window). Read a day no earlier than the **next day**, and treat any day younger
  than 7 days as "still growing". Same-day numbers are never a basis for a kill.
- Scheduled report emails land about 5-6 am account time, after 5-6 hours of processing [Official].
  https://ads.tiktok.com/help/article/create-scheduled-reports

---

## 10. Kill rules

Before killing, check the same three things as on Meta: **(1) the optimization event, (2) the stage,
(3) the layer** (ad or store). See `AD-KILL-RULES.md`.

**What TikTok itself says [Official]:**
- Close ads whose **CPA is more than 2x the usual**, or that have **no conversions**.
  https://ads.tiktok.com/business/en-US/blog/tiktok-fundamentals-unlock-full-potential-tiktok-advertising
- Smart+ defines "underperforming" as **0 conversions in the past 7 days** and CPA above the 7-day average.
  https://ads.tiktok.com/business/library/TikTok_Smart_Plus_Playbook.pdf
- Fatigue signs: CPA 2x business as usual, or CTR/CVR falling for 2 days.
  https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-app-campaigns

**Table (tune per account):**

| Signal | Action | Tag and source |
|---|---|---|
| Inside the first 7 days, any metric looks bad | **Do not kill, do not edit.** | [Official] Smart+ 7-day learning |
| Spend under ~1.5-2x break-even CPA, 0 purchases | **Do not kill.** No sample yet. | [Practitioner] sprites.ai, video guide above |
| Spend ≥ 2x break-even CPA, 0 purchases, **and** CTR and hook rate below account median | **Kill the ad** (creative problem). | [Practitioner] https://www.sprites.ai/media-buyer/kill-or-scale-rules |
| Spend ≥ 2x break-even CPA, 0 purchases, CTR at or above median, good add-to-carts | **Do not kill the ad.** Check the store and tracking (on-site leak). | Same logic as `AD-KILL-RULES.md` |
| Spend ≥ 3x break-even CPA, 0 purchases | Kill. | [Practitioner] sprites.ai |
| CPA > 2x break-even after 7+ days | Kill (bleeder). | [Official] 2x rule above |
| 2-second view rate (hook) well under account median | Recut the first 2 seconds. | [Practitioner] https://www.sparkugc.com/resources/hook-rate-benchmarks-2026 |
| 6s views / 2s views (hold) low, hook fine | Rebuild seconds 3-15. | [Practitioner] same |

**TikTok's metric equivalents:**
- **Hook rate = 2-second video views / impressions.** Hold rate = 6-second views / 2-second views. Note: on
  TikTok an early like or click counts as a 6-second view, so hold reads high on interactive ads.
  https://www.sparkugc.com/resources/hook-rate-benchmarks-2026
- **Benchmarks are lower than Meta [Practitioner].** Median TikTok ecommerce **CTR is about 0.6%**
  (Triple Whale, Aug 2025 to Jul 2026), median CPA $17, CVR 1.6%.
  https://adbacklog.com/blog/tiktok-ads-benchmarks-per-industry-2026
  Other sources put the all-objective median near 0.8-1.2% and Spark at ~1.6%.
  https://www.1clickreport.com/blog/tiktok-ads-dashboard-2026-guide ; https://www.webtonic.io/blog/plumbing-tiktok-ads-statistics
  6-second view rate: 25-35% average, 35-50% good (one practitioner source, low confidence).
  **Do not port Meta's "CTR under 1.5-2% = kill" rule to TikTok.** Use our own account median once we have one.
- **Kill unit in Smart+:** native automated rules can only switch off a whole ad, which holds up to 50
  creatives. To drop one video, switch that creative off by hand in the ad view.
  https://www.adrate.io/en/solutions/tiktok-smart-plus-turn-off-creatives-automatically

---

## 11. Scale rules

**Conditions (all three), same as Meta:** out of learning (7+ days and ~25 results), CPA at or under break-even,
stable for 3+ settled days.

- **Vertical [Official]:** raise budget at most **30% per change** after learning (40% during learning), no more
  often than every **2 days**. https://ads.tiktok.com/help/article/budget
  - **[Disagree]** Other TikTok pages allow up to **50%** when the campaign spends 80%+ of budget
    (https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf ;
    https://ads.tiktok.com/business/en/blog/test-learn-performance-marketing), +30% when it spends 90%+
    (https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-web-campaigns), and "at least 20%"
    on the bidding page. CBO page says within 30%. **We follow 20-30% every 2-3 days**, like Meta.
  - [Official] Smart+ playbook: raise budget ≥20% when an ad group has **10+ conversions in 28 days** and CPA is
    below its 7-day average. https://ads.tiktok.com/business/library/TikTok_Smart_Plus_Playbook.pdf
- **Horizontal:** move the winning concept into a scale campaign (CBO or fully automatic Smart+) with more
  executions of it. Do not duplicate ad groups to scale; duplicates restart learning [Practitioner].
  https://coinis.com/how-to/reduce-cost-per-purchase-tiktok-ads
- **Keep the winner untouched.** New ideas go in a test lane.
- **Cost Cap when scaling [Official]:** switch to Target Cost per Result to hold CPA while budget grows.
  https://ads.tiktok.com/resources/help/article/best-practices-for-bidding-strategies
- **Goal-based budget increase [Official]:** with Cost Cap or ROAS goals, Smart+ can raise the budget itself when
  CPA is within target and 90% of budget is spent. Leave it off until we have a stable CPA.
  https://ads.tiktok.com/resources/help/article/about-smart-plus-auto-budget-increase-cost-cap-minimum-roas-target-roas

**Creative fatigue and refresh:**
- [Official] Refresh every **2-4 weeks**, or sooner if results drop.
  https://ads.tiktok.com/business/en/guides/video-advertising-guide
- [Official] Smart+: upload **3-5 new creatives weekly**. https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf
- [Official] Fatigue "tends to occur after 5-7 days" in lead-gen accounts.
  https://ads.tiktok.com/business/library/TikTok_LeadGeneration_AgencySMB.pdf
- [Official] Add new creatives **into the existing ad group**, not a new one; refresh when delivery falls steadily
  or daily new users are low. https://ads.tiktok.com/help/article/creative-best-practices
- [Practitioner] Frequency around 4 per user per week is the sweet spot; above 6, CTR drops ~31%.
  https://www.webtonic.io/blog/plumbing-tiktok-ads-statistics
- **Rule:** TikTok fatigues faster than Meta. Plan 2-3 new executions per live concept every 1-2 weeks.

---

## 12. Reporting

- Report on the same settled-day basis as Meta (`engine/tiktok_sync.py` pulls TikTok data).
- Per ad and per creative, read: spend, impressions, CPM, 2s views, 6s views, 25/50/75/100% views, clicks,
  CTR, CPC, add to cart, checkout, Complete Payment, CPA, ROAS, frequency.
- **Real-time columns** show conversions by event date instead of impression date; use them only to explain a
  gap with Shopify, not for kill calls. https://ads.tiktok.com/help/article/about-reporting-discrepancies-between-tiktok-ads-manager-and-mmps?lang=es
- TikTok counts view-through and engaged view-through (6 s+) conversions inside "Conversions". Break them out
  with custom columns when a number looks too good.
  https://ads.tiktok.com/resources/help/article/about-engaged-view-through-attribution
- Cross-check TikTok purchases against Shopify orders with `utm_source=tiktok`.

**PhotoFigure numbers (owner to fill):**
- Price: from $34.99. Break-even CPA: **$__** (price minus product, shipping and fees).
- Fair-shot spend per concept (2x break-even): **$__**.
- Official "proper" daily budget per ad group (10x break-even): **$__**.

---

## 13. Common mistakes

1. Porting Meta's CTR kill line (1.5-2%) to TikTok. TikTok ecommerce median CTR is ~0.6%.
2. One creative per ad group. TikTok's system and every TikTok guide expect 3-6.
3. Plain CBO with 2 ad groups for a concept test: one ad group takes most of the spend; the other gets no fair read.
4. Text, captions or the CTA card below y 1260 on a 1080x1920 cut: TikTok's caption and button cover them.
5. Using a trending sound from the general library in a brand ad. Use the Commercial Music Library or owned sound.
6. Judging in the first 7 days of a Smart+ campaign, or editing it then.
7. Reading yesterday's purchases as final. TikTok back-fills them to the impression day for up to 7 days.
8. Two setups firing the same event (double counting), or browser pixel only with no server-side events.
9. Leaving Spark push posts private and the brand profile empty: Spark sends people to the profile.
10. Duplicating ad groups to scale, or raising budget more than 30% at once.

---

## 14. Gaps in our current PhotoFigure TikTok setup

Live as DISABLED (`products/photofigure-figurine/ads/CAMPAIGN-PLAN.md`, ids in
`marketing/facebook-ads/reports/PFN-C0-tiktok-ids.json`): campaign 1885565070770257, Upgraded Smart+ Sales,
CBO $50/day (dynamic daily), 2 ad groups x 1 ad each (one concept each), US, age 25+, automatic targeting, TikTok
placement only, Complete Payment, Maximum Delivery, Spark push from the brand account, "Shop now", auto-add
creatives and auto enhancements off. Videos: grandma 27.8 s, laughing man 15.1 s, both 1080x1920.

**What already matches the playbook:** Sales objective on Upgraded Smart+ (ready for the 2027 change); Complete
Payment; Maximum Delivery for a new pixel; broad automatic targeting with only location and an age floor; Spark
Ads; TikTok-only placement (our chosen side of a disagreement); enhancements off for clean tests; 9:16 1080x1920;
both lengths inside one of TikTok's recommended ranges.

**Recommended changes** (none made; each needs the owner's yes before any write):

| # | Gap | Recommended change | Why | Source |
|---|---|---|---|---|
| 1 | **One video per ad group.** TikTok wants 3-6 creatives per ad group; one creative limits delivery. | Keep one concept per ad group, but add 2-4 executions of that concept to each ad: e.g. grandma 27.8 s + a 15 s grandma cut + a hook variant; laughing man + a captioned version + a hook variant. | Gives Smart+ choices without mixing concepts, so the concept stays the test unit. | [Official] https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-web-campaigns ; https://ads.tiktok.com/business/library/TikTok_LeadGeneration_AgencySMB.pdf ; [Practitioner] https://www.rocketshiphq.com/tiktok-smart-performance-campaign-app-installs |
| 2 | **Plain CBO across 2 ad groups.** TikTok says most spend going to 1-2 ad groups is normal, and its CBO guidance wants 3-5 ad groups. One concept may get almost nothing. | Either (a) recreate with **ad-group budgets, $25 each** (above the $20 minimum; campaign stays disabled, so recreating costs nothing), or (b) keep CBO and set a **spend target of ~$20-25 per ad group**. Owner chose CBO, so present both and let the owner pick. | A concept test needs each concept to get a fair spend. Same trade-off already noted for Meta in CAMPAIGN-PLAN.md. | [Official] https://ads.tiktok.com/resources/help/article/campaign-budget-optimization-faq ; https://ads.tiktok.com/resources/help/article/how-to-create-a-campaign-in-the-upgraded-smart-experience |
| 3 | **Captions and end card sit in TikTok's covered zone.** Grandma cards 1 and 4 are centred at y 1565; the end card's red CTA button and URL sit around y 1240-1400; TikTok's caption and CTA cover everything below ~y 1260 (and the right ~180-300 px below y 840). | Make a **TikTok-specific 9:16 export**: cards 1 and 4 moved to the top strip (y 250-470) or above y 1260 and left of x 780; end card CTA and URL moved above y 1260. Check in TikTok's ad preview before upload. | The story captions and the CTA are what sell; covered text wastes the ad. Our Meta zones do not fit TikTok. | [Official] https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?redirected=1 ; [Practitioner] https://www.bannersquad.com/tiktok-ad-specs |
| 4 | **Laughing-man video has no captions.** | Add story captions (inside the TikTok safe zone) once the owner confirms the figure reads as him. | TikTok recommends captions or text overlays for context. | [Official] https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en |
| 5 | **Budget is far below TikTok's guidance.** $50/day for two ad groups is $25 each; TikTok wants 10x CPA per ad group (or $200/day with no CPA history). At a $15-20 CPA the campaign will not reach ~25 purchases in 7 days. | Keep $50 if that is the owner's budget, but **label the test as directional**: no conclusions before 7 days; judge each concept on leading metrics plus CPA after a 2x break-even fair-shot spend. Fill the break-even box in section 12 first. | Sets the owner's expectations and stops early kills. | [Official] https://ads.tiktok.com/resources/help/article/budget-best-practices ; https://ads.tiktok.com/resources/help/article/learning-phase |
| 6 | **No UTMs on the landing URLs.** | Add `?utm_source=tiktok&utm_medium=paid&utm_campaign=PFN-C0&utm_content=<ad key>` (uploader change). | TikTok's Smart+ setup sheet requires UTMs; needed to check TikTok's purchases against Shopify. | [Official] https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf |
| 7 | **Pixel data sharing level not verified.** Complete Payment fired once (owner's test order). | In the server-side GTM container, check Complete Payment goes out through the Events API with value and currency, and that nothing else fires the same event a second time. | Standard (pixel only) loses purchases to ad blockers, which hides real buyers from the algorithm. | [Official] https://ads.tiktok.com/resources/help/article/best-practices-for-smart-plus-web-campaigns ; [Practitioner] https://www.endframe.io/blog/tiktok-pixel-shopify-setup |
| 8 | **Attribution window not set or recorded by the uploader.** | Confirm in Ads Manager it is **7-day click, 1-day view** and record it in CAMPAIGN-PLAN.md. | Matches TikTok's default and our Meta setting, so the two compare fairly. | [Official] https://ads.tiktok.com/help/article/attribution-manager |
| 9 | **Spark push posts go live private.** The PhotoFigure TikTok profile may be empty. | After ad review, make both posts public and put a few organic posts on the profile before launch. | Spark sends taps on the name or avatar to the profile; social proof builds on public posts. | [Official] https://ads.tiktok.com/help/article/how-to-create-spark-ads-for-smart-campaigns-on-tiktok-ads-manager ; https://ads.tiktok.com/resources/help/article/discrepancies-with-third-party-click-metrics?lang=en |
| 10 | **Ad text is longer than TikTok's recommended 60 characters** (grandma 82, laughing man 79). Only one text per ad. | Trim each to 60 or fewer, and optionally add 1-2 more short texts per ad (Smart+ takes up to 5). | Under 60 avoids truncation; 2-5 texts is TikTok's Smart+ setup advice. | [Official] https://ads.tiktok.com/standalone-preview/home ; https://ads.tiktok.com/business/library/SmartP_Web_Catalog_BestPractices.pdf |
| 11 | **Music source for TikTok not on record as "owned sound".** Both cuts use AI music (Lyria 3.5) baked in. | Keep it (owner ruling: licence passes), but record service, model and job id per video in the recipe, and confirm the music provider's terms allow commercial ad use. Use the Commercial Music Library for any future TikTok-only cuts if in doubt. | TikTok only allows Commercial Music Library or owned sound in brand ads. | [Official] https://ads.tiktok.com/business/library/TikTok_Music_Legality.pdf |
| 12 | **Campaign budget is exactly $50.** TikTok's rule says it "must exceed $50". The API accepted it. | No change needed unless TikTok rejects it on enable; if it does, set $51 or move to ad-group budgets (item 2). Also tell the owner daily spend can flex day to day (dynamic daily budget, weekly cap 7x). | Avoids a surprise at launch. | [Official] https://ads.tiktok.com/help/article/budget ; https://ads.tiktok.com/resources/help/article/about-dynamic-daily-budget?lang=es |
| 13 | **No TikTok kill/scale doc used in reports.** | Use sections 10-11 of this playbook; set TikTok thresholds from our own account median (CTR, 2s and 6s view rates), not Meta's. | TikTok's CTR norms are about a third of Meta's. | [Practitioner] https://adbacklog.com/blog/tiktok-ads-benchmarks-per-industry-2026 |

Kept on purpose (owner rules or our chosen side of a disagreement): age 25+ hard floor (TikTok would start at 18;
25+ fits gift buyers and is a TikTok-offered control); TikTok-only placement; enhancements and auto-add off;
Complete Payment only.

## Lesson 2026-12-26: set the start time when you create the ad group
TikTok refuses to change an ad group's start time once it has passed ("The start time can't be changed once delivery has
started"), even if the ad group was always disabled. To schedule a launch, create the ad groups with the start time
(`tiktok_upload.py --start "<UTC>" --enable`); do not create with "now" and plan to move it later.
