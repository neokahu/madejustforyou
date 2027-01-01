# Session: remake #12 v2 (v2v clone), quick-cut pipeline fixes, Meta T5 test, energetic end card, kids-gift research

**Dates covered:** 2026-12-30 to 2027-01-01.

## ⏸ IN PROGRESS — RESUME HERE

1. **Owner decision needed: white-print shots S01/S03b.** v2v clone failed twice on these two shots (kept the source's white two-man print instead of swapping to our figure), so they currently use start-frame-only clips from the approved key frames instead. Owner to say: keep as-is, drop the shots, or retry v2v once more. Hub: `ads/builds/PF-RM-TT73882897-1v2_caricature-dog-swap/`.
2. **Meta T5 ad blocked on auth.** Campaign + ad set created PAUSED on the second ad account (`act_2606033733082172`, "PhotoFigure - 01"), but the ad itself could not be created: Meta error 31/3858385 "Please authenticate your account" on the via login (Angelie Gumales). Owner reports no notification in Ads Manager. Options left open for the owner: (a) create the ad manually in Ads Manager using `ads/tests/2026-12-T5-rm12-caricature-pug/AD-FIELDS.txt` (already on clipboard once, fields listed below), (b) have the via re-authenticate then rerun `python3 marketing/facebook-ads/engine/upload_round.py <hub>/ads/tests/2026-12-T5-rm12-caricature-pug/campaign.json --execute` (resumes from `ids/`), or (c) move the test to the main ad account instead. **Declined:** owner asked to route the call through a proxy/GoLogin to dodge the Meta auth check; refused as security-check evasion, not attempted.
3. **No 4:5 cuts yet** for PF-RM-TT73882897-1v2. Needed before/alongside any live launch of T5.
4. **Next remake pick pending owner go:** #1 candidate is the peel-montage YouTube video `U3MxPeM9Afs` (87M views, code `YTxPeM9Afs`, next remake code would be `PF-RM-YTxPeM9Afs-1`), runner-up #2 is a clay mini-me video. Owner still needs to choose the figure for #1 (standing caricature person vs standing pug) before any build starts. Refs: `ads/research/downloads/energetic-refs/` (8 downloaded, README inside).
5. Quick-cut pipeline changes made this session (see below) are **proven on one test only** (T5 build), not yet applied as the official pipeline default — per owner ruling 2026-12-30, carried into this session: "test first, no pipeline change to official current yet." Do not generalize them to other builds without another owner go.
6. Pipeline-lesson entries logged this session (`research/reference/PIPELINE-LESSONS.md`) still need their fixes watched on the next few builds: B09-style hidden-part invention, the "phone look" creeping into every cut, choppy same-angle jump cuts, orbit shots reading as AI, separate start/end key frames causing a table-object flash, keeping one room per ad, and the S05 stage-change morph.

## What happened

### 1. Remake pass2 #12 — dasaqi.studio TikTok figure-making video (source `7609362449673882897`, code `TT73882897`)

**First build: `PF-RM-TT73882897-1` (quick-cut, generated).** Hub `ads/builds/PF-RM-TT73882897-1_caricature-dog-making/`. Built with the quick-cut method (generated frames + clips per the new `"style": "quick-cut"` shotlist rule from the 2026-12-30 session). **Owner rejected it**: too obviously AI, choppy, the orbit camera move read as AI, motion was invented rather than matching the source.

**Rebuild: `PF-RM-TT73882897-1v2` (v2v clone of the real source footage).** Hub `ads/builds/PF-RM-TT73882897-1v2_caricature-dog-swap/`. Owner's rule for the rebuild: "replicate #12 1:1, only replace the figure." Final method settled on: **video-to-video clone of the real source footage** via BOTSD `sd26`, in chunks of at least 4 seconds (BOTSD's v2v minimum):
   - J1: source 0–5 s
   - J2: source 6.34–10.34 s
   - J3: source 11.68–16.68 s
   - S15: source 15.88–19.88 s

