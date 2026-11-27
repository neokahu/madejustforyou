# K10 clips · batch 1 (2026-11-26)
Model: Seedance 2.0 Fast image-to-video (Atlas), 720p, 9:16, audio off; first frame = the 07-passed frame (i2v takes no extra refs; identity carried by the frame). Media: `products/MJ4U-133-family-wood-ornament/ads/MJ4U-133-C0/<K>/clips/` (gitignored, Drive). Self-check by 05 on 6 sampled frames per take + full-size crops at the risk points; **07 shot mode still owed**. Windows are seconds of the take. Prompt-guard note: the Atlas tool nests `prompt` inside `params`, so the PreToolUse guard does not see it; prompts were written to the method by hand (Shot 1, one move, constraint naming the failure mode). Locked plates (move added in post) = ACK-OPENMOVE per BRIEF ruling 8.
B1B and B5 = STILL+MOVE (no video, per shotlist).

| shot | take | verdict | usable in–out | cost | notes |
|---|---|---|---|---|---|
| B1A | v1 | **KEEP** | 0.0–2.0 | $0.78 | locked (post push-in 100→106 %); box lowers vertically into the tissue from frame 0, settles ≈1.5 s; flaps static; two hands, 5 fingers; placeholder face clear of fingers |
| B7 | v1 | **KEEP** | 0.3–3.0 (2.7 s) | $0.78 | locked (post drift 3 %); Grace turns into Daniel, hug reads by ≈1.3 s; both look down to Mochi; Mochi stays seated, front paws on the rug, head up (crop-checked 1.0/2.5/4.0 s); no ornament in frame (composited in post) |
Batch total K10: $1.56

