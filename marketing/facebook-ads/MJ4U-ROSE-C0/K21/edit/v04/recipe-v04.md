# MJ4U-ROSE-C0 · K21 · build recipe (role 06) · v04

Cell `MJ4U-ROSE_C0_K21X1` · 2026-12-21 · QA status: **PENDING (07)**.
v04 = v03 with the **2026-12-21 rebuild keepers** swapped in (`K21/gatec/CLIPS-MANIFEST.md`: William re-cast with the full beard, and the generated lamp now carries its real text). v03's real-photo shots (4a, 4b, end card from `designs/K21.png`), the caption text, caption timing, the music and the round standards are kept. Edit only, no generation.
v01, v02 and v03 are immutable and stay on disk. Their exact rebuild records are in `K21/edit/v01/`, `v02/` and `v03/` (build script, recipe json, sidecars, self-checks, `recipe-v0N.md`). To rebuild an old version, copy its folder's files back into `K21/edit/`.
Rebuild v04: from the repo root, `PY=~/.local/share/rea-video/.venv/bin/python3`, then
`$PY marketing/facebook-ads/MJ4U-ROSE-C0/K21/edit/build_k21.py prep` → `build` → `check` → `contact` → `r45 build` → `check45`.
Machine recipe: `K21/edit/k21-recipe.json` (version v04); real-photo layouts in `build_k21.py` (`PHOTO_SHOTS`, `EC`, `EC45`, unchanged from v03); 4:5 overrides `k21-recipe.reframe45-overrides.json`; caption zones `k21-recipe.caption-zones.json`; 4:5 plan `k21-recipe.reframe45.json`. Self-check data: `K21/edit/selfcheck-916.json`, `selfcheck-45.json`.
Tool (free text): Python 3 (rea-video venv) + Pillow + numpy + OpenCV (YuNet) + ffmpeg / libx264. The MJ4U-133 edit kit `rough.py`, MJ4U-003 `caption_zones.py`, `music_bed.py`, `reframe_45.py`, and the wrapper `K21/edit/build_k21.py`. Deterministic: no random input.

## Deliverables (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/cuts/`)

| Ad key | File | sha256 |
|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_v04` (arm A, built first) | `MJ4U-ROSE_C0_K21X1-H17_E0_916_v04.mp4` | 8b6e621991249c4cf76dd14852d9046d9e8ec2de1912d580fee33d6ca9778e69 |
| | `MJ4U-ROSE_C0_K21X1-H17_E0_45_v04.mp4` | 836c4d8ecb16ecd24f66848a26010a79caa4810341891035bb5b46b13bb27a54 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_v04` (arm B) | `MJ4U-ROSE_C0_K21X1-H19_E0_916_v04.mp4` | 03e2e7cc244679bedcf1e760d1d2a557ce6466abc0d310f0ea2b2ebc35203a9d |
| | `MJ4U-ROSE_C0_K21X1-H19_E0_45_v04.mp4` | 7589b6c930767f8cc35e2b8dc7cdf49dbdf369600fce5c74a1bea34469036200 |

Contact sheets (index only): `…_916_v04_contact.jpg` (first/last frame, every cut ±1, every caption on/off) and `…_45_v04-contact.jpg` (one frame per second).

## What changed from v03, and why

