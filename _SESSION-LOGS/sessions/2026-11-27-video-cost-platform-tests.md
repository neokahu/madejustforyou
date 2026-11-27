# 2026-11-27: final QA + fixes, video/image cost research, 5-route model tests

## MJ4U-133 C0 (ornament ads)
- **Final QA:** `marketing/facebook-ads/MJ4U-133-C0/FINAL-QA-2026-11-27.md`. Every fix was free:
  - K01: printed face under the caption. Fixed by starting B5 later and moving the frame down.
  - K02: beard colour matched (owner chose option b), and the shot lengths de-duplicated.
  - K04: Grandpa's glasses under the caption. Fixed by starting B5b later.
- **Rebuilds:** K01, K02 and K04, one concept at a time. Commit `bad2151`.
- **Owner accepted:** K02's 2.9 s first card and the ring in K02 B5a.
- **Owed:** a QA re-check of K01, K02 and K04; the 4:5 Feed versions; the ElevenLabs music licence (an upload BLOCKER); Gate D; the upload (~Nov 30).
- **Backup rule (owner, 2026-11-27):** Drive backup only when the owner asks. Recorded in CLAUDE.md, PROJECT-INDEX, memory and criteria E71. Drive still holds the 11-26 hand-fix build, not the 11-27 rebuilds.

## Cost research
- Report: `research/reference/video-gen-cost-alternatives-2026-11.md`. It covers about 20 platforms, a reputation check, the face-reference rule and all prices.
- **Decks on Cloudflare:**
  - Project deck: https://mj4u-video-cost.namvu47.workers.dev, source `marketing/facebook-ads/video-cost-deck/`.
  - General deck (18 slides, includes the H3 tests): https://ai-video-pricing.namvu47.workers.dev, source `research/reference/ai-video-pricing-deck/`.
  - The Unifically results are NOT in the general deck yet.

## Model/route tests (same 10 shots, same prompts and refs; reports in `marketing/facebook-ads/MJ4U-133-C0/`)
| Route | real $/s | usable | note | report |
|---|---|---|---|---|
| Seedance 2.0 Fast, AtlasCloud (old default) | 0.156 | ref | — | — |
| H3, AtlasCloud | 0.080 | 8/10 | timid camera moves | H3-TEST |
| H3, kie.ai | 0.040 | 7/10 | lower-quality re-encode; set 768P every time (default is 2K) | H3-KIE-TEST |
| **Seedance 2.0 Mini, Unifically** | **0.038** | 8/10 | AI faces accepted; strong motion; ~18% of takes come back landscape (omit aspect_ratio, reject landscape takes); ornament spins on the hanging-cord reference shot; audio forced on; 60 fps | UNIF-TEST |
| H3 Lite, Unifically | 0.036 | 3/3 | softest output | UNIF-TEST |

- Total spent on tests: $3.76 + $1.94 + $2.64.
- **Balances:** AtlasCloud ~$21.17; kie.ai 1,682 credits ($8.41; 1 credit = $0.005); Unifically ~$2.86.

## Decision proposed (owner to confirm)
- **Video default:** Unifically Seedance Mini for character shots and moving-product shots. H3 (kie.ai or Unifically Lite) for multi-reference group shots and the hanging ornament. AtlasCloud as backup.
- **Images:** Nano Banana Pro on kie.ai is $0.09 vs $0.14 on AtlasCloud (live CLI price). Quality not yet tested.
- **Projected cost per 25 s concept:** about $7.70 vs $18.50 today.

## Tooling changes
- rea-video CLI/skill installed globally.
- Unifically MCP added (user scope; tools load in the next session); key in `~/.global-keys.env`.
- kie.ai official skills (`kie-models`, `kie-chat-agents`) and CLI installed. Our own kie-ai MCP removed; its source stays in `~/Desktop/projects/kie-ai-mcp`. The CLI needs `KIE_API_KEY`; the keys file names it `KIE_AI_API_KEY`.
- **GAP:** the prompt-guard hook only matches `mcp__kie-ai__*`, so kie CLI and Unifically calls are unguarded. Fix this first.

## Next
1. Fix prompt-guard coverage for kie CLI and Unifically.
2. Image A/B on kie.ai Nano Banana Pro (3–5 images, ~$0.40).
3. Add the Unifically results to the general deck.
4. Optional: Seedance 1.0/1.5 filler-shot test (~$0.40).
5. MJ4U-133: QA re-check of K01/K02/K04 → 4:5 → music licence → Gate D → upload.

## Owner decision (end of session)
- **Model order:** H3 → Seedance 2.0 Mini → Seedance 2.0 Fast.
- **Platform order:** kie.ai → Unifically → AtlasCloud (final backup).
- **Old kie-ai MCP:** local source deleted; the repo remains on GitHub (neokahu/kie-ai-mcp).
