# MJ4U-ROSE-K04 · asset plan and budget (role 05, O4)

> 2026-12-18 · planning pass. Prices: `../PRODUCT-LOCK.md` §6 (checked live on PlenxAI 2026-12-18): image NBP 2K **$0.0085** · Seedream 5.5 **$0.034** · video Seedance 2.5 nova 1080p **$0.042/s** (15 cr/s) · BOTSD sd25hd fallback ≈ the same per second. Takes are maximums; a shot stops at its first take that passes the §2.7 self-check.
> Clip length: 4 s where the edit window is ≤ 3.2 s, else 5 s. ⚑ The 4 s length is not yet proven on nova (the K02 director's orbit plan also assumes it); if nova only takes 5 s, add $0.04 per 4 s clip (+$0.29 on first takes).

## Route (route lock)
Every K04 clip on **one route: PlenxAI Seedance 2.5 nova 1080p** (12-05 platform rule; also the routing-table model for the two generated moves, 5a push-through and 5c arc). Frames on Nano Banana Pro 2K, Seedream 5.5 for the relight pass and the size-card placements. If nova is down: BOTSD sd25hd for the whole ad. If 5c fails all 3 tries, 05 stops and asks the Producer (no silent route switch).

## Per shot

| shot | window (s) | source type | move (where made) | routed model · words (frame / clip) | frames (max) | clips (max) | cost (max) |
|---|---|---|---|---|---|---|---|
| HA | 2.80 | GEN-VIDEO | edit push 1.00-1.06 (held) | NBP · nova 4 s · 190 / 125 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1 reserve) | $0.017 + $0.168 (+$0.168) |
| HB | 2.80 | GEN-VIDEO | edit push 1.00-1.06 (boxed, held) | NBP · nova 4 s · 175 / 115 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 2a | 2.70 | GEN-VIDEO | locked #175 (standoff) | NBP · nova 4 s · 180 / 110 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 2b | 2.50 | GEN-VIDEO | edit drift #025 4 % (held, walking) | NBP · nova 4 s · 175 / 108 ACK-LENGTH, ACK-OPENMOVE | 2 | 2 | $0.017 + $0.336 |
| 3 | 3.00 | GEN-VIDEO | edit push 1.00-1.06 (held, close) | NBP · nova 4 s · 195 / 125 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 4 | 3.60 | STILL+MOVE of `ART-K04` | edit push 1.00-1.15 | no generator | — | — | $0 |
| 4b | 3.00 | GEN-VIDEO | edit push 1.00-1.06 (held, hand-over) | NBP · nova 4 s · 185 / 125 ACK-LENGTH, ACK-OPENMOVE | 2 | 2 | $0.017 + $0.336 |
| 5a | 3.80 | GEN-VIDEO | **generated push-through #027** | NBP · nova 5 s · 185 / 100 | 2 | 2 | $0.017 + $0.42 |
| 5b | 4.00 | GEN-VIDEO first + last frame | edit push 1.00-1.06 | NBP + NBP edit · nova F+L 5 s · 185, 70 / 107 ACK-LENGTH, ACK-OPENMOVE | 4 | 2 | $0.034 + $0.42 |
| 5c | 3.40 | GEN-VIDEO · **TEST SHOT** | **generated arc #030 15°** | NBP + Seedream relight · nova 5 s · 200 / 124 ACK-LENGTH | 2 + 1 | 3 | $0.051 + $0.63 |
| 5d | 3.20 | GEN-VIDEO | edit push 1.00-1.05 | NBP · nova 4 s · 185 / 119 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 6 | 3.00 | STILL+MOVE of `ART-K04` (06 round standard) | edit push | none | — | — | $0 |
| thumbnail | — | frame of shot 4 | — | none | — | — | $0 |

Seconds drawn, planned: 4+4+4+8+4+8+10+10+15+4 = **71 s**; with every reserve take: 91 s.

## Budget lines

| line | items | cost |
|---|---|---|
| **Gate B references (separate line)** | P-UNLIT-K04 ×2, C1 V1-3, C2 V1-3, LOC-LR, LOC-BR (10 NBP = $0.085) · SC-HELD (2 NBP + 2 Seedream = $0.085) · SC-STAND (1 Seedream $0.034) · SC-BOX (1 NBP + 1 Seedream $0.043) · retake reserve (5 NBP + 1 Seedream $0.077) | **$0.32** |
| Shared product refs (one sixth of PRODUCT-LOCK §5) | P-UNLIT, P-34L/R orbits, colour variants | $0.07 |
| Views after Gate B | C1 V4-V6, C2 V4-V5 + 1 retake = 6 NBP | $0.05 |
| First frames | 11 frames × 2 takes NBP ($0.19) + 4 Seedream relight passes ($0.14) | $0.32 |
| Video, planned takes | 71 s × $0.042 | $2.98 |
| **K04 planned total** | | **$3.74** |
| Video reserve (only if a reserve take is needed) | 20 s × $0.042 | $0.84 |
| **K04 ceiling** | | **$4.58** |

**Share of the $40 production cap (12 ads):** planned $3.74 = **9.4 %**; ceiling $4.58 = 11.5 %. Even share per concept is $6.67, so K04 leaves $2.09-2.93 headroom for the round.

## Order of work (after Gate B sign-off)
1. **Test first:** FF-5c → 07 → CLIP-5c (up to 3 tries, one variable each). Report to the Producer before anything else in K04 is generated. (It needs Gate B: Nina, Tom, SC-STAND, P-NF-K04.)
2. Views after Gate B → self-check → 07.
3. Remaining first frames (hook frames first, then body) → side-by-side dome-vs-head sheet across every held frame → 07 shot mode. No clip before 07 passes its frame.
4. Clips, hardest first: 4b → 2b → 5a → 5b (after the K09-3 method test) → HA → HB → 3 → 2a → 5d. Each judged on ≥ 5 full-res frames; usable window marked.
5. Hand-off to 06: verified windows, edit-move parameters (shotlist), shot 4 plate crop once `ART-K04` is measured, frame-1 pack, risks (05-NOTES).

Every paid call is logged in `marketing/facebook-ads/media-cost-ledger.csv` the same minute.
