# MJ4U-ROSE-C0 · K21 · build recipe (role 06) · v01

Cell `MJ4U-ROSE_C0_K21X1` · 2026-12-18 · QA status: **PENDING (07)**.
Rebuild: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K21/edit/build_k21.py prep` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe (every number below, exact): `K21/edit/k21-recipe.json`; 4:5 overrides `k21-recipe.reframe45-overrides.json`; caption zones `k21-recipe.caption-zones.json`; 4:5 plan `k21-recipe.reframe45.json`. Self-check data: `K21/edit/selfcheck-916.json`, `selfcheck-45.json`.
**Rebuild proof:** arm A 9:16 re-rendered into scratch: 840 of 840 decoded frames identical (framemd5) to the delivered file.

Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet face detector) + ffmpeg 9.1 / libx264; MJ4U-133 edit kit `rough.py`, MJ4U-003 `caption_zones.py`, `music_bed.py`, `reframe_45.py`, wrapper `K21/edit/build_k21.py`. `realism_pass.py` not used (owner rejected the edit-side realism pass for the K09 look, 2026-12-03).

## Deliverables

| Ad key | File (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/cuts/`) | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_v01` (arm A, control order: built first) | `MJ4U-ROSE_C0_K21X1-H17_E0_916_v01.mp4` | fceef9baded88b96402ea12847f1998cd0d6519c344187a3712ee927023db271 |
| | `MJ4U-ROSE_C0_K21X1-H17_E0_45_v01.mp4` | 2f6fec646cc0e4beaee1348492e4793d26eb7fa9936164e623cea8b32cfff82d |
| `MJ4U-ROSE_C0_K21X1-H19_E0_v01` (arm B) | `MJ4U-ROSE_C0_K21X1-H19_E0_916_v01.mp4` | 09d79066f13837075b2b3f2b911f34cd5a5db7fd7d1f8b8591c3e693c637d680 |
| | `MJ4U-ROSE_C0_K21X1-H19_E0_45_v01.mp4` | 2dfaedbe45e66f020303df77eb080d57bf88566aacac2169e489c9bda861955a |

Contact sheets (index only): `…_916_v01_contact.jpg` (first/last, every cut ±1, every caption on/off), `…_45_v01-contact.jpg` (1 s grid).

## Render settings
1080×1920 (9:16) and 1080×1350 (4:5): sources are 1080×1920, so 1080 is the honest ceiling (no upscale to 1440). 24 fps CFR: the BOTSD clips are 24 fps motion in a 60 fps container (CLIP-5b-r2: 97 unique of 241 frames in 4 s), so 24 is the source's real rate; 0 repeated frames inside any clip segment (measured). H.264 High, yuv420p, bt709 tv range, x264 CQP 18 preset slow, GOP 24 closed, no B-frames, forced IDR at every cut and caption change, square pixels, progressive, AAC 192 kb/s 48 kHz stereo, no edit list, faststart. 840 frames = 35.000 s.

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd`, every clip; frames PlenxAI Nano Banana Pro 2K)

