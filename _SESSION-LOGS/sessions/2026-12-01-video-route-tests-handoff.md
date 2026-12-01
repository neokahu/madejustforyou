# 2026-11-30 → 12-01: K06 built, video-route tests (Muse dropped), PlenxAI Seedance found — FULL HANDOFF

Read this whole file before doing any MJ4U-003 video work. It is self-contained.

## 1. Where MJ4U-003 C0 stands
- **K06 "Bear's collar on the hook" is built end to end on NBP + H3** (one-pass Nano Banana Pro frames with the panel drawn in hand → MiniMax H3 clips). Both rough cuts exist and **wait for owner review**:
  `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/gatec/cuts/K06-A-rough.mp4` (arm A, hook H50), `K06-B-rough.mp4` (arm B, hook H04). Recipe + deviations: `marketing/facebook-ads/MJ4U-003-C0/K06/gatec/ROUGH-CUT.md`.
- **Arm** = one of the two ads per concept; they differ only in the hook (0.00–2.40 s picture, captions to 4.60 s). A = H50 (son lifts the panel beside the collar), B = H04 (the panel in the door glass, seen from outside). From 4.60 s on they are frame-identical.
- **Known fixes still owed on the K06 cuts:** the 5b caption covers the panel base (E65); H04 has no door swing on H3; music is a placeholder; no 4:5; 07 QA not run.
- **Other 5 concepts (K01, K03, K09, K11, K21):** refs and Gate C stills done; not built. Spend MJ4U-003 ≈ $30 of $80 (ledger `marketing/facebook-ads/media-cost-ledger.csv`, test_id MJ4U-003-C0).

## 2. Video-model findings (evidence; don't re-test)
| shot | H3 (kie, $0.04/s) | Muse (Meta, by hand) |
|---|---|---|
| H50 lift (product large, big move) | panel turns narrow after 2.3 s | v3 held the product 10 s (prompt rules below) |
| H04/T1 door swing | no swing | v2 swings with the panel stuck to the glass |
| T2 hands + collar (still) | clean, camera stays put | Muse moves the camera by itself; faces drift |
| T3 lean (product small) | product and collar hold | Muse redrew the small product (wrong design) at 0.2 s |
- **Muse is DROPPED** (owner, 2026-12-01: "disregard muse"). Record: `_SESSION-LOGS/topics/muse-test/README.md`. Do not use it.
- H3 keeps the first frame's pixels (good for small product, still shots) but fails big product/camera moves.

## 3. NEW cheapest video route found: Seedance 2.5 Flash on PlenxAI
- **Owner pricing (seen in the PlenxAI GUI):** 149,000 VND = 2,000 credits → **74.5 VND/credit (≈$0.0028)**. Seedance 2.5 Flash **720p = 40 credits per 5 s, also with first + last frame attached** (8 cr/s). 480p 5 cr/s, 1080p 12 cr/s.
- **Per 5 s clip at 720p ≈ 2,980 VND ≈ $0.11** vs H3 $0.20 vs Seedance 2.5 Flash on kie ≈ $1.03 (kie: 41 cr/s = $0.205/s). 30 s at 720p ≈ 240 cr ≈ 17,900 VND ≈ $0.68.
- Seedance 2.5 Flash (kie doc): 4–30 s per call; modes are mutually exclusive: first frame / first+last frame / multimodal reference (≤10 images, ≤5 videos, ≤5 audio); edit + extend modes on a reference video.
- **PlenxAI MCP:** added at user scope: `claude mcp add --transport http -s user plenx https://plenxai.com/mcp`. Status "Needs authentication": in a NEW session run `/mcp` → plenx → Authenticate. (Tools only load at session start.)
- **Still to verify once connected:** the credit price of a **multi-reference** job (needed for a 30 s one-shot); real model vs knock-off (one test clip); refunds on failure.

## 4. Next steps (in order)
1. Owner reviews the K06 rough cuts (NBP + H3).
2. Connect plenx, check tools/pricing, run **one first+last-frame test on H50** (NBP start frame + NBP end frame with the panel beside the collar) — fixes H3's narrowing panel. Then H04 the same way (door closed → door swung).
3. If the reference-mode price is 8 cr/s: **one 25–30 s single-generation test of K06 arm A** (refs: cast sheets, clean product cutout, hall; shot 4 real artwork + end card + captions added in the edit). Compare against the rough cut.
4. Then build the other 5 concepts on the winning route.

