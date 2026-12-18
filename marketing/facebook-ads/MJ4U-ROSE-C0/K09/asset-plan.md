# MJ4U-ROSE-K09 · asset plan and budget (role 05, O4)

> 2026-12-18 · planning pass. Prices: `../PRODUCT-LOCK.md` §6 (live 2026-12-18): NBP 2K **$0.0085** · Seedream 5.5 **$0.034** · Seedance 2.5 nova 1080p **$0.042/s**. Takes are maximums. Clip length 4 s for windows ≤ 3.2 s, else 5 s (⚑ 4 s unproven on nova: +$0.04 per 4 s clip if only 5 s exists, +$0.20 on first takes).

## Route
All K09 clips on **PlenxAI Seedance 2.5 nova 1080p** (route lock); BOTSD sd25hd for the whole ad if nova fails. The lamp never moves and is never held, so K09 is the lowest-risk product build of the three; the risks are the Holographic colour and the switch-on light change.

## Per shot

| shot | window (s) | source type | move (where made) | routed model · words (frame / clip) | frames (max) | clips (max) | cost (max) |
|---|---|---|---|---|---|---|---|
| HA | 2.80 | GEN-VIDEO | edit push 1.00-1.08 (close product) | NBP · nova 4 s · 185 / 118 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| HB | 2.80 | GEN-VIDEO | edit push 1.00-1.08 (close product) | NBP · nova 4 s · 170 / 115 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 2a | 2.60 | GEN-VIDEO | locked #175 | NBP · nova 4 s · 190 / 120 ACK-LENGTH, ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 2b | 3.60 | GEN-VIDEO | locked #175 | NBP · nova 5 s · 180 / 97 ACK-OPENMOVE | 2 | 2 | $0.017 + $0.42 |
| 3 | 3.40 | GEN-VIDEO first + last frame · **TEST SHOT** | edit push 1.00-1.06 | NBP + NBP edit · nova F+L 5 s · 190, 70 / 123 ACK-LENGTH, ACK-OPENMOVE | 4 | 3 | $0.034 + $0.63 |
| 4 | 3.80 | STILL+MOVE of `ART-K09` | edit push 1.00-1.15 | no generator | — | — | $0 |
| 4b | 3.60 | GEN-VIDEO | **generated push-through #027** | NBP · nova 5 s · 175 / 100 | 2 | 1 (+1) | $0.017 + $0.21 (+$0.21) |
| 5a | 3.80 | GEN-VIDEO first + last frame | edit push 1.00-1.06 | NBP + NBP edit · nova F+L 5 s · 190, 65 / 106 ACK-LENGTH, ACK-OPENMOVE | 4 | 2 | $0.034 + $0.42 |
| 5b | 2.40 | STILL+MOVE + edit-built text | edit pan #025 | NBP still · 165 | 2 | — | $0.017 |
| 5c | 2.00 | GEN-VIDEO | locked #175 | NBP · nova 4 s · 170 / 100 ACK-OPENMOVE | 2 | 1 (+1) | $0.017 + $0.168 (+$0.168) |
| 5d | 4.00 | GEN-VIDEO | **generated push-in #027** | NBP · nova 5 s · 185 / 121 ACK-LENGTH | 2 | 2 | $0.017 + $0.42 |
| 6 | 3.00 | end card from `ART-K09` | edit push | none | — | — | $0 |

Seconds drawn, planned: 4+4+4+10+15+5+10+4+10 = **66 s**; with every reserve: 87 s.

## Budget lines

| line | items | cost |
|---|---|---|
| **Gate B references (separate line)** | P-UNLIT-K09 ×2, C1 V1-3, C2 V1-3, LOC-BR9 (9 NBP = $0.077) · SC-STAND-K09 (1 Seedream $0.034) · retake reserve (3 NBP + 1 Seedream $0.060) | **$0.17** |
| Shared product refs (one sixth, PRODUCT-LOCK §5) | | $0.07 |
| Views after Gate B | C1 V4-V7, C2 V4-V6 + 1 retake = 8 NBP | $0.07 |
| First frames and stills | 12 frames × 2 NBP ($0.20) + 4 Seedream relight passes ($0.14) | $0.34 |
| Video, planned takes | 66 s × $0.042 | $2.77 |
| **K09 planned total** | | **$3.42** |
| Video reserve (only if used) | 21 s × $0.042 | $0.88 |
| **K09 ceiling** | | **$4.30** |
| Contingent: K09 Holographic angle views | only if 07 sees the rose colour drift at the 30° nightstand angle: 2 orbit clips × 4 s on nova | $0.34 |

**Share of the $40 cap:** planned $3.42 = **8.6 %**; ceiling $4.30 = 10.8 % (with the contingent 11.6 %).

## Order of work (after Gate B sign-off)
1. **Test first: K09-3** (FF-3 → FF-3-LIT → 07 → CLIP-3, up to 3 tries). Report to the Producer: it decides the switch-on method for K04-5b, K09-5a, K10-5d and the other director's switch-on shots.
2. Views after Gate B → 07.
3. First frames, hooks first → side-by-side dome-vs-head and rose-colour sheet across every frame → 07.
4. Clips: 5a → 5d → 2b → 4b → HA → HB → 2a → 5c. ST-5b and its text plates with the frames.
5. Hand-off to 06: windows, edit moves, the 5b text plates with positions, frame-1 pack, risks.

Every paid call is logged in `marketing/facebook-ads/media-cost-ledger.csv` the same minute.