| Seg | Ad time | Source | sha256 (12) | In → out (src s) | 9:16 edit move | 4:5 window y0 |
|---|---|---|---|---|---|---|
| HA (A only) | 0.00-2.80 | `K21/gatec/clips/CLIP-HA-r2.mp4` | c9269669174e | 1.20 → 4.00 | push 1.00→1.05 about the card (312,808), smooth; grade gain (1.08, 0.96, 0.80), gamma 1.12, sat 1.10; card text overlay | 240 |
| HB (B only) | 0.00-2.80 | `CLIP-HB-r5.mp4` | 1b1b9db47674 | 0.45 → 3.25 | push 1.00→1.06 about the dome (480,1050) | 180 |
| 2 | 2.80-7.00 | `CLIP-2-r2.mp4` | ea02de670ab3 | 0.30 → 4.50 | none (locked) | 120 |
| 3a | 7.00-10.00 | `CLIP-3a-t2.mp4` | 497ccf7cc0ae | 0.00 → 3.00 | push 1.00→1.06 about the dome (240,1100) | 210 (override) |
| 3b | 10.00-12.20 | `CLIP-3b-two-t1.mp4` | 8d9dc1524c4d | 1.60 → 3.80 | push 1.00→1.04 about (540,1300) | 285 |
| 4b names | 12.20-18.00 | real photo `K21/refs/product/P-HERO.png` (d8209428184e) on `cuts/_prep/K21-4b-plate-2x.png` (78d61f52fc89) | | still, 5.80 s | push 1.00→1.10 about (540,1350) | 4:5 own canvas `K21-4b-plate-45-2x.png` (ed9ba4ba7072), y0 285, push 1.00→1.06 about the plate top (540,575) |
| 5a | 18.00-20.40 | `CLIP-5a-r2.mp4` | e4cddd43d180 | 0.45 → 2.85 | push 1.00→1.04 about (470,1100) | 60 |
| 5b | 20.40-23.60 | `CLIP-5b-r2.mp4` | f35e3a9539ae | 0.80 → 4.00 | static 9% crop anchored (860,1920) (no added motion) | 300, no crop (override) |
| 5c | 23.60-29.40 | `CLIP-5c-t1.mp4` | cdc2ea8c4f6b | 0.20 → 6.00 | none (generated pull-back) | 150 |
| 5d | 29.40-32.00 | still `K21/gatec/frames/ST-5d-r2.png` | 3ccc8bf53b12 | 2.60 s | push 1.00→1.06 centre | 255 |
| 6 end card | 32.00-35.00 | P-HERO + `library/brand/logo/lockup-horizontal.png` (c4bef758e30b) | | 3.00 s | plate fg_w 889 centred (540,1093), push 1.00→1.06; "Personalize yours" 76 px at y 322, logo pill at y 438 | native 4:5: plate fg_w 734 at (540,770), text y 150, logo y 262 |

4a (craft macro) does not run: the only photo is 654-714 px wide (shotlist / 05-NOTES N3 fallback: 4b runs 12.20-18.00, C3/C4 unchanged).
Real artwork appears only in 4b and the end card (sharp photo over a blurred, 40%-dimmed enlargement of itself, feathered 36 px). Plate width 889 px (1.36× upscale of the 654 px photo) instead of full width, so the names land at y ≈ 1460-1485 (lower third) instead of ≈ 1650 inside the bottom 35% UI zone; names ≈ 185 px wide (≥100), legible on all 139 frames of 4b and all 72 end-card frames.
Edit-built text: hook A's card "Sophia, / Happy / Valentine's, / W." (Bradley Hand Bold, ea54acf02ee9; ink rgb 52,30,40 at 92%, 1.2 px blur; `cuts/_prep/HA-card-text.png` c53067f7d124) on the generated blank card, static (the card never moves in the window). The body's cards (bin in 2, vase in 3a/3b) stay blank: the body is shared by both arms.

## Captions (house: Arial Bold 76 px, white, 10 px black outline, soft shadow, no box; caption sheet = `K21/script.md` "Caption sheet", 2026-12-18)
Zones chosen per card by `caption_zones.py` (YuNet faces + dome rects `caption_protect` / time-keyed `caption_protect_keys`); TOP centre y 360, LOWER centre y 1410 (9:16); 4:5 TOP box top 80 / LOWER box bottom 1200 (or centre 1125 where overridden).

