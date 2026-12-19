# MJ4U-ROSE-C0 · K02 · build recipe (role 06) · v01-PREVIEW-PENDING · ROUND CONTROL

Cell `MJ4U-ROSE_C0_K02X1` · 2026-12-19 · QA status: **PENDING (07)** · **NOT FOR UPLOAD.**
Shot 4b (names close-up) and the end-card plate are **placeholders**: the owner's real "Ben & Clara" personalizer preview has not arrived (`designs/EXPORTS-NEEDED.md`). They are neutral dark cards with a dashed frame and the words "PLACEHOLDER · real preview pending · not for upload", built exactly as K04's. No generated dome stands in for the real artwork. Every file name carries `PREVIEW-PENDING`, and no registry row was added for this version.

Rebuild: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K02/edit/build_k02.py prep` → `zones` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe (exact numbers): `K02/edit/k02-recipe.json`. Sidecars: caption zones `k02-recipe.caption-zones.json`, 4:5 overrides `k02-recipe.reframe45-overrides.json`, 4:5 plan `k02-recipe.reframe45.json`. Self-check data: `K02/edit/selfcheck-916.json`, `selfcheck-45.json`.
Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet, LK optical flow) + ffmpeg / libx264. The MJ4U-133 edit kit `rough.py`, MJ4U-003 `caption_zones.py`, `music_bed.py`, `reframe_45.py`, and the wrapper `K02/edit/build_k02.py` (copied from K04's `build_k04.py`, plus the note-handwriting module). Deterministic, no random input.

## Deliverables (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K02/cuts/`)

| Ad key | File | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K02X1-H02_E0` (arm A, control path) | `MJ4U-ROSE_C0_K02X1-H02_E0_916_v01-PREVIEW-PENDING.mp4` | 1ec4aa722d1b1a4a8684b534a32af5ae827415b88449a05ab05f6cec9a4f4780 |
| | `MJ4U-ROSE_C0_K02X1-H02_E0_45_v01-PREVIEW-PENDING.mp4` | 275a1b1659750ff155de9b1aacfc83e9b8ba0efe7ee5cd8123d0849b4e43e3e1 |
| `MJ4U-ROSE_C0_K02X1-H03_E0` (arm B) | `MJ4U-ROSE_C0_K02X1-H03_E0_916_v01-PREVIEW-PENDING.mp4` | d031495fa32fd85b730d643a990e2a056ae9b0b65dc0647fcb3ea93eb6929aeb |
| | `MJ4U-ROSE_C0_K02X1-H03_E0_45_v01-PREVIEW-PENDING.mp4` | f6ec2595545033e173e310f07249d8769f2c7ce67ce81dec34f56260dfea45bc |

Contact sheets (index only): `…_916_v01-PREVIEW-PENDING_contact.jpg` (first/last frame, every cut ±1, every caption on/off) and `…_45_v01-PREVIEW-PENDING-contact.jpg` (one frame per second).

## K21 final-QA lessons applied from the start

| Lesson (K21 `qa/QA-FINAL.md`) | K02 v01 |
|---|---|
| No card changes band while up | Every card keeps one band for its whole time, in both formats. The hook cards cross the 2.79 s hook cut (round standard) in TOP on both shots. |
| No card over a face or the dome | Dome protected by per-shot `caption_protect` rects; faces by YuNet; every card checked at full res. The zone tool's two "touches eyes/mouth" flags (card 2 on 3a, card 3 on 3b) are YuNet hits on hands and on the back of Ben's head; no eye or mouth is covered. |
| Every non-hook shot 2-5 s, no equal neighbours | 3.83 · 2.00 · 2.29 · 2.08 · 2.00 · 3.88 · 2.92 · 2.42 · 4.67 · 3.13 · 3.00 (5c cut from the script's 5.60 s to 4.67 s). |
| Each card over the shot that shows it | Card 1 sits on 2a only (the writing), card 2 starts on 3a (the hand-off), card 4 on 4b only, card 5 on 5c only. Cards 2 and 3 have to cross cuts, see Open 3. |
| Bottom-anchored pushes where a card sits low | Not needed: the only LOWER card (2) sits on 3a/3b, where the dome is held above y 1240. The 4a crop is top-anchored (manifest) so the TOP card stays on her hair. |
| End-card push smooth | End card rendered at 2x with a linear push and downscaled; smallest frame-to-frame step 0.167 (9:16) / 0.195 (4:5), none below 0.05. |

## Body re-cut (picture only; text verbatim, every card ≥ its README §2a minimum)

The script's timing could not hold the K21 rules:
1. **2b has no clear caption zone.** TOP = Ben's face, LOWER = the towel-covered dome and box. Card 1 ("So he kept a secret list / about Clara.") therefore runs on 2a only, and 2b plays wordless. 2a grows from 2.10 to 3.83 s (more of the same writing take) and 2b goes from 1.90 to 2.00 s.
2. **README §2a pace:** an 8-word card needs 3.21 s (77 frames) to stay ≤2.5 w/s.
3. **E30:** the names close-up (4b, core promise) must start by 15.0 s. It starts at **15.00 s** (script 13.60).
4. **E34:** 5c is cut from 5.60 to 4.67 s, and 5a, 5d and 4b lose a little.

Shot order, beats and length (35.00 s) are unchanged. 04 should confirm the new timings.

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd` for every clip; frames PlenxAI Nano Banana Pro 2K)

