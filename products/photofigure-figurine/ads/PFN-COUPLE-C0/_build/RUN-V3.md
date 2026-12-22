# v3 frame run order (PlenxAI nano-banana-pro 2K, server business, 3 credits each)

Run only after the PlenxAI top-up is confirmed. ONE job per Bash command, from the repo root, absolute job path.
`J=/Users/neovh34/Desktop/projects/worktree/madejustforyou/video-ads/products/photofigure-figurine/ads/PFN-COUPLE-C0/_build`
`F=products/photofigure-figurine/ads/PFN-COUPLE-C0/frames`

## Wave 1: scene pass (no product refs; people from the CP-2 v2 frame + cast portraits)
No product, the output IS the frame:
- `/usr/local/bin/python3 scripts/plenx_run.py $J/FF-CP-2-v3-s1.json $F/FF-CP-2-v3.png --purpose frames`
- same for CPA-1b, CP-3a -> `$F/FF-<id>-v3.png`
- CPB-1a, CPB-1b (arm B): job files written, but the guard refuses them (shot id not in "shots"; issue logged).

Product shots, product place left empty (output = scene for the red box):
- `/usr/local/bin/python3 scripts/plenx_run.py $J/FF-CPA-1a-v3-s1.json $F/FF-CPA-1a-v3-s1.png --purpose frames`
- same for CP-5, CP-6, CP-4, CP-3b, CP-7 -> `$F/FF-<id>-v3-s1.png`

## Wave 2: per product shot, after looking at its scene
1. Measure the anchor (shotlist "anchor": her face width for CPA-1a/CP-5/CP-6, her palm for CP-4, her hand for CP-3b,
   the tea-light glass for CP-7) and where the product's base sits.
2. `~/.local/share/rea-video/.venv/bin/python $J/redbox.py draw <shot> <ax0> <ay0> <ax1> <ay1> <cx> <base_y>`
   (draws the red box at mean(size_ratio) x anchor width, in a crop when the box is under 30% of frame width;
   lists refs/RB-<shot>.jpg with red_box: true; writes `$J/FF-<shot>-v3-s2.json`, method red-box, product = Image 2)
3. `/usr/local/bin/python3 scripts/plenx_run.py $J/FF-<shot>-v3-s2.json $F/FF-<shot>-v3-s2.png --purpose frames`
4. `~/.local/share/rea-video/.venv/bin/python $J/redbox.py paste <shot>` -> `$F/FF-<shot>-v3.png`
No blend pass over the placed product (lesson 2026-12-22: a pass over a frame holding the product redrew it).

## After
- CP-4, CP-7: real pier photo corner-pinned (`_build/pin_photo.py`) -> FF-CP-4-v3-photo.png, FF-CP-7-v3-photo.png;
  CP-7 real logo (`PFN-FS-C0/_build/foil_logo.py`) -> FF-CP-7-v3-logo.png.
- Measure product_box + anchor_box on each product frame into shotlist.json (ratio must sit in size_ratio, else
  regenerate, never resize by hand); compare_sheet.py; FRAMES-FOR-OWNER.jpg; open both; advance.
- Max 2 retakes per frame.
