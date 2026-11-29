# MJ4U-003-K09 · asset plan and budget (role 05, O4) · planning pass

> 2026-11-29. Prices at the owner stack in the Producer brief: stills $0.09/image · video main route $0.04/s at 768p · second route $0.038/s · last-resort route $0.156/s. The main route also charges **$0.02 per reference beyond 5** in a reference-guided call (`MJ4U-133-C0/H3-KIE-TEST-2026-11-27.md`). Nothing was generated in this pass; $0.00 spent.

## 1. Per shot: reuse vs new, source, takes

| shot | ads | source_type | reuse / new | first frame (stills) | clip takes × generated length | refs per clip |
|---|---|---|---|---|---|---|
| S1A | H33 only | GEN-VIDEO | new | 2 | 3 × 5 s | 5 |
| S1B | H36 only | GEN-VIDEO | new | 2 | 3 × 5 s | 5 |
| S2 | both (byte-identical) | GEN-VIDEO | new | 1 | 2 × 4 s | 4 |
| S3 | both | GEN-VIDEO (best-of-N, hands) | new | 1 | 3 × 4 s | 6 |
| S4 | both | GEN-VIDEO (best-of-N, hands) | new | 1 | 3 × 4 s | 5 (6 optional) |
| S5 | both | STILL+MOVE, real export | **reuse** `designs/K09.png` | 0 | 0 | — |
| S6 | both | GEN-VIDEO | new | 2 | 3 × 5 s | 6 |
| S7 | both | GEN-VIDEO (best-of-N, hands + hanger) | new | 1 | 3 × 5 s | 6 |
| S8 | both | GEN-VIDEO | new | 2 | 3 × 5 s | 6 |
| S9 | both | MOTION-GFX end card (06, round-wide) | **reuse** `designs/K09.png` | 0 | 0 | — |
| THUMB | both | real export crop | **reuse** | 0 | 0 | — |
| **total** | | | | **12 stills** | **23 clips, 107 s** | |

Byte-identical reuse: S2–S9 are one set of files used in both ads (E13); log it in the scene ledger as deliberate test-control reuse when the ads ship.

## 2. Cost

### Gate B references (separate line, as asked)

| item | images | cost |
|---|---|---|
| Grandpa, Lily, Max views 1–3 | 9 | $0.81 |
| P-iso (local name fill + mask, $0), P-34L, P-34R | 2 | $0.18 |
| SCALE-hands, SCALE-window | 2 | $0.18 |
| **Gate B planned** | **13** | **$1.17** |
| Gate B re-take reserve | 3 | $0.27 |
| **Gate B with reserve** | 16 | **$1.44** |

### Production after Gate B

| item | qty | unit | cost |
|---|---|---|---|
| Views 4–8 (3 people × 5) | 15 images | $0.09 | $1.35 |
| Props + locations (gift W1, W2, lead, living room, car) | 5 images | $0.09 | $0.45 |
| First frames (S1A 2, S1B 2, S2 1, S3 1, S4 1, S6 2, S7 1, S8 2) | 12 images | $0.09 | $1.08 |
| Video clips, main route, 768p | 107 s | $0.04/s | $4.28 |
| Extra-reference charge (6-ref calls: S3, S6, S7, S8 × 3 takes; S4 optional) | up to 15 calls | $0.02 | $0.30 |
| **Production planned** | | | **$7.46** |
| Re-take reserve: 3 stills + 2 clips × 4 s | | | $0.59 |
| **Production with reserve** | | | **$8.05** |

### Concept total

| | planned | with reserves |
|---|---|---|
| Gate B | $1.17 | $1.44 |
| Production | $7.46 | $8.05 |
| **K09 total** | **$8.63** | **$9.49** |
| Share of the $80 production cap | 10.8 % | 11.9 % |

Within the ≈ $10 per-concept target, retakes included. S5, S9 and the thumbnail cost $0 (real export).

**If the whole ad has to move route** (route lock: one route per ad): on the second route the 107 s cost $4.07 (−$0.21); on the last-resort route $16.69 (+$12.41, which would break the target: the Producer decides before any switch).
**If K09 is picked as a route pair:** a second build of the same 7 clips per ad on the pair route, 1 take each at generated length (S1A or S1B + S2–S8 = 32 s generated for one ad) ≈ $4.99 at $0.156/s, or ≈ $1.22 at $0.038/s. Producer's call (BRIEF Gate 0 ruling 5).

## 3. Order of work and stop points

1. **Gate B batch (13 paid images + P-iso made locally):** GR-1 → GR-2/3 → LI-1 → LI-2/3 → MX-1 → MX-2/3 → P-iso → P-34L/R → SCALE-hands → SCALE-window. → 07 shot mode → owner sign-off. **Stop.**
2. Views 4–8, props, locations (20 images). → 07.
3. First frames (12) → 05 self-check (rings, scale, wardrobe, caption zone; MJ4U-133 recurring defects) → 07. **No clip before its first frame passes.**
4. Clips, hooks first (S1A, S1B), then S4 and S7 (highest hand risk), then the rest. Self-check §2.7 on ≥ 5 full-res frames per clip; mark the verified in/out window; scale measured across the window. → 07.
5. S5 move, thumbnail crop: 06 builds from the parameters in `shotlist.md` §2; 05 checks the name ≥ 100 px on ≥ 5 frames.
6. Running ledger of every paid call in `marketing/facebook-ads/media-cost-ledger.csv`.

## 4. Risks that drive the take counts

| risk | shots | guard |
|---|---|---|
| Generated panel drifts off-model (pricked ears, other breed, invented lettering in the name area) | all GEN | product refs + W1/W2 paper hide the name; reject, never patch (E39, E41, E42) |
| Panel oversize in hands or the window | S1A, S3, S4, S6, S7, S8 | scale plate in every call; 07 measures across the used window, reject > 20 % over |
| Hands: extra fingers, pass-through, rings appearing | S1B, S3, S4, S6, S7 | best-of-3; bare ring fingers on the must-not-change list |
| Open laugh: teeth and jaw morph | S6 | 3 takes; fallback in `05-NOTES.md` Q4 |
| Free-hanging spin, invented back | S7, S8 | panel held to the glass (S7) or resting flat against it (S8) |
| Child identity or age drift | S1B, S3, S6, S7, S8 | front views in every call |
| Sun and colour light implausible, or projected letters | S6, S7, S8 | E43 check on 5 frames; reject |
