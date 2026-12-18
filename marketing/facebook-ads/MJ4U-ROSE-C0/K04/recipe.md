# MJ4U-ROSE-C0 · K04 · build recipe (role 06) · v01-PREVIEW-PENDING

Cell `MJ4U-ROSE_C0_K04X1` · 2026-12-18 · QA status: **PENDING (07)** · **NOT FOR UPLOAD.**
Shot 4 (names close-up) and the end-card plate are **placeholders**: the owner's real "Nina & Tom" personalizer preview has not arrived (`designs/EXPORTS-NEEDED.md`). They are neutral dark cards with a dashed frame and the words "PLACEHOLDER · real preview pending · not for upload". No generated dome stands in for the real artwork. Every file name carries `PREVIEW-PENDING`, and no registry row was added for this version.

Rebuild: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K04/edit/build_k04.py prep` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe (exact numbers): `K04/edit/k04-recipe.json`. Sidecars: caption zones `k04-recipe.caption-zones.json`, 4:5 overrides `k04-recipe.reframe45-overrides.json`, 4:5 plan `k04-recipe.reframe45.json`. Self-check data: `K04/edit/selfcheck-916.json`, `selfcheck-45.json`.
Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet) + ffmpeg 9.1 / libx264. The MJ4U-133 edit kit `rough.py`, MJ4U-003 `caption_zones.py`, `music_bed.py`, `reframe_45.py`, and the wrapper `K04/edit/build_k04.py` (built from K21's `build_k21.py`). Deterministic, no random input.

## Deliverables (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K04/cuts/`)

| Ad key | File | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K04X1-H51_E0` (arm A, control path) | `MJ4U-ROSE_C0_K04X1-H51_E0_916_v01-PREVIEW-PENDING.mp4` | 0a9d279ec1235819d81e9478cec85805add1de7ae4f54382a4bb908c27a9c088 |
| | `MJ4U-ROSE_C0_K04X1-H51_E0_45_v01-PREVIEW-PENDING.mp4` | fa8a2b1678340e214f3d4c7114b77c1f71537eaf767a9af30f9429f31c33a500 |
| `MJ4U-ROSE_C0_K04X1-H52_E0` (arm B) | `MJ4U-ROSE_C0_K04X1-H52_E0_916_v01-PREVIEW-PENDING.mp4` | cd22ea4f93aa73643a500a978c4b256d255e6578e9c8bb40e54ba104f1009dc6 |
| | `MJ4U-ROSE_C0_K04X1-H52_E0_45_v01-PREVIEW-PENDING.mp4` | 17b5edfc1a8f50c7c17d67ecf8326483c199d11a04c8581be9eca81ac4a8246a |

Contact sheets (index only): `…_916_v01-PREVIEW-PENDING_contact.jpg` (first/last frame, every cut ±1, every caption on/off) and `…_45_v01-PREVIEW-PENDING-contact.jpg` (one frame per second).

## K21 final-QA lessons applied from the start

| Lesson (K21 `qa/QA-FINAL.md`) | K04 v01 |
|---|---|
| No card changes band while up | Every card keeps one band for its whole time, in both formats. The two hook cards that cross the 2.79 s hook cut (A: "but Nina got him…", B: "Tom said no gifts…") stay LOWER on both shots. |
| No card over a face or the dome | Dome protected by per-shot `caption_protect` rects; faces by YuNet. Remaining YuNet "hits" are false positives on hands, legs, the box and the bed (checked at full res). One exception in 4:5 only, see Open 2. |
| Every non-hook shot 2-5 s | 2.71 · 2.58 · 3.71 · 3.75 · 2.96 · 3.71 · 3.75 · 3.29 · 2.75 · 3.00. No two neighbours equal. |
| Each card over the shot that shows it | Cards re-timed (text verbatim, each ≥ its sheet length) so every body card starts ≥0.2 s after its shot's cut and ends ≥0.2 s before the next cut: each body card plays over exactly one shot. See the caption table. |
| Bottom-anchored pushes where a card sits low | Shot 3 (card 2) and 5a (card 5): pushes anchored on the bottom edge lift the dome base above the LOWER card. 5b (card 6, TOP): push anchored on the top edge moves both heads down under the card. |
| End-card push smooth | End card rendered at 2x with a linear push and downscaled; smallest frame-to-frame step 0.167 (9:16) / 0.195 (4:5), none below 0.05. |

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd` for every clip; frames PlenxAI Nano Banana Pro 2K)

