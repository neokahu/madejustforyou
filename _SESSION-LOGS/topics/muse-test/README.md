# Muse (Meta) image + video test: is it better and cheaper than NBP + H3?

**Status: DROPPED (owner, 2026-12-01: "disregard muse").** Don't use Muse for MJ4U ads; the build stays on NBP frames + H3 clips. Everything below is the test record only.

## Evidence so far (K06 H50, the opening lift shot)
- Muse Image ≈ NBP for a one-pass held frame: real artwork, natural hold, right cast.
- Muse Video v1 redrew the product at ~4 s; v2 held it but the actor cried; **v3 held the product for all 10 s**, did the lift and kept a calm face. Open: the collar drifted to brown leather.
- What works in prompts: attach the product picture to the video step; describe the panel exactly incl. what it must NOT have; a locked camera; one action in the first 2–3 s then a hold; describe the face positively (dry eyes, warm smile), never "sad" or "tender"; no quotes (Muse speaks quoted text).
- Usage: 1 image + 3 videos = 7 % of the free weekly allowance (≈2 % per video). One free account ≈ 40–45 videos a week.
- Detail: `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/gatec/muse-test/RESULTS.md` (+ COMPARE-*.mp4, prompts STEP*.txt).

## In flight
- **Full-flow tests, ALL on Muse (cast sheets + hall → scene frames → clips; only the real product artwork comes from outside):** `products/.../K06/gatec/muse-flow/`, with T1 H04 door swing, T2 5b hands + collar and T3 5d mother's lean. The README there has the run order and a usage table. The collar is locked like the panel.
- **If they pass:** build all of K06 arm A on Muse, images to video, logging usage % per step, then compare cost and cut against the NBP + H3 rough cut.

## Routes (if we script it later)
- useapi.net: drives your own muse.ai account, $15/month, unofficial. muse-mcp (kleprevost) is chat-only, with no image upload: not usable.
- Meta's official Model API: Muse Image only (~$0.01 per image), no video.

## Prompt rules for Muse (learned 2026-11-30)
Muse follows the words literally and **fills any gap by copying an uploaded image**. So:
1. Say what each uploaded image is AND its viewpoint ("the hall seen from inside, looking at the back door; in this photo we are outside looking in"). T1 v1 pasted the hall ref behind the glass and showed a second outside door at the far end.
2. Spell out the spatial layout: what is where, what is behind what, what is at the far end.
3. Name what must NOT be there ("no second outside door, no daylight at the far end", "the only suncatcher", "fabric webbing, not leather").
4. Describe the product and the collar exactly every time, in both the image step and the video step (v1 redrew the product; v3 turned the collar to leather).
5. State ages as a number plus how they read ("looks exactly 63, youthful for her age"). "About 65" came out ~75.
6. Ask for the mood of the place ("clean, well-kept, lived-in home"), or it may go grungy.
7. Video: locked camera, one action in the first 2–3 s, then a hold; describe faces positively (dry eyes, warm smile).
Stage-1 results: son pass first time; mom and hall passed on v2. T1 frame passed on v2.
- **T1 clip v1 (door swing) FAILED:** the door swings, but the panel comes off the glass and floats in the hall; the camera pushes into the house despite "locked-off"; after 3 s the panel balloons and the dog gains a collar and tag. H3 failed the same shot (no swing). v2 prompt ties the panel to the glass physically and pins the camera. If v2 fails, change the shot (no door swing), not the model.
- **T1 clip v2 PASSED** (use 3.0–5.4 s): with the panel described as physically attached to the glass ("one connected object, like a sticker on the window") and the camera pinned in plain words, the panel turns with the door and keeps its artwork. Rule: describe how the product is attached and how it moves with what it is attached to.
- **T2 clip (owner): when the camera pulled back, the son and mom changed.** Rule: in the video step, attach the cast sheets as well (frame + product + son + mom), state that they must match in every frame, and forbid any zoom or pull-back. T2/T3 `2-VIDEO-PROMPT-v2.txt`.
- **T2 faces still drifted** with chins-only framing even with cast sheets attached. Rule: put every person's FULL face in the first frame; Muse cannot keep an identity it never saw in the frame. T2 frame v3.
- **H3 on the same Muse T2 chins-only frame ($0.20):** no drift. H3 kept the camera static as told, so the faces never came into view and nothing was invented; the panel artwork held for all 5 s and the collar lifted cleanly. Muse's T2 drift came from Muse ignoring 'no camera move' and pulling back. So far: H3 is stronger for static/small-action shots; Muse is stronger for big product moves (H50 lift, T1 door swing). A mixed route (Muse images; Muse video for motion shots, H3 for still ones) is worth testing, against the E17 one-route rule.
- **T2 clip v2 (cast sheets attached, chins-only frame):** identities held (the son matches; mom ages up to ~70 in close-up); the panel held 10 s; but Muse still tilted up to show the faces. → put full faces in the frame (frame v3).
- **T3 clip (Muse) FAILED on the product:** Muse re-draws the scene from frame 1, so the small hung panel (~8 % of the frame width) became a different design (a dog wearing a collar, flowers) and the collar went leather, at 0.2 s, even with the product picture attached. The lean and the static camera were good.
- **T3 on H3 from the same Muse frame ($0.20): PASS on the product.** The panel stays our design and the collar stays red fabric for 5 s; the camera is static; the lean is gentler (her head moves toward his shoulder).
- **Pattern:** Muse Video holds the product only when it is LARGE in frame, and wins on big product or camera moves (H50 lift, T1 door). H3 keeps the first frame's pixels, so it wins when the product is small or the shot is still (T2, T3). **Working proposal:** Muse Image for all frames → Muse Video for big-move shots, H3 for small-product/still shots. Needs an owner ruling against the E17 one-route-per-ad rule.
- **2026-12-01: full K06 on the mixed route planned:** `products/.../K06/gatec/muse-flow/K06-full/README.md` (shot table, run order, prompts per shot).
- **Product image changed (owner, 2026-12-01):** Muse copies the reference literally, including the mockup's chain pulled up in a V and the window background. Now `S0-product/product-front.png` and `product-back.png` are clean cutouts (panel only, white background, no chain; made from P2-SCENE, files `K06/refs/P2-CLEAN*.png`); every prompt says the image has no chain and describes the chain for that shot (held: hangs loose and falls behind; hung: V to one suction cup). The old mockups are in `S0-product/_old-mockup/`.
