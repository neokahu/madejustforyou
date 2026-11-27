# MJ4U-133-C0 rough-cut kit (role 06)

> **2026-11-26: no render overlays on generated clips; end card per concept. Slowed clips now default to frame REPEAT, not blend (blending ghosted moving hands; HAND-AUDIT-2026-11-26). Captions = boxed style (shared.json caption.box), auto-shrunk per card to fit the side safe zone.** (owner rulings)
> 1. If the ornament comes from a generated clip or plate, use the picture as generated (it already carries the concept design), cut at the 07 window. **No render overlay, no patches.** Pasting the flat render over a generated ornament leaves a visible "second layer" of design.
> 2. The real render goes only on dedicated product shots, such as a names close-up. Even there, **remove the generated ornament first**: on the render overlay, set `"erase": {"scale", "grow", "close", "rects", "work_scale"}` (OpenCV inpaint) and optionally `"plate_blur"` on the segment for a soft background. Check with `ROUGH_NO_OVERLAY=1 … preview` that zero generated pixels remain. If a shot can't be cleaned, tag it PLACEHOLDER.
> 3. **The end card is per concept: the recipe sets `"endcard": {"render": "products/MJ4U-133-family-wood-ornament/ads/renders/MJ4U-133-<K>-render.png"}`.** The build removes the hero photo's own ornament (soft fill, bokeh), hangs your render sharp on a gold cord with a slow push-in, keeps the same text, logo and timing, and caches it in `_kit/endcard_<render>_<hash>_….mkv`. The build stops if `endcard.render` is missing.

> **2026-11-26 (later): 25 s ads.** `duration_s` comes from the recipe (default **25.0**; 600 frames). The end card is always the last 2.5 s (**22.5–25.0 s**), and your concept's own ornament shows in the shot just before it, per `<K>/script-25s.md`. The music bed is extended automatically to the recipe length: `_kit/music_bed_norm_25s.wav` is a phrase-aligned 6.20 s loop of bed A (15.20 → 9.00 s, 120 ms equal-power crossfade) with 1.24 s of its silent lead-in removed, ending on the original resolve, at −16.1 LUFS / −1.5 dBTP; the 20 s `music_bed_norm.wav` is kept. Per-segment `"speed"` (source seconds per output second, **≥0.80**, the build refuses lower) plays the 07 window slower with **frame blending** (`"interp": "blend"`, default; `"repeat"` for frame repeat). Caption in/out times come from the script (0.2–0.5 s after a cut); `check` reports `pace_ok` (≥3.5 s, ≤2.0 w/s; hook cards exempt) and `duration_ok`. Pilot: `K10/edit/rough-recipe.json`.

Builds the 25.0 s (recipe `duration_s`) 9:16 **rough cuts** of the C0 ads from a per-concept JSON recipe. It is deterministic: the same recipe and sources always give the same frames, so the recipe is the rebuild record.

The pilot is K10 (`../K10/edit/rough-recipe.json`). Copy it for K01, K02, K04, K06 and K13.

## Requirements

You need Python 3 with Pillow and numpy, plus ffmpeg/ffprobe 6+ on PATH. The rea-video venv already has Pillow and numpy:

```bash
PY=~/.local/share/rea-video/.venv/bin/python3      # or any python with Pillow + numpy
KIT=marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py
```

Run every command from the repo root. Paths inside the recipes are repo-relative.

## Commands

| step | command | output |
|---|---|---|
| 0 · shared assets (once per round; already built) | `$PY $KIT shared` | `ROUGH-CUTS/_kit/music_bed_norm.wav` (bed A, 2-pass loudnorm to −16 LUFS / −1.5 dBTP), `endcard_hero_clean.png` (hero tree with its ornament removed), `shared-hashes.json`. The per-concept end card is built by `build` |
| 1 · layout check | `ROUGH_PREVIEW_DIR=<scratch> $PY $KIT preview <recipe> A 0 47 216 …` | single composed frames, so you can check placements fast (~3 s) |
| 2 · build | `$PY $KIT build <recipe>` | `ROUGH-CUTS/<ad_key>_916_rough.mp4` per arm (~1 min for 2 arms). The body is rendered once and streamed to every arm. |
| 3 · self-check | `$PY $KIT check <recipe>` | `<recipe dir>/rough-selfcheck.json`: probe, frames, LUFS/true peak, black/freeze, detected vs planned cuts, captions verbatim in the script, w/s, caption bbox vs safe zone, frame diff between arms |
| 4 · contact sheets | `$PY $KIT contact <recipe>` | `ROUGH-CUTS/<ad>_contact.jpg`: first and last frame, every cut ±1 frame, every caption on/off. **Look at them** (faces under the band? ornament scale? placeholder peeking?) |
| 5 · recipe doc | `$PY $KIT report <recipe>` | `<recipe dir>/rough-recipe.md` (hashes, in/out, moves, captions, measured self-check, plus your `manual_checks_md`) |

Shared settings live in `shared.json`: fps 24 (every accepted take is 24 fps), size, music, house caption style, encode, and the end-card layout. Do not change them per concept: the end card's text, logo and timing and the music must match in all 12 ads. Only the hung render differs.

## Recipe format (see `../K10/edit/rough-recipe.json`)

