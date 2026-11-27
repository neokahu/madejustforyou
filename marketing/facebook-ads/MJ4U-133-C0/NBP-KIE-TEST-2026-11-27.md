# Nano Banana Pro on kie.ai vs AtlasCloud: same 5 MJ4U-133-C0 stills (2026-11-27)

Same model, same exact prompt, same reference URLs, 9:16, 2K. The prompts and refs were recovered from the AtlasCloud session transcripts (inputs in `_NBP-KIE-TEST/inputs/`).
Spend: **90 credits = $0.45** (18 credits = $0.09 per image, exactly the list price, deducted at submit; balance 1682.1 → 1592.1). All 5 succeeded, none refused. Ledger: 5 rows under test_id `MJ4U-133-NBPKIE`.
Side-by-sides (AtlasCloud left, kie right): `products/MJ4U-133-family-wood-ornament/ads/MJ4U-133-C0/_NBP-KIE-TEST/SBS-*.jpg` (gitignored).

**Watch:** kie's default resolution is 1K. Set `"resolution": "2K"` every time.

| Shot | Job | Verdict | Why |
|---|---|---|---|
| K02-B5b-close | fix 6 printed names | **kie better** | kie spelled all 6 right; Atlas wrote "Koye" for "Kobe" |
| K10-B5 | new image, 4 refs: hand + ornament at true scale | **kie better** | ornament size closer to spec, gold band visible on the ring finger, 5 fingers; Atlas made the ornament larger and hid the ring |
| K01-B4 | 7-person group, swap pasted ornament for real one | tie | near-identical; all faces, dog, hands and box held |
| K10-B7 | add a small ornament to the tree | **kie much better** | true small size; Atlas's ornament came out about 3× too big |
| K04-B2-K4 | move one fingertip | Atlas slightly better | kie put the fingertip near the tab and cord, not just left of the ornament edge; small names garbled on both |

**Result: kie 3 better, 1 tie, 1 worse. No sign of a lower-quality route.** Output size and format match AtlasCloud (1536×2752, same PNG/JPG). One sample per shot, so the wins are within normal take-to-take variation, but there is no quality reason to stay on AtlasCloud at $0.14.

**Decision supported:** use Nano Banana Pro on kie.ai ($0.09) for stills, 2K set explicitly.
