# K03 · asset plan and budget (role 05, planning pass, 2026-11-29)

Prices (owner stack, Producer brief): still $0.09 per image (2K) · video main route $0.04/s at 768p · second route $0.038/s · last-resort route $0.156/s. Video drafts and finals are the same 768p generation (no separate low-res draft pass; 06 upscales keepers), so every take is billed once.

## Per shot
| shot | source | reuse / new | image first frames / stills (takes) | video (s × takes) | notes |
|---|---|---|---|---|---|
| 1A (arm A) | GEN-VIDEO from first frame + product refs | new | FF-1A × 3 | 5 s × 1 (+2 retakes) | highest-risk hand action (paper tear) |
| 1B (arm B) | GEN-VIDEO from first frame + refs | new | FF-1B × 3 | 5 s × 1 (+1) | emotional face |
| S2 (shared) | GEN-VIDEO from first frame + refs | new; byte-identical in both ads (logged test-control reuse) | FF-S2 × 3 | 5 s × 1 (+1) | sets LOC-L1 |
| B3 | GEN-VIDEO from first frame + refs | new | FF-B3 × 2 | 4 s × 1 (+1) | faces not shown |
| B4 | GEN-VIDEO from first frame + refs | new | FF-B4 × 2 | 4 s × 1 (+1) | names cropped out by framing |
| B4b | STILL+MOVE | new still from D1–D4 refs | STILL-B4b × 2 | 0 | panel-free shot |
| B5 | STILL+MOVE of the real export | **reuse** `designs/K03.png` | 0 | 0 | crop/move spec in shotlist |
| B6a | STILL+MOVE (council fix 3) | new | STILL-B6a × 3 | 0 | sets LOC-L2 |
| B6b | GEN-VIDEO from first frame (fallback still+move) | new | FF-B6b × 2 | 4 s × 1 (+1) | free-hanging panel risk |
| B6c | STILL+MOVE (council fix 3) | new | STILL-B6c × 3 | 0 | the peak |
| B7 | MOTION-GFX over the real export | **reuse** `designs/K03.png` | 0 | 0 | 06 owns the shared end-card treatment |

Totals: 23 planned first frames / stills, 6 video clips (27 s first takes), 4 shots with no generation at all (B5, B7 and the two council stills reuse nothing but cost only their still).

## Cost

| Line | Count | Ceiling $ | Floor $ (no retakes) |
|---|---|---|---|
| **Gate B references** (people views 1–3, 4 dog snapshots, product ¾ views and 2 scale plates; P-CUT local) | 31 images (24 + 7 retakes) | **2.79** | 2.16 |
| Later views used by K03 (C1 V4–V7, C2 V4–V6, C3 V4/V6, C4 V4/V6) | 13 images (11 + 2) | 1.17 | 0.99 |
| First frames and stills (23 planned takes + 4 after-07 retakes) | 27 images | 2.43 | 2.07 |
| Video, main route: 27 s first takes + 32 s retakes | 59 s × $0.04 | 2.36 | 1.08 |
| **Production after Gate B** | | **5.96** | 4.14 |
| **Concept total incl. Gate B** | | **8.75** | **6.30** |
| Share of the $80 production cap | | **10.9 %** | 7.9 % |

Target was ≈$10 or less per concept including retakes: **met at the ceiling ($8.75).**

**Conditional lines (not in the total):**
- **Route pair**, only if the Producer picks a K03 ad as one of the 2 pairs: the same 6 clips on the second route, 27 s × $0.038 = $1.03, plus one retake on each hook clip (15 s, $0.57) ≈ **$1.60**. Stills and refs are shared, so nothing else is re-made.
- **Last-resort route**, only if a clip fails twice on the main route: $0.62 (4 s) or $0.78 (5 s) per clip. Using it breaks the one-route lock for that ad, so it needs a Producer decision, not just money.
- Extra reference images on a video call: none of the K03 video briefs passes more than 4 refs, so no surcharge is expected.

## Order of work
1. Gate B set (see `refs/REFS-PLAN.md`): C1–C4 views 1–3 → P-CUT → P-34L/R → P-SP2 → P-SP1 → D1–D4. → 07 shot mode → owner. **Stop here until signed.**
2. Later views (13 images).
3. L1: FF-S2 → FF-1B → FF-1A → FF-B4 → FF-B3; STILL-B4b. L2: STILL-B6a → FF-B6b → STILL-B6c. → 07 shot mode on every frame (scale measured against the plate, rings, wardrobe, names).
4. Clips from accepted frames only, hook clips first (S2, 1B, 1A), then B3, B4, B6b. → self-check §2.7 on ≥5 full-res frames, verified windows marked → 07 shot mode.
5. Hand-off to 06: shot list with verified windows, refs/, assets named by shot_id, B5/B7 move parameters, the frame-1 pack, thumbnail plan, known risks (05-NOTES).

Every paid image and clip goes on the media cost ledger (`marketing/facebook-ads/media-cost-ledger.csv`) under test `MJ4U-003-C0`, concept K03.
