# Product and idea research flow (gated)

The one flow for finding new products and design ideas, from a competitor (spy lane) or from scratch
(original lane). Approved 2026-11-29. It wraps the older stage docs in this folder into 7 steps, each
ending in a gate with criteria set in advance.

Designs in this industry are open: we copy, remix and improve freely. Never stop to check design
ownership.

**Every gate ends in one of four verdicts:**
- **Go:** passes, move to the next step.
- **Kill:** fails a hard rule. Record why, stop.
- **Hold:** fine but not now (season closed, not enough evidence yet). Set a recheck date.
- **Recycle:** sent back one step for missing data. An idea can recycle once per gate; the second time it is a Kill.

`[CALIBRATE]` marks a number set by judgement that must be checked against our own results after 20
launched products (step 7).

```
1 WINDOW ─▶ 2 FIND (spy lane + original lane) ─▶ idea pool
                                                   │
3 QUICK SCREEN (Gate 1, free) ◀────────────────────┘
        │
4 EVIDENCE (Gate 2, credits) ─▶ 5 OUR ANGLE (Gate 3a) ─▶ 6 PICK + BUILD (Gate 3b, user approves)
                                                                    │
7 TEST + LEARN ◀── plan page, /video:new, FB-ads engine ◀───────────┘
        └──── results tune steps 3-5 and the mechanic library
```

## Where things are recorded

| What | Where |
|---|---|
| Every idea, from step 2 until a verdict | `research/idea-pool.csv`, one row per idea (columns below) |
| Ideas picked at step 6 | `products/_registry/product-tracker.csv` as `MJ4U-NNN`, stage `backlog`, plus the Google Sheet in the same step |
| Briefs | `research/templates/design-brief.md`, one copy per picked idea |
| Big pulls (WinningHunter, Koala) | TSV files in the week's sprint folder, written by a subagent |

**Idea-pool columns:** `idea_id` (IDEA-NNNN), `date_added`, `lane` (spy / original), `source_url`,
`competitor_url`, `product_type`, `recipient`, `occasion`, `mechanic`, `angle`, `hook`, `track`
(evergreen / trending), `gate` (G1 / G2 / G3a / G3b), `verdict`, `verdict_reason`, `recheck_date`,
`longest_ad_days`, `creatives_on_url`, `koala_rank`, `saturation_stores`, `competitor_price`,
`search_volume`, `score`, `edge`, `mj4u_id`, `result`, `notes`.

**The 108 rows already in the tracker at `backlog`** were scored in July and August and never gated.
The first run of this flow puts them through Gates 1 and 2 as one batch. Rows that fail go to
`killed` with the reason in `notes`.

---

## Step 1: Pick the window

**Goal:** decide what we hunt for this week, so research goes into gifts we can still sell.

**Inputs:** `research/calendar/occasions-calendar.csv` (`start_selling_by`, `last_order_by`),
the tracker (what we already sell), memory notes on season cutoffs.

**Actions:**
1. List the seasonal occasions whose `start_selling_by` is 4 to 12 weeks away.
2. Always include the evergreen occasions: birthday, anniversary, memorial, new baby, housewarming,
   "just because" for family.
3. For each occasion, **list every buyer group before scanning** (for Christmas: whole family, couples
   and first Christmas, baby, pets, kids, long-distance family, memorial, new home, grandparents).
   Each group gets at least 1 or 2 candidates in step 2, or a written reason why not. Without this the
   list drifts to last season's favourite group (the team's Christmas 2026 list leaned to grandparents).
   Check the tracker for gaps: a recipient × occasion with no live product is worth hunting.
4. **Work out the order deadline per supplier:** last customer order date = occasion date minus
   (production days + shipping days + 2 to 6 days of delay), per supplier we would use (US and Vietnam
   workshops differ a lot). Mark it "estimate" when the supplier gave no numbers.
5. Write a hunt list of 3 to 5 targets (recipient × occasion). At least half must be evergreen.

**Pass criteria (Gate 0):**

| Check | Pass | Else |
|---|---|---|
| Seasonal runway | `start_selling_by` is at least **4 weeks** away (time to design, build, make ads), and the supplier's last order date leaves at least 3 weeks of selling `[CALIBRATE]` | Hold to next year |
| Buyer groups | every buyer group of the occasion is listed | list them |
| Mix | at least half the targets are evergreen | add evergreen targets |
| Gap | each target has no live MJ4U product, or the live one is winning and we want a second | drop the target |

