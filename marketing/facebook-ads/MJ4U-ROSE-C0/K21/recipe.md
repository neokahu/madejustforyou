# MJ4U-ROSE-C0 · K21 · build recipe (role 06) · v07

Cell `MJ4U-ROSE_C0_K21X1` · 2026-12-21 · QA status: **PENDING (07)**.
v07 = v06 with ONE change: C5's text is now "So Sophia switched it on, / and it glowed." (script.md, 04). Owner ruling 2026-12-21 (BRIEF.md): the H19 4:5 mid-frame hook card is allowed. v06 = v05 with the v05 final-QA S2 fixes (`K21/qa/QA-FINAL.md`, v05 section). Edit only, no generation. v01-v06 are immutable; their rebuild records are in `K21/edit/v01/`…`v06/` (copy a folder's files back into `K21/edit/` to rebuild it).
Rebuild v07: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K21/edit/build_k21.py prep` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe: `K21/edit/k21-recipe.json` (version v07); 4:5 overrides `k21-recipe.reframe45-overrides.json`; sidecars and self-checks in `K21/edit/`. Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet) + ffmpeg / libx264; the MJ4U-133 kit `rough.py`, MJ4U-003 `caption_zones.py` / `music_bed.py` / `reframe_45.py`, wrapper `build_k21.py`. The `_prep` lossless clips re-render to identical decoded frames (container bytes vary), so they are identified by decoded MD5.

## Deliverables (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/cuts/`)

| Ad key | File | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_v07` (arm A, built first) | `MJ4U-ROSE_C0_K21X1-H17_E0_916_v07.mp4` | c73f987a4350bf2b0899458031524384bd48289d927bc8f91d097b97f9179683 |
| | `MJ4U-ROSE_C0_K21X1-H17_E0_45_v07.mp4` | c3a2e4843930f09df4482bd4eb7811e95c9af5e13445a470e3c6fe0a29d6c279 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_v07` (arm B) | `MJ4U-ROSE_C0_K21X1-H19_E0_916_v07.mp4` | 0a4a67c843e768e9ce209b8e2ddc5efe41ecbe81eb6b817502ac296313e577c4 |
| | `MJ4U-ROSE_C0_K21X1-H19_E0_45_v07.mp4` | a1c2ca424e7f0c5a8784ce37217136fa551ab8b5cd9f56921e144697f67500f9 |

Contact sheets (index only): `…_916_v07_contact.jpg` (first/last frame, every cut ±1, every caption on/off) and `…_45_v07-contact.jpg` (one frame per second).

## What changed from v06

| Item | v06 | v07 | Measured |
|---|---|---|---|
| C5 text | "So Sophia switched it on / and smiled." | **"So Sophia switched it on, / and it glowed."** (935 / 523 px at 76 px). Same timing (17.625-20.833, 5a only) and band (TOP) | All 77 frames: card bottom ≥7 px above her face box incl. its 35 % hair margin, ≥162 px above the face, ≥301 px above her eyes (9:16). 4:5 (window 195): 6 / 161 / 300 px. README §2a: 7 w, 2.49 w/s, 12.5 cps, longest line 25 chars ✓ |
| H19 4:5 mid-frame hook card (y 690) | open for the owner | **allowed** (owner ruling 2026-12-21, BRIEF.md); unchanged | — |

Decoded diff v06 → v07: only f423-f499 (C5 on screen) differ, in all four files. Every other frame and the audio are identical to v06.

## What changed from v05 to v06 (QA v05 S2 fixes)

