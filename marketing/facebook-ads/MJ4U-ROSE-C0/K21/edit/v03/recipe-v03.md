# MJ4U-ROSE-C0 · K21 · build recipe (role 06) · v03

Cell `MJ4U-ROSE_C0_K21X1` · 2026-12-20 · QA status: **PENDING (07)**.
v03 = v02 (07 PASS 2026-12-18, `K21/qa/QA-FINAL.md`) with **only the real-photo parts** rebuilt from the owner's full-resolution photo `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/designs/K21.png` (2048 × 2048, lit, sha256 a92398fad15d; same design as the old 654 px `P-HERO`: note "I met you / I liked you / I love you / I'm keeping you", "Forever Yours", "William & Sophia"). No generation.
v01 and v02 are immutable and stay on disk. Their exact rebuild records are in `K21/edit/v01/` and `K21/edit/v02/` (build script, recipe json, sidecars, self-checks, `recipe-v0N.md`). To rebuild an old version, copy its folder's files back into `K21/edit/` (the script resolves paths from `edit/`).
Rebuild v03: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K21/edit/build_k21.py prep` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe (exact numbers): `K21/edit/k21-recipe.json` (version v03); real-photo layouts in `build_k21.py` (`PHOTO_SHOTS`, `EC`, `EC45`); 4:5 overrides `k21-recipe.reframe45-overrides.json`; caption zones `k21-recipe.caption-zones.json`; 4:5 plan `k21-recipe.reframe45.json`. Self-check data: `K21/edit/selfcheck-916.json`, `selfcheck-45.json`.
Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet) + ffmpeg / libx264. The MJ4U-133 edit kit `rough.py`, MJ4U-003 `caption_zones.py`, `music_bed.py`, `reframe_45.py`, and the wrapper `K21/edit/build_k21.py`. Deterministic: no random input.

## Deliverables (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/cuts/`)

| Ad key | File | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_v03` (arm A, built first) | `MJ4U-ROSE_C0_K21X1-H17_E0_916_v03.mp4` | 098f59f7021780004c6217cdbb7da8e6d8a7ed562ac6699e186c5db997ad337c |
| | `MJ4U-ROSE_C0_K21X1-H17_E0_45_v03.mp4` | f3e9d2ddd5da0c3b91677d2487424a96b49fee42115932974d98869305fe2023 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_v03` (arm B) | `MJ4U-ROSE_C0_K21X1-H19_E0_916_v03.mp4` | 7cd06fe2dbe98d656f9192b4e602f1da496a5aa3101244825da763da1fbccbf9 |
| | `MJ4U-ROSE_C0_K21X1-H19_E0_45_v03.mp4` | b8695b5f697a5b8a6fe966a72e590ec25dd7710ccc36565a5442df27546f0359 |

Contact sheets (index only):
- `…_916_v03_contact.jpg`: first and last frame, every cut ±1 frame, every caption on and off.
- `…_45_v03-contact.jpg`: one frame per second.

## What changed from v02, and why