| Card | On-off (s) | 9:16 zone | 4:5 zone | Note |
|---|---|---|---|---|
| H-A By Friday, only one / rose still stood. | 0.20-3.20 | TOP (forced) | TOP | 0.4 s over shot 2: hair line of both heads, eyes clear |
| H-B William finally found / a rose that stays. | 0.20-3.20 | LOWER | LOWER (centre 1125) | TOP would cover Sophia's face in HB |
| C1 But for years, William's / roses died by Friday. | 3.20-6.70 | LOWER | LOWER | script said TOP; TOP covers both faces in shot 2 |
| C2 So this year, he wanted / one that stayed. | 7.20-10.40 | LOWER | LOWER (centre 1125) | script said TOP; TOP covers William's face in 3a |
| C3 What he found held / more than a rose: | 10.40-12.20 + 12.20-13.625 | LOWER → TOP | LOWER → TOP | **split at the 3b→4b cut** (same text, gap 0): TOP covers Sophia's eyes in 3b, LOWER would cover the real photo in 4b; off at f327 (13.625) so it holds 3.21 s at 24 fps |
| C4 the two of them, with / both their names. | 14.40-17.625 | TOP | TOP | off at f423 (17.625) for 3.21 s at 24 fps |
| C5 Sophia switched it on / and pulled him close. | 18.20-20.40 + 20.40-21.60 | TOP → LOWER | TOP → LOWER (centre 1125) | **split at the 5a→5b cut**: LOWER covers the dome + her fingertip in 5a (TOP sits on her hair, eyes clear); TOP covers William's face in 5b |
| C6 This time, Friday came / and the rose stayed. | 24.20-27.40 | TOP (forced) | TOP | **re-timed** from 24.20-27.80: no zone on 5c is clear; see "Open" below |

All cards verbatim with the script; README §2a: max 2.50 w/s (C2-C6 2.49), max 13.4 cps, every card ≥ its minimum (3.14 s for 8 words), 2 lines, ≤24 chars/line, ≤8 words, gaps 0 or ≥0.5 s.

## Music
AI-generated (owner rule 2026-12-18). Google Lyria 3.5 text-to-music via AtlasCloud (paid API account), model `google/lyria-3.5/text-to-music`, prediction **219b4d2eb89f477ca06de7535d081d4c**, seed 214021, charged **$0.11** (ledger row 2026-12-18T17:22:49). Exact prompt: "Instrumental only, no vocals, no drums, no percussion. A warm, romantic, intimate film score for a Valentine's short film about a couple. Felt piano (soft, close-miked, gentle hammer noise) with soft warm string ensemble. Slow tempo, about 72 bpm, major key, tender and hopeful. Structure: [0:00 - 0:09] solo felt piano, a simple gentle melody, sparse and wry. [0:09 - 0:18] a gentle lift: soft strings enter under the piano, warmer. [0:18 - 0:24] the melody grows, strings swell. [0:24 - 0:30] the emotional peak: full but soft swell of strings and piano, tender, never loud. [0:30 - 0:34] soft resolve: strings fall away, piano settles on the home chord. [0:34 - 0:42] piano final chord rings out and fades to silence. No vocals, no choir, no drums, no beats, no synths."
- Raw: `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/_MUSIC/ROSE-lyria.mp3` (62.75 s) sha256 97dfd14bc7dce48760aaca59ebac3f0cff4fdc6f6f685c29329b8d59a94c04a0.
- Lyria ignored the timestamps (it kept building to ~55 s), so the bed is one phrase-matched splice (chroma match, no time-stretch): source 0-29.35 s + 54.00 s-end, 0.6 s equal-power (qsin) crossfade centred ≈29.05→54.30 s. Command: `ffmpeg -i ROSE-lyria.mp3 -filter_complex "[0]atrim=0:29.35,asetpts=PTS-STARTPTS[a];[0]atrim=start=54.0,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.6:c1=qsin:c2=qsin" -ar 48000 -ac 2 -c:a pcm_s16le ROSE-lyria-splice.wav` → sha256 b9e8112071b596c96f02d0a34cae52a02a8defc7ba73058f9670058825437547 (37.50 s). The track's resolve now starts ≈30 s and rings out by 35 s.
- `music_bed.py`: trim to 35.0 s from offset 0 (frame 1), 50 ms fade-in, 1.5 s fade-out, two-pass loudnorm I −16 / TP −1.5 / LRA 11 (linear). Same file and offset in both arms (round bed for all ROSE ads). No VO, no ducking.
- Licence: AI output from a paid API account, owner ruling 2026-12-18 (CLAUDE.md: ad music always AI-generated, licence check passes by owner ruling). Licence ID = the prediction id above.
- Loudness target −16 LUFS integrated, true peak ≤ −1 dBTP, measured on the encoded files.

