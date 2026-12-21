# MJ4U-ROSE-C0 · K21 · build recipe (role 06) · v05

Cell `MJ4U-ROSE_C0_K21X1` · 2026-12-21 · QA status: **PENDING (07)**.
v05 = v04 with two caption fixes, so that no card sits off-band:
- **Hook B** goes TOP on the new `CLIP-HB-headroom-t1`.
- **C5** goes TOP over 5a only; 5b plays wordless.

Edit only, no generation. v01-v04 are immutable and stay on disk. Their rebuild records are in `K21/edit/v01/`…`v04/`; copy a folder's files back into `K21/edit/` to rebuild it.
Rebuild v05: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K21/edit/build_k21.py prep` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe: `K21/edit/k21-recipe.json` (version v05); real-photo layouts in `build_k21.py` (`PHOTO_SHOTS`, `EC`, `EC45`); 4:5 overrides `k21-recipe.reframe45-overrides.json`; caption zones `k21-recipe.caption-zones.json`; 4:5 plan `k21-recipe.reframe45.json`. Self-check data: `K21/edit/selfcheck-916.json`, `selfcheck-45.json`.
Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet) + ffmpeg / libx264; MJ4U-133 edit kit `rough.py`, MJ4U-003 `caption_zones.py`, `music_bed.py`, `reframe_45.py`, wrapper `K21/edit/build_k21.py`. Deterministic in pixels: the lossless `_prep` clips re-render to the same decoded frames, but their container bytes differ run to run, so they are identified by decoded MD5 below.

## Deliverables (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/cuts/`)

| Ad key | File | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_v05` (arm A, built first) | `MJ4U-ROSE_C0_K21X1-H17_E0_916_v05.mp4` | dd50732535abaeefb1dc251035a9bfa3447c429c3652aaf05050f0adc6efca74 |
| | `MJ4U-ROSE_C0_K21X1-H17_E0_45_v05.mp4` | 9bb0590e71163cbd60379550058828c7ade3c5756cf68ae664724a8abda12e41 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_v05` (arm B) | `MJ4U-ROSE_C0_K21X1-H19_E0_916_v05.mp4` | e1216a2db125a0b7ed1f8087b449cbb3804167c448dc18f429da938eb0cf25aa |
| | `MJ4U-ROSE_C0_K21X1-H19_E0_45_v05.mp4` | 03d13b67eefffc8c1c2479219adbc936be309cad5717130bf34f74f570f450df |

Contact sheets (index only): `…_916_v05_contact.jpg` (first/last frame, every cut ±1, every caption on/off) and `…_45_v05-contact.jpg` (one frame per second).

## What changed from v04, and why

| Item | v04 | v05 | Measured |
|---|---|---|---|
| HB keeper | CLIP-HB-rb-r3 0.40-3.20, card at mid-frame y 1040 | **`clips/rebuild/CLIP-HB-headroom-t1.mp4` (0d281ce8cd06), src 0.40-3.60**, push 1.00→1.03 anchored on the **top** edge (540,0), so her eyes move down, never up | Hook B card **TOP** (box y 268-464), held for 0.20-3.20. Checked on **every one of the 77 frames**: her eyes are ≥100 px below the card (9:16) and ≥94 px below it (4:5). The card covers only her hair and the top of her forehead (raw face box top ≈69 px above the card bottom), which is what 05's manifest describes. No lamp in the strip |
| Arm B hook length | HB 0.00-2.80, so the hook card ran on over shot 2's first 0.4 s, where TOP holds both faces | **HB runs 0.00-3.20** (src extended 3.20→3.60; frames checked: lit, smiling, same framing). Arm B's shot 2 starts at 3.20. Arm A keeps HA 0.00-2.80 and plays shot 2's first 0.4 s as segment `2h`, which joins shot 2 with no visible cut (same clip, source time continuous). The self-check counts this join as no cut (`joins_not_cuts`) | Both arms play identical frames from f77 (A vs B differ on f0-f76 only). Hook window unchanged (3.2 s) |
| 4b | 14.20-18.00 (3.80 s) | **14.20-17.625 (3.42 s)**, push 1.00→1.06 re-rendered over 82 frames (`_prep/K21-4b-plate-v05.mkv`, decoded MD5 57c19fdf…; 4:5 `K21-4b-plate-45-v05.mkv`, a2d05bb0…). C4 14.40-17.625 still ends on 4b's last frame | Names on 82 frames (≥5 ✓), 213→227 px (9:16), 255→271 px (4:5), bottom y 1234 / 1178 |
| 5a | 18.00-20.40, src 1.55-3.95, push 1.04 anchored bottom | **17.625-20.833 (3.21 s), src 0.35-3.56**: the added head is her reaching for the base with the dome unlit, then the switch-on at ≈1.75; frames are clean. Push **1.05→1.11 anchored on the top edge** (730,0), so her head moves down as she rises | — |
| C5 | 18.20-21.60 at mid-low y 1590 over 5a+5b | **17.625-20.833 TOP, over 5a only**, on at the 4b→5a cut and off at the 5a→5b cut (3.21 s ≥ 3.14). Text unchanged | **Every one of the 77 frames:** in 9:16 the card bottom is ≥8 px above her face box including its 35 % hair margin (≥163 px above the face, ≥302 px above her eyes). In 4:5 (window 195) it is ≥7 / 162 / 301 px. The card sits over the vase roses and the dark wall |
| 5b | 20.40-23.60 (3.20 s) under C5 | **20.833-23.60 (2.75 s), src 0.80-3.55, wordless.** It shows the pull-close the card names | — |
| 4:5 windows | HB 60 (4:5-only top push), 5a 380 | **HB 200** (no 4:5-only move), **5a 195** | 4:5 TOP card for hook B and C5. C2/C3 low cards unchanged from v04 |

