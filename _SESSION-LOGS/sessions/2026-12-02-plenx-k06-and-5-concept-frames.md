# 2026-12-01 → 12-02: K06 on PlenxAI (both arms, 35 s) + frames for K01/K03/K09/K11/K21 — FULL LOG

Self-contained. State lives in `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md` (approved frames, open items); this file is the history, decisions and the owner's corrections.

## 1. K06 built fully on PlenxAI (done, committed 360ed56)
- Route: Seedream 5.5 frames (people) + NBP (no people) + Omni Flash 1.2 clips (flow, 8 s, 1080p, paced prompts with own beats per person). Wrapper `K06/plenx-build/rough_k06_plenx.py` reuses `gatec/rough_k06.py`; recipes `plenx-recipe.json` (25 s) and `plenx-recipe-35s.json`.
- Cuts: `products/.../K06/gatec/cuts/K06-A-plenx-35s.mp4`, `K06-B-plenx-35s.mp4`, `COMPARE-K06-A-vs-B-plenx-35s.mp4`. A/B differ only to 6.58 s.
- Cost both arms ≈ 453 cr ≈ 33,750 VND ≈ $1.28 (kie equivalent ≈ $1.70/arm at 768p).
- Retakes: FF-3 (son drawn twice), CLIP-H50 (panel pushed onto hook over the collar). Omni Flash keeps acting past the scripted action → pick windows (5c he turns to camera after 4 s; 5d turn 3–4 s is the lean, usable).

## 2. Owner rulings (recorded in BRIEF/CRITERIA/script)
- **Ads run 35 s, not 25 s** (owner: "scene changing too fast, hard to follow the text and story"). BRIEF E1, CRITERIA E1/E14 updated. Hook sentence on ONE card (owner: "off its hook" split sounded cut off); hook card may drop to 70 px if 76 px leaves the safe zone.
- **Arm B hook caption = "Mom always kept Bear's / collar on its hook."** (owner: same meaning as arm A's "never took it off"). script.md, shotlist.md, capcheck.py updated.
- **Product lock rule (CLAUDE.md hard rule):** size anchored by an approved frame (text size drifts), natural hold (upright on cupped palms at chest; never tray, never "like a baby"), **no chain at all in held shots** (owner: "remove it in images with people… the chain is a minor"), chain only when hung (V to one suction cup), one exact hang spot per concept passed as a position reference; compare panel size across frames side by side before showing.
- **Ledger must show waste:** every job logs `generated` → `kept` / `rejected` + reason (owner: "the cost ledger should record all the waste").
- **K03 uses the 6 in panel** (owner: 8 in "ridiculously big"/"too big").

## 3. Owner corrections this session (what went wrong, so it doesn't repeat)
- I showed frames one at a time and missed **size inconsistency across frames** (K21 B1/B2/S2, K11 window spots, K03 1B/S2). Fix: side-by-side check against the anchor before showing.
- I misread "try nano banana and chatgpt" as K03 when the owner meant K21 (the old white man). Ask which concept when ambiguous.
- I anchored K03 to 1B, which was itself too big → made it worse. Anchor only to frames the owner approved.
- Tray/baby hold kept coming back on K21 A1/A2 because the over-shoulder camera forces it → changed the camera (front three-quarter), not the wording.
- K11 B-shots: "too narrow, too many unnecessary elements (cabinets)", eyeline up while panel lower → redone with one clean window + plain wall, panel at eye height; the empty plates were causing the clutter.
- Models draw extra things: a dog on Daisy's empty cushion (K11 B2), the husband before his beat (K11 B3), a duplicate son (K06 FF-3). Check story continuity per shot.
- K09 S6 chain "ridiculously long" → exact chain wording fixed length but it rose in a V → owner ruled no chain in held shots.
- Earlier `open` calls ran inside the sandbox and silently did nothing: run `open` unsandboxed.

## 4. Platforms learned
- **PlenxAI:** very cheap but unstable. Upload/gateway 504/520/522/525 for long stretches; `cheap`/`cheap-2` Seedream servers often in maintenance, **`nova` works** (same 12 cr). A **504 on submit can still run and charge** (K06 B H04: downloaded from the web history). 1080p→720p fallback refunds 16 of 48 cr; NBP 2K→1K refunds 1 cr. API has no task list or balance (only `/usage` with a login token). Runner `scripts/plenx_run.py` now: presign upload, status-read retries, `--resume`, `--purpose`, 5xx-on-submit warning, ledger file lock, refund-aware cost, status `generated`. Guard covers plenx_run jobs (paced clip prompts need ACK-LENGTH ACK-SHOTS).
- **kie:** GPT Image 2 image-to-image 10 cr ($0.05) at 2K (`input_urls`); NBP 18 cr; GPT Image 2.6 is per-token (blocked by `--max-credits`). Pipeline: `scripts/resolve_refs.py` → `kie-cli.mjs run … --input "$(cat <ABSOLUTE path>)"` (guard resolves relative paths from the shell cwd) → `scripts/kie_fetch_log.sh`.
- **Model results on size:** no model wins every shot. GPT Image 2 won K21 B1/S6, K03 B3; **Seedream won K03 1B** (GPT2 and NBP oversized). NBP drew biggest. → run risky held shots on Seedream + GPT Image 2 and pick.
- Memory pressure: running 5 parallel queues got them killed by Claude Code (low memory) → run one queue at a time.

## 5. Research
- `research/reference/product-scale-consistency-2026-12.md`: why products come out oversized (GenScale benchmark verified: models enlarge products; chest-held panel reads ~1.4× next to the face at ~1 m), recommended method (size card + window card, camera-distance wording, push-ins in the edit, ref-to-video or approved first+last frames), outline of `scripts/size_check.py` (not built), section 4 evidence table of 23 methods we tested + published ones, shortlist. Model note: test Seedream AND GPT Image 2.
- Reviewed MoneyPrinterTurbo (topic→stock-footage video tool): not for our pipeline; maybe its music-scoring APIs (ElevenLabs video-to-music, Sonilo) for our placeholder music.
- Stale: `research/reference/video-team/adapters/README.md` routing table still lists box placement (owner banned 11-30). Fix next session.

## 6. Spend this session (ledger is authoritative)
K06 ≈ 453 cr PlenxAI. Five-concept frames ≈ 459 cr PlenxAI + retakes; kie ≈ 25 GPT Image 2 images + ~4 NBP. Balance last confirmed by owner: 1,259 cr (2026-12-02 00:01) before the 5-concept batch. Not reconciled yet: outage jobs (K01 HA overloaded error, up to 3 jobs cut by the memory kill, K11 HB1 NBP after a 500).

## 7. Next (in order)
See `PLENX-BATCH-STATUS.md` "Next". Short: K03 S2 + B4 redo (medium/wide, Seedream + GPT2, B3/1B-v7 as size ref) · K11 HB1 · re-check held frames for chain · build + tune `size_check.py` on approved/rejected frames · update clip prompts with the lock · PlenxAI top-up (~1,630 cr) · clips concept by concept · 35 s cuts per arm · reconcile dashboard · fix stale routing row · media backup only when the owner asks.

Commits: 360ed56 (K06), b729e87 (frames, rules, runner), 8e754c7 + 30b85e9 (research). Not pushed at time of writing.
