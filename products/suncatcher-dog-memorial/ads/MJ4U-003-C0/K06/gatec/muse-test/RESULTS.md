# Muse test, K06 H50 (2026-11-30, run by hand in the Muse app)

| take | frame | product hold over 10 s | action | acting | other |
|---|---|---|---|---|---|
| H3 (baseline) | NBP one-pass | panel turns narrow after ~2.3 s | lift partly, then presses it to the wall | neutral | 5 s, $0.20 |
| Muse v1 | Muse Image | **fails at ~4 s**: the dog turns to face camera, red collar on it | lifts beside the collar | cries (overacted) | 10 s, 720p, native audio |
| Muse v2 | Muse Image | holds; small frame and flower drift | no lift | still cries despite the prompt | locked camera, exact product description |
| Muse v3 | Muse Image + P2-SCENE attached | **holds all 10 s**: back-view silhouette, heart, florals, sky, frame | lifts to chest as asked | calm, warm smile ✓ | **collar turns from red nylon to brown leather by ~5 s**; push-in stronger than asked |

What made v3 work: the product reference was attached as a 2nd image; the picture was described exactly, including what it must not have; "locked-off camera"; one move in the first 2 s, then a hold; the face was described positively ("dry eyes, warm smile, remembering a happy day") with no "sad" or "tender".
Open: lock the collar the same way as the panel ("faded red nylon with a brass buckle, stays exactly as in the first frame"); test 2–3 more shot types (H04 door swing, 5b hands with the collar, 5d two people) before any route decision (E17 route lock: a whole ad moves together).
Prompts: `H50-image-then-video/STEP*.txt`; compare videos `COMPARE-*.mp4`.

**Tests 2-4 prepared (2026-11-30):** H04 door swing, 5b hands with the collar, 5d two people. Upload files, prompts and order: `RUN-SHEET.md`. The collar now has its own reference image (`refs/P1-COLLAR.png`, cut from L1). **Owner 2026-11-30:** the NBP H04 and 5d frames (Seedream box placement) look fake, "like pasting the panel on the wall, not natural". They are not used as fallbacks; hanging frames must also come from a one-pass generation. Earlier unrun H04 draft moved to `H04-door-swing/_old-draft-video-prompt-v0.txt`.

## H04 on the API route (one-pass NBP + H3, run 2026-11-30, $0.29)
Same frame prompt text as the Muse step 1 (trimmed to 246 words for the guard): `prompts/gatec/FF-H04-onepass.json`, clip `CLIP-H04-v2.json`.
- **Frame** `gatec/ff/FF-H04-onepass.png`: one-pass, no placement. The panel hangs in the glass from a suction cup and looks natural, the collar is red nylon on its hook, the knob sits on the left (hinge right). Frame reads a little grey-silver rather than black.
- **Clip** `gatec/clips/CLIP-H04-v2.mp4` (H3, 768P, 5 s): **the door swings for the first time** (the old H3 clip had none). It opens inward, hinged right, but too far: about 45 degrees by 2.4 s instead of 20. The panel moves with the glass, artwork holds, only perspective foreshortening; the collar stays red nylon on the hook. A faint ghost of the collar appears in the glass after ~4 s, outside the 2.4 s edit window.
- Verdict pending owner. If kept, a take 2 can say "about 15 degrees, slowly over the whole clip".

## Usage (owner, 2026-11-30)
1 image + 3 videos = **7 % of the free weekly allowance**, so ≈2 % per video and ≈0.5–1 % per image. One free account ≈ 40–45 videos a week. One full ad (≈7 frames + 7 clips + retakes ≈ 15–25 calls) ≈ 30–50 % of a free week. The current route costs about $2 per ad (NBP $0.09 + H3 $0.20–0.24 per shot).

## Plan (owner, 2026-11-30)
1. **More one-shot tests first:** H04 door swing, 5b (hands + collar beside the panel), 5d (two people). Lock the collar like the panel ("faded red nylon, brass buckle, stays exactly as in the first frame").
2. **If they pass:** build ALL of K06 arm A on Muse, images to videos (every frame from Muse Image, every clip from Muse Video), same edit as `cuts/K06-A-rough.mp4`. Log the weekly-allowance % used after every step, so we get the true cost of one ad on Muse vs ≈$2 on NBP + H3, plus a side-by-side cut.
3. The owner runs Muse by hand in the app; the session prepares the numbered upload files + prompt per step. Scripting via useapi.net only if Muse wins (unofficial; $15/month).

## Usage log (owner fills in the weekly-usage % read in the Muse app)

| date | step | % before | % after | used | note |
|---|---|---|---|---|---|
| 2026-11-30 | H50: 1 image + 3 videos | | | 7 | first test |
| | H04 image | | | | |
| | H04 video | | | | |
| | 5b image | | | | |
| | 5b video | | | | |
| | 5d image | | | | |
| | 5d video | | | | |
