# MJ4U-003-C0 · K06 · owner-review rough cuts (role 06, 2026-11-30)

Arm A `MJ4U-003_C0_K06X1-H50_E0_v01` → `K06-A-rough.mp4` · Arm B `MJ4U-003_C0_K06X1-H04_E0_v01` → `K06-B-rough.mp4`.
9:16 only, 1080×1920, 24 fps, 25.00 s (600 frames). **Rough cut for owner review, not a Gate D deliverable** (no 4:5, 768P sources upscaled, placeholder music). QA status: PENDING (not sent to 07).

Media root: `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/gatec/` (gitignored). Outputs in `cuts/`:
`K06-A-rough.mp4`, `K06-B-rough.mp4`, `K06-{A,B}-rough-contact.jpg` (one frame per shot, mid-shot), `K06-{A,B}-rough_contact.jpg` (kit index sheet: every cut ±1 frame, every caption on/off, first/last), `_prep/` (prepared stills + cached end card).

## How it is built

Tool: the MJ4U-133-C0 rough-cut kit (`marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py`: PIL + numpy + OpenCV + ffmpeg 8.1, deterministic), driven by a K06 wrapper that overrides only round differences:
- `gatec/rough_k06.py` (wrapper) + `gatec/rough-recipe.json` (exact in/out, moves, captions). Self-check JSON: `gatec/rough-selfcheck.json`.
- Captions: round house style E4 (Arial Bold **76 px**, white, 10 px black outline + soft shadow, hard on/off), one fixed band centred y 1140 (bbox y 1054–1247). Not 133's boxed style (that was a 133-only ruling).
- End card: kit layout ("Personalize yours" at y 322, logo lockup in its pill at y 438), over a **moving plate of `designs/K06.png`**: blurred dimmed artwork fills the frame, the sharp artwork (feathered top/bottom, 1280 px wide) on top, both pushing 1.00 → 1.06 about the panel centre. Text at 76 px (133 kit used 84).
- Encode (kit): x264 high CQP 18, yuv420p bt709, GOP 24 closed + IDR at every cut and caption change, AAC 192k 48 kHz stereo, no edit list, faststart.

```bash
PY=~/.local/share/rea-video/.venv/bin/python3     # Pillow + numpy + OpenCV
G=marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py
$PY $G prep      # _prep/ST-2b-coatfix.png, _prep/K06-shot4-canvas.png
$PY $G build     # both arms (end card cached in _prep/ on first build)
$PY $G check     # -> gatec/rough-selfcheck.json
$PY $G contact   # both contact sheets per arm
```

## Sources, in/out (timeline frames at 24 fps)

| shot | timeline (s) | frames | source | sha256 (12) | in–out (s) | picture treatment |
|---|---|---|---|---|---|---|
| H50 (A) | 0.00–2.40 | 0–58 | `clips/CLIP-H50.mp4` | 1297705808fc | 0.00–2.40 | as generated, cover-fit (in-clip move) |
| H04 (B) | 0.00–2.40 | 0–58 | `clips/CLIP-H04.mp4` | 7b1d3be76fbe | 1.50–3.90 | as generated; skips the 0.25–1.25 s panel wobble |
| 2a | 2.40–3.60 | 58–86 | `ff/ST-2a.png` | 8bcc277488bf | still | push 1.00→1.06 centred on her hand (src 1200,1080) |
| 2b | 3.60–4.60 | 86–110 | `cuts/_prep/ST-2b-coatfix.png` (from `ff/ST-2b.png` b4ce216aa833) | 21e8917346ba | still | push 1.00→1.08 centred on Bear's head (src 688,1120) |
| 3 | 4.60–7.90 | 110–190 | `clips/CLIP-3.mp4` | 68eed649e703 | 0.00–3.30 | as generated |
| 4 | 7.90–10.40 | 190–250 | `cuts/_prep/K06-shot4-canvas.png` (from `designs/K06.png` 4c1cc9cec91c) | c1fe6c3a48e1 | still | shot list §4: crop 1560→1400 px wide on the 2048×3000 canvas, centre x 1075, silhouette centre fixed at 34 % height (push 1.114×) |
| 5a | 10.40–13.20 | 250–317 | `clips/CLIP-5a-v2.mp4` | f9b6ff83d5da | 0.00–2.80 | as generated (full lift off the hook) |
| 5b | 13.20–16.20 | 317–389 | `clips/CLIP-5b.mp4` | bbcaa519d8ce | 1.00–4.00 | as generated |
| 5c | 16.20–19.60 | 389–470 | `clips/CLIP-5c.mp4` | 5a2b8d5b6806 | 0.00–3.40 | as generated: Mom at the collar on its hook, he presses the cup and lets the panel hang; ends before he steps back |
| 5d | 19.60–22.50 | 470–540 | `clips/CLIP-5d.mp4` | c305488574e4 | 1.00–3.90 | as generated: the lean lands at ≈1.3 s into the shot |
| 6 end card | 22.50–25.00 | 540–600 | `cuts/_prep/endcard_K06_690bd73f92_1080x1920_24fps.mkv` | 676bbd9d8549 | — | moving K06 plate + text + logo |

Prep details: **2b coat fix** = inside the print rectangle only (x 148–1380, y 888–1872), pixels with hue 0–45°/340–360°, value <0.42 and saturation 0.12–0.75 (mask `_prep/ST-2b-coatfix-mask.png`, closed + 3 px feather) are replaced by a cool near-neutral of their own luminance (R 0.80, G 0.84, B 0.92). The red collar and grass stay out of the mask. **Shot-4 canvas** = the export pasted pixel-exact at (0,0) on 2048×3000; rows 2048–3000 are a PIL extension of the white sill (mean of the last 8 rows blended over 260 px into a stretched, 40 px-blurred copy of the bottom 300 rows, then a 6 px blur). No generator used anywhere.

