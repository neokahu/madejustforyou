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

## Not done yet

- Koala `product_saturation` for 001, 038, 004 (daily cap hit; resets midnight UTC).
- Meta Ad Library check of the longest ad for each of the 7.
- 30-day review count (layer B of the team's RS1 skill): store pages returned HTTP 429 to direct requests, and review widgets load by JavaScript. Needs the browser.
- Supplier and cost for each (any supplier, local workshops included; owner input where there is no data), then margin veto V4.
- Gate 3a (our edge, open hook angles, family story).
- Re-search the 6 short-code rows; recheck the 8 holds on 2026-12-13.
- Tracker + Google Sheet updated 2026-11-29: the 67 kills moved to `killed`, reason in `notes`.

## Rules learned in this batch (now in the flow doc, step 4)

1. WinningHunter has no days-running field; days = last seen minus start. An ad last seen months ago is history, not proof.
2. Evergreen products need ads seen in the last 14 days. Seasonal ones (Mother's / Father's Day) stop out of season, so they get Hold with a recheck at season start instead of Kill.
3. Wander Prints ads often land on a short code (`xx123abc456-fbf`), not the product URL. Search the code too before calling a product weak.
4. Koala `storesAdvertisingIt` said 0 for products WinningHunter shows with 20-88 creatives. Use WinningHunter for ads, Koala for store count.
