# 2026-12-03 → 12-05: MJ4U-003 C0, all six concepts rebuilt and approved (cine look, caption chains, Lyria music) — FULL LOG

## ⏸ RESUME HERE
Nothing in flight. All 11 cuts approved by the owner (2026-12-05). **NEXT:** 4:5 versions of every cut (edit only, per-shot reframe so faces, panel and captions stay in frame), then upload per the plan page (`marketing/facebook-ads/testing-plan-page/`, `engine/upload_draft.py`, ad copy as line arrays in `products/<id>/ads/ad-content.json`).

## 1. Deliverables (approved)
`products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/gatec/cuts/<K>-<arm>-plenx-35s.mp4`:
K01-B · K03-A/B · K06-A/B · K09-B · K11-A/B · K21-A/B. 35.0 s, 9:16, -16 LUFS, one shared music track. Final clips per concept: `_FINAL-CLIPS/<K>-NN-*.mp4` (symlinks, story order). Per-shot detail, takes, fixes: `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md` (updates 2026-12-03 late → 2026-12-05) and each `<K>/camera-plan.md`.

## 2. What was done
- **K09** finished (S1B counter-zoom, S4 chain removed at the frame, S7 cheek recolour, S8 hang spot), captions re-timed so each card plays over its shot; owner approved → reference look.
- **K01, K03, K11, K21, K06** rebuilt in the K09 cine method by agents (camera plans, relit frames, Seedance 2.5 clips), then QA'd here; reshoots: K01 5a/5b (panel redrawn from the design, paste removed), K03 1A/B6c locked retakes + B6b, K11 B3 v2 + hooks 2.4→4.0 s, K21 S2 real dog bowl, K03-B hook = single shot, K06 H04/S5a/S5d.
- **Captions:** all five non-K09 concepts failed the new therefore/but test; screenwriter-role rewrite (`CAPTION-CHAIN-REVIEW-2026-12-04.md`, `K06/CAPTION-CHAIN-K06.md`), owner approved, applied, every card checked over its shot.
- **Music:** model test on K09 (`_MUSIC-TEST/`: ElevenLabs Music v2.5, Sonilo v1.1 ×2, Mureka v9.5, Lyria 3.5, Suno v6 ×2; ~$1.28). Owner picked Lyria, then "one track for all": `_MUSIC/K09-lyria.mp3` in every recipe (`music_src`), `music_bed.py` trims/fades/loudnorms. Per-concept scores in `_MUSIC/` unused.

## 3. Learnt (evidence in PLENX-BATCH-STATUS.md / ledger)
- Seedance 2.5 ignores push size words ("very slow, subtle" gave +31-53 %); measure with ORB and counter-zoom in the edit, or lock the camera. Locked + edit push is the safe default on held/hung panels.
- Small hung panels get redrawn off-model (wrong dog, lost corners, missing name): fix by editing the START FRAME with the design as reference, then a new clip. Pasting the design is banned (rule now in CLAUDE.md).
- PlenxAI: Seedance servers nova (default, 15 cr/s) / plenex (26 cr/s, takes 5 s) / mango (14 cr/s, only 15/20/25/30 s) / max; nova and mango were in maintenance 12-04/05, plenex worked. Seedream frames timed out repeatedly → kie GPT Image 2 fallback ($0.05). PlenxAI's face filter is probabilistic: the same job can pass on retry. No cancel endpoint; jobs without a logged task id can only be fetched from the dashboard.
- Agents cannot spend on a coordinator-relayed approval: run owner-approved generations in the main session (agent writes job files only).
- The K06 builder needs `PLENX_RECIPE=plenx-recipe-35s.json`; default builds the old 25 s recipe.

## 4. Rules added (CLAUDE.md / script-method)
Captions one causal chain (therefore/but, `research/reference/script-method.md` R7b) · each card plays over the shot it describes · never paste the real design over a generated panel · show cuts by opening the cuts folder.

## 5. Cost
MJ4U-003 C0 production ≈ $60 (ledger, tests excluded ≈ $3.3): kie.ai ≈ $34 (mostly early Nano Banana Pro frames), PlenxAI ≈ $25, AtlasCloud ≈ $0.6. K06 ≈ $4.8. A new ad done once in this method ≈ $2.5-3.5.

## 6. Open / owner
- 4:5 versions; upload. Media backup to Drive only when the owner asks.
- Dropped: the Neon skill request (owner: wrong command).