**Cost and time:** free, 10 minutes. **Output:** the week's hunt list, at the top of the week's sprint
note.

*Example, 2026-11-29:* Christmas is closed (cutoff). Valentine's opens about mid-January, so it is
open. Mother's Day and evergreen grandparent and memorial gifts are open.

---

## Step 2: Find ideas (two lanes, one pool)

**Goal:** fill the idea pool with 15 to 30 cards a week, each with its source.

### Spy lane (what competitors prove)

| # | Source | Tool and call | Cost | When |
|---|---|---|---|---|
| S1 | New products at tracked stores | Koala `tracked_shops` | free | weekly |
| S2 | Brands launching the most new ads | WinningHunter `list_tracked_brands` sort `new_ads` (in a subagent) | 1 credit | weekly |
| S3 | A spiking brand's best ads | WinningHunter `get_store_top_ads` | 1 credit | when S2 shows a spike |
| S4 | Long-running ads in the gift niche we don't track | WinningHunter `search_facebook_ads` for the hunt-list recipient, US, ads running 30 days or more | 1 credit | weekly |
| S5 | Marketplace best sellers | Apify Etsy or Amazon best-seller actor for the hunt-list keywords | Apify credits | monthly |
| S6 | Competitor best-seller pages | the store's `/collections/<occasion>?sort_by=best-selling` (or `/collections/all`), then `/products/<handle>.js` for price and type. Fastest buyer-group coverage: take the top 60-70 of a big competitor's occasion collection and sort them by buyer group | free | per occasion |
| S7 | Competitor variant growth | count how many versions of one design a competitor lists (materials, shapes, recipients). Many new versions = they are expanding a design that sells | free | when a design repeats |

**S1 survivor rule:** a new product seen on `tracked_shops` becomes a card only when it is **still
listed on the next weekly read** (14 days or more). Note the read date, since Koala shows no dates.

### Original lane (what we invent)

| # | Method | How |
|---|---|---|
| O1 | Mechanic port | Take a proven mechanic (roster, handwriting, role change, data-to-art, belonging; see `2-generate.md`) and move it to a hunt-list recipient or occasion. Example: one flower per grandchild becomes one paw per pet. |
| O2 | Search demand | Ahrefs `keywords-explorer-matching-terms` on "personalized [product] for [recipient]" and "[occasion] gift for [recipient]". Keep terms with rising volume. |
| O3 | Review complaints | 1 to 3 star reviews on competitor and Etsy listings: each repeated complaint ("names too small", "only 4 names allowed") is an idea for a better version. |
| O4 | Trends | WinningHunter `search_exploding_topics`, Pinterest and TikTok trend reads. |

**Pass criteria (entry to the pool):**

| Check | Pass | Else |
|---|---|---|
| Card complete | product type, recipient, occasion, mechanic and lane all filled | not added |
| Source | at least one link (competitor product, ad, search term, review) | not added |
| Not a duplicate | no pool or tracker row with the same product type + mechanic + recipient | merge into the existing row (add the new source) |

**Cost and time:** spy lane about 3 to 5 WinningHunter credits a week; original lane free (Ahrefs
within plan). About 60 minutes.

---

## Step 3: Quick screen (Gate 1)

**Goal:** kill most ideas cheaply before spending credits. Free, about 2 minutes per card. Expect 20
to 40% to pass. Any failed veto ends the card.