## 5. Assets made this session
- Clean product cutouts (no background, no chain): `products/.../K06/refs/P2-CLEAN.png` (front), `P2-CLEAN-BACK.png` (mirrored, seen from outside). Owner: generators copy the mockup's chain and background literally — use these and describe the chain per shot (held: hangs loose and falls behind; hung: V to one suction cup).
- Muse test files (record only): `products/.../K06/gatec/muse-test/`, `muse-flow/`.

## 6. Prompt rules that carry over to any model (learned this session)
1. Say what each reference image is AND its viewpoint; the model fills gaps by copying a reference.
2. Spell out the layout and what must NOT be there ("no second outside door", "the only suncatcher", "fabric webbing, not leather").
3. Describe the product and collar exactly in every image and video step.
4. Ages as a number plus how they read ("looks exactly 63, youthful").
5. Ask for the place's mood ("clean, well-kept, lived-in home").
6. Product attached to something (glass): describe it as one connected object that moves with it.
7. Every face that should hold must be fully in the first frame.
8. Pin the camera in plain words ("does not move at all, no zoom, no pull-back").

## 7. Infra
- Worktrees: `video-ads` = all ad production; `product-research` = product research. This file lives in video-ads.
- Daily ads sync LaunchAgent repointed to video-ads and working (stderr `~/Library/Logs/mj4u-ads-daily-sync.err`; /bin/bash has Full Disk Access). It synced 0 ads on 2026-11-30: check whether any ads are live.
- ffmpeg reinstalled (no drawtext: use PIL for text overlays).

## 8. PlenxAI: how to actually use it (checked 2026-12-01, docs https://plenxai.com/docs, raw https://plenxai.com/docs.md)
- **MCP (`https://plenxai.com/mcp`) does NOT work with Claude Code:** it is OAuth-only (no API keys), and its OAuth dynamic client registration returns 405. Header keys get 403. Don't retry it.
- **Use the REST API instead:** base `https://api.plenxai.com/api/v1/developer`, header `X-API-Key: pk_...` (key in `~/.global-keys.env` as `PLENXAI_API_KEY`; checked valid and the plan has API access: a status call returns 404, not 403). Needs a Pro/Ultimate plan.
  - Video: `POST /generate/video-omni` {prompt, model, input_image_url, reference_images[], duration, aspect_ratio, resolution, generate_audio, server} → `task_id`; poll `GET /status/{task_id}` every 3–5 s → `result_url`. Rejected jobs come back HTTP 200 with `success:false`.
  - Upload refs: `POST /media-upload/direct` (base64, ≤10/min) or presign → PUT → confirm.
  - Public model + price list (no auth): `GET /models` (snapshot `research/reference/plenxai-models-2026-12-01.json`).
- **Prices (credits; owner pack 149,000 VND = 2,000 cr → 74.5 VND ≈ $0.0028 per credit):**
  | model (server) | 720p | 5 s clip ≈ | vs kie |
  |---|---|---|---|
  | **MiniMax H3 (enhance)** | **10 cr PER GENERATION** (durations 5/10/15; modes t2v, i2v, i2v_fl first+last, r2v) | **≈ 745 VND ≈ $0.03** | kie $0.20 / 5 s → ~7× cheaper (verify per_gen holds for 10 s) |
  | Seedance 2.5 Flash (nova, default) | 8 cr/s (480p 5, 1080p 12); 5/8/10/12/15/30 s | 40 cr ≈ $0.11 | kie ≈ $1.03 |
  | Seedance 2.5 full (mango) | 8 cr/s (≤9 images + 3 videos + 3 audio) | 40 cr ≈ $0.11 | kie ≈ $0.95 |
  | Seedance 2.5 full (nova, default) | 12 cr/s | 60 cr ≈ $0.17 | |