## 7. 4:5 versions (2026-12-05, later)
Built for all 10 ads with `marketing/facebook-ads/MJ4U-003-C0/reframe_45.py` (per-shot fixed crop + re-placed cards + native 4:5 end card), QA overrides per concept in `<recipe stem>.reframe45-overrides.json`. Files in `_CUTS-4x5/`. Detail: last update in PLENX-BATCH-STATUS.md. Next: upload.

## 8. Upload (2026-12-05, later)
PAUSED draft on Meta via new `engine/upload_round.py` (one ad per ad set, both ratios per ad, all enhancements off): campaign 120253958320800556. Hook Lab registration: hooks/cells ledgers + ad-creatives.csv (Sheet re-pushed), `db_sync.py seed` + `media`. Learnt: IG Explore placement is rejected by Marketing API v26; `caption_band` is a generated DB column (never in hooks.csv). Next: owner sets live.
Rebuilt on PURCHASE after the owner ruling (Meta cannot change a published ad set event); the 10 ATC ad sets deleted with approval. Rules: purchase only; confirm all upload details before uploading.

## 9. Later the same day
- Ad text method adopted (research `research/reference/meta-ad-copy-method-2026-12.md`; CRITERIA E77b; role 04; enforced in upload_draft.py); new copy on all 10 C0 ads, old creatives deleted.
- Hook Lab: Codes page (/codes, searchable incl. K/H IDs) and phone layout, deployed by the owner.
- Test-plan deck rebuilt in Vietnamese (method, terms, order, focus, purpose, pass/fail criteria, budget), `test-plan-deck/build.py`; live at https://mj4u-test-plan.namvu47.workers.dev (English at /en).
- Open: K01 and K09 have one hook each (C0 plan = 2 per concept); owner to decide whether to build the 2 missing ads. Caption zone vs Meta bottom-35% safe zone: owner decision pending.

## 10. Arm A for K01 and K09 (in flight at handoff)
- Owner approved building both (2026-12-05), PlenxAI only. Seedream 5.5 down on cheap/cheap-2 (maintenance) and nova (timeout): frames on Nano Banana Pro (business, 3 cr).
- K09 H33: frame FF-H33-cine.png (NBP) passed; clip t1 (Seedance plenex push-in) overshot, panel left frame by 2.5 s; t2 locked camera passed (`CLIP-H33-cine-t2.mp4`).
- K01 H10: frame t1 had a chain on a held panel and a legible generated name; t2 (name-free ref `K01-namefree.png`) dangles the panel by its chain: owner accepted the chain ("if chain look reasonable then its ok", "accept it"). t3 (no-chain ref) made, unused. Clip t1 projected rainbow light on the floor (banned); t2 locked, faint floor rainbow late in the clip: frame it out with the edit push, never paint.
- Owner also asked: Drive folder "Task 12107" with all final videos (rclone copyto per file from `products/.../MJ4U-003-C0/<K>/gatec/cuts/`); add the 2 new ads (4 files) when approved.
- Lessons: the prompt guard reads plenx job paths relative to the session cwd (run from repo root, one call per command); plenx_run needs the rea-video venv python (PIL).

## 11. Done (2026-12-06)
- K01-A (H10) and K09-A (H33) built (9:16 + 4:5), QA passed, uploaded PAUSED with owner OK: C0 = 12 ads; Hook Lab, creative log + Sheet, Drive "Task 12107" (24 files) updated.
- Decisions: purchase-only optimisation; confirm every upload detail with the owner before any Meta write; ad text method (E77b); platform order images PlenxAI NBP -> BOTSD Seedream, video PlenxAI nova (use up credits) -> BOTSD sd25hd; Vietnamese test-plan deck live.
- Lessons: Seedance 2.5 overshoots pushes on held panels -> locked camera + edit push; a floor rainbow (banned projected light) can be framed out with the edit push (bottom edge pinned above it); the 9:16 force_zone does not carry to 4:5 (use reframe45 overrides zone/crop_y0); Meta cannot change a published ad set conversion event (new ad sets needed); IG Explore placement rejected by API v26; design exports carry the chain + name, so make name-free, chain-cropped references; describe the product as flat artwork in image prompts, never as an animal; BOTSD env key is a guest token (log in), video field is `seconds`.