Clips in `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K04/gatec/clips/` (keepers per `CLIPS-MANIFEST.md`). All 1080x1920, 24 fps motion in a 60 fps container, audio unused.

| Seg | Frames (ad time) | Source (sha256 12) | In → out (src s) | 9:16 edit move | 4:5 window y0 |
|---|---|---|---|---|---|
| HA (A) | 0-67 (0.00-2.79) | `CLIP-HA-t1.mp4` (59f3f20572f6) | 0.00 → 2.79 | push 1.00→1.06 centre, from frame 1 | 210 |
| HB (B) | 0-67 (0.00-2.79) | `CLIP-HB-t1.mp4` (bb0ea13024d9) | 0.60 → 3.39 | push 1.00→1.06 about Tom's face (700,700) | 330 (override) |
| 2a | 67-132 (2.79-5.50) | `CLIP-2a-t1.mp4` (7b73152e4b5c) | 0.50 → 3.21 | none (locked by design) | 285 |
| 2b | 132-194 (5.50-8.08) | `CLIP-2b-t1.mp4` (0c3376412ce5) | 0.80 → 3.38 | drift right 42 px at a 1.04 crop, linear (05-NOTES N2) | 225 |
| 3 | 194-283 (8.08-11.79) | `CLIP-3-t1.mp4` (825d5f0a36b1) | 0.25 → 3.96 | push 1.04→1.08 anchored bottom (540,1920) | 285 |
| 4 | 283-373 (11.79-15.54) | **PLACEHOLDER** `cuts/_prep/K04-4-PLACEHOLDER-2x.png` (0e70eb6a925c) | still | push 1.00→1.06 centre, linear | 285 |
| 4b | 373-444 (15.54-18.50) | `CLIP-4b-t1.mp4` (3cacaa76306d) | 0.60 → 3.56 | push 1.00→1.06 centre | 255 |
| 5a | 444-533 (18.50-22.21) | `CLIP-5a-r2.mp4` (f518e3e3ca4b) | 0.00 → 3.71 | push 1.03→1.07 anchored bottom (540,1920) | 285 |
| 5b | 533-623 (22.21-25.96) | `CLIP-5b-t1.mp4` (a3e675c6004b) | 0.00 → 3.75 | push 1.00→1.08 anchored top (300,0) | 215, 4:5-only push 1.00→1.03 (override) |
| 5c | 623-702 (25.96-29.25) | `CLIP-5c-t2.mp4` (2b092ab692f8) | 0.30 → 3.59 | none (generated arc) | 315 |
| 5d | 702-768 (29.25-32.00) | `CLIP-5d-r2.mp4` (d1aaabe5c491) | 0.40 → 3.15 | push 1.00→1.05 centre | 285 |
| 6 end card | 768-840 (32.00-35.00) | **PLACEHOLDER** plate (built in code) + `library/brand/logo/lockup-horizontal.png` (c4bef758e30b) | 3.00 s | "Personalize yours" 76 px at y 322, logo pill at y 438, dashed plate 889x980 at (540,1093), push 1.00→1.06 linear, 2x render. Render file `_prep/endcard_ROSE-K04-PLACEHOLDER_25ad1bd5d6_1080x1920_24fps.mkv` (f9bc5e63d5c7) | native 4:5: text y 150, logo y 262, plate 734x820 at (540,770); `…_16618fe98e_1080x1350_24fps.mkv` (baba76c12936) |

Dome `caption_protect` rects (source px) are in the JSON recipe per segment.

## Captions (house style: Arial Bold 76 px, white, 10 px black outline, soft shadow; sheet = `K04/script.md`)