| # | Veto check | Pass | Else |
|---|---|---|---|
| V1 | Buildable | Teeinblue can do the personalization with features we know work (`research/reference/teeinblue-assets-guide.md`) | Kill (or Recycle if one question needs an answer) |
| V2 | Someone can make it | at least one of our suppliers can make the base product and ship to the US: a POD platform (Merchize and others) or a local workshop. Local workshops often have no website, so the answer can come from the owner or a supplier message, not a data pull | Kill, or Recycle while waiting for a supplier answer |
| V3 | Price band | planned price **$25 to $70** | Kill |
| V4 | Margin | break-even CPA = price + shipping charged − all-in cost − fees is **$25 or more** (formula in `marketing/facebook-ads/engine/economics.py`; MJ4U-111 sits near $38). At this gate the cost can be an estimate from a similar product we already make; mark it "est." The real quote comes at step 6 | Kill, or Recycle with a higher price or bundle |
| V5 | Timing | evergreen, or the occasion still has 4 weeks of runway | Hold to next season |
| V6 | Family connection | the ad can show a relative giving it and a family memory, not the receiver alone | Kill |
| V7 | Brand fit | warm, personal, heartfelt; not edgy, political or crude | Kill |
| V8 | Not already killed | no killed MJ4U or pool row with the same idea, unless there is new evidence | Kill, or Recycle with the new evidence |

**Output:** `gate = G1`, verdict and reason in the pool row.

---

## Step 4: Evidence check (Gate 2)

**Goal:** prove people buy this, with numbers. **Budget:** at most 5 ideas a week, so Koala stays
inside about 100 tokens a month for validation. Run the pulls in a subagent that writes a TSV.

### 4A. Spy lane: proof on the competitor's product URL

1. **Ads:** WinningHunter `search_facebook_ads`, `keyword=<product slug or domain>`,
   `searchkeyword=landingurl`, `country=US`. Count active creatives on the exact URL; note the
   longest-running one (1 credit).
2. **Confirm in the Meta Ad Library:** open the 1 or 2 longest ads and check the real start date.
   WinningHunter's run time alone is not trusted (two ads it showed at 350+ days had run for 11 hours
   and 3 days).
3. **Store side:** Koala `product` (2 tokens: best-seller rank, ads pointing to it) and
   `product_saturation` (2 tokens: how many stores sell the same listing, and whether that is rising).