| QA item | v05 | v06 | Measured |
|---|---|---|---|
| S2 #1 C5 over the wrong shot | "Sophia switched it on / and pulled him close." over 5a | **"So Sophia switched it on / and smiled."** (script.md, 04), still over 5a only, 17.625-20.833, **TOP** (04 wrote "LOW as built"; LOWER covers the lamp's note on 5a, measured 1.06 M px² overlap, TOP is clear) | Every one of the 77 frames, 9:16: card bottom ≥22 px above her face box incl. its 35 % hair margin, ≥177 px above the face, ≥316 px above her eyes. 4:5 (window 195): 21 / 176 / 315 px. The 914 px first line sits over the vase roses and wall. README §2a: 7 w, 2.18 w/s, 11.2 cps, ≥2.81 s ✓ |
| S2 #2 5b lettering melts | CLIP-5b-rb-t1 0.80-3.55 | **`clips/rebuild/CLIP-5b-close-t1.mp4` (409eea5579e8), src 0.40-3.98, 20.833-24.417 (3.58 s)**, wordless, no added move | Lamp text per 05's gate (holds at 2x); I did not re-grade it at 2x |
| S2 #2 late 5c melts | 23.60-27.64, src 1.96-6.00 | **24.417-27.00 (2.58 s), src 0.17-2.75**: from the lit-dome macro, ending before the note lines start to melt (QA: clean to src ≈2.75, melting from ≈3.4; my 2x crops at 3.0-3.3 show "I LOVE YOU" smearing) | — |
| 5d hold | 27.64-32.00 (4.36 s) | **27.00-32.00 (5.00 s)**, push 1.00→1.06 linear. C6 (27.84-31.04, LOWER) still over 5d | C6 LOWER clear |
| S2 #3 H19 4:5 product out of frame | window 200, card TOP; only the dome top showed | **window 520**: lamp base and her switch-on hand in frame, her eyes in (forehead trimmed). Hook-B card at **4:5 y 690** (raw 1210), between William's chin and the dome top | Every one of the 77 frames: card box ≥26 px below William's face (raw box) and ≥7 px above the dome's protect rect. The card is mid-frame in 4:5: no TOP/LOWER band is clear once the lamp base is in frame (TOP covers her face, LOWER the lamp). 9:16 hook unchanged (TOP) |
| S2 #4 4:5 C2/C3 in the bottom 10 % | centre 1190, glyphs to 1262 | **centre 1130** on 3a/3b and 3b/4a. **3a window 250** with the 9:16 bottom-anchored push (the 4:5-only no-push override is removed) so the lamp's names stay above the card | White glyph rows measured 1055-1201 on f175/f239/f247/f300; outline ends ≈1211 (≤1215 ✓). William's eyes stay in the 3a 4:5 frame (≈25-90 px from the top) |

- **Shot lengths, arm A:** 2.80 · 4.20 · 3.00 · 2.20 · 2.00 · 3.42 · 3.21 · 3.58 · 2.58 · 5.00 · 3.00.
- **Shot lengths, arm B:** 3.21 · 3.79 · then the same.
- All shots are 2-5 s, and no two neighbours are equal.
- **Decoded diff v05→v06:**
  - 9:16: f423-f767 changed (C5 text, 5b, 5c, 5d).
  - 4:5: also f168-f326 (C2/C3 position, 3a window) and, in arm B, f0-f76 (HB window and card).
  - Audio is identical.