Clips in `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K02/gatec/clips/` (keepers per `CLIPS-MANIFEST.md`). All 1080x1920, 24 fps motion in a 60 fps container, audio unused.

| Seg | Frames (ad time) | Source (sha256 12) | In → out (src s) | 9:16 edit move | 4:5 window y0 |
|---|---|---|---|---|---|
| HA (A) | 0-67 (0.00-2.79) | `CLIP-HA-t1.mp4` (e14c86bdfe09) | 0.00 → 2.79 | push 1.00→1.08 centre, from frame 1; note text "purple" (below) | 270 |
| HB (B) | 0-67 (0.00-2.79) | `CLIP-HB-t1.mp4` (66716df2083a) | 0.00 → 2.79 | push 1.08→1.14 anchored left edge (0,960): crops the wall-lamp shade at the right edge on every frame | 285 |
| 2a | 67-159 (2.79-6.63) | `CLIP-2a-t1.mp4` (8cecf748cfb7) | 0.20 → 3.99 | none (generated push-in); note list (below) | 330 |
| 2b | 159-207 (6.63-8.63) | `CLIP-2b-r2.mp4` (bdaa28dcf7ea) | 1.00 → 2.96 | none (locked) | 60 (override: keeps Ben's whole head) |
| 3a | 207-262 (8.63-10.92) | `CLIP-3a-t1.mp4` (b932fe5a9bc3) | 0.00 → 2.25 | push 1.08→1.12 anchored left edge: crops the wall-lamp shade | 555 |
| 3b | 262-312 (10.92-13.00) | `CLIP-3b-t1.mp4` (50e504fb2556) | 0.50 → 2.54 | none (locked) | 210 |
| 4a | 312-360 (13.00-15.00) | `CLIP-4a-r4.mp4` (49f58645541d) | 1.20 → 3.16 | crop 1.20→1.24 anchored top (540,0): only the dome top shows | 225 |
| 4b | 360-453 (15.00-18.88) | **PLACEHOLDER** `cuts/_prep/K02-4b-PLACEHOLDER-2x.png` (58199a32bbd6) | still | push 1.00→1.06 centre, linear | 285 |
| 5a | 453-523 (18.88-21.79) | `CLIP-5a-t1.mp4` (d9ad30be88ae) | 1.20 → 4.08 | none (locked); note list (below) | 285 |
| 5b | 523-581 (21.79-24.21) | `CLIP-5b-t1.mp4` (160106b75ae8) | 0.30 → 2.68 | push 1.00→1.04 centre | 435 |
| 5c | 581-693 (24.21-28.88) | `CLIP-5c-t1.mp4` (56d532480e4a) | 1.00 → 5.63 | none (generated lateral track) | 150 |
| 5d | 693-768 (28.88-32.00) | still `gatec/frames/ST-5d.png` (c5e1b942a2dc, 1536x2752) | still | push 1.00→1.06 centre | 285 |
| 6 end card | 768-840 (32.00-35.00) | **PLACEHOLDER** plate (built in code) + `library/brand/logo/lockup-horizontal.png` (c4bef758e30b) | 3.00 s | "Personalize yours" 76 px at y 322, logo pill at y 438, dashed plate 889x980 at (540,1093), push 1.00→1.06 linear, 2x render. `_prep/endcard_ROSE-K02-PLACEHOLDER_91db91e8b7_1080x1920_24fps.mkv` (8b54742b5235) | native 4:5: text y 150, logo y 262, plate 734x820 at (540,770); `…_fcb17fe060_1080x1350_24fps.mkv` (99827147e58f) |

Dome `caption_protect` rects (source px) are in the JSON recipe per segment.

## EDIT-BUILT handwriting (never generated)

Font: Bradley Hand Bold, ink rgb(30,32,58) at 0.9-0.92 opacity, light blur to match the plate. Each note's text is drawn in note space and warped onto the generated blank note by a per-frame homography. The ink is multiplied by a paper-colour mask (Lab distance to the paper's colour, red channel weighted 2.5x so skin is excluded), so his hand, the pen and her fingers stay in front of the ink. Exact quads, sample rects and reveal times are under `notes` in the JSON.