| Shot | v03 | v04 keeper (manifest 2026-12-21) | In → out | 9:16 move | Why / measured |
|---|---|---|---|---|---|
| HA (A) | CLIP-HA-r2 | `clips/rebuild/CLIP-HA-rb-r2.mp4` | 1.20 → 4.00 | push **1.05→1.10** anchored on the bottom edge under the card (318,1920) | Manifest asks a 5 % push on the card. Anchoring it on the bottom edge lifts the dome base (raw y 1335) to ≤1306, so hook A stays LOWER (0 face, 0 lamp px). Card text re-fitted to the new blank card (x 225-412, y 745-855): overlay cx 318, cy 800, w 180. v02 grade kept |
| HB (B) | CLIP-HB-r5 | `clips/rebuild/CLIP-HB-rb-r3.mp4` | 0.40 → 3.20 | push **1.00→1.03** about (490,1700) | Manifest push 1.06 would take her eyes to the top edge (raw eyes y ≈120) or the names out of frame. 3 % keeps both. See the HB caption below |
| 2 | CLIP-2-r3 | `clips/rebuild/CLIP-2-rb-t1.mp4` | 0.80 → 5.00 | none | Roses held over the bin until src ≈3.5 s (ad ≈5.5 s), dropped by ≈3.7 s. C1 (3.20-6.70) is over visible wilted roses for 2.3 of its 3.5 s, then over the bin with the stems showing |
| 3a | CLIP-3a-t2 | `clips/rebuild/CLIP-3a-rb-t1.mp4` | 0.00 → 3.00 | push 1.00→1.06 anchored on the bottom edge (240,1920) | The lamp behind his back has its names at raw y 1295→1325; the bottom-anchored push keeps them ≤1295, above the LOWER card. C2 LOWER clear (0/0). Protect rect keyed in time (`caption_protect_keys`) |
| 3b | CLIP-3b-two-t1 | `clips/CLIP-3b-text-t1.mp4` | **1.00 → 3.20** (manifest 1.00-4.00 cut to the 2.2 s slot: the set-down and her curious look) | push 1.00→1.04 anchored (540,1920) | C3 LOWER now clear with no force (v02's hand false positive is gone) |
| 5a | CLIP-5a-r3 | `clips/rebuild/CLIP-5a-rb-t1.mp4` | 1.55 → 3.95 | push 1.00→1.04 anchored (730,1920) | Bottom anchor lifts the dome base clear of the C5 band below it |
| 5b | CLIP-5b-r2 | `clips/rebuild/CLIP-5b-rb-t1.mp4` | 0.80 → 4.00 | none (generated handheld) | v02's static 9 % crop dropped: it could not lift the lamp out of LOWER (needs ≥13 %) |
| 5c | CLIP-5c-t1 | `clips/rebuild/CLIP-5c-rb-t1.mp4` | **1.96 → 6.00** (4.04 s; manifest 0.20-6.00 trimmed to the v02 slot) | none (generated pull-back) | Shots stay ≤5 s. Starts mid-pull-back from the lit dome, ends on the cuddle. No caption |
| 5d | ST-5d-r2 | `frames/rebuild/ST-5d-rb-r2.png` (1536×2752) | 4.36 s still | push 1.00→1.06 linear, centre | C6 LOWER clear (0/0): the card sits on the nightstand front, under the lamp and the petal |
| **Hook B card** | LOWER | **fixed centre y 1040** (box 948-1153), on HB and shot 2's first 0.4 s | | | HB-rb-r3 has her face in the top strip (TOP covers her mouth and chin) and the lit lamp filling the lower third (LOWER covers its note lines). The only band clear of both is between William's chin and the dome top. Checked by eye at f6, f40 and f66: about 40 px clear of William's chin, and the dome top sits just under the card. On shot 2 the card sits under the rose heads. The detector reports face px there, but they come from its grown box on William's face plus a false positive on her forearm |
| **C5** | LOWER | **fixed centre y 1590** (box 1498-1702), on 5a and 5b | | | In 5a/5b, TOP covers William's eyes (5b 20.40-21.60) and LOWER covers the lamp's FOREVER YOURS / names. Under both lamps the band is clear on every sample (detector 0 face, 0 lamp px) |

**Unchanged from v03:** 4a / 4b / end card (frames f293-f431 and f768-f839 are identical to v03 in 9:16), every caption's text and timing, the music and mix, shot lengths (2.80 · 4.20 · 3.00 · 2.20 · 2.00 · 3.80 · 2.40 · 3.20 · 4.04 · 4.36 · 3.00), and the hook window.
**Proof:** decoded frames v03 vs v04 differ on f0-f292 and f432-f767 in 9:16 (629 frames). In 4:5 they differ on f0-f326 and f432-f767: C3's 4:5 card moved over 4a too. Decoded audio is identical to v03 in all four files.

## Sources (video route: BOTSD Seedance 2.5 1080p `sd25hd`; frames PlenxAI Nano Banana Pro)

| Seg | Ad time | Source (sha256 12) | In → out (src s) | 9:16 edit move | 4:5 window y0 / 4:5 move |
|---|---|---|---|---|---|
| HA (A) | 0.00-2.80 | `K21/gatec/clips/rebuild/CLIP-HA-rb-r2.mp4` (ef321cef183e) | 1.20 → 4.00 | push 1.05→1.10 anchored (318,1920), smooth. Grade gain (1.08, 0.96, 0.80), gamma 1.12, sat 1.10. Card text overlay `_prep/HA-card-text.png` (c53067f7d124) at cx 318, cy 800, w 180 | 300 |
| HB (B) | 0.00-2.80 | `clips/rebuild/CLIP-HB-rb-r3.mp4` (cda701ae0978) | 0.40 → 3.20 | push 1.00→1.03 about (490,1700) | **60**; 4:5-only push 1.00→1.03 anchored on the top edge (490,0) |
| 2 | 2.80-7.00 | `clips/rebuild/CLIP-2-rb-t1.mp4` (b28b69d7be25) | 0.80 → 5.00 | none | 120 |
| 3a | 7.00-10.00 | `clips/rebuild/CLIP-3a-rb-t1.mp4` (c540c61842e2) | 0.00 → 3.00 | push 1.00→1.06 anchored (240,1920) | **240**; 4:5-only no push |
| 3b | 10.00-12.20 | `clips/CLIP-3b-text-t1.mp4` (872bf74c4539) | 1.00 → 3.20 | push 1.00→1.04 anchored (540,1920) | **215** |
| 4a | 12.20-14.20 | v03: `K21.png` → `_prep/K21-4a-plate-v03.mkv` (98cb8e30cd48) | crop x 360-1680, y 712-1492 | baked pan right 65 px | 285 |
| 4b | 14.20-18.00 | v03: `_prep/K21-4b-plate-v03.mkv` (1f66d9f09e25) | crop y 352-2048 | baked push 1.00→1.06 about the names (y 1236) | 285, own clip `K21-4b-plate-45-v03.mkv` (469c9d973512) |
| 5a | 18.00-20.40 | `clips/rebuild/CLIP-5a-rb-t1.mp4` (88e74c3d7a9d) | 1.55 → 3.95 | push 1.00→1.04 anchored (730,1920) | **380** |
| 5b | 20.40-23.60 | `clips/rebuild/CLIP-5b-rb-t1.mp4` (695c56c4ea59) | 0.80 → 4.00 | none | 300, no push |
| 5c | 23.60-27.64 | `clips/rebuild/CLIP-5c-rb-t1.mp4` (e1c90f70df25) | 1.96 → 6.00 | none | 0 |
| 5d | 27.64-32.00 | still `gatec/frames/rebuild/ST-5d-rb-r2.png` (2a1a9edba4a7) | 4.36 s | push 1.00→1.06 centre, linear | 255 |
| 6 end card | 32.00-35.00 | v03: `K21.png` + logo → `_prep/endcard_ROSE-K21_5ac5093a78_1080x1920_24fps.mkv` (1299b1f2e068) | 3.00 s | whole photo 840 px, names held at y 1236, push 1.00→1.06 linear | native 4:5 `endcard_ROSE-K21_86f6c664c3_1080x1350_24fps.mkv` (044e3fac7471) |

Real artwork from the photo appears only in 4a, 4b and the end card. The generated lamps carry their own text (manifest QA: lettering exact). No overlay is placed on any generated lamp. The only composite on a generated shot is HA's card text, on the blank vase card.
Names legible on 91 frames (4b) and 72 frames (end card) per ad and format: 4b 213→227 px, end card 166→176 px (9:16); 4b 255→271 px, end card 196→208 px (4:5).

## Captions (house style: Arial Bold 76 px, white, 10 px black outline, soft shadow; sheet = `K21/script.md`; text and timing unchanged)

| Card | On-off (s) | Shots under it | 9:16 | 4:5 (centre y) |
|---|---|---|---|---|
| H-A By Friday, only one / rose still stood. | 0.20-3.20 | HA, 2 | LOWER, clear | LOWER |
| H-B William finally found / a rose that stays. | 0.20-3.20 | HB, 2 | **centre 1040** (forced; checked by eye) | **990** on HB and 2 |
| C1 But for years, William's / roses died by Friday. | 3.20-6.70 | 2 | LOWER, clear | LOWER |
| C2 So this year, he wanted / one that stayed. | 7.20-10.40 | 3a, 3b | LOWER, clear | **1190** on 3a and 3b |
| C3 What he found held / more than a rose: | 10.40-13.625 | 3b, 4a | LOWER, clear | **1190** on 3b and 4a |
| C4 the two of them, with / both their names. | 14.40-17.625 | 4b | TOP, clear | TOP |
| C5 Sophia switched it on / and pulled him close. | 18.20-21.60 | 5a, 5b | **centre 1590** (forced; detector 0/0) | **1205** on 5a and 5b |
| C6 This time, Friday came / and the rose stayed. | 27.84-31.04 | 5d | LOWER, clear | LOWER |

- **One position per card:** every card keeps one centre for its whole time on screen, in both formats.
- **README §2a:** all cards pass (max 2.49 w/s, max 13.4 cps, every 8-word card ≥3.14 s, 2 lines, ≤8 words). Gaps: 0 · 0.50 · 0 · 0.79 · 0.58 · 6.25.
- **No card covers a face or the lamp's lettering.** Checked by detector on every 6th frame, plus by eye on full-res crops (HB f6/f40/f66; 4:5 3b f241/f247/f290; 3a; 5a/5b).

## Music (unchanged from v01)
- Lyria 3.5 via AtlasCloud (paid API account), prediction **219b4d2eb89f477ca06de7535d081d4c**, seed 214021. Licence: AI output from a paid API account, owner ruling 2026-12-18; licence ID = prediction id.
- Splice `_MUSIC/ROSE-lyria-splice.wav` (b9e81120…; 0-29.35 s + 54.00 s-end, 0.6 s qsin crossfade, no time-stretch). `music_bed.py`: 35.0 s from offset 0, 50 ms fade-in, 1.5 s fade-out, two-pass loudnorm to −16 LUFS / −1.5 dBTP. Prompt and commands in `edit/v01/recipe-v01.md`.

## Render settings (unchanged)
1080×1920 and 1080×1350 (sources are 1080 px: no upscale to 1440). 24 fps CFR (the BOTSD clips are 24 fps motion in a 60 fps container). H.264 High, yuv420p, bt709 tv, x264 CQP 18 preset slow, GOP 24 closed, no B-frames, IDR at every cut and caption change, square pixels, progressive. AAC 192 kb/s 48 kHz stereo. No edit list, faststart. 840 frames. Frame 0 held 63 ms (AAC priming; 07 S3, carried).

## Self-check (measured on the encoded files)

| Check | A 9:16 | B 9:16 | A 4:5 | B 4:5 |
|---|---|---|---|---|
| spec | 1080×1920 h264 High yuv420p 24/1, sar 1:1, progressive | same | 1080×1350, same | same |
| frames | 840 ✓ | 840 ✓ | 840 ✓ | 840 ✓ |
| loudness | −15.9 LUFS, TP −3.6 dBTP ✓ | same | same | same |
| edit list / black / freeze | none | none | none | none |
| cuts (kit scdet, threshold 12) | 9 of 10 (4a→4b at f341 scores 8.48), 0 extra | same | 10 of 10, 0 extra | 10 of 10, 0 extra |
| lowest planned cut vs highest non-cut (threshold 0) | 8.48 vs 2.79 (3.0×) | 8.48 vs 3.50 (2.4×) | 12.03 vs 3.91 (3.1×) | 12.03 vs 4.26 (2.8×) |
| repeated frames inside clip segments | 0 | 0 | 0 | 0 |
| frame diff A vs B | 77 frames, f0-f76 (hook window + the hook card's last frame), 0 after | | 77, f0-f76 | |
| frame diff v03 vs v04 | f0-f292 + f432-f767; audio identical | same | f0-f326 + f432-f767; audio identical | same |
| motion gate (motion_qa.py, report only) | hook3 3.59, motion 4.75, cuts/s 0.26, onsets/s 0.29, static 33 % | 5.19 / 4.90 / 0.26 / 0.29 / 32 % | 4.06 / 5.60 / 0.29 / 0.34 / 18 % | 4.66 / 5.66 / 0.29 / 0.37 / 17 % |

## Open for 07 / the owner
1. **Two 9:16 cards sit outside the TOP/LOWER bands** (CLAUDE.md "never mid-frame"). No TOP/LOWER band is clear on these keepers, and the face/lettering rules win:
   - **Hook B at y 1040**: mid-frame, over her tee/forearm, between William's chin and the dome top.
   - **C5 at y 1590**: under the lamp, inside the Reels bottom UI area.

   The clean fixes are generative, routed to 05:
   - HB reframed with her face lower and the dome smaller or lower.
   - 5b with William's head out of the top strip.
2. **4:5 compromises (no 4:5 band holds faces and the lettered lamp in these shots):**
   - **HB 4:5 (window 60)** keeps her eyes, but the lamp shows only its dome and note lines at the frame bottom (couple and names out of frame).
   - **C2, C3 and C5 in 4:5** sit low (centre 1190-1205). Their boxes run up to ≈90 px past the 4:5 bottom-10 % line (1215).
   - **3a 4:5** trims William's crown, with his eyes in.
3. **Motion gate:** 9:16 hook3 for arm A fell 4.20 → 3.59, because the new HA wilt is slower and the push is 5 %. Report only.
4. **5c starts mid pull-back** (src 1.96), not on the lettering macro at 0.20, to stay ≤5 s in the v02 slot.
5. **Carried:**
   - Promise (names legible) at 14.21 s.
   - The real photo is lit before the switch-on.
   - C6 on 5d departs from the sheet timing (04 to confirm).
   - Rings (S3, manifest).
   - Real-time phone playback, muted then unmuted, is still to do.
6. **Registry:** four v04 rows added to `products/_registry/ad-creatives.csv` (qa_status PENDING). Not done by 06 per the caller: Sheet re-push, media backup, commit.
