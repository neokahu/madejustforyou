# MJ4U-003-K01 · asset plan and budget (role 05, O4)

> 2026-11-29 · planning pass. Prices are the owner stack in the Producer's brief: stills **$0.09** per image · video main route **$0.04/s** at 768p · second route **$0.038/s** · last resort **$0.156/s**. Takes listed are the maximum drawn; a shot stops at its first take that passes the §2.7 self-check, so the real spend should come in under these lines.

## Route (BRIEF route lock)
All six K01 clips run on **one video route: the main route**. The two shots with product motion (3, and HA's lowering) were re-staged so the panel never swings or spins: it is pressed flat to the glass or held by both edges. That keeps them inside what the main route did well in the MJ4U-133 tests (r2v holds the product face-on), so no K01 shot needs the second route. If shot 3 fails all four takes plus its fallback on the main route, 05 stops and asks the Producer before switching the whole ad to another route.
Every product clip passes ≤5 references (no extra-reference surcharge on the main route).

## Per shot

| shot | window (s) | source type | reuse / new | assets to make | takes (max) | generate | cost |
|---|---|---|---|---|---|---|---|
| HA | 2.40 | GEN-VIDEO from FF-HA | new | FF-HA still + clip | 2 stills · 3 clips | 3 × 4 s | $0.18 + $0.48 |
| HB | 2.40 | GEN-VIDEO from FF-HB (fallback first + last frame) | new | FF-HB still + clip (+ FF-HB-lit fallback) | 2 + 1 stills · 3 clips | 3 × 4 s | $0.27 + $0.48 |
| 2a | 2.60 | GEN-VIDEO from FF-2a | new | FF-2a + clip | 2 stills · 3 clips | 3 × 5 s | $0.18 + $0.60 |
| 2b | 2.00 | STILL+MOVE (edit push-in) | new | ST-2b (+ ST-2b-alt without photo) | 2 + 1 stills | — | $0.27 |
| 3 | 3.40 | GEN-VIDEO from FF-3 | new | FF-3 + clip | 2 stills · 4 clips | 4 × 5 s | $0.18 + $0.80 |
| 4 | 3.20 | STILL+MOVE of the real export | **reuse** `designs/K01.png` | none | — | — | $0 |
| 5a | 4.20 | GEN-VIDEO from FF-5a | new | FF-5a + clip | 2 stills · 3 clips | 3 × 6 s | $0.18 + $0.72 |
| 5b | 4.70 | GEN-VIDEO from FF-5b | new | FF-5b + clip | 2 stills · 4 clips | 4 × 6 s | $0.18 + $0.96 |
| 6 | 2.50 | STILL+MOVE / motion graphics (round end card, 06) | **reuse** `designs/K01.png` | none | — | — | $0 |
| thumbnail | — | frame from shot 4 | reuse | none | — | — | $0 |

Video seconds drawn at most: 12 + 12 + 15 + 20 + 18 + 24 = **101 s**. Generated length ≥ edit window everywhere; 06 trims to the verified window only (E38).

## Budget lines

| line | items | cost |
|---|---|---|
| **Gate B references (separate line)** | 13 images (C1 V1–3, C2 V1–3, D1, P-34L, P-34R, LOC-K, SP1, SP2, SP3) + up to 4 retakes = 17 × $0.09 | **$1.53** |
| Views after Gate B | C1 V4–V8 (5) + C2 V4–V10 (7) = 12 + up to 3 retakes = 15 × $0.09 | $1.35 |
| First frames and stills | 14 + 2 fallbacks (FF-HB-lit, ST-2b-alt) = 16 × $0.09 | $1.44 |
| Video clips (main route) | 101 s × $0.04 | $4.04 |
| Retake reserve (video) | 20 s × $0.04 (about one extra take on 3 and 5b) | $0.80 |
| Real-artwork shots, end card, thumbnail, local crop | edit only | $0 |
| **K01 production excluding Gate B** | | **$7.63** |
| **K01 total including Gate B** | | **$9.16** |

**Share of the $80 production cap:** $9.16 = **11.5 %** (target ≈ $10 or less per concept including retakes: met, $0.84 headroom). Excluding Gate B: $7.63 = 9.5 %.

**Route pair (Producer's call, not in the line above):** K01 is the control, so it is a natural pair candidate. Re-rendering its six keepers on the last-resort route with one take each is 4 + 4 + 5 + 5 + 6 + 6 = 30 s × $0.156 = **≈ $4.68** (≈ $7.0 with a 50 % retake allowance). No new stills or refs are needed: the pair reuses the approved first frames and references.

## Order of work (after Gate B sign-off)
1. Views after Gate B (C1 V4–V8, C2 V4–V10) → self-check → 07.
2. First frames FF-HA, FF-HB, FF-2a, ST-2b(+alt), FF-3, FF-5a, FF-5b → self-check (rings, scale vs SP plates, wardrobe, caption band) → 07 shot mode. **No video before 07 passes the frame.**
3. Clips, hardest first so a route problem shows early: 3 → 5b → HA → HB → 2a → 5a. Each judged on ≥5 full-res frames with its usable window marked.
4. Hand-off to 06: shot list with verified windows, accepted assets named by shot_id, still-move parameters (shots 2b and 4 in `shotlist.md`), frame-1 pack, known risks (`05-NOTES.md`).

Every paid call is logged in `marketing/facebook-ads/media-cost-ledger.csv`.
