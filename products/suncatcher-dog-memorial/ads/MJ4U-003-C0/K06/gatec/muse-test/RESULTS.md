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

## Usage (owner, 2026-11-30)
1 image + 3 videos = **7 % of the free weekly allowance**, so ≈2 % per video and ≈0.5–1 % per image. One free account ≈ 40–45 videos a week. One full ad (≈7 frames + 7 clips + retakes ≈ 15–25 calls) ≈ 30–50 % of a free week. The current route costs about $2 per ad (NBP $0.09 + H3 $0.20–0.24 per shot).

## Plan (owner, 2026-11-30)
1. **More one-shot tests first:** H04 door swing, 5b (hands + collar beside the panel), 5d (two people). Lock the collar like the panel ("faded red nylon, brass buckle, stays exactly as in the first frame").
2. **If they pass:** build ALL of K06 arm A on Muse, images to videos (every frame from Muse Image, every clip from Muse Video), same edit as `cuts/K06-A-rough.mp4`. Log the weekly-allowance % used after every step, so we get the true cost of one ad on Muse vs ≈$2 on NBP + H3, plus a side-by-side cut.
3. The owner runs Muse by hand in the app; the session prepares the numbered upload files + prompt per step. Scripting via useapi.net only if Muse wins (unofficial; $15/month).
