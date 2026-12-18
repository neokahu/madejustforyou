# MJ4U-ROSE-C0 · K21 · build recipe (role 06) · v02

Cell `MJ4U-ROSE_C0_K21X1` · 2026-12-18 · QA status: **PENDING (07)**.
v02 answers 07 final QA on v01 (`K21/qa/QA-FINAL.md`: FAIL, 4 × S2). v01 is immutable and stays on disk. Its exact rebuild record is in `K21/edit/v01/` (build script, recipe json, sidecars, `recipe-v01.md`).
Rebuild v02: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K21/edit/build_k21.py prep` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe (exact numbers): `K21/edit/k21-recipe.json` (version v02), 4:5 overrides `k21-recipe.reframe45-overrides.json`, caption zones `k21-recipe.caption-zones.json`, 4:5 plan `k21-recipe.reframe45.json`. Self-check data: `K21/edit/selfcheck-916.json`, `selfcheck-45.json`.
Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet) + ffmpeg 9.1 / libx264. The MJ4U-133 edit kit `rough.py`, MJ4U-003 `caption_zones.py`, `music_bed.py`, `reframe_45.py`, and the wrapper `K21/edit/build_k21.py`. `realism_pass.py` is not used (the owner rejected the edit-side realism pass, 2026-12-03).
v01 was rebuilt from its recipe with 840 of 840 frames identical. v02 uses the same deterministic path (no random input).

## Deliverables (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/cuts/`)

| Ad key | File | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_v02` (arm A, built first) | `MJ4U-ROSE_C0_K21X1-H17_E0_916_v02.mp4` | 40b5d0536544423e0a3e8bcb1035061bd07880dc468edda76020189bbd384db5 |
| | `MJ4U-ROSE_C0_K21X1-H17_E0_45_v02.mp4` | e956319f9dd24341ae43633560fc96215c6af78d3ef4658b788bbf18b78828d9 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_v02` (arm B) | `MJ4U-ROSE_C0_K21X1-H19_E0_916_v02.mp4` | 315b80cc83537a0772a11c48a78e35621cec7185177036793ebdef66fd918b8c |
| | `MJ4U-ROSE_C0_K21X1-H19_E0_45_v02.mp4` | d8b43f0dfa664d65f46d20a760a706154cb5ed8082544f8bc4cb0b01e81ea83f |

Contact sheets (index only):
- `…_916_v02_contact.jpg`: first and last frame, every cut ±1 frame, every caption on and off.
- `…_45_v02-contact.jpg`: one frame per second.

## What changed from v01, and why