Figure swapped in: the owner's picked **sarcastic caricature fawn pug** (generated; owner explicitly overrode the "must match the store" default — "not necessarily the same as on store"). Request for this caricature prompt was sent to and produced by the separate **shopify-live-previewer** session; the owner pasted it in here.

**White-print shots (S01, S03b):** v2v failed twice on these — kept showing the source's original two-man white print instead of swapping to our figure. Resolved for now by using start-frame-only clips (no clone) from the approved key frames. Open owner decision at top of this log.

**Gift-reveal scene swap-in:** borrowed from a different reference, kids-gift-laugh #01 (TikTok `7724183484519959822`, code `TT19959822`), the 24–32 s segment, also cloned via `sd26`. Cast: boy (10) + sister (13); kraft box. The pug was sized up twice on owner request — first pass "ridiculously small," second pass still "bigger."

**Captions:** 4 cards, placed in 4:5-safe zones.

**New tool — animated end card:** `ads/tools/endcard_energetic.py`. Implements "look D": `.io` orange sunburst with a photo-to-figure layout, `--brand` flag for net (red/Lora/Inter) vs io variants, laid out to stay inside the 4:5-safe zone.

**Final cuts (both brand variants from one build):**
- `.io`: `ads/builds/PF-RM-TT73882897-1v2_caricature-dog-swap/cuts/PFIO-RM-TT73882897-1v2_9x16.mp4`
- `.net`: `ads/builds/PF-RM-TT73882897-1v2_caricature-dog-swap/cuts/PF-RM-TT73882897-1v2_9x16.mp4`

Both are 9:16 only — no 4:5 cut yet (see RESUME block item 3).

**Registry:** added to `marketing/facebook-ads/_ledgers/remakes.csv` (worktree) and Supabase `mj4u-ads` → `remakes` table, status `approved`.

**Cost:** v2 build ≈ $5.70 total, ≈ $3.70 of that waste (rejected v1 generated build + two failed white-print v2v attempts). Detail in the build's own `BUILD-LOG.md`.

### 2. Pipeline lessons + code changes (this worktree, uncommitted until this handoff)

