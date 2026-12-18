# MJ4U-ROSE-K10 · asset plan and budget (role 05, O4)

> 2026-12-18 · planning pass. Prices: `../PRODUCT-LOCK.md` §6 (live 2026-12-18): NBP 2K **$0.0085** · Seedream 5.5 **$0.034** · Seedance 2.5 nova 1080p **$0.042/s** · Kling 4.0 on PlenxAI (gon) 11 cr/s ≈ $0.031/s (comparison only). Takes are maximums. Clip length 4 s for windows ≤ 3.4 s, else 5 s (⚑ 4 s unproven on nova: +$0.04 per 4 s clip if only 5 s exists, +$0.24 on first takes).

## Route
All K10 clips on **PlenxAI Seedance 2.5 nova 1080p** (route lock); BOTSD sd25hd for the whole ad if nova fails. The slow dance has no routing row: the 5a test decides. If Seedance fails it and Kling wins the comparison, the Producer decides whether all of K10 moves to Kling (route lock).

## Per shot

| shot | window (s) | source type | move (where made) | routed model · words (frame / clip) | frames (max) | clips (max) | cost (max) |
|---|---|---|---|---|---|---|---|
| HA | 2.80 | GEN-VIDEO | edit push 1.00-1.06 (held, POV) | NBP · nova 4 s · 195 / 125 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| HB | 2.80 | GEN-VIDEO | **generated push-in #027** | NBP · nova 4 s · 190 / 124 ACK-LENGTH | 2 | 2 | $0.017 + $0.336 |
| 2 | 3.20 | GEN-VIDEO (flashback, no product) | locked + edit shake | NBP · nova 4 s · 170 / 70 ACK-OPENMOVE | 2 | 2 | $0.017 + $0.336 |
| 3a | 2.60 | GEN-VIDEO (FF = edit of FF-2) | locked, match cut #042 | NBP edit · nova 4 s · 150 / 120 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 3b | 3.80 | GEN-VIDEO | edit push 1.00-1.05 (held, walking) | NBP · nova 5 s · 190 / 135 ACK-LENGTH, ACK-OPENMOVE | 2 | 2 | $0.017 + $0.42 |
| 4 | 3.60 | STILL+MOVE of `ART-K10` | edit push 1.00-1.15 | none | — | — | $0 |
| 4b | 3.40 | GEN-VIDEO | edit push 1.00-1.06 (held) | NBP · nova 4 s · 195 / 130 ACK-LENGTH, ACK-OPENMOVE | 2 | 2 | $0.017 + $0.336 |
| 5a | 3.80 | GEN-VIDEO · **TEST SHOT** | **generated arc #030 15°** | NBP + Seedream relight · nova 5 s · 195 / 107 ACK-LENGTH | 2 + 1 | 3 | $0.051 + $0.63 |
| 5b | 3.60 | GEN-VIDEO | **generated arc #030**, motion-matched | NBP · nova 5 s · 190 / 107 ACK-LENGTH | 2 | 2 | $0.017 + $0.42 |
| 5c | 2.80 | GEN-VIDEO | edit push 1.00-1.05 | NBP · nova 4 s · 180 / 105 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 5d | 2.40 | GEN-VIDEO first + last frame | edit push 1.00-1.05 | NBP + NBP edit · nova F+L 5 s · 185, 65 / 107 ACK-LENGTH, ACK-OPENMOVE | 4 | 1 (+1) | $0.034 + $0.21 (+$0.21) |
| 6 | 3.00 | end card from `ART-K10` | edit push | none | — | — | $0 |

Seconds drawn, planned: 4+8+8+4+10+8+15+10+4+5 = **76 s**; with every reserve: 97 s.

## Budget lines

| line | items | cost |
|---|---|---|
| **Gate B references (separate line)** | P-UNLIT-K10 ×2, P-TISSUE-K10 ×2, C1 V1-3, C3 V1-3, C4 V1-3, C1y V1, PLATE-YOUNG-DADS, LOC-HALL, LOC-KIT (17 NBP = $0.145) · SC-HELD (2 NBP + 2 Seedream = $0.085) · SC-STAND (1 Seedream $0.034) · retake reserve (6 NBP + 1 Seedream $0.085) | **$0.35** |
| Shared product refs (one sixth, PRODUCT-LOCK §5) | | $0.07 |
| Views after Gate B | C1 V4-V6, C1y V2, C3 V4, C4 V4, LOC-BR10 + 1 retake = 8 NBP | $0.07 |
| First frames | 11 frames × 2 NBP ($0.19) + 4 Seedream relight passes ($0.14) | $0.32 |
| Video, planned takes | 76 s × $0.042 | $3.19 |
| **K10 planned total** | | **$4.00** |
| Video reserve (only if used) | 21 s × $0.042 | $0.88 |
| **K10 ceiling** | | **$4.88** |
| Contingent: Kling comparison on the 5a test | 5 s × 11 cr, only with the Producer's yes | $0.15 |

**Share of the $40 cap:** planned $4.00 = **10.0 %**; ceiling $4.88 = 12.2 % (with the contingent 12.6 %). K10 is the most expensive of the three (heaviest cast, three dance clips).

## Order of work (after Gate B sign-off)
1. **Test first: K10-5a** (FF-5a → 07 → CLIP-5a, up to 3 tries, then the Kling comparison only with a yes). Report to the Producer; HB, 2, 5b and 5c wait on it.
2. Views after Gate B → 07.
3. First frames: FF-2 first (FF-3a is an edit of it), then the rest → side-by-side dome-vs-head sheet for HA, 3a, 3b, 4b → 07.
4. Clips: 5b → 3b → 4b → 2 → 3a → HB → HA → 5c → 5d (after the K09-3 switch-on test).
5. Hand-off to 06: windows, edit moves, the match-cut alignment (2 → 3a), the flashback grade, frame-1 pack, risks.

Every paid call is logged in `marketing/facebook-ads/media-cost-ledger.csv` the same minute.
