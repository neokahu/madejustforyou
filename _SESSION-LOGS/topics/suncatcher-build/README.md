# Topic — Suncatcher build (dog memorial, German Shepherd "Alex")

**Status (2026-11-29):** C0 via the video team. **Gate B in progress:** role-05 plans done; references built; 07 re-check left 12 defects, 6 fixed. Open items: `marketing/facebook-ads/MJ4U-003-C0/GATE-B-FIX-PASS-2.md`. Session log: [2026-11-29](../../sessions/2026-11-29-mj4u-003-c0-gate-b.md). Product truth: black frame, chain on two top holes, 6 or 8 in; angle views via Seedance Mini orbit; scale plates via Seedream with a measured box.

## Product
Printed acrylic panel — stained-glass landscape, solid black silhouette, name in small white script *inside* the silhouette. The name/florals are the panel's **most translucent** areas → read as bright script inside the shadow on the wall. Artwork already runs cool→warm.

## Current decisions
- Beat 3: room floods blue-and-gold, Alex's shadow falls across the wall with his name glowing inside it.
- Close-up = 4K still (REF-PANEL-SCENE) + ffmpeg Ken Burns at native res; compositing engine removed.
- One video model for the whole build: Seedance 2.0. Video now via AtlasCloud (see [platforms-and-cost](../platforms-and-cost/README.md)).
- Shared hook pair across three bodies (14 clips → 12).

## Test results
A scale ✅ · B identity ✅ · C motion+fidelity ✅ (after prompt fix) · E people ✅ (hook3 14.90 / motion 14.96) · F name rendering ✅ stills / ⚠️ video drifts typeface.