## Batch 2 (rows added 2026-11-26 from the cost ledger + 07-CLIPS.md; no new generation)
| shot | take | verdict | usable in–out | cost | notes |
|---|---|---|---|---|---|
| B2 (FF t3) | v1 | **KEEP (07 PASS)** | 0.75–3.05 (2.3 s) | $0.63 | `K10/clips/K10-B2-t3-v1.mp4`, Seedance 2.0 Fast i2v 720p 9:16, 4.04 s; Atlas id 09b2acd65bea4953b9b967565f664c17 |
| B3 (FF t4) | v1 | **KEEP (07 PASS, S3)** | 0.00–2.10 | $0.63 | `K10/clips/K10-B3-t4-v1.mp4`, 4.04 s; id fe78500e2ca047aca98a97e864bda234; S3 Daniel's open grin |
| B4 (FF t4) | v1 | **KEEP (07 PASS, S3)** | 1.00–3.60 | $0.63 | `K10/clips/K10-B4-t4-v1.mp4`, 4.04 s; id 5d252ff6dc5e43978f0fe5fb009d6971; never use before 1.00 (hinged lid grows 0–0.95 s); holds rather than lifts (optional re-take $0.63, owner's call) |
| B6 (FF t3) | v1 | **KEEP (07 PASS)** | 1.25–3.85 (2.6 s) | $0.63 | `K10/clips/K10-B6-t3-v1.mp4`, 4.04 s; id 6f9e05ffcdfc4b7ca257289c2b0e171e |
Batch 2 total K10: $2.50 · K10 clips total: $4.06

## Scale re-take round (2026-11-26, owner rough-cut ruling: same generated design all video, true 5 in; budget $3–4, cap $5). Role 05
First frames: NBP Edit 2k (Atlas), refs = scene + K10 render (front) + turntable 34L (+34R/hands/SCALE-palm for B5). Video: **Seedance 2.0 Fast Reference-to-Video** (not i2v), 720p 9:16, audio off; refs = scale-guide first frame (image 1) + render + 34L + 34R + `refs/K10-SCALE-branch.jpeg` + cast (G1, D1, M2). Free-prompt scale words alone failed (NBP kept the ornament at 1.5–2.3× head), so the B6/B7 video refs and B1B's still came from a **scale-guide**: the render pasted with PIL at the measured target width (old ornament patched out), then re-rendered by the model. No render is pasted in any delivered frame/clip. Scale measured by 05 on full-res frames; 07 still owed.

| shot | file (products/.../MJ4U-133-C0/K10/) | type | verdict (05 self-check) | window | measured scale | cost |
|---|---|---|---|---|---|---|
| B6 ff | first-frames/K10-B6-ff-s1.jpg | NBP edit | FAIL (ornament 366 px vs head ≈250 px = 1.46×) | — | — | $0.14 |
| B6 ff | first-frames/K10-B6-ff-s2.png | NBP edit of guide | FAIL (model regrew it ≈1.6×) | — | — | $0.14 |
| B6 | clips/K10-B6-r2v-v1.mp4 | R2V 4 s, push-in | REJECT: ornament turns edge-on ≈1.5–2.0 s; ratio grows 1.0→1.35× face (push-in); Grace looks to camera at end | — | — | $0.63 |
| B6 | **clips/K10-B6-r2v-v2.mp4** | R2V 4 s, slow lateral track | **KEEP** | 0.40–3.00 | ornament 83–85 px vs face ≈75 px / head ≈90 px at 720w = ≈0.95× head, stable ±3 % over 0.25/1.5/3.0/3.9 s; face-on throughout | $0.63 |
| B7 ff | first-frames/K10-B7-ff-s1.png | NBP edit of t4 | FAIL (ornament ≈1.5× head; Grace's pose changed) | — | — | $0.14 |
| B7 ff | first-frames/K10-B7-ff-s2.jpg | NBP edit of guide | FAIL (regrew ≈3×) | — | — | $0.14 |
| B7 | **clips/K10-B7-r2v-v1.mp4** | R2V 5 s, slow lateral track | **KEEP** | 1.75–4.45 | ornament ≈50 px vs Grace head ≈60 px at 720w = ≈0.83× head (≈5 in), stable 0.5–4.5 s; design reads only as shape (3 hatted figures + 2026) at this size | $0.78 |
| B1B | first-frames/K10-B1B-ff-s1.jpg | NBP edit | FAIL (ornament 2.2× bauble) | — | — | $0.14 |
| B1B | **first-frames/K10-B1B-ff-s2.jpg** | NBP edit of guide | **KEEP, still + move** | n/a (2.0 s in edit) | ornament 523 px vs bauble 311 px = 1.68× (≈5.0 in for a 7.5 cm bauble) | $0.14 |
| B5 | **first-frames/K10-B5-ff-s1.png** | NBP multi-ref (G6b hand, 34R, render, SCALE-palm) | **KEEP, still + move** | n/a (3.2 s in edit) | ornament 1024 px vs knuckle width ≈640 px = 1.6× palm (≈5.3 in) | $0.14 |
Round total: $3.01 (7 images $0.98 + 3 R2V clips $2.03), all 10 calls in media-cost-ledger.csv.

## Stills → clips (2026-11-26, role 05; owner rule "no stills except the end card"; cap $8.00 shared with K04 1B/B2/B3/B4; 07 shot mode still owed)
Method as the scale round: **Seedance 2.0 Fast Reference-to-Video**, 720p, 9:16, audio off, bitrate high. Ref 1: B1B = `first-frames/K10-B1B-ff-s2.jpg` as is (already 1.68× bauble); B5 = 1100×1956 crop of `K10-B5-ff-s1.png` (ornament ≈92 % of width, scratchpad only). Other refs: `_render-white.jpg`, `turntable/K10/K10-34left|34right.jpg`, `refs/K10-SCALE-branch.jpeg` / `K10-SCALE-palm.png`, G1 + D1 (B1B) / G6b hands (B5). No render pasted in any delivered frame. Guard passed.

| shot | take | file (`products/.../MJ4U-133-C0/K10/clips/`) | cost | verdict | clean window | measured scale (3 times) | design / names | defects |
|---|---|---|---|---|---|---|---|---|
| B1B | v1 (4 s, lateral track R) | **K10-B1B-r2v-v1.mp4** | $0.63 | **KEEP → 07** | **0.05–2.25 (2.20 s)**; ornament leaves frame left from ≈2.3 | ornament 458 / 485 / 463 px at 0.10 / 1.10 / 2.20 (±3 %); at 2.20 bauble 274 px → **1.69× bauble ≈ 5 in** | figures, hats, Corgi, tab, 2026 match render; names ≈40 px, soft ("Dunlel"/"Muchi" at 1080 crop) | `[S2]` window 2.20 s < 2.5 asked (plays 2.00 s at 1.0×). `[S3]` names soft/garbled at ≈40 px (shotlist expects them unreadable at this size). Grace leans on Daniel's shoulder, smiles; Daniel turns to her ✓; Grace red / Daniel green Fair Isle ✓; ornament sways, faces camera, no spin |
| B5 | v1 (7 s, push-in toward fingertips) | **K10-B5-r2v-v1.mp4** | $1.09 | **KEEP → 07** | **0.05–6.80 (6.75 s)** whole ornament in frame (left edge cut from ≈6.9) | ornament 676 / 940 / 982 px at 0.50 / 3.60 / 6.70 (camera pushes in); vs hand: ≈1.5 palm widths at 0.5 (≈5.0–5.4 in); from ≈3 s her fingers lift toward the lens and read larger, ornament ≈1.2 palm (≈4.1–4.6 in apparent, low edge of band; 07 to confirm) | **Daniel, Grace, Mochi, 2026 exact**; names 75 / 69 / 65 px at 3.6, **77 / 74 / 69 px at 6.7** (Daniel ≥75 from ≈3.6; Grace/Mochi max ≈74/69: the design's names are ≈7 % of ornament width, so ≥75 px for all three needs the ornament wider than the frame) | gold ring on her ring finger ✓, red Fair Isle cuff ✓, thumb on the wood edge ✓; tab = render |

Round total K10: **$1.72** (2 calls). K04 + K10 this round: **$7.95** of the $8.00 cap.
