# 2026-11-29/30: research flow, first batch, team Teeinblue plugins

## ⏸ IN PROGRESS — RESUME HERE

1. **First research batch: finish the 7 Gate 2 survivors** (MJ4U-050, 080, 001, 038, 004, 014, 024). Open per product, in order:
   - Koala `product_saturation` for 001, 038, 004 (050 and 080 done). 2 tokens each.
   - 30-day new reviews + Meta Ad Library check of the longest ad: needs the browser (Shopify pages returned HTTP 429 to direct requests from this machine all session).
   - Supplier + cost (any supplier, local workshops included; ask the owner where there is no data), then margin veto V4.
   - Gate 3a: our edge, 2+ open hook angles, family story. Then Gate 3b slate pick with the owner.
   - Re-search the 6 short-code rows (032, 077, 085, 092, 098, 102). Recheck the 8 holds on 2026-12-13.
2. **Teeinblue build flow: dry run.** Team plugins `mj4u-setup` + `mj4u-launch` and the Teeinblue MCP are installed; tools load only in a NEW session. Needed first: owner logs in to the Teeinblue portal in the browser the session will use. Shopify launch steps need an adapter (our app creds `mj4u-catalog`, not a Shopify MCP). Dry run stops at Gate A (owner approval), nothing published.
3. **Keys file:** `~/.global-keys.env` line 103 is a bare value with no `NAME=`; it got printed once in this session's tool output when the file was sourced. Owner to fix the line and rotate if it is a live secret. Never `source` the whole file: grep the one key.

## Goal

Build a gated flow for finding new products (spy lane + original lane) with pass criteria per step, run it on the backlog, and adopt the team's Teeinblue upload flow.

## What was done (in order)

Earlier in the same session (all on `main`, then cherry-picked here): Christmas banner; Mullvad split-tunnel fix for the Cloudflare tunnel; Koala Inspector MCP installed + guide (`research/reference/koala-inspector-guide.md`), 3 competitors tracked; WinningHunter guide (`research/reference/winninghunter-guide.md`).

1. **Flow designed and approved.** `research/method/product-research-flow.md`: 7 steps (window, find, quick screen G1, evidence G2, our angle G3a, pick + build G3b, test + learn), verdicts Go / Kill / Hold / Recycle, `[CALIBRATE]` marks on judgement numbers. Idea pool `research/idea-pool.csv`. Commits `de169b1` (main) / `3834d2c` (here).
2. **First batch run on the 96 backlog rows.** Detail: `research/sprints/2026-11-first-batch/README.md`.
   - G1: 61 go, 8 hold, 5 recycle, 22 kill (friend/self/occupation gifts fail family-connection, crude copy, duplicates of live designs, Christmas held).
   - G2 (3 WinningHunter subagents, ~70 credits): 7 go, 8 hold, 6 recycle, 45 kill (ads stopped 2023-2025, price under $25).
   - Koala saturation: 050 sold by 3 stores (1 in Mar, 3 now), on 1 best-seller list; 080 sold only by Macorner.
   - 67 kills moved to `killed` in the tracker + Google Sheet with reason in `notes` (owner approved). Commit `efdc81f`. Tracker now: 69 killed, 29 backlog, 35 live, 5 design, 1 ads-live.
3. **Team repo checked:** `HaiTrung-Workspace/mj4u-product` (private, owner Hai Trung, cloned to `~/Desktop/projects/mj4u-product`): 4 Claude plugins (research, setup, launch, ops), Vietnamese.
   - Owner decision: take their **Teeinblue upload flow**, not their research. Research stays ours; their research lessons were folded in (commit `b2b2337`): buyer-group coverage, per-supplier order deadline, competitor best-seller pages and variant growth, 30-day reviews with traps, exact-copy check by image, ad-search rules, read-across rule, price = competitor rounded to .95, product-type balance, save competitor ads for the video team.
   - Owner correction: Merchize is only one supplier; many are local workshops with no data. V2 and V4 rewritten.
   - English map of their build flow: `research/reference/teeinblue-upload-flow-map.md` (`6c25167`, install notes `49eb51e`).
4. **Installed:** Teeinblue MCP `teeinblue` (user scope, Connected; token `TEEINBLUE_API_KEY`). Plugins `mj4u-setup@mj4u` (1.8.0) + `mj4u-launch@mj4u` (1.3.19) via local marketplace `~/.claude/local-marketplaces/mj4u` (symlinks into the clone). Update command in the map doc.

## What was learnt (evidence)

- **WinningHunter has no days-running field**; days = lastSeen minus started. Most Wander Prints "long" ads were last seen 2023-2025, so they are history. Rule added to flow step 4: evergreen ads must be seen in the last 14 days; seasonal ones get Hold with a recheck at season start. Evidence: `g2-out-*.tsv`.
- **Wander Prints ads land on short codes** (`xx123abc456-fbf`); searching the product handle undercounts them.
- **Koala `storesAdvertisingIt` = 0** for products WinningHunter shows with 20-88 live creatives (050, 080). Use WinningHunter for ads, Koala for store counts.
- **Koala daily cap** is 20 tokens by default; tracking (15) used most of it. Raise it in the extension before a validation day.
- **Gate 1 passed 64%** (target 20-40%) because the backlog was pre-picked competitor products, not raw ideas.
- **The `main` checkout tracker was stale** (111 rows vs 139 on `product-research`). Run research on `product-research`.
- **Sourcing `~/.global-keys.env` breaks** (malformed lines) and leaked a value. Grep single keys instead.
- **Claude Code installs plugins from a marketplace**, not from `.plugin` files; a local marketplace with symlinks works. The repo's `plugins/*/plugin.json` version lags `dist/`, contents identical.

## Commits (branch `product-research`)
`3834d2c` flow · `59baea0` batch G1-G2 · `b2b2337` research gaps + supplier rule · `efdc81f` tracker kills · `6c25167` Teeinblue map · `49eb51e` install notes · `5858049` `56128cd` `a30c31e` Koala + WinningHunter guides (cherry-picked from main) · handoff commit (this log).

## Where everything is

| What | Where |
|---|---|
| Flow (entry point) | `research/method/product-research-flow.md` |
| Idea pool (96 rows) | `research/idea-pool.csv` |
| First batch | `research/sprints/2026-11-first-batch/` |
| Tool guides | `research/reference/koala-inspector-guide.md`, `winninghunter-guide.md` |
| Teeinblue build flow (team) | `research/reference/teeinblue-upload-flow-map.md`; source `~/Desktop/projects/mj4u-product` |
| Tracker | `products/_registry/product-tracker.csv` + Sheet `1BBO5WRBeBVQLkJI8l6zVBe2Ud1qzl7QOL7g5VS8ZoTE` |
