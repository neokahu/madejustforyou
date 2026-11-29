# WinningHunter (MCP) - usage guide and best practice

WinningHunter is an ad-spy and ecom research tool: Meta, TikTok, Pinterest and Google ads, the Shopify stores
and landing pages behind them, TikTok Shop data, a Brand Tracker, and trend discovery. Its MCP server
(`winninghunter`) is connected in Claude Code.

Sources: WinningHunter docs (app.winninghunter.com/docs: MCP setup, MCP tools reference), their blog
"How to Find Winning Products in 2026", and our own use since 2026-07 (memory files
`winninghunter-ad-counting-and-context` and `winninghunter-confirm-before-run`, sprint folders under
`research/sprints/2026-07-*` to `2026-09-*`). Checked live 2026-11-29.

## Account and credits

- **Credits:** every successful MCP call costs 1 credit; calls that return an error are refunded
  (`credit_charged: false`). On 2026-11-29: 20,000 credits per billing period, 1 used. Credits are not the
  constraint. (Earlier, in 2026-08, reads looked free. That has changed: they now cost 1 each.)
- **The real cost is context.** `search_facebook_ads` returns about 60 KB per call and
  `list_tracked_brands` about 137 KB. About 4 big calls in one conversation trigger context warnings.
- Write tools: `track_brand`, `track_store`, `save_ad`, `toggle_lander_favorite`; `get_ad_transcript`
  generates and stores a transcript. Everything else only reads.
- Check balance with `check_credits`.

## Tools by job

| Job | Tools |
|---|---|
| Find winning ads and products | `search_facebook_ads`, `find_winning_products`, `daily_radar`, `search_tiktok_ads`, `search_pinterest_ads`, `search_google_ads` |
| Study one competitor | `brief_competitor`, `get_store_details` (revenue, growth, apps, theme, traffic), `get_store_top_ads`, `search_landers` |
| Creative ideas | `creative_inspiration_pack`, `scan_ad`, `get_ad_transcript` |
| Follow brands over time | `track_brand` (by Meta `page_id` or Ad Library URL), `list_tracked_brands` (sort `new_ads` or `growth`), `analyze_tracked_brand`, `track_store` |
| Find similar stores | `search_shopify_stores`, `find_similar_shops`, `find_similar_stores_by_image` |
| Trends | `search_exploding_topics`, `get_exploding_topic_detail`, TikTok Shop tools |
| Save | `save_ad`, `list_saved_ad_boards` |

Pagination on Meta ad tools: `page` starts at 1, but deep paging needs the `scroll` cursor from the previous
response (`mcp_pagination.scroll_next`). Raising `page` alone does not move through results.

## Best practice

### Our rules (each one came from a real mistake)

1. **Confirm the exact brand before any pull.** Page-name search is fuzzy: "Wander Prints" matched a
   different brand ("Wonder Print"), and "Macorner" matched a sub-page. State the page and filters, then run.
2. **Query by landing domain, not page name.** `search_facebook_ads` with `keyword=<domain or product slug>`
   and `searchkeyword=landingurl`, `country=US`. This returns a brand's real ads however WinningHunter labels
   the page.
3. **Count active creatives per exact landing URL**, for the same store. Never count by keyword or ad text.
   Separate variants and other sellers that share a URL fragment.
4. **Don't use the seller count to validate.** An exact-URL search only finds sellers reusing that URL, so
   the number sits near 1. Real copycats sell a similar concept on their own listing, which needs human
   judgement. (WinningHunter's blog uses seller thresholds of under 15 / 15-40 / 40+; that works for generic
   dropshipping, not for our personalized designs.)
5. **Validate on longevity, then confirm in the Meta Ad Library.** The longest-running creative for a
   product is our best signal. But WinningHunter's run time is not trustworthy alone: two ads it listed at
   350+ days were live for 11 hours and 3 days in the Meta Ad Library. Every "winner" gets checked there.
6. **Account-wide ad counts mean nothing for a product.** A page with 4,000 active ads tells you nothing
   about one product. Score products, not pages.
7. **US spend, reach and demographics do not exist publicly.** Meta only discloses them for EU-delivered
   and political ads. EU numbers are a rough proxy at best. No spy tool can get US spend.
8. **Run big pulls in subagents.** Each subagent makes its calls in its own context, writes the fields we
   need to a file (TSV), and returns a short summary. This kept a 25-product recount out of the main
   conversation. If a big result lands inline anyway, it is saved under `tool-results/`; read it with `jq`.
9. **`get_ad_transcript` often fails.** Fallback that works: download the video and transcribe it locally
   with Whisper, or use the `rea-video` tool.

### From WinningHunter's own playbook (useful, adjusted for us)

- **Start from ads, not product lists.** Someone pays to run every ad; that is the cheapest market research
  there is.
- **Ignore ads younger than 7 days**; they are still being tested.
- **Look for a scaling pattern, not one big number:** reach climbing for 2-3 weeks while new versions of the
  same ad keep launching beside the original. That means the advertiser found something that sells and is
  duplicating it.
- **Watch the direction of demand:** 12 advertisers today versus 3 last month beats 80 versus 90.
- **Check creative runway:** if every ad for a product uses the same hook and format, that angle is used up.
  Variety of hooks means room for our own angle.
- **Check the margin:** the product must carry a $25-40 cost per purchase and still make money.

## How we use it at MJ4U

1. **Product validation** (the research method in `research/method/` and the scorecard
   `research/method/new-ad-potential-scorecard.md`): landing-URL search, then longevity plus scaling by the
   lead seller, then a Meta Ad Library check on the top ads.
2. **Competitor brand watch.** 11 brands tracked on 2026-11-29: Macorner, Wander Prints, Personalized Family
   Gifts (trendingcustom.com, the PFG store), Personal Chic, Custom Chic UK, AlmaGems (two pages),
   OrnamentallyYou, Jesuspirit, Pawsionate, Pawesome Love. Read `list_tracked_brands` sorted by `new_ads` or
   `growth` in a subagent (the response is large) to see who is launching new ads this week.
3. **Hooks and creative ideas before scripting:** pull a competitor's longest-running ads, transcribe them,
   and break them down with `rea-video`. The video team's hook ideator uses these as references, not
   templates to copy.
4. **Landing pages:** `search_landers` and `get_store_details` to see how winners lay out their product
   pages.

### WinningHunter or Koala?

They overlap; pick one per question.

| Question | Tool |
|---|---|
| Is this product's ad still running, and for how long? How many creatives? | WinningHunter |
| What hooks and formats are competitors using? | WinningHunter |
| Who is launching the most new ads this week? | WinningHunter Brand Tracker |
| What products did a competitor add, remove or reprice? | Koala `tracked_shops` (free) |
| Best-seller rank, product saturation, price position | Koala |
| Store traffic and revenue estimate | Either; treat both as estimates |

Koala guide: `research/reference/koala-inspector-guide.md`.