Music: MJ4U-133 bed A, 25 s loop `ROUGH-CUTS/_kit/music_bed_norm_25s.wav` (8563220a8cdc), offset 0, from frame 1, no ducking (no VO). **Placeholder**: the MJ4U-003 round bed is not chosen yet (BRIEF Producer ruling 3), and that bed's commercial-use confirmation is still owed.

## Self-check (measured on the encoded files)

| check | arm A | arm B |
|---|---|---|
| sha256 (12) | 87aec40379a3 | 5db16ee7951c |
| video | H.264 High 1080×1920 yuv420p 24/1 SAR 1:1 progressive | same |
| frames | 600 (target 600) | 600 |
| audio | AAC stereo 48 kHz 192 kb/s | same |
| edit list | none | none |
| loudness | −16.1 LUFS, −1.5 dBTP | −16.1 LUFS, −1.5 dBTP |
| black / freeze ≥0.5 s | none / none | none / none |
| detected cuts = planned (scdet 12, ±1 f) | yes, 0 missing, 0 extra | yes |
| frames differing A vs B | f0–f109 (ends 4.583 s, inside the 4.60 hook window); 0 after | |

**Captions vs script caption sheet** (all verbatim, line breaks as the sheet; times snap to the nearest 24 fps frame, max error ½ frame):

| card | script on–off | built on–off | w/s | bbox (x0,y0,x1,y1) |
|---|---|---|---|---|
| A1 He noticed Mom never / took Bear's collar | 0.20–3.05 | 0.208–3.042 | 2.47 | 126,1055,956,1232 |
| A2 off its hook. | 3.05–4.60 | 3.042–4.583 | 1.95 | 315,1100,762,1186 |
| B1 Mom kept Bear's / collar on its hook. | 0.20–4.60 | 0.208–4.583 | 1.60 | 206,1055,872,1232 |
| 3 Her son picked Bear's / breed from over 100, | 4.60–7.90 | 4.583–7.917 | 2.40 | 134,1055,947,1241 |
| 4 and added Bear's / name for Mom. | 7.90–10.40 | 7.917–10.417 | 2.40 | 215,1055,864,1232 |
| 5a Mom finally took / the collar down, | 10.40–13.20 | 10.417–13.208 | 2.15 | 232,1054,849,1241 |
| 5b and held it up / to Bear's suncatcher. | 13.20–16.20 | 13.208–16.208 | 2.33 | 144,1055,932,1232 |
| 5c They hung Bear's / suncatcher by the collar. | 16.20–19.60 | 16.208–19.583 | 2.07 | 83,1055,994,1247 |
| (wordless peak) | 19.60–22.50 | no caption | | |
| End: Personalize yours | 22.50–25.00 | 22.50–25.00 (end-card element) | | |

All caption boxes sit inside x 65–1015, y 269–1248 (top 14 %, bottom 35 %, 6 % sides). Gaps are 0 except the planned wordless peak (2.9 s).

**Name size in shot 4:** "Bear" is 147 px wide in the export. Scale is 0.692 at the first frame and 0.771 at the last, so the name is **102 → 113 px** at 1080w, ≥100 px on all 60 frames. The silhouette sits at y ≈326–980 (start) and ≈288–1017 (end), clear of the caption band (y ≥1054). On the end card the name is ≈92 px (1280/2048 scale; not the read beat).

## Deviations from the shot list / open points for the owner

1. **H50 divider-line wipe: skipped.** The H50 clip has no split composition: the son's face and body are in frame from 0.00, and a line at y 960 would cut across his body and the panel. Arm A's **sync hit at 0.30 s (AU1)** is also omitted (no SFX asset, no paid calls).
2. **Arm A caption over the panel, 0.2 to ≈0.8 s.** In CLIP-H50 the panel starts at y ≈990–1230, inside the caption band, and rises clear by ≈1.0 s (the shot list's risk R2, but longer than its 0.3 s). Card A1 still starts at 0.20 per script.
3. **5b: the caption covers the panel's lower part** (bottom frame bar and the florals at the silhouette base) for the whole shot. The clip frames the panel at y ≈840–1280, not the planned 420–900, and one fixed band per ad cannot dodge it. E65 risk. Fixes: re-roll 5b framed higher, or reframe in Gate D.
4. **5a:** the caption top touches the son's hands under the panel. The panel itself is clear.
5. **H04:** window 1.50–3.90 avoids the wobble. The clip shows no door swing (only camera drift and parallax), so arm B's planned "door opens" surprise (E28) is not in the picture.
6. **5c:** the clip opens with Mom's hand already at the collar on its hook. The "puts it back first" beat reads only as her hand at the hook, then the hang. Mom never touches the chain.
7. **5b action** differs from the plan: the son holds the panel up by its chain from above, not by its bottom corners. The panel, the collar and both chins still read.
8. **2b coat fix applied** (local cool + desaturate, mask saved). The coat now reads black. Check that the fur edge looks natural at full size.
9. **Shot 4:** the white sill extension sits under the caption. White text there relies on the outline (E64 contrast check at QA). No grade was applied to match shots 3/5a: the export's own colours are kept.
10. **No grade** on any shot (the 133 kit has none either). Generated clips are used as generated.
11. **Music is a placeholder** (133 bed A); the round bed and its licence evidence are owed before any Gate D build.
12. **Resolution:** 768×1344 sources are upscaled about 1.43× to 1080×1920. Fine for review only; never deliver these as 1440 (E21).
13. Not done in this pass: 4:5 cuts, backup, log row in `ad-creatives.csv`, 07 hand-off (QA PENDING).
