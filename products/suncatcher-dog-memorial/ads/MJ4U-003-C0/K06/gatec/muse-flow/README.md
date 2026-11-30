# Muse full flow: every image and every video made on Muse (K06, 2026-11-30)

The only outside input is the real product artwork (`S0-product/`, name-free, made from the store design). Muse makes everything else: cast, set, scene frames and clips. Nothing comes from NBP or H3.

## Run order (save each result with the exact name shown)

**Stage 1: cast and set (text only, no uploads); make once, shared by all three tests**
| # | paste | save as |
|---|---|---|
| A | `S1-cast-and-set/A-son-PROMPT.txt` | `S1-cast-and-set/son.png` |
| B | `S1-cast-and-set/B-mom-PROMPT.txt` | `S1-cast-and-set/mom.png` |
| C | `S1-cast-and-set/C-hall-PROMPT.txt` | `S1-cast-and-set/hall.png` |

**Stage 2: scene frames (upload in this order, then paste the prompt)**
| test | upload, in order | paste | save as |
|---|---|---|---|
| T1 door swing (H04) | hall.png, product-back.png | `T1-H04-door/1-FRAME-PROMPT.txt` | `T1-H04-door/frame.png` |
| T2 hands + collar (5b) | son.png, mom.png, product-front.png, hall.png | `T2-5b-hands/1-FRAME-PROMPT.txt` | `T2-5b-hands/frame.png` |
| T3 mother's lean (5d) | hall.png, mom.png, son.png, product-front.png | `T3-5d-lean/1-FRAME-PROMPT.txt` | `T3-5d-lean/frame.png` |

**Stage 3: videos (attach two images: the frame first, the product second)**
| test | attach | paste | save as |
|---|---|---|---|
| T1 | T1 frame.png, product-back.png | `T1-H04-door/2-VIDEO-PROMPT.txt` | `T1-H04-door/clip.mp4` |
| T2 | T2 frame.png, product-front.png | `T2-5b-hands/2-VIDEO-PROMPT.txt` | `T2-5b-hands/clip.mp4` |
| T3 | T3 frame.png, product-front.png | `T3-5d-lean/2-VIDEO-PROMPT.txt` | `T3-5d-lean/clip.mp4` |

If a stage-1 or stage-2 image is wrong (wrong age, a ring, a second panel, a brown collar), redo it before going on: every later step inherits it.

## Usage log (Muse weekly %, note before and after each step)
Start: 7 % used (1 image + 3 videos on the H50 test).
| step | before | after |
|---|---|---|
| A son | | |
| B mom | | |
| C hall | | |
| T1 frame | | |
| T2 frame | | |
| T3 frame | | |
| T1 clip | | |
| T2 clip | | |
| T3 clip | | |

Total ≈ 6 images + 3 videos. From the H50 numbers, expect ≈ 10–12 %.

## What gets checked
- Cast and set: ages (mom 62–68, son 32–38), wardrobe exact, bare hands; the hall has the slate-blue door, empty glass, and a faded red nylon collar on a brass hook.
- Frames: the panel matches the real artwork and is about 6 in; one panel only; the people match the stage-1 sheets.
- Clips: panel close-ups every 1.5 s against the product; the collar keeps its colour; the action happens; no crying; 5 fingers per hand. Side by side with the H3 clips (`../clips/CLIP-H04.mp4`, `CLIP-5b.mp4`, `CLIP-5d.mp4`).
- Cost: usage % per step → the cost of one full ad on Muse vs ≈$2 on NBP + H3.
