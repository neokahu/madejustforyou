# Muse (Meta) image + video test: is it better and cheaper than NBP + H3?

**Status (2026-11-30):** running by hand in the Muse app (no official video API). The owner suspects Muse is cheaper and better than H3.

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
