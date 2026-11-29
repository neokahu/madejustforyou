# Koala Inspector (MCP) - usage guide and best practice

Koala Inspector is a Shopify spy tool. Its MCP server lets Claude call it directly: store profiles, best sellers,
store change history, ads, traffic and revenue estimates, product saturation, niche data. Data covers about
970,000 Shopify stores.

Verified 2026-11-29 (connected, `account` and tool list read live). Sources: koala-apps.io/koala-inspector-mcp,
Koala's blog "Research Shopify Stores in Claude and ChatGPT", Semrush KB 1390 (tracker behaviour).

## Setup (done)

- Server: `koala-inspector`, `https://koala-inspector.koala-apps.io/mcp`, added at user scope (all projects).
- Signed in as the store's support account, **Premium** plan ($22/month, 220 tokens/month). Balance on
  2026-11-29: 280 tokens.
- Tools load only in sessions started after the server was added. Tool names: `mcp__koala-inspector__<tool>`.
- If it shows "Needs authentication": run `claude` in a terminal, `/mcp`, koala-inspector, Authenticate,
  then click Allow in the Koala popup.
- Daily spend cap: set in the Chrome extension, Account > Koala MCP. Default **20 tokens/day**, max 300,
  0 turns it off. Every call appears in Token Usage as `Koala MCP · tool · store`.

## Cost rules

- Every price shows before a tool runs.
- **Same tool + same input within 24 hours is free.** Re-ask freely inside a research session.
- **Calls that find nothing cost nothing.**
- Free tools: `account`, `find`, `tracked_shops`, `untrack_shop`.

| Tokens | Tools |
|---|---|
| 0 | `account` (balance, prices) · `find` (turns a loose name into the exact store/niche/app/theme) · `tracked_shops` (latest changes at tracked stores) · `untrack_shop` |
| 1 | `store` (profile: theme, apps, niches, catalog size, prices, POD/dropship signs, socials) · `store_products` (up to 250 products, sort by best selling / newest / price, filters) |
| 2 | `store_history` (products added/removed, price changes, sales, app changes, 7-90 days) · `store_ads` (Meta + Google ads running now) · `product_trends` (store products gaining visitors now) · `stack_gap` (apps bigger stores in the niche use) · `product` (one product: price history, best-seller rank, ads pointing to it) · `product_saturation` (how many stores sell the same listing, growth by month) · `find_retailers` (AliExpress + Shopify stores selling it) · `price_check` (price percentile vs same product type) · `app` · `market_overview` · `market_products` · `market_trends` · `market_discounts` · `market_countries` |
| 3 | `store_traffic_revenue` (monthly visits, channels, countries + low/mid/high revenue estimate; free what-if reruns for 24 h with your own conversion rate / AOV) |
| 5 | `top_products`, `top_stores` (Top 10 lists; max 10 per day) |
| 15 | `track_shop` (start tracking a store; paid plans) |

## Best practice

1. **Resolve the store with `find` first (free).** Pass the exact domain to paid tools. Same lesson as
   WinningHunter: a fuzzy name can hit the wrong brand and waste tokens.
2. **Start with `account` (free)** in any session that will spend, to see balance and today's remaining cap.
3. **Track, then read for free.** `track_shop` costs 15 once; after that `tracked_shops` reads every change
   for free. Data can take up to 24 hours to appear after you start tracking. This is the cheapest way to
   monitor competitors over time. Prefer it to repeated `store_history` calls (2 each).
4. **Chain questions in one session.** Koala's own advice: run several questions in a row so the assistant
   keeps context (store profile, then best sellers, then a product, then saturation). Repeats inside 24 hours
   are free.
5. **Check the category the answer used.** `price_check` and market tools compare against a product type.
   Name the type precisely ("personalized acrylic ornament", not "ornament") and confirm which category came
   back before trusting the number.
6. **Treat traffic, revenue and "best seller" as estimates.** They come from public storefront data and
   Koala's model, not the store's dashboard. Use them to rank and compare, not as real sales figures. The
   tracker sees only what is public, so it can miss hidden or deleted items.
7. **Watch the daily cap.** At the default 20 tokens/day you can start only one `track_shop` per day. Raise
   the cap in the extension for a one-off setup, then lower it again.

## How we use it at MJ4U

**Competitor watch (core use).** Track the main POD gift competitors once, then read `tracked_shops` weekly
for free:
- Tracked as of 2026-11-29 (9 stores): Macorner, Wander Prints and Trending Custom (PFG; tracked that day,
  15 tokens), plus ALMAGEMS, Wrappiness UK, Wrappiness Gifts, Unitrophy, Jesuspirit and A Gift Customized,
  which were already on the account. `track_shop` on an already-tracked store costs nothing.
- New products that appear and **survive** several weeks are their winners. New products that vanish within
  days are failed tests. Price drops and sales show which items they push.

**Validating a product idea** (before a registry item moves past backlog), on the competitor's product URL
from `products/_registry/product-tracker.csv`:
- `product` (2): price history, best-seller rank, and whether ads point to it.
- `product_saturation` (2): how many stores sell the same listing and whether that is still growing.
- `price_check` (2): where our planned price sits.

**Spotting what is rising:** `product_trends` (2) on a competitor store, or `top_products` with
`sort: rising` (5) for a niche.

**Koala vs WinningHunter.** They overlap on ads; don't pay twice.
- WinningHunter: ad side. Ad longevity per landing URL stays our validation signal
  (see memory "WinningHunter ad-counting").
- Koala: store side. Catalog changes, best-seller rank, product saturation, traffic estimates.

**Monthly budget (220 tokens on Premium):** tracking is set up (15 spent) + about 100 for product validation
(about 16 products at 6 tokens each) + the rest for trend checks. After setup, weekly monitoring is free.

## Open questions

- Whether tracking keeps costing after the first 15 tokens, or how long a store stays tracked. Check
  `account` a month after setup.
- How many stores Premium can track at once (the older Semrush app version allowed 75; 9 tracked now).
- `tracked_shops` shows no dates on changes; note the read date when logging findings.