## Self-check (measured on the encoded files)

| Check | A 9:16 | B 9:16 | A 4:5 | B 4:5 |
|---|---|---|---|---|
| spec | 1080×1920 h264 High yuv420p 24/1 sar 1:1 progressive | same | 1080×1350 same | same |
| frames / duration | 840 / 35.00 s ✓ | 840 ✓ | 840 ✓ | 840 ✓ |
| audio | AAC 2ch 48 kHz 192 kb/s | same | same | same |
| edit list | none | none | none | none |
| loudness | −15.9 LUFS, TP −3.6 dBTP ✓ | same | same | same |
| black / freeze | none / none | none | none | none |
| detected cuts = planned | yes (0 missing, 0 extra) | yes | yes | yes |
| repeated frames in clip segments | 0 | 0 | 0 | 0 |
| frame diff A vs B | 77 frames, f0-f76 (ends 3.208 s = hook window 3.20 s + the hook card's last frame); 0 after | | same: 77, f0-f76 | |
| motion gate (motion_qa.py, report only) | hook3 3.97, motion 5.02, cuts/s 0.26, onsets/s 0.26, static 22% | 4.27 / 5.03 / 0.26 / 0.26 / 23% | 4.29 / 5.53 / 0.26 / 0.40 / 31% | 4.61 / 5.54 / 0.26 / 0.37 / 31% |

Motion gate misses hook3 ≥8, motion ≥6 and static ≤10% (n=1 benchmark, report-only). Reference: the approved K09-B cut scores hook3 3.36, motion 5.99, static 2%; K21's static share comes from the slow pushes on 4b (5.8 s), 5d and the end card (11.4 s of stills).
Captions vs sheet: all verbatim. Names on ≥5 frames: 139 (4b) + 72 (end card) per ad. Pronoun pass: he/him = William, her = Sophia, only two people on screen.

## Open for 07 / the owner
1. **C6 on 5c has no clean zone (S2 candidate).** LOWER covers the lit dome on every frame; TOP touches the dome's empty glass top 24.20-~24.55 s and William's forehead ~26.5-27.4 s as the pull-back raises his head into the strip (his eyes stay left of the text). Script timing 24.20-27.80 kept the face under the card longer; 23.80-27.00 put the text on the dome top. Fix if 07 fails it: a 5c retake whose pull-back keeps both heads below y ≈ 500, or move C6 (script change, 04).
2. **Two cards change zone at a cut** (C3 at 12.20, C5 at 20.40), same text, gap 0. The only way to keep them off faces and the product; 07 to rule.
3. Script zones TOP for C1/C2/HB were wrong by detection (faces fill the top strip in shots 2, 3a, HB); moved to LOWER (zone choice, not a text or timing change).
4. 4b and the end card show the photo lit before the story's first switch-on (05-NOTES N4, known).
5. Plate width 889 px instead of BRIEF §6's full width (keeps the names out of the bottom 35% UI zone; P-HERO is 654 px wide, so full width would be a 1.65× upscale with names at y ≈ 1650).
6. No `MJ4U-ROSE-C0/CRITERIA.md` exists; checks follow the MJ4U-003 C0 criteria sheet (BRIEF: "copy of MJ4U-003 C0") and the ROSE BRIEF round standards.
7. Not done by 06 per the caller: media backup (owner asks first, CLAUDE.md), commit.