| Item | v02 | v03 | Measured result |
|---|---|---|---|
| Source of the real artwork | `refs/product/P-HERO.png`, 654 × 784 store screenshot, shown at 1.28-1.65× (upscaled) | `designs/K21.png`, 2048 × 2048 owner photo. Every real-photo frame is rendered from the photo per frame at 2× and LANCZOS-downscaled once; never above 1.0 output px per photo px | No upscale in any shot (max 1.00 in 4a, 0.56 / 0.66 in 4b, 0.43 / 0.51 on the end card) |
| 12.20-14.20 (2.00 s) | 4b1: the whole lamp, wide, 1.28× | **4a craft macro restored** (script beat 4a, shot list K21-4a). Photo crop x 360-1680, y 712-1492: gold leaves, fairy-light strand, the printed couple, both dome edges. No lettering in frame (crop runs from 17 px under the note to 13 px above "FOREVER"). 1.00 out px per photo px. Lateral pan right 65 px (6 % of the width), linear. Plate y 470-1250 | C3 stays LOWER for its whole card (box 1318-1508): 0 face px and 0 product px on 4a; its only "face" hits are still the 3b hand false positive (10.92-12.17 s), as in v02. 4:5 uses the same clip, window y0 285 (plate 4:5 y 185-965, low card from 1030) |
| 14.20-18.00 (3.80 s) | 4b2: P-HERO crop y 135-784, 1000 px wide, names y ≈1347-1378 (in Meta's bottom 35 %) | **4b**: photo crop y 352-2048 (note, couple, "Forever Yours", names), **full width** (1080 px, 0.527 out px per photo px). Push 1.00→1.06 linear about the names, held at y 1236. Plate top 514→470, under the C4 TOP box (ends 464). The note starts 66 photo px under the plate top, feather 18 px, so the first line is fully opaque (v02 faded it) | Names **213→227 px** wide, bottom **y 1234** (Meta bottom 35 % starts at 1248). C4 TOP clear (0 face, 0 product px). 4:5: own clip, 1276 px wide (0.623→0.660), names **255→271 px**, bottom 4:5 y 1178 (bottom 10 % starts at 1215), plate top 4:5 326→275 under the TOP box (ends 264) |
| End card 32.00-35.00 | P-HERO 889 px wide (1.36×) about the plate centre; names y ≈1500-1530 (in bottom 35 %) | Whole photo 840 px wide (0.410→0.435), push 1.00→1.06 linear about the names, held at y 1236. Dome top 548→506 (logo pill ends 488). Top feather 10 px (the dome is 44 photo px under the photo's edge). Text, logo, pill, timing: v02's | Names **166→176 px**, bottom y 1234. 4:5: 990 px wide (0.483→0.512), names **196→208 px**, bottom 4:5 y 1186; dome top 377→328 (pill ends 312) |
| Segment names | 4b1, 4b2 | 4a, 4b (the script's own beat names) | |
| Shot lengths | 2.80 · 4.20 · 3.00 · 2.20 · 2.00 · 3.80 · 2.40 · 3.20 · 4.04 · 4.36 · 3.00 | unchanged | |

Everything else is v02's: clips, in/out points, moves, grades, captions (text, timing, zones), the hook card text, music and mix.
**Proof:** decoded frames v02 vs v03 differ only on f293-f431 (4a, 4b) and f768-f839 (end card): 211 of 840 frames, in all four files. Decoded audio is identical to v02 in all four files.

### Why 4a fits without breaking v02's QA fixes
- **Length:** the script places 4a at 12.20-14.20 and 4b at 14.20-18.00, exactly v02's 4b1/4b2 slots. 4a replaces 4b1, so every shot length is unchanged (2-5 s, no two neighbours equal).
- **One band per card:** C3 (10.40-13.625) stays LOWER across 3b and 4a. The 4a plate ends at y 1250, above the card.
- **Card over the shot that shows it:** the script puts "more than a rose:" over the lift and the macro, and "both their names" over the names. C3 now runs over 3b and 4a, C4 over 4b.
- **Cost:** the whole-lamp wide shot (v02 4b1) is gone, so the names are first legible at **14.21 s** (f341), not 12.21 s. That is the script's own promise time (Q3, "core at 14.20 s"), inside the 15 s backstop.
- Product truth: the macro is the real photo, not generated, and shows no lettering. The real artwork still appears only in 4a, 4b and the end card.

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd` for every clip; frames PlenxAI Nano Banana Pro 2K)

| Seg | Ad time | Source (sha256 12) | In → out (src s) | 9:16 edit move | 4:5 window y0 |
|---|---|---|---|---|---|
| HA (A) | 0.00-2.80 | `K21/gatec/clips/CLIP-HA-r2.mp4` (c9269669174e) | 1.20 → 4.00 | push 1.06→1.11 anchored (312,1920). Grade gain (1.08, 0.96, 0.80), gamma 1.12, sat 1.10. Edit-built card text overlay | 300 |
| HB (B) | 0.00-2.80 | `CLIP-HB-r5.mp4` (1b1b9db47674) | 0.45 → 3.25 | push 1.00→1.06 about (480,1050) | 180 |
| 2 | 2.80-7.00 | `CLIP-2-r3.mp4` (80d5fccbe1eb) | 0.80 → 5.00 | none | 75 |
| 3a | 7.00-10.00 | `CLIP-3a-t2.mp4` (497ccf7cc0ae) | 0.00 → 3.00 | push 1.00→1.06 about (240,1100) | 210 (override) |
| 3b | 10.00-12.20 | `CLIP-3b-two-t1.mp4` (8d9dc1524c4d) | 1.60 → 3.80 | push 1.05→1.08 anchored (540,1920) | 225 |
| **4a** | 12.20-14.20 | real photo `designs/K21.png` (a92398fad15d) → `cuts/_prep/K21-4a-plate-v03.mkv` (98cb8e30cd48, 48 frames) | crop x 360-1680, y 712-1492 | baked in the clip: 1.00 out px per photo px, c_src (625,390) on (540→475, 860), linear pan right 65 px; plate y 470-1250 over a blurred, 40 %-dimmed enlargement of the photo (blur 34, panned with it); feather 36 | 285, same clip |
| **4b** | 14.20-18.00 | `K21.png` → `_prep/K21-4b-plate-v03.mkv` (1f66d9f09e25, 91 frames) | crop x 0-2048, y 352-2048 | baked: 1080 px wide, push 1.00→1.06 linear about crop (1021.5,1370) = names bottom on (540,1236); feather 18 | 285, own clip `_prep/K21-4b-plate-45-v03.mkv` (469c9d973512): 1276 px wide, names bottom on canvas (540,1465) = 4:5 y 1180 |
| 5a | 18.00-20.40 | `CLIP-5a-r3.mp4` (8dbcaae20e33) | 1.50 → 3.90 | push 1.00→1.04 about (730,720) | 285 |
| 5b | 20.40-23.60 | `CLIP-5b-r2.mp4` (f35e3a9539ae) | 0.80 → 4.00 | static 9 % crop anchored (860,1920), no added motion | 300, no crop (override) |
| 5c | 23.60-27.64 | `CLIP-5c-t1.mp4` (cdc2ea8c4f6b) | 1.96 → 6.00 | none (generated pull-back) | 180 |
| 5d | 27.64-32.00 | still `gatec/frames/ST-5d-r2.png` (3ccc8bf53b12) | 4.36 s | push 1.00→1.06 centre, linear | 255 |
| **6** end card | 32.00-35.00 | `K21.png` + `library/brand/logo/lockup-horizontal.png` (c4bef758e30b) → `_prep/endcard_ROSE-K21_5ac5093a78_1080x1920_24fps.mkv` (1299b1f2e068) | 3.00 s | whole photo 840 px wide, names bottom (1021.5,1722) on (540,1236), push 1.00→1.06 linear, 2× render, feather (36, 10, 36, 36). "Personalize yours" 76 px at y 322, logo pill at y 438 | native 4:5 `endcard_ROSE-K21_86f6c664c3_1080x1350_24fps.mkv` (044e3fac7471): 990 px wide, names bottom on (540,1188), text y 150, logo y 262 |

Photo landmarks (photo px, measured on a 20 px grid): dome top y 44 · note y 418-695, x 760-1300 · printed couple y 790-1500 · "Forever Yours" y 1505-1650 · names y 1663-1722, x 815-1228 (413 px) · base bottom y 2000.
Names legible on 91 frames (4b) + 72 frames (end card) per ad and format. 4a shows no lettering.
The edit-built card text in hook A ("Sophia, / Happy / Valentine's, / W.", Bradley Hand Bold, `_prep/HA-card-text.png` c53067f7d124) is unchanged.

## Captions (house style: Arial Bold 76 px, white, 10 px black outline, soft shadow; sheet = `K21/script.md`)

| Card | On-off (s) | 9:16 | 4:5 |
|---|---|---|---|
| H-A By Friday, only one / rose still stood. | 0.20-3.20 | LOWER, clear | LOWER |
| H-B William finally found / a rose that stays. | 0.20-3.20 | LOWER, clear | LOWER, centre 1125 |
| C1 But for years, William's / roses died by Friday. | 3.20-6.70 | LOWER, clear | LOWER |
| C2 So this year, he wanted / one that stayed. | 7.20-10.40 | LOWER, clear | LOWER, centre 1125 |
| C3 What he found held / more than a rose: | 10.40-13.625 (over 3b and **4a**) | LOWER (forced: 3b hand false positive; 0 hits on 4a) | LOWER, centre 1125 (same flag as v02, 95282 px², all on 3b) |
| C4 the two of them, with / both their names. | 14.40-17.625 | TOP, clear | TOP, clear |
| C5 Sophia switched it on / and pulled him close. | 18.20-21.60 | LOWER, clear | LOWER, centre 1125 |
| C6 This time, Friday came / and the rose stayed. | 27.84-31.04 | LOWER, clear | LOWER |

Unchanged from v02. Every card keeps one band for its whole time on screen. All text is verbatim. README §2a: all cards pass (max 2.49 w/s, max 13.4 cps, every 8-word card ≥3.14 s, 2 lines, ≤8 words). Gaps: 0 · 0.50 · 0 · 0.79 · 0.58 · 6.25.

## Music (unchanged from v01)
- AI-generated: Google Lyria 3.5 text-to-music via AtlasCloud (paid API account), model `google/lyria-3.5/text-to-music`, prediction **219b4d2eb89f477ca06de7535d081d4c**, seed 214021, $0.11 (ledger 2026-12-18T17:22:49).
- Raw file: `_MUSIC/ROSE-lyria.mp3` (97dfd14b…).
- Phrase-matched splice: 0-29.35 s + 54.00 s-end, 0.6 s qsin crossfade, no time-stretch → `_MUSIC/ROSE-lyria-splice.wav` (b9e81120…). The exact prompt and ffmpeg command are in `edit/v01/recipe-v01.md`.
- `music_bed.py`: 35.0 s from offset 0, 50 ms fade-in, 1.5 s fade-out, two-pass loudnorm to −16 LUFS / −1.5 dBTP.
- Licence: AI output from a paid API account, owner ruling 2026-12-18. Licence ID = the prediction id.

## Render settings (unchanged)
- 1080×1920 and 1080×1350. The clip sources are 1080 px, so there is no upscale to 1440. The real-photo shots could go higher now, but the deliverable stays 1080 to match the clips.
- 24 fps CFR. H.264 High, yuv420p, bt709 tv range, x264 CQP 18 preset slow, GOP 24 closed, no B-frames, forced IDR at every cut and caption change, square pixels, progressive.
- AAC 192 kb/s, 48 kHz, stereo. No edit list, faststart. 840 frames. Frame 0 held 63 ms (AAC priming, no edit list; 07 S3, carried).
- Real-photo clips: ffv1 rgb24 lossless intermediates in `cuts/_prep/`, rendered by `build_k21.py prep`.

## Self-check (measured on the encoded files)

| Check | A 9:16 | B 9:16 | A 4:5 | B 4:5 |
|---|---|---|---|---|
| spec | 1080×1920 h264 High yuv420p 24/1, sar 1:1, progressive | same | 1080×1350, same | same |
| frames | 840 ✓ | 840 ✓ | 840 ✓ | 840 ✓ |
| audio | AAC 2ch 48 kHz 192 kb/s | same | same | same |
| loudness | −15.9 LUFS, TP −3.6 dBTP ✓ | same | same | same |
| edit list / black / freeze | none / none / none | same | same | same |
| cuts (kit scdet, threshold 12) | 9 of 10 found, 0 extra; 4a→4b (f341) scores 8.48 | same | **10 of 10**, 0 extra | 10 of 10, 0 extra |
| cut score at every planned cut (threshold 0) | lowest f341 8.48; highest non-cut 2.40 (3.5×) | 8.48 / 2.25 (3.8×) | 12.03 / 3.62 | 12.03 / 3.97 |
| repeated frames inside clip segments (incl. 4a, 4b) | 0 | 0 | 0 | 0 |
| frame diff A vs B | 77 frames, f0-f76 (hook window + the hook card's last frame), 0 after | | 77, f0-f76 | |
| frame diff v02 vs v03 | f293-f431 + f768-f839 only (211 frames); audio identical | same | same | same |
| still-shot motion (smallest / mean step, mean abs luma, 270 px wide) | 4a 1.40 / 1.56 · 4b 0.29 / 0.43 · end 0.30 / 0.34 | | 4a 1.89 / 2.10 · 4b 0.51 / 0.70 · end 0.48 / 0.54 | |
| names width (px, start→end of push) | 4b 213→227 · end card 166→176 | same | 4b 255→271 · end card 196→208 | same |
| names bottom (Meta 9:16 bottom 35 % = y 1248; 4:5 bottom 10 % = y 1215) | 4b y 1234 · end card y 1234 | same | 4b y 1178 · end card y 1186 | same |
| motion gate (motion_qa.py, report only) | hook3 4.20, motion 5.07, cuts/s 0.26, onsets/s 0.29, static 33 % | 4.55 / 5.10 / 0.26 / 0.29 / 33 % | 4.79 / 5.91 / 0.29 / 0.37 / 14 % | 5.04 / 5.93 / 0.29 / 0.37 / 14 % |

Notes:
- The only "missing" cut is 4a→4b in 9:16. Both are warm close framings of the same photo, so the colour-based detector scores 8.5, still 3.5× above any non-cut frame and a clean hard cut by eye. In 4:5 it is detected.
- Every move in the changed shots is linear and moving on its first and last frame. No step is below 0.05.
- Motion gate (report only): 9:16 static share rose from 27 % to 33 %, because the 4b and end-card pushes are slower in luma terms at 128 px (the photo sits smaller on screen). 4:5 fell from 26 % to 14 %. hook3 is unchanged (the hook is v02's).

## Open for 07 / the owner
1. **Promise time moves from 12.21 s to 14.21 s.** Restoring 4a removes the whole-lamp wide shot that showed the names early. 14.2 s is the script's own timing, inside the 15 s backstop. If the owner prefers the names earlier, swap 4a and 4b (a script change, back to 04).
2. **4a shows the printed couple** (between the note and "Forever Yours"; the only lettering-free region of the photo that is wide enough at native resolution). So the couple appears in 4a, then again with the names in 4b. The rose itself carries the note across its middle, so a rose-only macro would be a 1080 × 370 strip.
3. **9:16 4b and end-card lamp size.** Keeping the names out of Meta's bottom 35 % (and the note and dome clear of the caption band and logo pill) fixes the scale: in 9:16 the lamp is ≈505 px wide in 4b and ≈390-415 px on the end card (v02 end card ≈490 px, names in the bottom zone). 4:5 has room and is larger.
4. Carried, unchanged: the real photo is lit before Sophia's switch-on (05-NOTES N4); C6 on 5d departs from the caption sheet timing (04 to confirm); 4:5 cards on shot 2 touch the lowest wilted roses; Sophia's hair tone shift at 5a→5b (S3); no `MJ4U-ROSE-C0/CRITERIA.md` (MJ4U-003 C0 sheet used); real-time phone playback, muted then unmuted, is still to do.
5. Registry: four v03 rows added to `products/_registry/ad-creatives.csv` (qa_status PENDING). Not done by 06 per the caller: Sheet re-push, media backup, commit.