- **Unchanged from v05:** everything else (HA/HB/2/3a/3b/4a/4b/5a picture in 9:16, the other captions, the music, the end card).

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd`; frames PlenxAI Nano Banana Pro)

| Seg | Ad time | Source (sha256 12) | In → out (src s) | 9:16 edit move | 4:5 window y0 |
|---|---|---|---|---|---|
| HA (A) | 0.00-2.80 | `gatec/clips/rebuild/CLIP-HA-rb-r2.mp4` (ef321cef183e) | 1.20 → 4.00 | push 1.05→1.10 anchored (318,1920); grade gain (1.08, 0.96, 0.80), gamma 1.12, sat 1.10; card text overlay cx 318, cy 800, w 180 | 300 |
| 2h (A) | 2.80-3.20 | `clips/rebuild/CLIP-2-rb-t1.mp4` (b28b69d7be25) | 0.80 → 1.20 | none | 120 |
| HB (B) | 0.00-3.20 | `clips/rebuild/CLIP-HB-headroom-t1.mp4` (0d281ce8cd06) | 0.40 → 3.60 | push 1.00→1.03 anchored (540,0) | **520** |
| 2 | 3.20-7.00 | `CLIP-2-rb-t1.mp4` | 1.2167 → 5.00 | none | 120 |
| 3a | 7.00-10.00 | `clips/rebuild/CLIP-3a-rb-t1.mp4` (c540c61842e2) | 0.00 → 3.00 | push 1.00→1.06 anchored (240,1920) | **250**, same push |
| 3b | 10.00-12.20 | `clips/CLIP-3b-text-t1.mp4` (872bf74c4539) | 1.00 → 3.20 | push 1.00→1.04 anchored (540,1920) | 215 |
| 4a | 12.20-14.20 | `designs/K21.png` → `_prep/K21-4a-plate-v03.mkv` (decoded MD5 2f737693…) | crop x 360-1680, y 712-1492 | baked pan right 65 px | 285 |
| 4b | 14.20-17.625 | `K21.png` → `_prep/K21-4b-plate-v05.mkv` (57c19fdf…) | crop y 352-2048 | baked push 1.00→1.06 about the names (y 1236), 82 frames | 285, `K21-4b-plate-45-v05.mkv` (a2d05bb0…) |
| 5a | 17.625-20.833 | `clips/rebuild/CLIP-5a-rb-t1.mp4` (88e74c3d7a9d) | 0.35 → 3.56 | push 1.05→1.11 anchored (730,0) | 195 |
| 5b | 20.833-24.417 | `clips/rebuild/CLIP-5b-close-t1.mp4` (409eea5579e8) | 0.40 → 3.98 | none | 135 (detector) |
| 5c | 24.417-27.00 | `clips/rebuild/CLIP-5c-rb-t1.mp4` (e1c90f70df25) | 0.17 → 2.75 | none | 0 |
| 5d | 27.00-32.00 | `gatec/frames/rebuild/ST-5d-rb-r2.png` (2a1a9edba4a7) | 5.00 s | push 1.00→1.06 centre, linear | 255 |
| 6 end card | 32.00-35.00 | `K21.png` + logo → `_prep/endcard_ROSE-K21_5ac5093a78_1080x1920_24fps.mkv` | 3.00 s | v03 layout | native 4:5 `endcard_ROSE-K21_86f6c664c3_1080x1350_24fps.mkv` |

The real artwork from the photo appears only in 4a, 4b and the end card. The generated lamps carry their own text, with no overlay. The one composite on a generated shot is HA's card text on the blank vase card.

## Captions (house style: Arial Bold 76 px, white, 10 px black outline, soft shadow; sheet = `K21/script.md`; text unchanged)

| Card | On-off (s) | Shots under it | 9:16 | 4:5 |
|---|---|---|---|---|
| H-A By Friday, only one / rose still stood. | 0.20-3.20 | HA, 2h | LOWER, clear | LOWER |
| H-B William finally found / a rose that stays. | 0.20-3.20 | HB only | TOP (forced: the detector's grown box and a false face in her hair; eyes ≥100 px clear on every frame) | **4:5 y 690** (window 520; between William's chin and the dome) |
| C1 But for years, William's / roses died by Friday. | 3.20-6.70 | 2 | LOWER, clear | LOWER |
| C2 So this year, he wanted / one that stayed. | 7.20-10.40 | 3a, 3b | LOWER, clear | low card **y 1130** |
| C3 What he found held / more than a rose: | 10.40-13.625 | 3b, 4a | LOWER, clear | low card **y 1130** |
| C4 the two of them, with / both their names. | 14.40-17.625 | 4b | TOP, clear | TOP |
| C5 **So Sophia switched it on, / and it glowed.** (v07) | 17.625-20.833 | 5a only | TOP, clear (every frame) | TOP (every frame, measured; reframe_45's coarse flag is the vase roses) |
| C6 This time, Friday came / and the rose stayed. | 27.84-31.04 | 5d | LOWER, clear | LOWER |

- **Rules:** one band per card in both formats. No card covers a face or the lamp's lettering. README §2a: all pass.
- **Gaps:** 0 · 0.50 · 0 · 0.79 · **0** (C4→C5 at the 4b→5a cut) · 7.00.
- **Changes to the caption sheet:**
  - C5 now runs 17.625-20.833, on 5a only.
  - The arm-B hook shot is 3.2 s.

  04 to confirm.

## Music, render settings (unchanged)
- **Music:** Lyria 3.5 via AtlasCloud, prediction **219b4d2eb89f477ca06de7535d081d4c** (licence ID; owner ruling 2026-12-18). Splice `_MUSIC/ROSE-lyria-splice.wav`, bed 35.0 s at offset 0, −16 LUFS / −1.5 dBTP two-pass loudnorm. Details in `edit/v01/recipe-v01.md`.
- **Render:**
  - 1080×1920 and 1080×1350, no upscale to 1440 (the sources are 1080 px).
  - 24 fps CFR. H.264 High yuv420p bt709, CQP 18 slow, GOP 24 closed, no B-frames, IDR at every cut and caption change.
  - AAC 192 kb/s 48 kHz stereo. No edit list, faststart. 840 frames.

## Self-check (measured on the encoded files)

| Check | A 9:16 | B 9:16 | A 4:5 | B 4:5 |
|---|---|---|---|---|
| spec / frames | 1080×1920 h264 High 24/1 sar 1:1 progressive, 840 ✓ | same | 1080×1350, 840 ✓ | same |
| loudness | −15.9 LUFS, TP −3.6 dBTP ✓ | same | same | same |
| edit list / black / freeze | none | none | none | none |
| cuts (kit scdet, threshold 12) | 9 of 10 (4a→4b f341, 8.48), 0 extra; 2h→2 join (f77) is not a cut | 9 of 10, 0 extra | 10 of 10 | 10 of 10 |
| lowest planned cut vs highest non-cut | 8.48 vs 3.50 (2.4×) | same | 12.03 vs 4.31 (2.8×) | same |
| repeated frames inside clip segments | 0 | 0 | 0 | 0 |
| frame diff A vs B | 77 frames, f0-f76, 0 after | | 77, f0-f76 | |
| C5 TOP clearance, every frame (grown face box / face / eyes), v07 text | 7 / 162 / 301 px | same | 6 / 161 / 300 px | same |
| hook-B card, every frame | — | TOP, her eyes ≥100 px below | — | y 690: ≥26 px under William's face, ≥7 px above the dome rect |
| 4:5 C2/C3 glyph rows | — | — | 1055-1201 (outline ≈1211 ≤ 1215) | same |
| names on screen | 4b 82 frames, end card 72 | same | same | same |
| motion gate (motion_qa.py, report only) | hook3 3.59, motion 4.78, cuts/s 0.26, static 34 % | 2.19 / 4.93 / 0.26 / 34 % | 4.06 / 5.52 / 0.29 / 16 % | 2.73 / 5.62 / 0.29 / 16 % |

## Open for 07 / the owner
1. **H19 4:5 hook card mid-frame (y 690): ALLOWED** by the owner, 2026-12-21 (BRIEF.md).
2. **5b lamp lettering is not re-graded by me at 2x**; I relied on 05's gate. 07 to confirm.
3. **C5 zone:** script.md says "LOW (as built)". The built and measured band is TOP, because LOWER covers the lamp's note on 5a. 04 to update the sheet's zone column.
4. **3a 4:5:** William's crown is trimmed; his eyes are ≈25 px from the top at the end of the shot (S3 class).
5. **Carried:**
   - Arm B hook stillness (hook3 2.19 / 2.73).
   - The hook-B 9:16 card over her hair/forehead (S3 per QA).
   - Promise at 14.21 s.
   - The real photo is lit before the switch-on.
   - Real-time phone playback, muted then unmuted, is still to do.
6. **Registry:** four v07 rows added to `products/_registry/ad-creatives.csv` (qa_status PENDING). Not done by 06 per the caller: Sheet re-push, media backup, commit.
