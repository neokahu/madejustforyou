# MJ4U-133-C0 · ornament scale + design audit (07, SHOT mode, 2026-11-26)

**Why:** the owner rejected the K10 rough cut because the ornament was far too big (K10 B6 ≈10 in vs 5 in). New ruling (BRIEF § "Owner ruling 2026-11-26 — rough-cut review"): no flat render is pasted over a generated ornament, so the **generated ornament has to be the right size and match the concept's design**. The real render is allowed only in the dedicated names close-up and the end card.
**Spec (E41):** K01 = 7 in (17.8 cm). K02, K04, K06 and K13 = 5 in (12.7 cm). OK band ±20 %: K01 5.6–8.4 in, the others 4.0–6.0 in.
**Method:** frames at 1080 w (lanczos from 720p clips, or 1080-w downscales of stills), taken at window start +0.02 s, the midpoint and end −0.05 s. Measurements use a 50/100 px grid. The saved frames are in the session scratchpad `scale-audit/` (`<K>-<shot>_{s,m,e}.png`, `g_*` gridded, `tri_*` triptychs, `z_*` crops). They are not in the repo.
**References** (the depth-matched one is used first): adult palm 8.5 cm, adult thumb ≈2.0 cm, index fingertip ≈1.8 cm, adult head 15 cm (face cheek to cheek ≈14 cm), child head 13 cm (face ≈12.5 cm), iPhone 7.15 cm, 4×6 print, BIC pen 14.9 cm, A4 sheet, fir needle ≈1.9 cm (the SA1 calibration says 6.6 needles = 5 in). When the reference sits at a different depth, a ≈1.1–1.35 perspective factor is applied. **The uncertainty is about ±15 %**, so values within a few percent of the band edge are marked "borderline".
**Out of scope here** (render-only shots, allowed by the ruling): K01 B5 and B7, K02 B4 and B6, K13 B4 and B7, every end card.

## K01 (spec 7 in)

| shot | source | ref used | px ratio (orn / ref) | implied in | design match | verdict | fix | est. cost |
|---|---|---|---|---|---|---|---|---|
| H76 (arm A) | clip H76-v1 0.00–2.00 | Grandma's lower palm on the box rim (≈250 px) | 660 / 250 = 2.6 | **≈8.7 (+24 %)** | **NO.** The upper ledge shows pine trees and a snowman instead of Emma + Cooper. Only 5 figures, **no dog**. Names garbled ("Mchlal", "Fumpy"). | **RE-TAKE** | new FF + clip, two rows of 7 with the dog, sized ≈1.2 palm-pairs | $0.77 |
| H79 (arm B) | clip H79-v1 0.00–2.00 | Grandma head 225 px (box ~25 cm nearer); her hand ≈108 px | 175 / 225; 175 / 108 | **≈4.5–5.4 (−25 to −35 %)** | **NO.** A generic blob with an extra bottom bar. No readable figures and **no dog**, although the hook says "Even the dog's". | **RE-TAKE** | new FF + clip | $0.77 |
| B2 | still FF-B2-wide-t1 | Grandma head ≈80 px | n/a | n/a | **NO.** The box holds a red round "2026" disc (invented object). | **FIX-IN-EDIT** | Inpaint the disc so the box shows tissue only. The beat needs the box, not the print, and this is a retouch, not a paste. Fallback: one NBP edit. | $0 (fallback $0.14) |
| B3 | clip K01-B3-v2 1.8–4.1 | thumb width ≈85 px; the "Sarah" label is 160 px (the label is 6 % of the render width) | ornament ≈2,700 px ≈ 32 thumbs | **≈25 (×3.5)** in the clip | yes (Cooper on the upper ledge; "Cooper" and "Sarah" correct) | **FIX-IN-EDIT** | Use the still+move from **FF-B3-t2** (same framing, no finger). With no in-frame reference, the ECU makes no size claim. Do not use the v2 clip: the thumb makes it read as ≈25 in. | $0 |
| B4 | still FF-B4-t2 | Grandma head 342 px (ornament at her chest, same depth) | 711 / 342 = 2.08 | **≈12.3 (+75 %)** | yes (matches the render: two rows, names right) | **RE-TAKE** | Re-make the still with the ornament ≈1.2× her face width, in both hands | $0.14 |
| B6a | clip K01-B6a-v2 0.00–2.60 | Grandma's thumb ≈55 px (holding the ornament's edge) | 555 / 55 = 10 | ≈8.0 (+14 %) | yes (7 members in two rows, grandparents hatless, dog, 2026). S3: names garbled at 40–60 px ("Bmrd", "Frmdmy", "Gnyer"); outline ≈1.6:1 against the render's ≈1:1 | **OK** | Optional: soften the name strip, or accept it as unreadable at phone size | $0 |
| B6b | clip K01-B6b-v1 1.00–3.70 | Grandma's index fingertip on the bottom edge, 54–58 px | 675 / 54 (s); 765 / 58 (m) | **≈8.9–9.3 (+27 to +33 %)** | Mostly. **"Cooper" is printed "Gorper" and is legible** (wrong name). | **RE-TAKE** | new FF + clip, ornament ≈8–9 fingertips wide | $0.77 |