| 07 item | v02 change | Measured result |
|---|---|---|
| S2 E65: C6 on William's face and the dome top (5c) | **C6 moved onto 5d: 27.84-31.04** (3.20 s, 2.50 w/s, 13.4 cps). It comes on 0.20 s after the 5c→5d cut and goes off 0.96 s before the end card. 5d shows the lit dome alone where the vase stood, which is the picture of "the rose stayed". The three ordered options were measured on 5c and none works. (a) Re-timing: TOP is clear only between src ≈1.1 s (the dome top leaves the strip) and ≈1.6-2.0 s (William's head enters), under 1 s against the 3.14 s minimum. (b) A static crop: a bottom-anchored crop lifts the dome base clear of LOWER only from src ≈4.3 s at 1.2× (≈3.4 s at 1.35×, which cuts his head off). A right-anchored crop that pushes his head out of the text crops Sophia's face. (c) Moving the window: the geometry is the same on every frame of the pull-back. | caption_zones on 5d: LOWER **clear** (0 face px, 0 dome px); TOP is also clear. 4:5: LOWER clear. |
| S2 E61: C3 changed band at 12.20 | **C3 stays LOWER 10.40-13.625.** The real-photo beat is now two shots, and 4b1 (wide) is laid out with the plate above the LOWER band (plate y 270-1277 → 241-1288 at the 1.04 push). | 0 dome px. Its only "face" hits are YuNet false positives on William's hands in 3b (eyes and mouth clear, checked by eye). The TOP alternative covers Sophia's eyes. |
| S2 E61: C5 changed band at 20.40 | **C5 stays LOWER 18.20-21.60.** The new 5a keeper (CLIP-5a-r3, medium shot) has a clear lower third. | caption_zones: LOWER **clear** across 5a and 5b. |
| S2 E34: 4b 5.79 s, 5c 5.83 s | **4b split** into 4b1 12.20-14.20 (2.00 s, wide plate, push 1.00→1.04) and 4b2 14.20-18.00 (3.80 s, closer crop of the same photo on the note lines, couple and names, push 1.00→1.08 on the names). Both are the real photo only. **5c trimmed** to 23.60-27.64 (4.04 s, src 1.96-6.00, the pull-back from the dome to the couple). **5d held** at 27.64-32.00 (4.36 s, was 2.60). | Non-hook shots: 4.20 · 3.00 · 2.20 · 2.00 · 3.80 · 2.40 · 3.20 · 4.04 · 4.36 · 3.00. All 2-5 s, no two neighbours equal. |
| New keepers (CLIPS-MANIFEST) | 2 = `CLIP-2-r3` 0.80→5.00 (wilted roses held over the bin under C1). 5a = `CLIP-5a-r3` 1.50→3.90 (identity fix, medium). 5c stays `CLIP-5c-t1`. | |
| Hook A band | Hook A is now LOWER for the whole card: an HA push anchored on the bottom edge (1.06→1.11) lifts the dome base clear. In v01 it was TOP, and on the new shot 2 the TOP strip meets both faces. | 9:16 LOWER **clear** (0/0) |
| S3: C2 on the dome base 10.00-10.21 | 3b push now anchored on the bottom edge (1.05→1.08), which lifts the dome base from y≈1293 to ≤1262. | 9:16 C2 LOWER **clear** (0 dome px) |
| S3: 4:5 C3 and H19 cards touching the dome base | Low card (centre 1125, box ≈1030-1220) for hook B (HB, 2), C2 (3a, 3b), C3 (3b, 4b1) and C5 (5a, 5b). | Judged by eye on the 4:5 frames. Dome bases clear. |
| S3: end-card push stepping (f837) | The end card is rendered at 2× and downscaled, with a sub-pixel affine plate and a linear push. The 5d still push is also linear now. | Smallest frame-to-frame step (mean abs luma): end card **0.689** in 9:16 and **0.592** in 4:5 (v01: 0.044). 5d 0.368 / 0.394. 4b1 0.151 / 0.190. 4b2 0.171 / 0.125. No step below 0.05. |
| S3: C6 re-timed against the sheet | C6 now 27.84-31.04 (see above). | |

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd` for every clip; frames PlenxAI Nano Banana Pro 2K)

| Seg | Ad time | Source (sha256 12) | In → out (src s) | 9:16 edit move | 4:5 window y0 |
|---|---|---|---|---|---|
| HA (A) | 0.00-2.80 | `K21/gatec/clips/CLIP-HA-r2.mp4` (c9269669174e) | 1.20 → 4.00 | push 1.06→1.11 anchored (312,1920). Grade gain (1.08, 0.96, 0.80), gamma 1.12, sat 1.10. Edit-built card text overlay | 300 |
| HB (B) | 0.00-2.80 | `CLIP-HB-r5.mp4` (1b1b9db47674) | 0.45 → 3.25 | push 1.00→1.06 about (480,1050) | 180 |
| 2 | 2.80-7.00 | `CLIP-2-r3.mp4` (80d5fccbe1eb) | 0.80 → 5.00 | none | 75 |
| 3a | 7.00-10.00 | `CLIP-3a-t2.mp4` (497ccf7cc0ae) | 0.00 → 3.00 | push 1.00→1.06 about (240,1100) | 210 (override) |
| 3b | 10.00-12.20 | `CLIP-3b-two-t1.mp4` (8d9dc1524c4d) | 1.60 → 3.80 | push 1.05→1.08 anchored (540,1920) | 225 |
| 4b1 | 12.20-14.20 | real photo `refs/product/P-HERO.png` (d8209428184e) on `cuts/_prep/K21-4b1-plate-2x.png` (d0c89b82e457): fg 840 px (1.28×), plate y 270-1277 | still | push 1.00→1.04 about (540,1000) | own canvas `K21-4b1-plate-45-2x.png` (f45760ebee62), y0 285, push 1.04 about (540,1100) |
| 4b2 | 14.20-18.00 | P-HERO crop y 135-784 on `K21-4b2-plate-2x.png` (345f4c1ffb9e): fg 1000 px (1.53×), plate y 560-1552, names y ≈1347-1378 | still | push 1.00→1.08 about the names (540,1362); plate top 560→496 | own canvas `K21-4b2-plate-45-2x.png` (eabcf4179a5c), y0 285, push 1.06 about the plate top (540,575) |
| 5a | 18.00-20.40 | `CLIP-5a-r3.mp4` (8dbcaae20e33) | 1.50 → 3.90 | push 1.00→1.04 about (730,720) | 285 |
| 5b | 20.40-23.60 | `CLIP-5b-r2.mp4` (f35e3a9539ae) | 0.80 → 4.00 | static 9% crop anchored (860,1920), no added motion | 300, no crop (override) |
| 5c | 23.60-27.64 | `CLIP-5c-t1.mp4` (cdc2ea8c4f6b) | 1.96 → 6.00 | none (generated pull-back) | 180 |
| 5d | 27.64-32.00 | still `gatec/frames/ST-5d-r2.png` (3ccc8bf53b12) | 4.36 s | push 1.00→1.06 centre, linear | 255 |
| 6 end card | 32.00-35.00 | P-HERO + `library/brand/logo/lockup-horizontal.png` (c4bef758e30b) | 3.00 s | plate fg 889 at (540,1093), push 1.00→1.06 linear, 2× render. "Personalize yours" 76 px at y 322, logo pill at y 438 | native 4:5: plate fg 734 at (540,770), text y 150, logo y 262 |

4a (craft macro) still does not run: the only photo is 654 px wide. The real artwork appears only in 4b1, 4b2 and the end card. Names are legible on 91 frames (4b2) + 72 frames (end card) per ad. 4b1 shows them small (whole lamp), with the names first readable at 12.21 s.
The edit-built card text in hook A ("Sophia, / Happy / Valentine's, / W.", Bradley Hand Bold, `_prep/HA-card-text.png` c53067f7d124) is unchanged. The body's cards stay blank because both arms share the body.

## Captions (house style: Arial Bold 76 px, white, 10 px black outline, soft shadow; sheet = `K21/script.md`)

| Card | On-off (s) | 9:16 | 4:5 |
|---|---|---|---|
| H-A By Friday, only one / rose still stood. | 0.20-3.20 | LOWER, clear | LOWER |
| H-B William finally found / a rose that stays. | 0.20-3.20 | LOWER, clear | LOWER, centre 1125 |
| C1 But for years, William's / roses died by Friday. | 3.20-6.70 | LOWER, clear | LOWER |
| C2 So this year, he wanted / one that stayed. | 7.20-10.40 | LOWER, clear | LOWER, centre 1125 |
| C3 What he found held / more than a rose: | 10.40-13.625 | LOWER (forced: hand false positive, 0 dome px) | LOWER, centre 1125 |
| C4 the two of them, with / both their names. | 14.40-17.625 | TOP, clear | TOP |
| C5 Sophia switched it on / and pulled him close. | 18.20-21.60 | LOWER, clear | LOWER, centre 1125 |
| C6 This time, Friday came / and the rose stayed. | **27.84-31.04** | LOWER, clear | LOWER |

Every card keeps one band for its whole time on screen. All text is verbatim. README §2a: max 2.49 w/s, max 13.4 cps, every 8-word card ≥3.14 s, 2 lines, ≤8 words. Gaps: 0 · 0.50 · 0 · 0.79 · 0.58 · 6.25 (wordless 5b tail and 5c peak).

## Music (unchanged from v01)
- AI-generated: Google Lyria 3.5 text-to-music via AtlasCloud (paid API account), model `google/lyria-3.5/text-to-music`, prediction **219b4d2eb89f477ca06de7535d081d4c**, seed 214021, $0.11 (ledger 2026-12-18T17:22:49).
- Raw file: `_MUSIC/ROSE-lyria.mp3` (97dfd14b…).
- Phrase-matched splice: 0-29.35 s + 54.00 s-end, 0.6 s qsin crossfade, no time-stretch → `_MUSIC/ROSE-lyria-splice.wav` (b9e81120…). The exact prompt and ffmpeg command are in `edit/v01/recipe-v01.md`.
- `music_bed.py`: 35.0 s from offset 0, 50 ms fade-in, 1.5 s fade-out, two-pass loudnorm to −16 LUFS / −1.5 dBTP.
- Licence: AI output from a paid API account, owner ruling 2026-12-18. Licence ID = the prediction id.

## Render settings
- 1080×1920 and 1080×1350. The sources are 1080 px, so there is no upscale to 1440.
- 24 fps CFR: the BOTSD clips are 24 fps motion in a 60 fps container. 0 repeated frames in any clip segment.
- H.264 High, yuv420p, bt709 tv range, x264 CQP 18 preset slow, GOP 24 closed, no B-frames, forced IDR at every cut and caption change, square pixels, progressive.
- AAC 192 kb/s, 48 kHz, stereo. No edit list, faststart. 840 frames.
- Frame 0 is held 63 ms (the 21 ms AAC priming is absorbed into the first video sample, since there is no edit list; container 35.021 s). 07 noted this as S3; Meta transcodes it away.

## Self-check (measured on the encoded files)

| Check | A 9:16 | B 9:16 | A 4:5 | B 4:5 |
|---|---|---|---|---|
| spec | 1080×1920 h264 High yuv420p 24/1, sar 1:1, progressive | same | 1080×1350, same | same |
| frames | 840 ✓ | 840 ✓ | 840 ✓ | 840 ✓ |
| audio | AAC 2ch 48 kHz 192 kb/s | same | same | same |
| loudness | −15.9 LUFS, TP −3.6 dBTP ✓ | same | same | same |
| edit list / black / freeze | none / none / none | same | same | same |
| cuts (scdet 12) | 9 of 10 found, 0 extra | same | same | same |
| cut score at every planned cut (scdet, threshold 0) | lowest = 4b1→4b2 at f341 **8.51**; highest non-cut frame 2.40 (3.6×) | 8.51 / 2.25 | 9.50 / 3.62 | 9.50 / 3.97 |
| repeated frames inside clip segments | 0 | 0 | 0 | 0 |
| frame diff A vs B | 77 frames, f0-f76 (ends 3.208 s = hook window + the hook card's last frame), 0 after | | 77, f0-f76 | |
| motion gate (motion_qa.py, report only) | hook3 4.20, motion 5.01, cuts/s 0.26 (was 0.26), onsets/s 0.29, static 27% | 4.55 / 5.04 / 0.26 / 0.29 / 27% | 4.79 / 5.66 / 0.26 / 0.37 / 26% | 5.04 / 5.69 / 0.26 / 0.37 / 26% |

The only "missing" cut is 4b1→4b2: two framings of one photo, so the kit's colour-based detector (threshold 12) scores it 8.5. That is still 3.6× above any non-cut frame and a clean hard cut by eye; see the contact sheet at f340-f342. The motion gate still misses hook3 ≥8, motion ≥6 and static ≤10% (report-only). Most of the static share is the 4b1, 4b2, 5d and end-card stills (14.2 s). For reference, the approved K09-B cut scores hook3 3.36, motion 5.99.

## Open for 07 / the owner
1. **C6 is now on 5d (27.84-31.04), not on 5c.** It remains the shot that shows the line, but the "a few nights later" jump now reads from the picture (lights out, new sleepwear, the vase gone) for 4 s before the card names it. The body runs wordless from 21.60 to 27.84. 04 may want to confirm the move.
2. **4:5 cards on shot 2** (H-A/H-B tail 2.80-3.20, C1): the low card sits over the bottom of the wilted bunch in William's hand. YuNet reads the bunch as low-confidence heads; the rose heads above it stay visible. 4:5 cannot hold both faces (y ≈100), the bunch (to y ≈1260) and a card in 1350 rows.
3. **4:5 3b:** window y0 225 trims the top of Sophia's hair, which makes the detector's "cut" 0.33. Her eyes and face are in frame.
4. Carried from v01, unchanged: the lamp is lit in the real photo before the switch-on (05-NOTES N4); the plate is narrower than BRIEF §6 (the names stay out of the bottom UI zone); there is no `MJ4U-ROSE-C0/CRITERIA.md` (MJ4U-003 C0 sheet used). The muted cold read and phone playback (07 S3 item 12) are 07's.
5. Not done by 06 per the caller: media backup and commit.
