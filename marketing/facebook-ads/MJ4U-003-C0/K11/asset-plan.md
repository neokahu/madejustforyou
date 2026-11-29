# MJ4U-003-K11 · asset plan and budget (role 05, O4)

> 2026-11-29 · planning pass, $0 spent. Prices at the owner stack (BRIEF 05 brief): stills $0.09/image · video main route $0.04/s at 768p · second route $0.038/s · last-resort route $0.156/s. Every paid call is logged in `marketing/facebook-ads/media-cost-ledger.csv`.

## Per shot
| shot | ad time | source type | reuse / new | first frame | clip (generate → use) | takes | est. |
|---|---|---|---|---|---|---|---|
| HA1 (arm A) | 0.00–3.00 | STILL+MOVE, real artwork | REUSE P-HERO (K11.png) on CANVAS-916 (local) | — | — | 1 local | $0 |
| HB1 (arm B) | 0.00–1.00 | GEN-VIDEO | frame 1 = REUSE SCALE-SILL (Gate B plate, logged) | $0 | 4 s → 1.0 s | 2 | $0.32 |
| HB2 (arm B) | 1.00–3.00 | STILL+MOVE, real artwork | REUSE P-HERO on CANVAS-916 | — | — | 1 local | $0 |
| B2 | 3.00–8.00 | GEN-VIDEO | NEW | FF-B2 × 2 = $0.18 | 6 s → 5.0 s | 3 | $0.72 + $0.18 |
| B3 | 8.00–11.70 | GEN-VIDEO | NEW | FF-B3 × 2 = $0.18 | 5 s → 3.7 s | 3 | $0.60 + $0.18 |
| B4 | 11.70–16.00 | GEN-VIDEO | NEW | FF-B4 × 2 = $0.18 | 5 s → 4.3 s | 3 | $0.60 + $0.18 |
| B5a | 16.00–18.40 | GEN-VIDEO | NEW | FF-B5a × 2 = $0.18 | 4 s → 2.4 s | 3 | $0.48 + $0.18 |
| B6 | 18.40–22.50 | GEN-VIDEO | NEW | FF-B6 × 2 = $0.18 | 5 s → 4.1 s | 3 | $0.60 + $0.18 |
| B7 end card | 22.50–25.00 | STILL+MOVE + MOTION-GFX | REUSE P-HERO in 06's round kit | — | — | kit | $0 |

Every clip uses ≤5 references, so no extra-reference surcharge on the main route. Both ads share every body file (E13); only HA1 vs HB1+HB2 differ.

## Cost lines
| line | detail | planned | with reserve |
|---|---|---|---|
| **Gate B references** (separate line) | Ruth V1–3, husband V1–3, P-34L, P-34R, SCALE-SILL = 9 stills | **$0.81** | $1.08 (+3 re-rolls) |
| References after Gate B | views 4–8 × 2 people = 10 stills | $0.90 | $1.08 (+2 ring re-rolls) |
| First frames | 5 new × 2 takes (HB1 reuses SCALE-SILL) | $0.90 | $0.90 |
| Video, main route | 83 s generated (8 + 18 + 15 + 15 + 12 + 15) × $0.04 | $3.32 | $3.92 (+1 take on B3, B4, B6 = 15 s) |
| Canvas seam fallback | background outpaint, export pasted back unchanged (only if the local blur-extend shows a seam) | $0 | $0.09 |
| Local builds | P-SCENE, CANVAS-916, still moves (PIL / edit) | $0 | $0 |
| **K11 total** | | **$5.93** | **$7.07** |
| Share of the $80 production cap | | 7.4 % | 8.8 % (target ≤ ≈$10, i.e. 12.5 %) |

Not in K11's line (Producer's):
- **Route pair**, only if the Producer picks K11 for a matched pair: the six generated shots again on the last-resort route, 29 s × 1 take × $0.156 = **≈$4.52** (≈$6.79 at 1.5 takes).
- **Route failure:** if the main route fails a shot after its retakes, E17 moves the whole concept to the second route: ≈83 s × $0.038 = ≈$3.15 more.

## Order of work
1. Local, $0: P-SCENE; CANVAS-916; render HA1 and HB2 moves at native resolution so 06 and 07 can check the name width and the band now (no spend, can run before Gate B).
2. Gate B ($0.81): P-34R → P-34L → SCALE-SILL; Ruth V1 → V2, V3; husband V1 → V2, V3. Hand to 07 shot mode, then the owner (casting per the 2026-11-29 recast; the nameless reference is already approved).
3. After sign-off: views 4–8 ($0.90) → first frames FF-B2 … FF-B6 ($0.90) → 07 shot mode on every FF (rings, scale, wardrobe self-check first, per the MJ4U-133 summary).
4. Clips in story order, HB1 first (cheapest, proves light physics and the panel on-model): 3 takes each, one variable changed per retry; self-check §2.7 on ≥5 full-res frames per clip with the scale measured at the last used frame; mark each clip's usable window → 07 shot mode (Gate C).
5. Handoff to 06: accepted assets named by shot_id, windows, the still-move parameters (`shotlist.md` § Still moves), the caption-band recommendation, known risks.
