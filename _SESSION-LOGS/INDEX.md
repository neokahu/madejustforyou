# Session Logs — INDEX (read this first)

**How to use:** read only this file at session start. Then follow a path below — a topic README for the
current state of an area, a session log for full detail. Never load every log.

```
_SESSION-LOGS/
  INDEX.md                      ← you are here (resume block + map, pointers only)
  topics/<topic>/README.md      ← per-topic summary: decisions, evidence pointers, open items
  sessions/<YYYY-MM-DD-slug>.md ← full detailed per-session logs
```

## ⏸ IN PROGRESS — RESUME HERE  (as of 2026-11-29)

_Scope of this worktree: products + ads only. Support tickets live in the `customer-support` worktree._

1. **MJ4U-003 suncatcher C0: Gate B in progress (2026-11-29).** The six role-05 plans are done; owner rulings are in BRIEF.md (recast, black frame, name-free scene ref, K06 mirrored back, angles via Seedance Mini, scale plates via Seedream with a measured box). The refs are built (`products/.../MJ4U-003-C0/<K>/refs/`, sheets `GATE-B-sheet.jpg`); 07 ran a first check and a re-check (`<K>/qa/GATE-B-07.md`). **NEXT: finish the open items in `marketing/facebook-ads/MJ4U-003-C0/GATE-B-FIX-PASS-2.md`** ("Still open": K01 and K03 hands plates, K03 window, K09 clean empty hands, K09 and K11 grey-start orbits), then 07 re-checks those files, then owner Gate B. Paid calls run in the main session (the owner approves each; subagent paid calls get denied). Spend $12.45 of $80; kie ≈$44 left. Model routing: `research/reference/video-team/adapters/README.md` table. Helpers: `scripts/kie_upload.sh`, `kie_fetch_log.sh`, `make_views_2_3.py`, `name_free_ref.py`, `orbit_sheet.sh`, `scale_plate.py`, `gate_sheet.py`, `media_ledger.py log-kie`.
2. **Cost stack (owner, 2026-11-27):** H3 → Seedance Mini → Fast; kie.ai → Unifically → AtlasCloud; stills NBP on kie at 2K. Prompt guard covers kie CLI + Unifically.
3. **MJ4U-133 ornament: PAUSED** (Christmas cutoff passed). Rough cuts kept for next season.
Full detail: `sessions/2026-11-29-mj4u-003-c0-gate-b.md` (RESUME HERE); before that `sessions/2026-11-28-mj4u-003-c0-to-gate-a.md`; earlier `sessions/2026-11-27-video-cost-platform-tests.md`, guard fix `sessions/2026-11-27b-prompt-guard-kie-unifically.md`; earlier `sessions/2026-11-26b-mj4u-133-c0-rough-cuts-power-loss.md`.

## Current state by area

| Area | State (1–2 lines) |
|---|---|
| Suncatcher MJ4U-003 | C0: Gate B in progress (2026-11-29); refs built, 07 re-check in, 6 fixes open (GATE-B-FIX-PASS-2.md) |
| Blanket MJ4U-012 | D1–D5 passed; no scripts, no character sets; child/adult casting open |
| MJ4U-111 candle warmer | Ads live since 2026-08-09; checkout verified working + real orders (2026-10-08) |
| Platforms | 2026-11-27: AtlasCloud ~$21, kie.ai 1,682 cr ($8.41, official skill/CLI), Unifically ~$2.86 (MCP). See video-gen-cost-alternatives-2026-11.md |
| Prompt method | Seedance 2.0 two-shot recipe settled; prompt-guard enforces it on all routes incl. kie CLI + Unifically |
| Testing plan page | Live, approval pending; blanket row fix not redeployed |
| Ad-testing method | Deep plan (C0→H1+C1→C2+H2→B) built into the system 2026-11-23; first run = MJ4U-133 C0 (12 rough cuts built, captions on cuts) |
| Shopify catalog | All 43 products tagged MJ4U-NNN (2026-11-23); apps mj4u-catalog + mj4u-orders |
| Teeinblue / pajama | Base PSD done; campaign build + anchors + Route A/B open |
| Theme | Home rework live; 3 admin items open |

## Pending user decisions
- Child vs adult granddaughter · Approve testing-plan page
- Delete stale Workers `testing-plan`, `mj4u-test-protocol`? · Cancel TopView monthly plan?
- Teeinblue title render Route A vs B · Which new Tier-1 products for Phase 1

## Topic map

| Topic | README |
|---|---|
| Video prompting (Seedance) | [topics/video-prompting](topics/video-prompting/README.md) |
| Image prompting | [topics/image-prompting](topics/image-prompting/README.md) |
| Product text fidelity | [topics/product-text-fidelity](topics/product-text-fidelity/README.md) |
| Platforms & cost | [topics/platforms-and-cost](topics/platforms-and-cost/README.md) |
| Script method | [topics/script-method](topics/script-method/README.md) |
| Character references | [topics/character-references](topics/character-references/README.md) |
| Prompt-guard hook | [topics/prompt-guard-hook](topics/prompt-guard-hook/README.md) |
| Suncatcher build | [topics/suncatcher-build](topics/suncatcher-build/README.md) |
| Blanket build | [topics/blanket-build](topics/blanket-build/README.md) |
| Testing-plan page | [topics/testing-plan-page](topics/testing-plan-page/README.md) |
| Translation tooling | [topics/translation-tooling](topics/translation-tooling/README.md) |
| Ad-testing framework | [topics/ad-testing-framework](topics/ad-testing-framework/README.md) |
| FB-ads automation + MJ4U-111 | [topics/fb-ads-mj4u-111](topics/fb-ads-mj4u-111/README.md) |
| AI film studio (demoted) | [topics/ai-film-studio](topics/ai-film-studio/README.md) |
| Competitor research | [topics/competitor-research](topics/competitor-research/README.md) |
| Idea research + GPD | [topics/idea-research-gpd](topics/idea-research-gpd/README.md) |
| Teeinblue + pajama | [topics/teeinblue-and-pajama](topics/teeinblue-and-pajama/README.md) |
| Shopify theme | [topics/shopify-theme](topics/shopify-theme/README.md) |