| Shot | Text | Placement / tracking | Timing |
|---|---|---|---|
| HA (arm A) | "purple" | On the pad's top surface, starting at the pen tip. LK feature track of the counter plane. | Written left to right, src 1.0-2.1 s. |
| 2a | "purple" / "red curls" already written; "round glasses" being added | First two lines in the visible part of the pad, right of his hand. The new line starts at the pen, mostly under his hand. LK track of the counter plane (stable through the generated push-in). | The new line is revealed src 2.3-3.95 s, to 60 %. |
| 5a | "purple / red curls / round glasses" | On the open note in Clara's hands. Per-frame quad fit of the paper, smoothed ±2 frames. | Fully legible on all 70 frames. |

The small notes on the nightstand in 5b, 5c and 5d stay blank (script: "may be unreadable").

## Captions (house style: Arial Bold 76 px, white, 10 px black outline, soft shadow; sheet = `K02/script.md`)

| Card | Sheet on-off | Built on-off (s) | Shot under | 9:16 | 4:5 |
|---|---|---|---|---|---|
| H-A Ben noticed Clara's / favorite color first. | 0.20-3.20 | 0.208-3.208 | HA → 2a (round standard) | TOP, clear | TOP |
| H-B Ben had noticed more / than Clara knew. | 0.20-3.20 | 0.208-3.208 | HB → 2a (round standard) | TOP, clear | TOP |
| C1 So he kept a secret list / about Clara. | 3.20-6.50 | **3.208-6.417** | 2a only | TOP (on the back of Ben's hair) | TOP |
| C2 His Valentine's gift was / made from that list. | 7.00-10.20 | **8.833-12.042** | 3a (2.1 s) → 3b (1.1 s) | LOWER, clear (box, his hands; 3b her arm and scarf) | LOWER |
| C3 But Clara first saw / only a rose lamp. | 10.20-13.40 | **12.042-15.250** | 3b → 4a → 4b (last 6 frames) | TOP (forced: 4a LOWER = the rose); on 3b its lower edge touches the glasses pushed up in her hair, eyes clear | TOP |
| C4 Closer, Clara found her / glasses, curls and purple. | 13.40-16.80 | **15.250-18.667** | 4b only (placeholder) | TOP, clear (opposite the names) | TOP |
| C5 Now Clara knows / Ben notices everything. | 24.40-28.00 | **25.000-28.583** | 5c only | TOP (on the crown of Clara's hair) | TOP |

C4 runs the **main** version (the provisional print shows round glasses, red curls and purple), per the caller. If the real preview lacks any trait, switch to the fallback "Closer, Clara found / every detail he'd listed." with the same timing.
All text is verbatim with the sheet. README §2a: max 2.49 w/s, max 14.6 cps, every card ≥ its minimum, 2 lines, ≤8 words, widest line 948 px (C4 line 2, font not enlarged). Gaps are 0, 2.42 s and 6.42 s. Every card change is ≥5 frames from a cut. Words per ad: 43 (A) / 44 (B) + end card 2.

## Music
- Shared round bed `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/_MUSIC/ROSE-lyria-splice.wav` (b9e8112071b5…), same as K21 and K04. AI-generated with Google Lyria 3.5 via AtlasCloud, prediction 219b4d2eb89f477ca06de7535d081d4c (licence ID). Licence: owner ruling 2026-12-18 (AI output from a paid API account).
- `music_bed.py`: 35.0 s from offset 0, 50 ms fade-in, 1.5 s fade-out, two-pass loudnorm to −16 LUFS / −1.5 dBTP → `_prep/music_ROSE-lyria-splice_35s.wav` (da54789678d4). No VO, so the target is −16 LUFS integrated. No time-stretch.

## Render settings
- 1080×1920 and 1080×1350. The sources are 1080 px, so nothing is upscaled to 1440.
- 24 fps CFR. The BOTSD clips are 24 fps motion in a 60 fps container, and no clip segment has a repeated frame.
- Video: H.264 High, yuv420p, bt709 tv range, x264 CQP 18 preset slow, GOP 24 closed, no B-frames, forced IDR at every cut and caption change, square pixels, progressive.
- Audio: AAC 192 kb/s 48 kHz stereo, no edit list, faststart, 840 frames.
- Frame 0 is held 63 ms (the AAC priming is absorbed, as in K21/K04); the container runs 35.021 s.

## Self-check (measured on the encoded files)

| Check | A 9:16 | B 9:16 | A 4:5 | B 4:5 |
|---|---|---|---|---|
| spec | 1080×1920 h264 High yuv420p 24/1, sar 1:1, progressive | same | 1080×1350, same | same |
| frames | 840 ✓ | 840 ✓ | 840 ✓ | 840 ✓ |
| audio | AAC 2ch 48 kHz 192 kb/s | same | same | same |
| loudness | −15.9 LUFS, TP −3.6 dBTP ✓ | same | same | same |
| edit list / black / freeze | none / none / none | same | same | same |
| cuts (scdet 12) | 9 of 11, 0 extra | 9 of 11, 0 extra | 10 of 11, 0 extra | 10 of 11, 0 extra |
| cut score (scdet 0): lowest planned / highest non-cut | 10.79 (4a→4b) / 3.52 (3.1×) | same | 9.79 / 5.04 (1.9×) | same |
| repeated frames in clip segments | 0 | 0 | 0 | 0 |
| stills move (smallest step: 4b / 5d / end card) | 0.148 / 0.119 / 0.167 | same | 0.203 / 0.119 / 0.195 | same |
| frame diff A vs B | 77 frames, f0-f76 (ends 3.208 s = the hook window), 0 after | | 77, f0-f76 | |
| decoded audio | identical in all four files (md5 0afb7fae…) | | | |
| captions vs sheet | verbatim, all README §2a rules pass | same | same cards and timing | same |
| names on ≥5 frames | **not measurable: placeholder** | | | |
| motion gate (motion_qa.py, report only) | hook3 4.41, motion 5.14, cuts/s 0.32, static 30% | 5.17 / 5.21 / 0.32 / 32% | 4.62 / 5.75 / 0.29 / 27% | 5.76 / 5.84 / 0.29 / 27% |

The "missing" cuts are the two cuts into stills: 4a→4b (into the dark placeholder) and 5c→5d (into the still). Both are clean hard cuts by eye. The kit's colour detector scores them 10.8 and 11.0 against its threshold of 12, still 3× above any non-cut frame. The motion gate misses hook3 ≥8, motion ≥6 and static ≤10% (report only, as in K21 and K04). The placeholder, the 5d still and the end card carry most of the static share.

## Open for 07 / the owner
1. **Placeholders block upload.** Shot 4b and the end-card plate wait on the real "Ben & Clara" preview. When it arrives:
   - Build 4b and the end card with K21's real-photo plate method (`build_k21.plate`). C4 stays TOP, opposite the names.
   - Re-run zones and check that the names show on ≥5 frames.
   - Confirm the traits for C4 (main or fallback).
   - Publish as v02 with registry rows.
2. **Promise at 15.00 s,** the E30 backstop exactly (S3 band 10-15 s). The script had 13.60 s. It moved because 2b cannot carry a caption and every 8-word card needs 3.21 s. To land nearer 10 s, 04 would have to drop or merge a beat (the script's own option: fold 3b into 3a).
3. **Cards that cross cuts:**
   - C2 runs 1.1 s into 3b.
   - C3 covers 3b, then 4a (glasses going on and the surprise from ~14.3 s), then the first 6 frames of 4b. "Only a rose lamp" over her surprise face for ~0.7 s is the weakest card-to-picture match.
   - This cannot be fixed without moving 4b past 15.0 s (S2) or changing the script. Same band throughout, so no E61 issue.
4. **Card timings moved from the sheet** (text unchanged): C1 ends 0.08 s earlier; C2-C4 start 1.8 s later; C5 starts 0.6 s later. 04 should confirm the sheet change.
5. **Light contacts at the caption edges:**
   - C3's lower edge touches the glasses Clara wears pushed up in her hair on 3b.
   - C1's left end sits on the back of Ben's hair on 2a.
   - C5 sits just above Clara's hair on 5c.
   - No eye, mouth or dome is covered in either format.
6. **Carried flags from the clips manifest:**
   - 2b: the towel rests on the dome top; it reads as hiding the gift.
   - 5c: the lamp is cut at the right edge for the first ~1.5 s of the shot (src 1.0-2.5) and enters whole after that. She brushes her own curl instead of Ben tucking it.
   - Rings on Ben's hand (HA) and Clara's hand (3a).
   - 5a's note is a folded letter-size sheet, not a sticky note.
   - The product plate in every clip is PROVISIONAL until the real preview.
7. **Edit-built note text:**
   - In 2a most of the list sits under Ben's writing hand. Only "purple / red curls" read clearly, to the right of his hand.
   - In HA "purple" is small (≈100 px wide on the foreshortened pad) but legible at full res.
   - 5a carries the legible list.
   - Arm B never sees "purple" being written; that is by design.
8. **N8 (05-NOTES):** in HA and 2a the finished lamp already sits in the box while Ben writes the list, so the HA note reads as a card for the box. Left as planned.
9. **Not done by 06, per the caller:** registry row, media backup, commit, opening files. The muted cold read and phone playback belong to 07.
