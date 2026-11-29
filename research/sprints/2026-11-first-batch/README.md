# First batch: the 96 backlog rows through Gates 1 and 2 (2026-11-29)

Method: `research/method/product-research-flow.md`. Results per row: `research/idea-pool.csv` (IDEA-0001 to 0096, `mj4u_id` links back to the tracker).

## Result

| Gate | Go | Hold | Recycle | Kill |
|---|---|---|---|---|
| Gate 1 (free screen, 96 rows) | 61 | 8 (Christmas / Day of the Dead) | 5 (links not a product) | 22 |
| Gate 2 (WinningHunter, 66 rows) | **7** | 8 | 6 (short-code ads not searched) | 45 |

Gate 1 passed 64%, above the 20-40% target, because these rows were already hand-picked competitor products.

## The 7 that passed Gate 2

| ID | Product | Ads (creatives / longest / live) | Price | Notes |
|---|---|---|---|---|
| MJ4U-050 | Moon-phase crystal ball "our moon" (PFG) | 88 / 199d / 38 ads live | $29.99 ad, $44 on page | Koala: 3 stores sell it (1 in Mar, 3 now), best seller at 1. Valentine's fit |
| MJ4U-080 | Couple photo sketch line-art tumbler (Macorner) | 20 / 160d / all 13 live | $31.95 | Koala: only Macorner sells it. Needs photo-to-line-art (Teeinblue check). Valentine's fit |
| MJ4U-001 | Pet-portrait phone case (Macorner) | 33 / 248d / 7 live | $29.95 | Family-giver angle weak (pet owner self-buy); many phone models |
| MJ4U-038 | "Adventure partners" couple solar mason-jar light (Macorner) | 8 / 301d / 7 live | $36.95 | Supplier check (who can make it). Valentine's fit |
| MJ4U-004 | "Once a brother" distance tumbler (Macorner) | 14 / 309d / 3 recent | $29.95 | Siblings |
| MJ4U-014 | Pet memorial collar frame (Wander Prints) | 2 / 996d / live | $35.95 | Fits the live memorial line |
| MJ4U-024 | "Daddy's team" baseball family poster (PFG) | 23 on 4 pages / 356d / 8 live | $24.99 | Father's Day, not urgent; price at band edge |

## Gate 2 verification of the 7 (2026-11-30)

Each ad was checked in the Meta Ad Library itself, and 30-day reviews were read from the competitor pages (Judge.me API for Macorner and Wander Prints, Loox widget for PFG). Full evidence: `g2-verify.tsv`; WinningHunter's re-pulled ad list: `g2v-ads.tsv` (10 credits).

| ID | Product | Verified in Meta | Reviews 30d / 90d | Proposed |
|---|---|---|---|---|
| MJ4U-050 | Moon crystal ball (PFG) | live 188d + about 10 new ads on Nov 23 | 50 / - | **Go** |
| MJ4U-014 | Pet collar memorial frame (Wander Prints) | live 648d (since Feb 2025) | 1 / 10 | **Go** |
| MJ4U-038 | Adventure-partners solar jar (Macorner) | live 304d + 3 new in Nov | 0 / 0 | **Go, flagged** (reviews look seeded) |
| MJ4U-080 | Couple line-art tumbler (Macorner) | long ads stopped (99d, 92d); live ones started Nov 23-29 | 3 / 7 | Hold to 2026-12-21 |
| MJ4U-001 | Pet phone case (Macorner) | long ads stopped in June; 1 ad since Nov 18 | 0 / 3 | Kill |
| MJ4U-004 | "Once a brother" tumbler (Macorner) | all stopped, last Nov 18 | 0 / 0 (none since Jan) | Kill |
| MJ4U-024 | Daddy's-team poster (PFG) | nothing verifiable | 0 / 0 (none since Jul) | Hold to 2027-04-15 (Father's Day) |

MJ4U-017 (killed 2026-11-29) is the same product as MJ4U-014: the Wander Prints short code redirects to 017's URL. 017 stays killed as a duplicate; 014 carries the idea.

### Gate 3a drafts (for the three Go rows)

| | MJ4U-050 moon ball | MJ4U-014 collar frame | MJ4U-038 solar jar |
|---|---|---|---|
| Competitor hooks (live ads) | husband to wife romance: "Boys buy flowers. Men buy the moon", "Do you know what the moon looked like on your wedding night?", "Every love story has one night" | "Frame the memories of a lifetime"; copycats use "The hardest goodbye deserves a beautiful tribute" | couple self-gift: "adventure partners for life" |
| Open hook angles | grown kids give parents for a 25th/40th anniversary; grandparents: "the moon the night you were born"; memorial: the night Dad was born | a sibling's sympathy gift; "the dog who grew up with our kids"; the moment the collar is handed over | grown kids give retired camper parents; whole-family "adventure crew" with kids and dog |
| Edge (first image) | family version: wedding-night moon plus the kids' names on the base, or two moons (the night we met / the night we married) | "loved by" line with every family member's name, plus a bundle with our live pet memorial line (MJ4U-003, 025, 047) | family version: every name of the crew, camper scene with kids and dog |
| Family story | adult kids surprise Mom and Dad at their anniversary dinner; flashback to the wedding photo | grown son brings his parents the old family dog's collar framed; flashback to the kids with the puppy | kids give parents the jar at a campsite; it glows at dusk over old family trip photos |
| Margin (est., $9.99 ship, 3% fee) | at $39.99 (3.2 in, their best seller), cost ~$18 → break-even CPA ~$30.5. At $29.99 it fails ($22.8) | at $35.95, cost ~$16 → ~$28.6 | at $36.95, cost ~$17 → ~$28.5 |

Costs are estimates; real supplier quotes are still needed (V4, step 6).

## Not done yet

- Owner: approve the verdicts above, then the tracker + Sheet update.
- Supplier and real cost for 050, 014, 038 (any supplier, local workshops included).
- Koala `product_saturation` for 038 and 014 (daily cap hit; resets midnight UTC). 001 and 004 no longer need it if killed.
- Gate 3b slate pick with the owner.
- Re-search the 6 short-code rows; recheck the 8 holds on 2026-12-13.

## Rules learned in this batch (now in the flow doc, step 4)

1. WinningHunter has no days-running field; days = last seen minus start. An ad last seen months ago is history, not proof.
2. Evergreen products need ads seen in the last 14 days. Seasonal ones (Mother's / Father's Day) stop out of season, so they get Hold with a recheck at season start instead of Kill.
3. Wander Prints ads often land on a short code (`xx123abc456-fbf`), not the product URL. Search the code too before calling a product weak.
4. Koala `storesAdvertisingIt` said 0 for products WinningHunter shows with 20-88 creatives. Use WinningHunter for ads, Koala for store count.
5. WinningHunter's `lastSeen` is not reliable either: ads it marked as seen on Nov 28-29 were inactive in Meta since June and October. Most of its `productid` values do not open in the Meta Ad Library (usually a deleted ad or a group id). Verify in Meta with the advertiser page + keyword + "active" filter, which also shows the start date of what runs today.
6. Reviews: Judge.me stores answer `judge.me/reviews/reviews_for_widget?...&sort_by=created_at&sort_dir=desc` from the product page; Loox stores show reviews in a `loox.io/widget/...` iframe with a "Newest" sort. Seeded reviews show as bursts with the same timestamp (Macorner pet case: 9 reviews within one minute on 2026-04-16).