## Session map (newest first)

| Date | Log | Topics |
|---|---|---|
| 2026-11-29 | [mj4u-003-c0-gate-b](sessions/2026-11-29-mj4u-003-c0-gate-b.md) | suncatcher, platforms, video-prompting |
| 2026-11-28 | [mj4u-003-c0-to-gate-a](sessions/2026-11-28-mj4u-003-c0-to-gate-a.md) | suncatcher, ad-testing-framework |
| 2026-11-27 | [prompt-guard-kie-unifically](sessions/2026-11-27b-prompt-guard-kie-unifically.md) | prompt-guard |
| 2026-11-27 | [video-cost-platform-tests](sessions/2026-11-27-video-cost-platform-tests.md) | platforms, ad-testing-framework |
| 2026-11-26 | [mj4u-133-c0-rough-cuts-power-loss](sessions/2026-11-26b-mj4u-133-c0-rough-cuts-power-loss.md) | ad-testing-framework |
| 2026-11-25 | [mj4u-133-c0-gates-a-b](sessions/2026-11-25-mj4u-133-c0-gates-a-b.md) | ad-testing-framework, video-prompting, platforms |
| 2026-10-08 | [suncatcher-ads-built](sessions/2026-10-08b-suncatcher-ads-built.md) | suncatcher, character-refs, script-method |
| 2026-10-08 | [research-consolidated-handoff](sessions/2026-10-08-research-consolidated-handoff.md) | platforms, character-refs, script-method |
| 2026-09-26 | [testing-complete-both-products](sessions/2026-09-26-testing-complete-both-products.md) | suncatcher, blanket, text-fidelity, prompt-guard |
| 2026-09-25 | [topview-evaluated-seedance-method](sessions/2026-09-25-topview-evaluated-seedance-method.md) | video-prompting, platforms |
| 2026-09-23 | [phase1-testing-plan-page](sessions/2026-09-23-phase1-testing-plan-page.md) | testing-plan-page, translation |
| 2026-09-13 | [video-ad-decomposition-and-pod-tailoring](sessions/2026-09-13-video-ad-decomposition-and-pod-tailoring.md) | ad-testing-framework |
| 2026-09-07 | [ads-testing-framework](sessions/2026-09-07-ads-testing-framework.md) | ad-testing-framework |
| 2026-08-14 | [cro-diagnosis-speed-ruled-out-efficiency-kill](sessions/2026-08-14-cro-diagnosis-speed-ruled-out-efficiency-kill.md) | fb-ads-mj4u-111 |
| 2026-08-09 | [fb-ads-automation-and-mj4u111-launch](sessions/2026-08-09-fb-ads-automation-and-mj4u111-launch.md) | fb-ads-mj4u-111 |
| 2026-08-08 | [ai-film-studio-and-mjp111](sessions/2026-08-08-ai-film-studio-and-mjp111.md) | ai-film-studio |
| 2026-08-06 | [video-ad-pipeline-and-repo-restructure](sessions/2026-08-06-video-ad-pipeline-and-repo-restructure.md) | competitor-research, platforms |
| 2026-08-02 | [competitor-ad-links-csv-PROBLEMS-and-data](sessions/2026-08-02-competitor-ad-links-csv-PROBLEMS-and-data.md) | competitor-research |
| 2026-07-31 | [research-competitor-ad-scoring-gpd](sessions/2026-07-31-research-competitor-ad-scoring-gpd.md) | competitor-research, idea-research-gpd |
| 2026-07-31 | [theme-home-design-handoff](sessions/2026-07-31-theme-home-design-handoff.md) | shopify-theme |
| 2026-07-28 | [winninghunter-ad-scoring-handoff](sessions/2026-07-28-winninghunter-ad-scoring-handoff.md) | competitor-research, teeinblue |
| 2026-07-26 | [teeinblue-asset-system-handoff](sessions/2026-07-26-teeinblue-asset-system-handoff.md) | teeinblue-and-pajama |
| 2026-07-20 | [pajama-clone-handoff](sessions/2026-07-20-pajama-clone-handoff.md) | teeinblue-and-pajama |
| 2026-07-10 | [session-01-handoff](sessions/2026-07-10-session-01-handoff.md) | idea-research-gpd |

## Handoff rule (every session)
1. Write the full detailed log to `sessions/<YYYY-MM-DD-slug>.md`.
2. Update/create the touched `topics/<topic>/README.md` (≤ ~60 lines, pointers to detail).
3. Update this INDEX: resume block, state table, decisions, both maps. **Never pile detail in here.**