```jsonc
{
  "concept": "K10", "version": "rough",
  "script": "<path to the locked script.md>",      // captions are checked verbatim against it ("line 1 / line 2")
  "band_center_y": 380,                             // ONE caption band per ad; 380 = upper band y 285-475 at 1080x1920
  "hook_window_s": 3.2,
  "notes": ["…"],                                   // judgement calls, omissions, placeholders -> go into rough-recipe.md
  "segments": {
    "B2": {"type": "clip", "src": "<REVIEW-accepted-shots/...mp4>",
           "in_s": 0.75, "out_s": 3.05,             // 07 window; the build fails if the timeline needs frames past out_s
           "speed": 1.0, "reverse": false,          // speed = source seconds per output second, >=0.80 (K10 B4: 0.80); frame-blended
           "move": {"zoom": [1.0, 1.05], "src": [[x0,y0],[x1,y1]] | [x,y], "out": [x,y] | [[..],[..]], "ease": "smooth"},
           "overlays": [ … ], "patches": [ … ], "tag": "PLACEHOLDER – …"},
    "B5": {"type": "still", "src": "<first frame / plate>", "move": {…}, "overlays": [ … ]},
    "Bx": {"type": "slate", "label": "B3 MISSING – no source"},
    "B8": {"type": "endcard"}                       // per-concept end card (needs top-level "endcard": {"render": …})
  },
  "arms": [ {"id": "A", "ad_key": "MJ4U-133_C0_K10X1-H01_E0",
             "timeline": [{"seg": "B1A", "start_s": 0.0, "end_s": 2.0}],
             "captions": [{"lines": ["…", "…"], "start_s": 0.0, "end_s": 3.2, "size": 84}]}, … ],
  "body_timeline": [ {"seg": "B2", "start_s": 2.0, "end_s": 4.3}, … , {"seg": "B8", "start_s": 17.5, "end_s": 20.0} ],
  "body_captions": [ … ],
  "endcard": {"render": "products/MJ4U-133-family-wood-ornament/ads/renders/MJ4U-133-<K>-render.png"},
  "manual_checks_md": ["| check | result |", …]   // your by-eye results, copied into rough-recipe.md
}
```

**Move.** `zoom` is relative to cover-fit (1.0 = source just fills 1080×1920). The source point `src` sits at output point `out` (default the frame centre). Both can be keyframed as `[start, end]`. Use a fixed `src` with `out` = its own cover position for a push-in that keeps the subject in place (K10 B6). `ease: smooth` starts soft and is still moving on the last frame. The build clamps the move so the frame is always covered (no letterbox).

**Overlays** are placed in the segment's source pixel space, so they ride the move:
- `{"image": "ads/renders/MJ4U-133-<K>-render.png", "keys": [{"t": 0, "cx", "cy", "w", "rot?", "blur?", "opacity?"}, …], "erase": {…}}`, for dedicated product shots only (2026-11-26). `t` is seconds from the segment start. Values interpolate linearly between keys, which gives keyframed placement for a moving placeholder without a tracker. `w` is the width of the render's alpha bbox. Make it about 5 % wider than the generated placeholder so the placeholder is covered.
- Options: `sy` (vertical squash for a tilted face), `sway {amp°, period, damp, t0}` (pivot = the top of the hanger tab), `cord {len, into, width}` (gold cord drawn above the tab), `shadow {dx, dy, blur, opacity}` (output px), a `blur` key ramp (fake rack focus on the product layer).
- `{"text": {"s": "DECORATIONS", "px": 220, "index": 1, "rgba": […]}, "keys": […]}` draws marker lettering (Marker Felt Wide).

**Patches** (`[{"from": [x0,y0,x1,y1], "to": [x,y], "feather": px}]`) are feathered clone patches in source pixels. They apply to stills and to every frame of a clip. Use them to hide generated artefacts behind the real render, such as K10 B5's generated figures, or K01 B2's invented "2026" disc.

**Timing.** Cuts and captions round to the nearest 24 fps frame: 25.0 s = 600 frames (20.0 s = 480), and e.g. a 2.3 s shot at 2.0–4.3 s = f48–103 = 55 frames. Retime picture only; the music is never stretched.

## How to build the next concept (K01, K02, K04, K06, K13)

1. Copy `K10/edit/rough-recipe.json` to `<K>/edit/rough-recipe.json`. Fill `segments` from `clips-07-SUMMARY.md` § "Final per-concept source table" (accepted files are in `REVIEW-accepted-shots/<K>/`, with `in_s`/`out_s` = the 07 window), and fill the timeline and captions from the locked `<K>/script.md`. Use the hook-card sizes from BRIEF (K01 H79 two lines at 84; K13 H17 at 77).
2. Generated clips and plates go in as generated, with no render overlay (see the 2026-11-26 rule at the top). Put the real render only on dedicated product shots, and erase any generated ornament under it first. Use a labelled `slate` for any shot with no source, and a `tag` for OPEN shots.
3. Run `preview` on the key frames: the hook, frame 1 of every shot, the names beat and 17.0–17.5 s. Fix the placements, the band clearance over faces and names, and anything peeking out from behind the render.
4. Run `build` → `check` → `contact` (look at the sheets) → add `manual_checks_md` → `report`.
5. Check that the arms differ only inside the hook window (`framediff_*` in the self-check), that LUFS is −16 ±0.5 and true peak ≤ −1.0, and that there are 480 frames. Media stays out of git (all outputs go under `products/…/ROUGH-CUTS/`, which `.gitignore` covers).

## Guarantees and limits

- The encode is x264 CQP 18, closed GOP 24, no B-frames, with a forced IDR at every cut and caption change, AAC 192 kb/s, no edit list and faststart. Shared segments are byte-identical before encoding and frame-identical after decoding: K10 has 0 differing frames after 3.2 s.
- Audio is the normalised bed from frame 1. There is no ducking (no VO in C0). The AAC encoder's priming means the audio stream reports ≈19.96 s, inside ±1 frame.
- This is a rough-cut tool. It has no planar tracking, roto, occlusion mattes or per-shot 4:5 re-framing. Those come in the final (Gate D) pass.
