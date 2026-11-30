# Muse full flow: image → video, one clip per test (K06, 2026-11-30)

Each test makes its frame in Muse Image, then animates it in Muse Video. Nothing comes from NBP or H3.
Built on what worked in the H50 test (`../muse-test/RESULTS.md`): attach the product picture to the video step, describe the product exactly (including what it must NOT have), locked camera, one action in the first 2–3 s then a hold, calm faces described positively, and now **the collar locked as well** (it turned brown leather in v3).

## How to run each test
1. **Image:** in Muse, upload `step1/` images **in number order**, paste `step1/PROMPT-IMAGE.txt`. Save the result as `step1/muse-frame.png` (or .webp).
2. **Video:** attach **two** images: first your `muse-frame`, then `step2/2-*.png` (the product). Paste `step2/PROMPT-VIDEO.txt`. Save as `step2/muse-clip.mp4`.
3. **Usage:** note Muse's weekly-usage % before and after each step in the table below.

| test | shot | what it tests | image % | video % |
|---|---|---|---|---|
| T1-H04-door | arm B hook: panel in the door glass from outside, door swings inward | product motion (H3 failed: no swing, the panel wobbled); mirrored back view | | |
| T2-5b-hands | close-up: his hands hold the panel, her hand holds the collar beside it | 4 hands + collar + product in one frame (the anatomy risk) | | |
| T3-5d-lean | from behind: mother leans her head on her son's arm, panel in the glass | two people kept apart, a small hung panel, emotion without crying | | |

Start at usage % (owner, 2026-11-30): 7 % used after 1 image + 3 videos.

## What I check on each result
- **Frame:** the panel matches the real artwork, nearly square, the right size; the people match the cast; the collar is faded red nylon; no extra panel.
- **Clip:** close-ups of the panel every 1.5 s against the product picture; the collar holds its colour; the action happens; no crying; hands keep 5 fingers.
- **Compare:** each clip side by side with the H3 version (`../clips/CLIP-H04.mp4`, `CLIP-5b.mp4`, `CLIP-5d.mp4`).