- **Prompt guard:** `research/scripts/generation-prompt-guard.py` covers kie/Atlas/TopView/Unifically, not PlenxAI; extend it to `api.plenxai.com/.../generate/` before any batch (CLAUDE.md hard rule).
- **Reference-image limits on PlenxAI (`/generate/video-omni`, field `reference_images[]`, extras silently dropped):** Seedance 2.5 nova 30 / plenex 30 / mango 9 (+3 videos, 3 audio) / cheap 1 video only; Seedance 2.5 Flash 9 (+3 audio); Seedance 2.0 Pro 9; Kling 4.0 gon 10; MiniMax H3 9 (+3 videos, 3 audio). Server notes read "first/last frame OR references" — treat them as separate modes. The end-frame field name for video-omni is not documented (Veo uses `end_image_url` on /generate/video) — confirm with one test call. References must be public URLs (upload via `/media-upload/direct`).
- **First PlenxAI test (2026-12-01), K06 5a frame `FF-5a-onepass-v2.png`, same prompt as kie `CLIP-5a-v2`:** Seedance 2.5 (mango) 5 s 720p, 40 cr ≈ 2,980 VND ≈ $0.11, ~4 min. Result ≈ the kie H3 clip: the product holds (back-view dog, heart, chain falls behind), the collar comes off cleanly with the hook empty after, and it follows the slow push-in better than H3. H3 (enhance) and Kling 4.0 (gon) were rejected `server_maintenance` (no charge); retry later. Runner `scripts/plenx_run.py` (REST, honest User-Agent: Cloudflare blocks Python's default UA; system CA bundle). Files `products/.../K06/gatec/plenx-test/`.
- **Grain fix (owner: "looks a bit grainy"):** Seedance 2.5 at 720p draws film grain (the file is 9.4 Mbps, so it is not compression). At **1080p with "clean, sharp digital video like a modern phone camera: no film grain, no noise"** it is clearly sharper and clean (mango 14 cr/s, 70 cr ≈ 5,200 VND ≈ $0.20 per 5 s). Use 1080p + that line. File `plenx-test/5a-seedance25-mango-1080p-clean.mp4`, comparison `COMPARE-720p-vs-1080p-clean.mp4`.
- **PlenxAI 1080p prices, other models (2026-12-01; $ at 74.5 VND/cr, 26,300 VND/$):** Veo 3.1 Fast 14 cr per clip (≤8 s) ≈ $0.04 (kie: R2V Fast 1080p $0.325) · Veo 3.1 Relaxed 7/clip ≈ $0.02 · Veo 3.1 Lite 8/clip ≈ $0.023 (R2V) · Omni Flash 2–3 cr/s → 5 s ≈ $0.03–0.04 · Omni Flash 1.2 4–6 cr/s → 5 s ≈ $0.06–0.09 (kie $0.25) · Kling 4.0 gon 11 cr/s → 5 s ≈ $0.16 (kie $1.06) · Kling 4.0 Omni 10 cr/s ≈ $0.14 · MAGI 2.0 241 cr per 30 s ≈ $0.68 · Seedance 2.5 mango 14 cr/s ≈ $0.20 · H3 20 cr/clip ≈ $0.06 · Grok 1.5 mag 4 cr/s ≈ $0.06 · Wan 3.0 17 cr/s ≈ $0.24 · Flux 3 10 cr/s ≈ $0.14. Quality ranks: Veo 3.1 sat near the bottom for image-to-video in the 2026-11 cost report; Seedance and H3 are the proven ones for us.
- **Five-way video test (1080p clean, 5a frame), 2026-12-01:** Veo 3.1 Fast `pool_missing`; H3 and Kling 4.0 gon `server_maintenance` (all rejected with no charge). Omni Flash 1.2 (flow) delivered: 30 cr, 126 s (`plenx-test/5a-omniflash12-1080p.mp4`). Kling 4.0 Omni was still pending at writing. PlenxAI servers are often down: always have a fallback.
- **Nano Banana on PlenxAI:** NBP 2K = 3 cr (≈224 VND ≈ $0.0085, 10× cheaper than kie $0.09), output 1536×2752, same as kie. **But any prompt with people in its reference images is refused** ("content violates safety policy"), with and without the cast photos; NB Full the same. A product-only image worked perfectly (exact artwork, `plenx-test/img-nbpro-2k-productonly.png`). → PlenxAI NBP is usable for product/scene shots without people; frames with our cast stay on kie.
- **Owner on Seedance 2.5 vs Omni Flash 1.2 (1080p, 5a):** Seedance's film texture looks weird and not smooth, and the son's face drifts redder by the end; Omni Flash 1.2 looks smoother. → Omni Flash 1.2 (flow, 30 cr per 5 s ≈ $0.085) is the lead PlenxAI video candidate; Seedance 2.5 is second.
- **Pacing (owner: Omni Flash 'too fast, no emotional pacing'):** two fixes tested on 5a. (1) Free: slow 1.35× with motion interpolation (`setpts=1.35*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1`) → `5a-omniflash12-1080p-slow135.mp4`. (2) Paced prompt, 8 s (48 cr): 'slow, unhurried, emotional pacing… first 2 s only a breath, lift over ~3 s, hold the last 3 s' → `5a-omniflash12-paced8s.mp4`: the lift lands at 2–4 s, then a long, tender hold. Kling 4.0 Omni timed out after 25 min (task 10cc8097…; check whether it was charged).
- **Son motion (owner: 'stands still like a statue'):** giving the second person his own beats ('alive and present, never frozen: breathes, eyes move from the collar to his mother, swallows, brow softens, small sad smile; leans a little toward her and raises the suncatcher a few cm toward her, flat, thumbs shifting') works: he turns to her, leans in and offers the panel; the product holds. `5a-omniflash12-paced8s-sonalive.mp4`, 48 cr. **Rule: every person in frame gets their own small actions and breathing, or they freeze.**
- **Cheap image models (≤5 cr) on the 5a frame, 2026-12-01:** Nano Banana 2 refused (people filter); Kling 3.0 Omni Image and Kling O1 Image in maintenance; Grok Image failed (mag allows ≤3 refs; vip-01 'generation failed'); Seedream 4.5 allows ≤2 refs. **GPT Image 2 low (3 cr) accepts people and keeps the scene and cast well, but drew the WRONG product (a compass-star panel) at 941×1672.** Seedream 4.5 (5 cr, 2 refs: scene + product): the product is close, but the staging is wrong (Mom hangs the panel on the hook) — its prompt was cut short by a script slip, so it is not a fair fail. Verdict: no cheap PlenxAI image model replaces kie NBP for frames with people yet; GPT Image 2 medium (12–15 cr) and Seedream 5.5 (12 cr, 10 refs) are the next to try. `plenx_run.py` now caches uploads (10/min limit). Comparison: `plenx-test/COMPARE-5a-frames-cheap-models.jpg`.
- **Image round 2 (5a frame with people), 2026-12-01: Seedream 5.5 (cheap, 2K, 12 cr ≈ 894 VND ≈ $0.034) PASSES** — the product is exact (back-view dog, heart, florals, swirls, curled frame), a natural hold at about the right size, the chain falls, cast and collar correct, 1504×2664; ≈2.6× cheaper than kie NBP ($0.09). GPT Image 2 medium (12 cr): wrong product again (a flower panel) → GPT Image 2 can't hold our product. Seedream 4.5 fair rerun (5 cr, 2 refs): product right but too big (~2× size), son faces camera → fail. **New image route candidate: Seedream 5.5 on PlenxAI for frames with people; NBP on PlenxAI (3 cr) for product-only.** Comparison `plenx-test/COMPARE-5a-frames-round2.jpg`.
- **ALL-PlenxAI shot PASS (5a), 2026-12-01:** Seedream 5.5 frame (12 cr) → Omni Flash 1.2 paced 8 s with the son's beats (48 cr) = **60 cr ≈ 4,470 VND ≈ $0.17 per shot at 1080p** (kie NBP + H3 = $0.29 at 768p). The product holds in his cupped hands for 8 s, the slow lift and hold land, the son is alive (smiles, looks at her). `plenx-test/5a-ALLPLENX-sd55-omniflash.mp4`. **Next: build all of K06 arm A on this route** (Seedream 5.5 frames for people shots, NBP for product-only, Omni Flash 1.2 paced 8 s; kie as fallback when servers are down).
