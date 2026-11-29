# MJ4U-003-C0 · K06 · O4 asset plan and budget (role 05, planning pass, 2026-11-29)

Prices (Producer brief, owner stack): stills **$0.09/image** · video main route **$0.04/s** at 768p · second route **$0.038/s** (big camera moves or product motion) · last-resort route **$0.156/s**. Route lock (E17): every generated clip in both K06 ads comes from **one** route. K06 is planned on the main route; if it fails a product-motion shot (H04 door swing, 5c hanging), the **whole concept** moves to the second route and all seven clips are remade there (the second-route line below prices that).

## 1 · Per shot (both ads; arm-specific rows marked)

| shot | tc | source_type | reuse / new | stills (planned → budget) | video: gen s × takes | cost at budget, main route |
|---|---|---|---|---|---|---|
| H50 (arm A) | 0.00–2.40 | GEN-VIDEO r2v + MOTION-GFX divider | new | FF 1 → 2 | 5 s × 3 = 15 s | $0.18 + $0.60 = **$0.78** |
| H04 (arm B) | 0.00–2.40 | GEN-VIDEO r2v | new | FF 1 → 2 | 5 s × 3 = 15 s | **$0.78** |
| 2a | 2.40–3.60 | STILL+MOVE (generated still) | new | 1 → 3 | — | **$0.27** |
| 2b | 3.60–4.60 | STILL+MOVE (generated still) | new | 1 → 2 | — | **$0.18** |
| 3 | 4.60–7.90 | GEN-VIDEO r2v | new | FF 1 → 2 | 5 s × 3 = 15 s | **$0.78** |
| 4 | 7.90–10.40 | STILL+MOVE of the **real export** | reuse `designs/K06.png` | PIL canvas extension $0 (outpaint fallback $0.09) | — | **$0** |
| 5a | 10.40–13.20 | GEN-VIDEO r2v | new | FF 1 → 2 | 5 s × 3 = 15 s | **$0.78** |
| 5b | 13.20–16.20 | GEN-VIDEO r2v | new | FF 1 → 2 | 5 s × 3 = 15 s | **$0.78** |
| 5c | 16.20–19.60 | GEN-VIDEO r2v | new | FF 1 → 2 | 6 s × 3 = 18 s | $0.18 + $0.72 = **$0.90** |
| 5d | 19.60–22.50 | GEN-VIDEO r2v | new | FF 1 → 2 | 5 s × 2 = 10 s | $0.18 + $0.40 = **$0.58** |
| 6 end card | 22.50–25.00 | MOTION-GFX over the real export (round template) | reuse | — | — | $0 (06) |
| thumbnail | — | still of shot 4's end frame | reuse | — | — | $0 |

Shots and refs from the real artwork or PIL: 4, end card, thumbnail, P2-SCENE, P2-BACK, P2-BACK-HERO. Generated clips: **7** (H50 and H04 are each used in one ad only; the five body clips are shared by both ads, E13).

## 2 · Reference stills

| set | when | planned | budget (retakes) | cost at budget |
|---|---|---|---|---|
| **Gate B**: C1 V1–3, C2 V1–3, D1-A/B, L1, P2-34L/R, SP1, SP2 | before any scene asset | 13 | 20 | **$1.80** (planned $1.17) |
| After B: C1 V4, V6, V7, W2 · C2 V4, V6, V7, W2 | after sign-off | 8 | 10 (V6 hands × 2) | $0.90 |
| After B: L1e evening | after sign-off | 1 | 2 | $0.18 |

## 3 · Totals

| line | planned (1 take each) | budget (with retakes) |
|---|---|---|
| **Gate B references (separate line)** | **$1.17** | **$1.80** |
| After-B reference stills | $0.81 | $1.08 |
| Scene stills (2a, 2b) + 7 FF | $0.81 | $1.71 |
| Video, main route (36 s → 103 s) | $1.44 | $4.12 |
| Extra-reference surcharge allowance (calls with 6 refs) | — | $0.10 |
| **Production excl. Gate B** | **$3.06** | **$7.01** |
| **K06 total incl. Gate B** | **$4.23** | **$8.81** |
| Share of the $80 production cap | 5.3 % | **11.0 %** (target ≈ $10 per concept ✓) |

**Same plan on other routes (budget, incl. Gate B):** second route 103 s × $0.038 = $3.91 → **$8.60** · last-resort route 103 s × $0.156 = $16.07 → **$20.76** (over the ≈$10 target: needs a Producer decision before use).
**If K06 is picked as a route pair (E18):** the pair copy re-renders the 7 clips on the pair route at $0.156/s: 36 s per take set = **$5.62** at 1 take, $11.23 at 2. Gate 0 assumed ≈$4 per pair; K06's seven generated clips make it a costly pair candidate (05-NOTES N8).

## 4 · Order of work
1. PIL, $0: P2-SCENE (name filled, background masked); P2-BACK (name-free export, mirrored) and P2-BACK-HERO (export, mirrored), per the owner's 2026-11-29 ruling.
2. Gate B stills (13): C1 V1 → V2, V3 · C2 V1 → V2, V3 · D1-A, D1-B · L1 → SP2 · P2-34L/R · SP1. Self-check (§2.7, rings first, scale measured), then **07 shot mode → owner**. Nothing below starts before sign-off.
3. After B: views V4, V6, V7, W2 for both; L1e.
4. Stills 2a and 2b (final assets) and the seven FF. 07 checks every FF for scale, identity, rings and frame-1 content (H50, H04) **before** any video.
5. Clips: **H04 and 5c first** (the product-motion shots most likely to force a route change under E17, 05-NOTES N9), then the other four body clips, then H50. Draft = final at the route's 768p; select from N takes, change one variable per retry; trim to each verified window.
6. Shot 4 move and canvas, thumbnail: PIL/edit, any time after step 1.
7. Handoff to 06 per `shotlist.md` §2 and role-05 §2.9.

## 5 · O6 scene-ledger rows (written when the ads ship, not now)
One row per shipped shot in `marketing/facebook-ads/_ledgers/scene-ledger.csv`: `date · ad_id · K06 · shot_id · setting (back hall slate-blue door / Mom's kitchen / fridge door) · cast_ids (C1, C2, D1-photo) · product_presentation (hero / in-scene / hung / real-artwork) · size+move · palette_light (cool overcast; dusk + lamp for 2a) · frame1 (H50, H04 = yes) · asset_file · reuse_reason` (the five body clips + 2a, 2b, 4 are byte-identical across the two K06 ads by design, E13).
</content>
</invoke>