- **No card is off-band any more:** I removed `force_center_y` from the recipe. Every card is TOP or LOWER in 9:16; in 4:5, TOP, LOWER or the v02-style low card under the lamp.
- **Shot lengths now:**
  - Arm A: 2.80 · 4.20 (2h + 2) · 3.00 · 2.20 · 2.00 · 3.42 · 3.21 · 2.75 · 4.04 · 4.36 · 3.00.
  - Arm B: 3.21 · 3.79 · then the same.
  - All are 2-5 s and no two neighbours are equal.
- **Decoded diff v04 → v05:**
  - Arm A: f342-f565 changed (4b's new push, 5a, C5, 5b).
  - Arm B: f0-f76 also changed (new HB).
  - Shot 2 (f84-f160) differs on some frames only by source sampling. At half-frame positions the picker lands on the other copy of the same 24 fps motion frame in the 60 fps container, so the motion is the same and there are 0 repeated frames.
  - Everything from f566 on, and 3a-4a, is identical. Audio is identical.

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd`; frames PlenxAI Nano Banana Pro)

| Seg | Ad time | Source (sha256 12) | In → out (src s) | 9:16 edit move | 4:5 window y0 |
|---|---|---|---|---|---|
| HA (A) | 0.00-2.80 | `gatec/clips/rebuild/CLIP-HA-rb-r2.mp4` (ef321cef183e) | 1.20 → 4.00 | push 1.05→1.10 anchored (318,1920); grade gain (1.08, 0.96, 0.80), gamma 1.12, sat 1.10; card text overlay cx 318, cy 800, w 180 | 300 |
| 2h (A) | 2.80-3.20 | `clips/rebuild/CLIP-2-rb-t1.mp4` (b28b69d7be25) | 0.80 → 1.20 | none | 120 |
| HB (B) | 0.00-3.20 | `clips/rebuild/CLIP-HB-headroom-t1.mp4` (0d281ce8cd06) | 0.40 → 3.60 | push 1.00→1.03 anchored (540,0) | 200 |
| 2 | 3.20-7.00 | `CLIP-2-rb-t1.mp4` | 1.2167 → 5.00 | none | 120 |
| 3a | 7.00-10.00 | `clips/rebuild/CLIP-3a-rb-t1.mp4` (c540c61842e2) | 0.00 → 3.00 | push 1.00→1.06 anchored (240,1920) | 240, 4:5 no push |
| 3b | 10.00-12.20 | `clips/CLIP-3b-text-t1.mp4` (872bf74c4539) | 1.00 → 3.20 | push 1.00→1.04 anchored (540,1920) | 215 |
| 4a | 12.20-14.20 | `designs/K21.png` → `_prep/K21-4a-plate-v03.mkv` (decoded MD5 2f737693…) | crop x 360-1680, y 712-1492 | baked pan right 65 px | 285 |
| 4b | 14.20-17.625 | `K21.png` → `_prep/K21-4b-plate-v05.mkv` (57c19fdf…) | crop y 352-2048 | baked push 1.00→1.06 about the names (y 1236), 82 frames | 285, `K21-4b-plate-45-v05.mkv` (a2d05bb0…) |
| 5a | 17.625-20.833 | `clips/rebuild/CLIP-5a-rb-t1.mp4` (88e74c3d7a9d) | 0.35 → 3.56 | push 1.05→1.11 anchored (730,0) | 195 |
| 5b | 20.833-23.60 | `clips/rebuild/CLIP-5b-rb-t1.mp4` (695c56c4ea59) | 0.80 → 3.55 | none | 300, no push |
| 5c | 23.60-27.64 | `clips/rebuild/CLIP-5c-rb-t1.mp4` (e1c90f70df25) | 1.96 → 6.00 | none | 0 |
| 5d | 27.64-32.00 | `gatec/frames/rebuild/ST-5d-rb-r2.png` (2a1a9edba4a7) | 4.36 s | push 1.00→1.06 centre, linear | 255 |
| 6 end card | 32.00-35.00 | `K21.png` + logo → `_prep/endcard_ROSE-K21_5ac5093a78_1080x1920_24fps.mkv` | 3.00 s | v03 layout | native 4:5 `endcard_ROSE-K21_86f6c664c3_1080x1350_24fps.mkv` |

The real artwork from the photo appears only in 4a, 4b and the end card. The generated lamps carry their own text, with no overlay. The one composite on a generated shot is HA's card text on the blank vase card.

## Captions (house style: Arial Bold 76 px, white, 10 px black outline, soft shadow; sheet = `K21/script.md`; text unchanged)

| Card | On-off (s) | Shots under it | 9:16 | 4:5 |
|---|---|---|---|---|
| H-A By Friday, only one / rose still stood. | 0.20-3.20 | HA, 2h | LOWER, clear | LOWER |
| H-B William finally found / a rose that stays. | 0.20-3.20 | **HB only** | **TOP** (forced: the detector's grown box and a false face in her hair; eyes ≥100 px clear on every frame) | **TOP** (eyes ≥94 px clear) |
| C1 But for years, William's / roses died by Friday. | 3.20-6.70 | 2 | LOWER, clear | LOWER |
| C2 So this year, he wanted / one that stayed. | 7.20-10.40 | 3a, 3b | LOWER, clear | low card y 1190 |
| C3 What he found held / more than a rose: | 10.40-13.625 | 3b, 4a | LOWER, clear | low card y 1190 |
| C4 the two of them, with / both their names. | 14.40-17.625 | 4b | TOP, clear | TOP |
| C5 Sophia switched it on / and pulled him close. | **17.625-20.833** | **5a only** | **TOP, clear** (every frame) | **TOP** (every frame, measured; reframe_45's coarse flag is the vase roses) |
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
| cuts (kit scdet, threshold 12) | 9 of 10 (4a→4b f341, 8.48), 0 extra; the 2h→2 join at f77 is not a cut | 9 of 10, 0 extra | 10 of 10 | 10 of 10 |
| lowest planned cut vs highest non-cut | 8.48 vs 2.04 (4.2×) | 8.48 vs 1.82 (4.7×) | 12.03 vs 3.15 (3.8×) | 12.03 vs 2.90 (4.1×) |
| repeated frames inside clip segments | 0 | 0 | 0 | 0 |
| frame diff A vs B | 77 frames, f0-f76, 0 after | | 77, f0-f76 | |
| C5 TOP clearance, every frame (to grown face box / face / eyes) | 8 / 163 / 302 px | same | 7 / 162 / 301 px | same |
| Hook B TOP, eyes below card, every frame | — | ≥100 px | — | ≥94 px |
| motion gate (motion_qa.py, report only) | hook3 3.59, motion 4.74, cuts/s 0.26, onsets/s 0.29, static 32 % | **2.19** / 4.89 / 0.26 / 0.29 / 32 % | 4.06 / 5.54 / 0.29 / 0.29 / 18 % | **1.85** / 5.58 / 0.29 / 0.29 / 18 % |

## Open for 07 / the owner
1. **Hook B motion is low.** hook3 is 2.19 (9:16) and 1.85 (4:5), against 5.19 in v04: the headroom take is calm, with a 3 % push. Report only, but arm B's first 3 s are now the stillest in the round.
2. **The hook B card is over her hair and upper forehead,** with her eyes ≥94 px clear. This matches 05's accepted staging. A strict "face box" reading would flag it.
3. **HB 4:5 (window 200)** shows the dome and its note lines at the frame bottom. The couple and names are out of frame (better than v04's window 60).
4. **Caption-sheet timing changes for 04 to confirm:**
   - C5 is now 17.625-20.833, on 5a only.
   - Arm B's hook shot is 3.2 s, so hook B never crosses a cut.
   - C6 is on 5d (since v02).
5. **Carried, unchanged:**
   - The 4:5 low cards for C2/C3 sit ~90 px past the 4:5 bottom-10 % line.
   - 3a 4:5 trims William's crown.
   - Promise (names legible) at 14.21 s.
   - The real photo is lit before the switch-on.
   - Real-time phone playback, muted then unmuted, is still to do.
6. **Registry:** four v05 rows added to `products/_registry/ad-creatives.csv` (qa_status PENDING). Not done by 06 per the caller: Sheet re-push, media backup, commit.