4. Optional: Koala `price_check` (2 tokens) when our price would sit far above theirs.
5. **New reviews in the last 30 days** on the competitor's product page (read in the browser; the review
   widgets load by JavaScript). This is the closest thing to real recent sales. Traps from the team's
   Christmas 2026 run:
   - Koala's best-seller rank and "% growth" are cumulative. A pajama product ranked first had 1 new
     review in 30 days (its rank came from Father's Day); a "+269%" product had 0.
   - Some stores share the same reviews across products (same review ID on two products): then the
     review count for that store means nothing.
   - Reviews dated before the product's publish date were moved over from another product. Don't count them.
6. **Exact copies:** Koala `find_retailers` (2 tokens) lists the stores selling the same design. Check
   them by image, not by name or store; "same design" means the same design on any store. 0 exact
   copies = open. A factory selling it ready-made = prices will be pushed down.

**Searching ads well (before concluding "no ads"):**
- Search several parts of the product URL in one call, comma-separated (WinningHunter reads them as OR),
  then a search in ad text (`searchkeyword=adtext`) on the product's main phrase.
- Include stopped ads of the same design: "tested and turned off" is a signal too.
- Report one of three: running now / ran and stopped (how many days) / never advertised.
- A keyword search pulls in other products of the same idea. Count only the same design (check by image);
  same-idea ads go in a separate "same concept" group.

**Read across, never one number.** A Go needs the layers to agree: ads (running, long, several
creatives) + recent reviews + store count. When they disagree, write down what each says and decide in
step 5, not here.

**Pass criteria:**

| Track | Go | Hold (recheck in 3 weeks, at most twice, then Kill) | Kill |
|---|---|---|---|
| Evergreen | longest **verified** ad **60 days or more** AND **2 or more** active creatives on the URL. Strong: 90+ days and 4+ creatives | under 60 days, or only 1 creative | ads stopped (0 active) and the product's ads never passed 30 days |
| Trending | ads under 30 days old but **4 or more** creatives and rising | 2 to 3 creatives | 1 creative and under 30 days |

**Live-ad rule (added after the first batch, 2026-11-29):** WinningHunter has no days-running field, so
days = last seen minus start. For evergreen products the long ads must have been **seen in the last 14
days**; an ad stopped more than 6 months ago is a Kill. Seasonal products (Mother's Day, Father's Day)
stop out of season, so they get Hold with a recheck at the next season start. Wander Prints ads often
land on a short code (`xx123abc456-fbf`); search that code too before calling a product weak. Use
WinningHunter for ad counts; Koala's "stores advertising it" missed products with 20+ live creatives.

**Verify in Meta, not WinningHunter (added 2026-11-30):** WinningHunter's start and last-seen dates were
wrong for 4 of 7 products in the first batch (ads it marked as seen yesterday had stopped in June), and most
of its ad ids do not open in the Meta Ad Library. The Go evidence is what Meta shows: open the advertiser's
page in the Ad Library with the "active" filter and a keyword from the product (`view_all_page_id=<page>&q=<word>`),
and read the start date of each live ad. Days live = today minus that start date. Reviews: Judge.me stores
answer `judge.me/reviews/reviews_for_widget?...&sort_by=created_at&sort_dir=desc`; Loox stores show a
"Newest" sort in their `loox.io/widget` iframe. Many reviews with the same timestamp are seeded; ignore them.

Saturation is a flag, not a kill: if many stores sell the same listing and the count has stopped
rising, step 5 must find a clear edge. (Margin and a better version beat headcount; see the scorecard,
principle P4.)

### 4B. Original lane: proof without a direct competitor

Needs at least **one** of these two:
1. **Search demand:** the keyword cluster for the idea has **500 or more US searches a month**, and
   Ahrefs volume history is flat or rising `[CALIBRATE]`.
2. **Closest proven product:** the nearest competitor product with the same mechanic or the same
   recipient × product type passes the 4A evergreen test (60+ days, 2+ creatives).

Neither: Hold if a season is coming that might lift demand; otherwise Kill.

### 4C. Score

- Spy lane: score on the matching card in `new-ad-potential-scorecard.md` (A for evergreen, B for
  trending). Go needs **60% or more of the maximum** and no auto-skip flag `[CALIBRATE]`.
- Original lane: score with the rubric in `3-score.md`. Go needs a composite of **3.0 or more**.

**Cost and time:** about 1 to 2 WinningHunter credits and 4 to 6 Koala tokens per spy idea; original
lane about 0 to 1. About 15 minutes per idea in a subagent. **Output:** evidence columns, score and
`gate = G2` in the pool row.

---

## Step 5: Our angle (Gate 3a)

**Goal:** be sure our version wins on something, not just matches. Copying without an edge loses to a
competitor with more pixel data and reviews.

**Actions:**
1. Look at the competitor's product page and top 5 to 10 ads (already pulled in step 4).
2. Write the edge in one sentence in the `edge` column.
3. Tag the hooks the top ads use (from the video team's hook mechanisms), and list the ones they don't.

**Pass criteria (all three):**

| Check | Pass | Else |
|---|---|---|
| Edge | at least one edge a buyer would see **in the first product image**: (a) a more personal mechanic (more names, photos, it grows with the family), (b) a clearly better design, (c) a better offer (bundle, second item, premium version), or (d) a fix for a repeated review complaint | Hold (watchlist) |
| Ad room | at least **2 hook angles** none of the competitor's top ads use | Hold |
| Story | one family-connection story we could film: who gives it, to whom, which memory | Kill (fails the brand rule) |

**Output:** `edge`, open hook angles and the story line in the pool row; `gate = G3a`.

---

## Step 6: Pick the slate and build (Gate 3b)

**Goal:** turn the best survivors into live products, no more than we can make ads for.

**Actions:**
1. Rank the Gate 3a survivors by score. Pick a slate of **2 to 3 a week** `[CALIBRATE to freelancer
   and ad capacity]`. Ties go to evergreen, then to the bigger edge.
2. For each pick: a one-page brief (`research/templates/design-brief.md`), a concept mockup (read the
   generation prompt docs first; the guard enforces them), a Teeinblue layer and option plan, and a
   real cost quote from the supplier that will make it (any supplier, including local workshops), with
   the final price. Price rule: match the competitor's price, rounded to .95; ask the owner only if a
   live product on the same base is priced differently.
   **Product-type balance:** count the slate (and the season's picks so far) by product type. If one
   type is more than 2/3 of the picks, write why and add 1 or 2 picks of another type, preferring
   ones that raise order value (apparel) or sell alongside. The team's first Christmas 2026 picks were
   all ornaments: correct by the data, but the store looked like an ornament shop with low order value.
   **Competitor ads, downloaded (owner rule 2026-11-30):** whenever we capture a competitor product,
   also download all its related ads: same design and same concept, live and stopped, with media
   (video or image), copy, page and start date. Store them in
   `products/<ID>-<slug>/ads/competitor/`: `wh/` + `wh-ads.tsv` (WinningHunter landing-URL pull: the
   only source for stopped and deleted ads) and `meta/` + `meta-live-ads.tsv` (what runs today, from the
   advertiser page in the Meta Ad Library). Media stays out of git. Method that works logged out: one
   download per fresh browser tab (Chrome blocks repeat downloads per page), media taken from the ad's
   own card after checking it holds exactly one Library ID. These feed `/video:new` and `rea-video`.
3. **The user approves the slate.** This gate is the user's decision, not Claude's.
4. Add each approved idea to the tracker as `MJ4U-NNN`, stage `backlog`, with `ref_product_link`,
   `ref_ads_link` and the score in `notes`. Push the Google Sheet in the same step. Write the
   `mj4u_id` back into the pool row.
5. Normal path: `design` → `sent-to-freelancer` → `live`.

**Pass criteria:**

| Check | Pass |
|---|---|
| Brief | every brief field filled, including cost, price and break-even CPA from the real quote |
| Margin re-check | V4 still passes with the real cost (break-even CPA $25 or more) |
| Approval | user approves the slate |
| Live check (before ads) | page live, personalizer preview works for every option, price and shipping correct, pixel fires on add-to-cart |

---

## Step 7: Test and learn

**Goal:** a clear verdict for every launched idea, fed back into the flow.

**Test:** the Phase-1 testing plan page decides what is tested; `/video:new` builds the ads; the
FB-ads engine applies the kill and scale rules (`engine/config/thresholds.json`) on settled days only.

**Idea verdict:**

| Verdict | Rule |
|---|---|
| Winner | at least one ad reaches the engine's keep or scale verdict (1+ purchase at or under break-even CPA) on settled data |
| Loser | every creative killed by the engine after **two creative rounds** (fair-iteration rule: the first creative might be the problem, not the idea) |
| Unclear | test stopped early (budget, season ended). Note it; it does not count in calibration |

**Learn (within 7 days of a verdict):**
1. Write the verdict, spend, CPA and one learning line into the pool row (`result`) and the tracker.
2. Add a tally to the mechanic library: mechanic × recipient × product, won or lost.
3. **Every 20 verdicts, recalibrate:** which Gate 2 signals did winners have that losers didn't (90 vs
   60 days, creative counts, search volume, edge type)? Move the `[CALIBRATE]` numbers in this doc to
   match, and note the date and reason here.

**Flow health (checked monthly):**

| Measure | Target `[CALIBRATE]` |
|---|---|
| Cards added per week | 15 to 30 |
| Gate 1 pass rate | 20 to 40% (much higher means the vetoes are too soft) |
| Card to live | 14 days or less |
| Launched products that become winners | 1 in 5 or better |

---

## Weekly rhythm

| Day | Work | Steps | Cost |
|---|---|---|---|
| Monday | Window, spy reads, original ideas, quick screen | 1, 2, 3 | free to about 5 WinningHunter credits |
| Wednesday | Evidence batch (top 5 survivors), angle check | 4, 5 | about 10 credits, 20 to 30 Koala tokens |
| Friday | Slate pick with the user, briefs, tracker | 6 | free |
| Ongoing | Tests and verdicts | 7 | ad spend |

The Monday part runs automatically: scheduled task `mj4u-weekly-product-research` (desktop app, Mondays 08:00 local, set up 2026-11-30). It writes `research/sprints/<date>-weekly/` and appends Gate 1 cards to the pool. Wednesday and Friday stay manual.

## How this relates to the older docs

This flow is the entry point. The older docs hold the detail it points to: `0-foundation.md`
(vocabularies, occasion lead times), `1-discover.md` (signal sources), `2-generate.md` (mechanics,
angles, hooks), `3-score.md` (rubric), `4-validate.md` (test ladder, design-before-product rule),
`new-ad-potential-scorecard.md` (spy-lane scoring and calibration), and the tool guides
`research/reference/winninghunter-guide.md` and `koala-inspector-guide.md`.
