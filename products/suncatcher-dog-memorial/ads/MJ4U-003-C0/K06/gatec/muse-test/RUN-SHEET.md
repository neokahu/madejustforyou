# Muse one-shot tests 2-4: H04 door swing, 5b hands with the collar, 5d two people (prepared 2026-11-30)

Same method as H50 v3: Muse Image makes the first frame, then Muse Video animates it with the product reference attached. New in these three: **the collar gets its own reference image** (`refs/P1-COLLAR.png`, cut from the accepted L1 hall plate: faded red woven nylon, brass buckle, round brass tag) and is described exactly, the same way the panel is.

Settings for every run: 9:16. Video at the same settings as H50 v3 (720p, 10 s), so the usage numbers compare.

## Order and what to upload

Before step 1, write down the weekly-usage %. After every step, write it down again (table in `RESULTS.md`).

| # | Folder | Step | Upload, in this order | Prompt | Save the result as |
|---|---|---|---|---|---|
| 1 | `H04-door-swing/` | Image | `img-1` → `img-2` → `img-3` | `STEP1-IMAGE-PROMPT.txt` | `muse-image.png` |
| 2 | `H04-door-swing/` | Video | your `muse-image.png` → `vid-2` → `vid-3` | `STEP2-VIDEO-PROMPT.txt` | `muse-video.mp4` |
| 3 | `5b-hands-collar/` | Image | `img-1` → `img-2` → `img-3` → `img-4` → `img-5` | `STEP1-IMAGE-PROMPT.txt` | `muse-image.png` |
| 4 | `5b-hands-collar/` | Video | your `muse-image.png` → `vid-2` → `vid-3` | `STEP2-VIDEO-PROMPT.txt` | `muse-video.mp4` |
| 5 | `5d-two-people/` | Image | `img-1` → `img-2` → `img-3` → `img-4` → `img-5` | `STEP1-IMAGE-PROMPT.txt` | `muse-image.png` |
| 6 | `5d-two-people/` | Video | your `muse-image.png` → `vid-2` → `vid-3` | `STEP2-VIDEO-PROMPT.txt` | `muse-video.mp4` |

If Muse Video takes only two images: upload the frame and `vid-2`, and use `STEP2-VIDEO-PROMPT-2img.txt` instead (same prompt without the collar image).

If a Muse frame is clearly wrong (two panels, wrong person, panel far too big, panel looks pasted on): run the image step once more (take 2) before any video.
- **5b only:** if take 2 also fails, run the video from `vid-1-FALLBACK-nbp-frame.png` (the NBP one-pass frame) so the video test still happens.
- **H04:** a new one-pass NBP frame (no placement) is in the folder as `vid-1-FALLBACK-nbp-onepass-frame.png`. It hangs naturally in the glass. You can also run the Muse video from it, for a like-for-like video comparison with the H3 clip.
- **5d has no fallback frame.** Its NBP frame came from the Seedream box placement and looks pasted on (owner, 2026-11-30).

## What each test answers

| Test | Shot job | Pass if |
|---|---|---|
| H04 | door swings in, panel moves with the glass, no people (H3 gave no swing) | the door visibly opens by ~2-3 s; panel sways and settles, never turns edge-on, artwork holds; collar stays red nylon on the hook |
| 5b | three hands, collar held beside the panel | 5 fingers per hand on every frame; collar beside the panel, never across it; collar stays red woven nylon with the brass buckle; panel artwork holds |
| 5d | two people, small lean, panel hung in the door glass | she leans onto his arm and stays; both faces stay the same people; panel stays still on the glass with its artwork; collar unchanged; no crying |

Drop the files back in each folder with the names above. I then make the contact sheets, the panel and collar zooms, and the side-by-side with the H3 clip of the same shot.

## If all three pass: K06 arm A on Muse

Arm A needs 8 generated frames and 6 clips. Shot 4 and the end card use the real artwork, no generation.

| Shot | Frame | Clip | Status |
|---|---|---|---|
| H50 | done (H50 test) | v3 done; re-run once with the collar lock (v3's collar turned to brown leather) | 1 video |
| 2a, 2b | new | stills, moved in the edit | 2 images |
| 3 | new | new | 1 image + 1 video |
| 5a | new | new | 1 image + 1 video |
| 5b, 5d | from these tests | from these tests | 0 |
| 5c | new | new (6 s, two-step action) | 1 image + 1 video |

So about 5 images and 4 videos after the tests, plus retakes. Same edit as `cuts/K06-A-rough.mp4`, then a side-by-side cut and the real cost per ad: total weekly-usage % for one ad vs about $2 on NBP + H3.