**K01: OK 1 · FIX-IN-EDIT 2 · RE-TAKE 4 · $2.45**
Note: `K01/shotlist.md` "Product size depicted" still says **5 in**, while E41 and BRIEF say 7 in. Fix this before the re-take briefs are written.

## K02 (spec 5 in)

| shot | source | ref used | px ratio | implied in | design match | verdict | fix | est. cost |
|---|---|---|---|---|---|---|---|---|
| H61 (arm A) | clip H61-v2 0.90–2.90 | kid thumb ≈37 px; index finger ≈25 px (on the box rim) | 292 / 37; 292 / 25 | ≈4.7–6.0 (≈5.3) | yes (6 on the ledge, white dog L, cat R, 2026). S3: tab right of centre | **OK** | — | $0 |
| H63 (arm B) | clip K02-H63-v2 0.30–2.30 | BIC pen 480 px; A4 sheet height 671 px (top-down, same plane) | 333 / 480; 333 / 671 | 4.1 / 5.8 → ≈5.0 | yes; tab left of centre (S3) | **OK** | — | $0 |
| B2 | clip B2-v1 0.70–3.30 | Jacob head 225–261 px (depth-corrected ×1.3) | 261–324 / 225–261 | ≈5.0–5.6 (Jacob's edge-on hands suggest more; low weight) | yes | **OK (watch)** | — | $0 |
| B3 | clip K02-B3-v4 1.40–5.60 | Jacob's thumb on the box corner ≈50 px | 342 / 50 | ≈5.4 | Partly. 6 members, dog, cat and 2026 all present. **S3:** printed Jacob has no glasses and a green sweater (render: circle glasses, jet black); stacked/layered edge (E40). Upside-down to camera because it faces Jacob (natural). | **OK** (the planned corner-pin is now dropped) | Optionally note the E40 edge for 07 at gate D | $0 |
| B5a | clip K02-B5a-v2 0.30–2.90 | Jacob head 189 px, Mary head 180 px (ornament ≈1.2 nearer) | 216 / 189 | ≈5.0–5.6 | yes | **OK** | — | $0 |
| B5b | clip K02-B5b-v2 2.00–4.00 + end-state | Jacob head in profile ≈180 px (≈19 cm) | 108 / 180 | ≈4.5 | **NO: the year is printed "2025"** (S1). It hangs at a side branch, not dead centre. **The end-state (2026 ≥0.9 s at ≈60 % width) has no source.** | **RE-TAKE** | New FF + 5 s clip: hang it centre-front and end on a push-in to the ornament at ≈60 % width so the clip itself carries the 2026 end-state | $0.92 |

**K02: OK 5 · FIX-IN-EDIT 0 · RE-TAKE 1 · $0.92**

## K04 (spec 5 in)

| shot | source | ref used | px ratio | implied in | design match | verdict | fix | est. cost |
|---|---|---|---|---|---|---|---|---|
| 1A (arm A) | clip K04-1A-v2 2.00–3.45 | Olivia's flat palm on the box rim ≈250 px; index finger ≈54 px | 660 / 250; 660 / 54 | **≈8.5–8.8 (+70 %)** | Figures, glasses, hats and Rosie match. **Names garbled and legible** ("Gramdma", "Ohia", "Rsvie"). | **RE-TAKE** | new FF + clip, ornament ≈1.5 palm widths | $0.77 |
| 1B (arm B) | **not ornament-free:** `refs/K04-1B-R-plate-v2b.jpeg` carries a generated face + PROP-young-grandpa | none (plain cream backdrop): no size claim | n/a | n/a | yes. **Circle glasses** on Grandpa, names correct at native resolution. Open S2 from Gate B: plywood edge band 2–3× too thick (E40). | **FIX-IN-EDIT** | Build the split from the plate's **own** face (drop the render warp in `k04_prep.py`); thin the edge band to ≤5 px in post | $0 |
| B2 | still K04-B2-F1-t3 + screen recording | phone 270 px (7.15 cm); 4×6 print 387 px wide | 450 / 270; 450 / 387 | 4.7 / 4.65 | yes (names legible and correct) | **OK** | — | $0 |
| B3 | still+move from K04-B4-plate-t1 (ECU on Rosie) | none in an ECU | n/a | n/a | yes. **The plate's generated names read "Grandpa, Grandma, Olivia, Rosie" correctly** | **OK** | Run on the plate's own face; no render paste needed | $0 |
| B4 | still+move K04-B4-plate-t1 | box (generated); 07-SHOT measured box ≈1.3× the ornament | n/a | plausible | yes (as above) | **OK** | Same as B3 (or the render, as the proof close-up) | $0 |
| B5a | clip K04-B5a-v2 1.00–3.20 | Grandpa's fist ≈144 px; head (ornament ≈15 cm in front) | 256 / 144; head → 4.4 | ≈4.4–5.9 (≈5) | yes | **OK** | — | $0 |
| B5b | clip K04-B5b-v1 0.20–3.50 | Grandpa's open palm under it ≈160 px; head | 150 / 160; head → 4.7 | ≈3.5–4.7 (≈4.3) | yes | **OK** (low side) | — | $0 |

**K04: OK 5 · FIX-IN-EDIT 1 · RE-TAKE 1 · $0.77**

## K06 (spec 5 in)

| shot | source | ref used | px ratio | implied in | design match | verdict | fix | est. cost |
|---|---|---|---|---|---|---|---|---|
| A-1 (arm A) | still K06-P1-t4 (own generated face) | needles 175–210 px (at 1536 w) | 1210 / ≈190 ≈ 6.4 needles | ≈5 | yes (Dad, Mom, Sofia, Mateo, names correct, 2026) | **OK** | Run on P1-t4's own face, no render | $0 |
| B-1 (arm B) | same plate, ECU of printed Mateo | — | — | ≈5 (same plate) | yes | **FIX-IN-EDIT** | The ECU needs ≈3× upscale of the 2k plate. Re-render P1-t4 at 4K, or the owner rules this ECU counts as the render close-up | $0.24 (4K) or $0 |
| 2 (ledge slide) | same plate | — | — | ≈5 | yes | **FIX-IN-EDIT** | Slide at render scale 0.667 ≈1.5× upscale of the plate; same 4K plate covers it | (in the $0.24 above) |
| 3 | clip K06-V3-v1 0.10–2.90 (reversed) | needles ≈125 px (start, widest) | 855 / 125 ≈ 6.8 needles | ≈5 | yes (names legible and correct) | **OK** | — | $0 |
| 4 (proof) | render straight-on | — | — | — | real render | **OK** (dedicated names close-up) | — | $0 |
| 5a | **F5a-plate-t1: ornament-free** | — | — | — | **no ornament source** | **RE-TAKE** | New FF + clip with the ornament hanging at Sofia's chest height, ≈2 of her palm widths (≈290 px at 1536 w). History: 6 edits never shrank it and it printed "2024"; **generate fresh (no base image)**, as P1-t4 did. | $0.77 |
| 5b | **no plate** (F5b-FF-t3 rejected) | — | — | — | **no ornament source** | **RE-TAKE** | FF from the new 5a keeper + clip (or a still+move at $0.14) | $0.77 |

**K06: OK 3 · FIX-IN-EDIT 2 · RE-TAKE 2 · $1.54 (+$0.24 optional 4K plate)**

## K13 (spec 5 in)

| shot | source | ref used | px ratio | implied in | design match | verdict | fix | est. cost |
|---|---|---|---|---|---|---|---|---|
| 1A (arm A) | clip 1A-v1 0.00–2.00 | Lily's head 225 px (ornament ≈1.1 nearer) | 243 / 225 | ≈5.0 | yes (3 ginger figures + golden dog, 2026) | **OK** | — | $0 |
| 1Ba (arm B) | still ST-1Ba-plate-t2 | — | — | — | **ornament-free.** The script needs it hanging soft above the bed. | **RE-TAKE** | still+move, ornament soft on the lowest branch, ≈ bed-width/4 | $0.14 |
| 1Bb (arm B) | still ST-1Bb-plate-t4 | — | — | — | **ornament-free** (empty branch) | **RE-TAKE** | still+move, ornament on the branch, sized against the needles (≈6.5 needles) | $0.14 |
| B2 | clip B2-v2 0.00–2.60 | Lily's face 190 px; her hand ≈85 px | 170 / 190 (depth ×1.1); 170 / 85 | ≈4.1–4.7 | yes | **OK** (low side, borderline) | — | $0 |
| B3 | clip B3-wide-v2 0.00–5.00 | Mom's face 150 px; Noah's face 160 px (beside it) | 235 / 150 (×1.18 depth); 235 / 160 | **≈6.6–7.3 (+30 to +45 %)** | Figures match, but **a stray floating "2026" sits above the ornament** (mid + end frames). The tracked render was going to cover it; that is now banned. | **RE-TAKE** | new FF + 5 s clip, ornament ≈1.2× Mom's face width in her cupped palms, nothing above it | $0.92 |
| B5 | clip B5-v1 0.00–3.00 | — | — | — | **no ornament anywhere in the clip** (the kids' hands withdraw from an empty branch) | **RE-TAKE** | new FF + clip with the ornament already hanging | $0.77 |
| B6 | FF-B6-plate-t1 (**ornament-free**); FF-B6-t3 also in the folder | Mom's head ≈130 px (t3) | 292 / 130, and the ornament hangs *behind* her | **>13** in t3 | t3 design matches, but it hangs high, not on the lowest branch | **RE-TAKE** | new FF + clip (3.9 s), ornament low over the bed at 5 in | $0.77 |

**K13: OK 2 · FIX-IN-EDIT 0 · RE-TAKE 5 · $2.74**

## Re-take list (prices from the brief: FF $0.14 · 4 s clip $0.63 · 5 s clip $0.78 · still+move $0.14)

| # | shot | what | cost |
|---|---|---|---|
| 1 | K01 H76 | FF + 4 s | $0.77 |
| 2 | K01 H79 | FF + 4 s | $0.77 |
| 3 | K01 B4 | still+move | $0.14 |
| 4 | K01 B6b | FF + 4 s | $0.77 |
| 5 | K02 B5b (+ end-state) | FF + 5 s | $0.92 |
| 6 | K04 1A | FF + 4 s | $0.77 |
| 7 | K06 5a | FF + 4 s | $0.77 |
| 8 | K06 5b | FF + 4 s | $0.77 |
| 9 | K13 1Ba | still+move | $0.14 |
| 10 | K13 1Bb | still+move | $0.14 |
| 11 | K13 B3 | FF + 5 s | $0.92 |
| 12 | K13 B5 | FF + 4 s | $0.77 |
| 13 | K13 B6 | FF + 4 s | $0.77 |
| | **Total (one keeper each)** | | **$8.42** |
| | Optional: K06 P1-t4 at 4K ($0.24); K01 B2 NBP fallback ($0.14) | | +$0.38 |

Past keeper rates on this round averaged about 2 takes per frame, so budget **≈$15–17** realistically.

## Cross-cutting findings

1. **Garbled printed names.** Where the generated ornament runs uncovered, legible garbled names are invented text: K01 H76, K01 B6b ("Gorper"), K04 1A. K01 B6a is S3. Every re-take brief needs a ≥5-frame name read at 1080 w. K04 B4-plate-t1, K06 P1-t4 and K06 V3 prove the generator *can* print them correctly.
2. **Accepted clips that relied on the cover-up.** K02 B5b ("2025"), K13 B3 (floating "2026") and K13 B5 (no ornament at all) were accepted because a render would cover them. Under the new ruling none of them stands.
3. **Brief assumption corrected.** K04 1B is **not** ornament-free: the 1B-R plate has a matching generated face. K04 B3/B4 need no render either. **K13 B5** is an extra ornament-free source not on the brief's list.
4. **Scale drift is not only upward.** K01 H79 is undersized (≈−30 %). K13 B2 and K04 B5b sit at the low edge.
5. K01 shotlist and E41 disagree on size (5 vs 7 in); the 7 in from E41/BRIEF was used here.