Logged via `pipeline.py issue` into `research/reference/PIPELINE-LESSONS.md`:
- B09-style hidden-part invention (model invents content for a part of the frame it can't see) — policy: enforce the end-frame rule (below).
- "Phone look" creeping into every cut regardless of the source's actual look.
- Choppy same-angle jump cuts reading as a bad edit rather than a stylistic quick-cut.
- Orbit camera moves reading as obviously AI-generated.
- Generating separate start and end key frames (rather than one continuous clip) makes a table/object flash between them.
- Keep one room per ad — mixing rooms mid-ad reads as wrong.
- S05 stage-change "morph" artifact (one figure-stage bleeding into the next instead of a clean cut).

Code changes (all currently **uncommitted** in this worktree — committed as part of this handoff):
- `scripts/pipeline/pipeline.py`:
  - Quick-cut owner-quoted `_cut_override` allows cuts up to 4 s (was stricter) for the quick-cut style.
  - `dropped_in_edit` shots are now skipped by the quick-cut check instead of failing it.
  - New `PIPELINE-ENDFRAME` guard: an end frame must carry a ref `edit_of` its start frame (prevents the separate-start/end flash lesson above) — v2v jobs are exempt (they don't generate separate end frames).
  - Selftest passes with these changes.
- `marketing/facebook-ads/engine/upload_draft.py`: `Uploader` now takes an optional `app_secret`, used to compute `appsecret_proof` on every Graph API call (needed for the second ad account's via-login token).
- `marketing/facebook-ads/engine/upload_round.py`: `campaign.json` now supports a per-file `"ad_account": {token_env, account_env, app_secret_env}` block, so a campaign file can target a non-default ad account/token set instead of the global `META_SYSTEM_USER_TOKEN`.

### 3. Meta test T5 — `ads/tests/2026-12-T5-rm12-caricature-pug/`

Files: `README.md`, `campaign.json`, `AD-FIELDS.txt`.

Account: **PhotoFigure - 01**, `act_2606033733082172`. Spend cap raised to $1,012.88 this session; pixel `1165428922637824` connected this session (both were blockers noted in the 2026-12-30 hub README — now cleared).

Created PAUSED via `upload_round.py --execute`:
- Campaign `120253551890410346`
- Ad set `120253551890460346` — $20/day, US 25–65, optimizing for Purchase, Advantage+ on, start 2026-12-31 00:00 America/Los_Angeles
- Creative `4626821190978436`

**Ad NOT created** — Meta error 31/3858385 "Please authenticate your account" on the via (Angelie Gumales) login. Owner checked Ads Manager and saw no authentication notification there. Declined the owner's ask to route the call through a proxy/GoLogin to bypass the check (security-check evasion).

Ad fields were put on the owner's clipboard as `AD-FIELDS.txt` for manual ad creation: 4 primary-text variants, 5 headlines, 5 descriptions, display link `photofigure.net`, UTM `utm_campaign=c-12572-6` (optional `utm_content={{ad.name}}`).

Open: owner creates the ad manually, or the via re-authenticates and `upload_round.py --execute` is rerun (it resumes from `ids/`), or the test moves to the main ad account.

### 4. Research

- **Kids-gift reaction references:** `ads/research/downloads/kids-gift-laugh/` — 12 TikTok videos pulled + README. #01 (code `TT19959822`) is the one used for the gift-reveal scene swap above.
- **Energetic-style references:** `ads/research/downloads/energetic-refs/` — 8 videos downloaded + README. Top pick for the next remake: #1 peel-montage YouTube `U3MxPeM9Afs` (87M views, code `YTxPeM9Afs`) — pending owner go + figure choice (see RESUME item 4). Runner-up #2: clay mini-me video.
- The sarcastic-caricature pug prompt itself was generated in the separate shopify-live-previewer session and pasted into this one; no new prompt-engineering work happened here beyond using it.

### 5. New durable facts (recorded here; add to memory / hub docs as applicable)
- Energetic `.io` ads should end on `endcard_energetic.py` look D (orange sunburst, photo→figure layout) — saved as a cross-session memory.
- BOTSD `sd26` v2v jobs need ≥4 s chunks; plan chunk boundaries around that minimum up front rather than after a failed short job.
- v2v clone can fail to swap a figure into a shot that's visually dominated by printed reference material (white print-on-paper shots here); have a start-frame-only fallback ready rather than retrying v2v more than twice.

## Where everything is

| What | Where |
|---|---|
| Remake #12 v1 (rejected) | hub `ads/builds/PF-RM-TT73882897-1_caricature-dog-making/` |
| Remake #12 v2 (final, v2v clone) | hub `ads/builds/PF-RM-TT73882897-1v2_caricature-dog-swap/`, cuts in its `cuts/` |
| Registry | worktree `marketing/facebook-ads/_ledgers/remakes.csv` + Supabase `mj4u-ads.remakes` |
| Pipeline lessons | worktree `research/reference/PIPELINE-LESSONS.md` |
| Pipeline/engine code changes | worktree `scripts/pipeline/pipeline.py`, `marketing/facebook-ads/engine/upload_draft.py`, `upload_round.py` |
| Meta T5 test | hub `ads/tests/2026-12-T5-rm12-caricature-pug/` (README, campaign.json, AD-FIELDS.txt) |
| Energetic end card tool | hub `ads/tools/endcard_energetic.py` |
| Kids-gift-laugh research | hub `ads/research/downloads/kids-gift-laugh/` |
| Energetic-style research | hub `ads/research/downloads/energetic-refs/` |

## Suggested skills next session
- `keyframe-swap-generic` — before building the next remake (#1 peel montage or #2 clay mini-me), once the owner picks the figure.
- `botsd` — v2v clone jobs route through BOTSD `sd26`.
- `session-handoff` — at wrap-up.