| Card | Sheet on-off | Built on-off (s) | Shot under | 9:16 | 4:5 |
|---|---|---|---|---|---|
| H-A1 Tom banned / Valentine's gifts, | 0.20-2.60 | 0.208-2.583 | HA | LOWER, clear | LOWER |
| H-A2 but Nina got him / one anyway. | 2.60-5.20 | 2.583-5.208 | HA → 2a (by script design) | LOWER, clear | LOWER |
| H-B1 Tom said no gifts / this year, | 0.20-3.00 | 0.208-3.000 | HB → 2a (by script design) | LOWER (forced: one band; TOP meets Tom's head on 2a) | LOWER (forced) |
| H-B2 and he meant it. | 3.00-5.20 | 3.000-5.208 | 2a | LOWER, clear | LOWER |
| 1 So Tom wouldn't / even look. | 5.20-7.50 | **5.708-7.875** | 2b | TOP, clear | TOP |
| 2 But Nina held it up, / watching his face. | 7.50-10.70 | **8.375-11.583** | 3 | LOWER, clear | LOWER |
| 3 It looked just like them, / names and all, | 11.20-14.40 | **12.083-15.292** | 4 (placeholder) | TOP, clear | TOP |
| 4 so Tom's stern face / gave up. | 14.90-17.40 | **15.792-18.292** | 4b | TOP, clear | TOP |
| 5 Mr. No Gifts gave it / his own nightstand. | 17.90-21.20 | **18.792-22.000** | 5a | LOWER (forced: TOP = Tom's head; LOWER on the drawer, his hand, the bed) | LOWER |
| 6 The couple on it / gave Tom an idea, | 21.70-24.90 | **22.500-25.708** | 5b | TOP (forced: LOWER = the lit dome; card sits above Tom's hair, gap ≈30 px at full res) | TOP (forced) |
| 7 so he carried Nina / just like them. | 25.60-28.60 | **26.208-29.042** | 5c | LOWER (forced: TOP = both faces; dome at x ≤180 clear of the card x 200-879) | LOWER |

All text verbatim with the sheet. README §2a: max 2.49 w/s, max 12.5 cps, every card ≥ its minimum (8 words 3.208 s, card 1 2.167 s vs 2.15, card 4 2.50 vs 2.48, card 7 2.833 vs 2.81), 1-2 lines, ≤8 words. Gaps 0 or 0.50 s. Every card change is ≥5 frames (0.21 s) from a cut. Words per ad: 60 + end card 2 (unchanged).
**Card 7 judgement:** kept the written line, not the fallback. 5c shows Tom holding Nina up in his arms (side carry), and the lit print on the dome in the same frame shows a man carrying a woman, so "carried Nina just like them" matches the picture. Re-check when the real preview arrives: if its printed pose is not a carry, card 7 switches to the fallback "so he pulled Nina / close, just like them." (same timing).

## Music
- Shared round bed `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/_MUSIC/ROSE-lyria-splice.wav` (b9e8112071b5…), same as K21. AI-generated: Google Lyria 3.5 via AtlasCloud, prediction 219b4d2eb89f477ca06de7535d081d4c (licence ID). Licence: owner ruling 2026-12-18 (AI output from a paid API account).
- `music_bed.py`: 35.0 s from offset 0, 50 ms fade-in, 1.5 s fade-out, two-pass loudnorm to −16 LUFS / −1.5 dBTP → `_prep/music_ROSE-lyria-splice_35s.wav` (da54789678d4). No VO, so −16 LUFS integrated. No time-stretch.

## Render settings
- 1080×1920 and 1080×1350 (sources are 1080 px; no upscale to 1440).
- 24 fps CFR (BOTSD clips are 24 fps motion in a 60 fps container; 0 repeated frames in any clip segment).
- H.264 High, yuv420p, bt709 tv range, x264 CQP 18 preset slow, GOP 24 closed, no B-frames, forced IDR at every cut and caption change, square pixels, progressive. AAC 192 kb/s 48 kHz stereo, no edit list, faststart, 840 frames. Frame 0 is held 63 ms (AAC priming absorbed, as K21; container 35.021 s).

## Self-check (measured on the encoded files)

| Check | A 9:16 | B 9:16 | A 4:5 | B 4:5 |
|---|---|---|---|---|
| spec | 1080×1920 h264 High yuv420p 24/1, sar 1:1, progressive | same | 1080×1350, same | same |
| frames | 840 ✓ | 840 ✓ | 840 ✓ | 840 ✓ |
| audio | AAC 2ch 48 kHz 192 kb/s | same | same | same |
| loudness | −15.9 LUFS, TP −3.6 dBTP ✓ | same | same | same |
| edit list / black / freeze | none / none / none | same | same | same |
| cuts (scdet 12) | 9 of 10, 0 extra | 9 of 10, 0 extra | 10 of 10 | 10 of 10 |
| cut score (scdet 0): lowest planned cut / highest non-cut | 11.25 (5c→5d) / 1.80 (6.2×) | 11.25 / 1.90 (5.9×) | 5.2× | 4.8× |
| repeated frames in clip segments | 0 | 0 | 0 | 0 |
| stills move (smallest step, shot 4 / end card) | 0.147 / 0.167 | same | 0.200 / 0.195 | same |
| frame diff A vs B | 125 frames, f0-f124 (ends 5.208 s = hook-caption window), 0 after | | 125, f0-f124 | |
| decoded audio | identical in all four files (md5 0afb7fae…) | | | |
| captions vs sheet | verbatim, all README §2a rules pass | same | same cards and timing | same |
| names on ≥5 frames | **not measurable: placeholder** | | | |
| motion gate (motion_qa.py, report only) | hook3 4.67, motion 4.51, cuts/s 0.29, static 25% | 4.20 / 4.46 / 0.29 / 24% | 5.47 / 4.92 / 0.29 / 24% | 4.85 / 4.86 / 0.29 / 23% |

The only "missing" 9:16 cut is 5c→5d (standing carry → sitting on the bed, same room and light), which the kit's colour detector scores 11.25 against its 12 threshold; it is a clean hard cut by eye and 6× above any non-cut frame. The motion gate misses hook3 ≥8, motion ≥6 and static ≤10% (report only, as K21; the two 3-4 s stills carry part of the static share).

## Open for 07 / the owner
1. **Placeholders (blocks upload).** Shot 4 and the end-card plate wait on the real "Nina & Tom" preview. When it arrives: build shot 4 and the end card with K21's real-photo plate method (`build_k21.plate`), card 3 stays TOP above the plate, re-run zones, check names on ≥5 frames, publish as v02 with registry rows. The personalization promise (names legible) cannot be measured on v01.
2. **4:5 shot 5b.** 1350 rows cannot hold the TOP card, both heads and the whole dome (hair crown ≈ y 360 to dome base ≈ y 1610 raw). Chosen: card above Tom's hair, the lower part of the black dome base trimmed (glass, rose and print stay in). LOWER would cover the lit dome.
3. **4:5 shot 3.** Window y0 285 trims the top of Tom's head above the brows (eyes in); lowering it puts card 2 on the dome base.
4. **Card timings moved from the sheet** (text unchanged, each card ≥ its sheet length; body shots re-cut within the same 35 s): cards 1-7 start 0.3-0.9 s later so each sits over the one shot that shows it. 04 should confirm the sheet change.
5. **Hook cards that cross the hook cut** (H-A2 on HA's last 0.21 s; H-B1 on 2a's first 0.21 s) are by script design (round standard: hook picture to 2.80 s, hook captions to 5.20 s). Same band on both sides.
6. Carried from the clips manifest (05/07 shot mode): small ring on Nina's hand in 4b (src 3.0-3.5 = ad 17.94-18.44 s, inside the window) and on Tom's left hand in 5a (src 2.5-3.5 = ad 21.0-22.0 s); 2a dome under 1/6 width with a soft print; product plates in every clip are PROVISIONAL until the real preview.
7. Not done by 06 per the caller: registry row, media backup, commit, opening files. Muted cold read and phone playback are 07's.
