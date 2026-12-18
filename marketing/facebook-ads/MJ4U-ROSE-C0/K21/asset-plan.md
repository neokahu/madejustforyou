# MJ4U-ROSE-K21 · asset plan and budget (role 05, O4)

> 2026-12-18 · planning pass. Prices (CLAUDE.md 2026-12-05 stack, PlenxAI pack ≈ $0.0028/credit): **Nano Banana Pro 2K 3 cr ≈ $0.0085** · Seedream 5.5 (fallback / red-box placement) ≈ $0.034 · **Seedance 2.5 nova 1080p 15 cr/s ≈ $0.042/s**, min 4 s · BOTSD sd25hd if nova fails, same ≈ $0.042/s. Takes listed are the maximum drawn; a shot stops at its first take that passes the §2.7 self-check, so real spend should land under these lines.

## Route (route lock)
Every K21 clip runs on one route: Seedance 2.5 on PlenxAI nova (fallback BOTSD sd25hd for the whole ad, not per shot). Frames on Nano Banana Pro; Seedream only for the SC-STAND placement and as the fallback when a frame fails twice on Nano Banana Pro. First + last frame mode on HA, HB, 3b, 5a (dome handled or the light changes).

## Per shot

| shot | window (s) | source type | reuse / new | stills (max) | clip (max) | gen s | cost (max) |
|---|---|---|---|---|---|---|---|
| HA | 2.80 | GEN-VIDEO FLF (fallback edit-built from the same stills) | new | FF-HA-A, FF-HA-B × 2 = 4 | 2 × 4 s | 8 | $0.034 + $0.34 |
| HB | 2.80 | GEN-VIDEO FLF | new | FF-HB, LF-HB × 2 = 4 | 2 × 4 s | 8 | $0.034 + $0.34 |
| 2 | 4.20 | GEN-VIDEO i2v | new | FF-2 × 2 | 1 × 5 s (+1 reserve) | 5 (10) | $0.017 + $0.21 (+$0.21) |
| 3a | 3.00 | GEN-VIDEO i2v | new | FF-3a × 2 | 2 × 5 s | 10 | $0.017 + $0.42 |
| 3b | 2.20 | GEN-VIDEO FLF · **test shot** | new | FF-3b, LF-3b × 2 = 4 | 2 × 4 s | 8 | $0.034 + $0.34 |
| 4a | 2.00 | STILL+MOVE real photo · conditional on Q-P3 | reuse P-HERO / owner photo | — | — | — | $0 |
| 4b | 3.80 (5.80 fallback) | STILL+MOVE real photo | reuse P-HERO | — | — | — | $0 |
| 5a | 2.40 | GEN-VIDEO FLF | new | FF-5a, LF-5a × 2 = 4 | 2 × 4 s | 8 | $0.034 + $0.34 |
| 5b | 3.20 | GEN-VIDEO i2v | new | FF-5b × 2 | 1 × 5 s (+1 reserve) | 5 (10) | $0.017 + $0.21 (+$0.21) |
| 5c | 5.80 | GEN-VIDEO i2v (pull-back) | new | FF-5c × 2 | 2 × 7 s | 14 | $0.017 + $0.59 |
| 5d | 2.60 | STILL+MOVE (generated still) | new | ST-5d × 2 | — | — | $0.017 |
| 6 | 3.00 | real photo plate, edit move | reuse P-HERO | — | — | — | $0 |
| thumbnail | — | frame from 5c | reuse | — | — | — | $0 |

Video seconds drawn at most: 8 + 8 + 5 + 10 + 8 + 8 + 5 + 14 = **66 s** (+ 10 s reserve on 2 and 5b). One-take floor: 38 s ≈ $1.60.

## Budget lines

| line | items | cost |
|---|---|---|
| **Gate B references (separate line)** | 10 Nano Banana Pro + 1-2 Seedream + 3 retakes (`refs/REFS-PLAN.md` §4) | **$0.19** |
| SC-BOX-K21 (after Q-P2) | 1 plate + 1 Seedream placement | $0.04 |
| Shared product refs, K21's sixth | `PRODUCT-LOCK.md` §5 ($0.40 / 6) | $0.07 |
| Views after Gate B | C1 V4-V9 (6) + C2 V4-V10 (7) = 13 + 2 retakes = 15 × $0.0085 | $0.13 |
| First/last frames and stills | 26 Nano Banana Pro (table) + 4 Seedream fallbacks | $0.22 + $0.14 = $0.36 |
| Video clips | 66 s × $0.042 | $2.77 |
| Video reserve | 10 s (2, 5b) | $0.42 |
| Real-artwork shots, end card, thumbnail, card text, plate layout | edit only | $0 |
| **K21 total (max, incl. Gate B)** | | **$3.98** |
| K21 expected (first-pass keeps on half the 2-take shots) | | ≈ $2.9 |

**Share of the $40 production cap:** $3.98 = 10.0 % (an even share is $6.67 per concept). Combined with K02 and K01 (`../K02/asset-plan.md`, `../K01/asset-plan.md`): see the K01 file's round line.

## Order of work
0. **Test shot first (prove-one-shot rule):** after Gate B, K21-3b alone (FF-3b, LF-3b, two FLF clips, ≈ $0.38). Nothing else in any ROSE concept is generated until it passes 07 and the owner has seen it (`05-NOTES.md` T1). Its result fixes the lock wording, the FLF mode and the size band for the round.
1. Views after Gate B → self-check → 07.
2. Frames in story order (one continuity sheet per location), size-band check side by side across every dome frame → 07 shot mode. **No video before 07 passes the frame.**
3. Clips, hardest first (HB and 5a only after K09-3 has proved the switch-on method, `../PRODUCT-LOCK.md` §9.5): 5a (light onset) → HB → HA (time-lapse) → 3a (push-through) → 5c (pull-back) → 2 → 5b. Each judged on ≥ 5 full-res frames with its usable window marked.
4. Hand-off to 06: verified windows, accepted assets named by shot_id, card-text plate + position (HA), the 4b/6 plate layout and push parameters, the frame-1 pack, known risks.

Every paid call is logged in `marketing/facebook-ads/media-cost-ledger.csv` the same minute.