## Open items
1. User: listen to music bed · confirm delivery promise · approve upload (review: https://claude.ai/artifact/QHgZNZfk24WQzCb376NSFz).
2. Extend `engine/upload_draft.py` (2 videos + 1 image), write `ads/ad-content.json`, upload PAUSED.
3. Parked: Body B, Hook 2 (late-reveal T1 test), breed-swap variants, who-buys check (Ad Library).

## Build (2026-10-08)
Revisions after user review: S-C6 hand-off recast (friend → grieving woman); S-C1 framed photo regenerated (old one was a face-swap). kie.ai is out of credits — use AtlasCloud `google/nano-banana-pro/edit`.

Script v2 = `PHASE1-SUNCATCHER-shooting-scripts.md` (council-shaped). `ads/build_v2.py` rebuilds everything from
`ads/frames/` + `ads/shots/`. Both videos pass motion_qa gate (hook3 17.3 / 16.2). Name in every read beat is real artwork.

## Assets
- Committed (force-added): `products/suncatcher-dog-memorial/assets/product-alex-german-shepherd.png`, `REF-ALEX-PHOTO.png`.
- Media is gitignored and backed up to `gdrive:madejustforyou/repo/products/suncatcher-dog-memorial/` (scripts/backup-media.sh).

## Detail
- `marketing/facebook-ads/PHASE1-SUNCATCHER-video-build-plan.md` · `PHASE1-SUNCATCHER-shooting-scripts.md`
- Sessions: [2026-09-25](../../sessions/2026-09-25-topview-evaluated-seedance-method.md) · [2026-09-26](../../sessions/2026-09-26-testing-complete-both-products.md) · [2026-10-08](../../sessions/2026-10-08-research-consolidated-handoff.md) · [2026-10-08b](../../sessions/2026-10-08b-suncatcher-ads-built.md)

## 2026-12-02
K06 built on PlenxAI (both arms, 35 s: `products/.../K06/gatec/cuts/K06-{A,B}-plenx-35s.mp4`). Ads now 35 s (owner). Frames for K01/K03/K09/K11/K21 approved into `<K>/gatec/plenx-build/FINAL/`; open items in `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md`. Log: `sessions/2026-12-02-plenx-k06-and-5-concept-frames.md`.

## 2026-12-05 — C0 approved
All six concepts rebuilt in the cine look and approved (10 ads: K01-B, K03-A/B, K06-A/B, K09-B, K11-A/B, K21-A/B), caption chains rewritten (therefore/but), one shared Lyria track. 12 ads (2 hooks per concept after K01-A and K09-A were added 2026-12-06). 4:5 versions built 2026-12-05 (`_CUTS-4x5/`, tool `marketing/facebook-ads/MJ4U-003-C0/reframe_45.py`). Uploaded 2026-12-05 as a PAUSED draft: Meta campaign 120253958320800556 (10 ad sets, one ad each, ad IDs in `marketing/facebook-ads/reports/MJ4U-003-C0-draft-ids.json`), registered in Hook Lab (https://mj4u-hook-lab.vercel.app). Next: owner sets it live. State: `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md`; log `sessions/2026-12-05-c0-all-approved-captions-music.md`.
- **Retake rate:** `python3 scripts/tries_per_clip.py [--since YYYY-MM-DD] [--images]` reports tries per clip and the retake rate from the cost ledger (per concept, per provider). Name every job `CLIP-<shot>-<variant>` / `FF-<shot>-<variant>` so tries group. MJ4U-003 C0: 2.38 tries per finished clip (58% retakes), ~$0.44 per finished clip.

## 2026-12-09 — independent final QA (role 07)
All 24 C0 files FAIL the locked CRITERIA.md: K06 panel reads "Bear", K09-A wardrobe mismatch, captions over panel (K11-B, K21), music licence unconfirmed (S1 on all), plus paperwork. Report `marketing/facebook-ads/MJ4U-003-C0/QA-FINAL-2026-12-09.md`. Ads still PAUSED; owner decides fixes. Product score 91% explained in `sessions/2026-12-17-meta-api-qa-final.md` §3 (no written edge exists).

## 2026-12-22 — new reference target: Download.mp4 (@figurine.memories3d)
Two reference analyses added under `products/suncatcher-dog-memorial/ads/reference/`: `ANALYSIS-figurinestudio.md` (TikTok, 751k views, mapped to our concept/hook codes, proposed new POV code PV5 maker/seller) and `ANALYSIS-Download-figurine-memories3d.md` (**next task**). The owner wants `Download.mp4` (16 s: gel-block break-out hook, dad opens box and cries, daughter hugs him, figurine beside photo, then CTA) replicated exactly, product swapped to the dog memorial suncatcher (film-peel reveal as our hook equivalent). Two owner decisions open before generation starts: (1) caption 2 in the reference says "photo", ours must not; (2) reference uses first-person "my dad", which conflicts with our no-fake-customer-testimonial rule, so we need a ruling on how to phrase it instead. Keep a `BUILD-LOG.md` with time per stage and cost for this build (new owner rule, also see [platforms-and-cost](../platforms-and-cost/README.md)). Log: [2026-12-22](../../sessions/2026-12-22-rose-lamp-c0-and-suncatcher-reference.md).

## New rules added 2026-12-22 (apply to every build, not just suncatcher)
Video always BOTSD `sd25hd`; ad music always AI (Lyria) plus owner manual licence pass; frame gate before any clip (cut waste from 48% to 25-27% on the rose dome lamp test); max 2 retakes then change approach; `scripts/waste_report.py <test-id>` for cost and waste; no paid generation without a real sharp product reference image, stop and tell the owner if one is missing; log time per stage plus cost; products with printed text keep their real text by passing the real photo into frame and clip prompts, panel or dome at least 20-25% of frame width; BOTSD known quirks (reframes the start frame, completes bodies cut off at the edge, sometimes adds unasked rings, pitfalls around the words "laugh" and "button"); the prompt guard now also covers BOTSD job files, checked by `scripts/verify.sh`; the routing table has a new NBP red-box warning for 3D-printed products; the owner's personalizer skin scale is Fair, Light, Tan, Deep.
