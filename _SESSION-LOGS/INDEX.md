# Session Logs — INDEX (read this first)

**How to use:** read only this file at session start. Then follow a path below — a topic README for the
current state of an area, a session log for full detail. Never load every log.

```
_SESSION-LOGS/
  INDEX.md                      ← you are here (resume block + map, pointers only)
  topics/<topic>/README.md      ← per-topic summary: decisions, evidence pointers, open items
  sessions/<YYYY-MM-DD-slug>.md ← full detailed per-session logs
```

> **2026-12-26: all PhotoFigure work moved to its own hub** `~/Desktop/projects-restored/photofigure/` (ads, builds,
> campaigns, research, brand kit, session logs in `ads/history/`). Paths below that start `products/photofigure-figurine/`
> now live there (see `ads/README.md` in the hub). PhotoFigure ads are LIVE from 2026-12-26 00:00 GMT-8 on Meta and TikTok.

## ⏸ RESUME HERE (as of 2027-01-01: remake #12 v2 done, Meta T5 blocked on auth)
1. **Owner decision: white-print shots S01/S03b in `PF-RM-TT73882897-1v2`** (v2v clone failed twice, kept the source's white print; currently start-frame-only clips) — keep, drop, or retry v2v once more.
2. **Meta T5 test blocked**: campaign 120253551890410346 + ad set 120253551890460346 created PAUSED on "PhotoFigure - 01" (`act_2606033733082172`), creative 4626821190978436 — but the ad itself failed with Meta error 31/3858385 "Please authenticate your account" on the via (Angelie Gumales) login; no notification seen in Ads Manager. Owner to: create the ad manually from hub `ads/tests/2026-12-T5-rm12-caricature-pug/AD-FIELDS.txt`, or re-auth the via then rerun `upload_round.py --execute` (resumes), or move to the main ad account. Declined: routing the call through a proxy/GoLogin to bypass the auth check (security-check evasion).
3. No 4:5 cuts yet for `PF-RM-TT73882897-1v2`.
4. **Next remake pending owner go:** #1 peel-montage YouTube `U3MxPeM9Afs` (code `YTxPeM9Afs`, next code `PF-RM-YTxPeM9Afs-1`) — owner still needs to pick the figure (standing caricature person vs standing pug); runner-up #2 clay mini-me. Refs: hub `ads/research/downloads/energetic-refs/`.
5. Quick-cut pipeline changes this session (cut-length override, `dropped_in_edit` skip, new `PIPELINE-ENDFRAME` guard) are proven on one test only (T5) — **not yet the official default**, per owner ruling; don't generalize without another go. Pipeline lessons logged (`research/reference/PIPELINE-LESSONS.md`): hidden-part invention, phone-look creep, choppy same-angle jump cuts, AI-looking orbit shots, start/end-key-frame table flash, one room per ad, S05 stage-change morph — watch these on the next few builds.
Full detail: `sessions/2026-12-31-remake12-v2-quickcut-t5-pipeline-lessons.md`. New memory: energetic `.io` ads end on `ads/tools/endcard_energetic.py` look D (hub tool).
**Suggested skills:** `keyframe-swap-generic` before the next remake build · `botsd` for v2v clone jobs · `session-handoff` at wrap-up.

### Earlier resume block (2026-12-30: T3 + T4 live from 00:00 PST; hand-painted store copy live)
1. Store copy: hand-painted text live; help pages + policies go-live tracked in hub `marketing/2026-12-30-help-pages-and-policies.md` (photofigure-cf); the 12 reviews are real (owner), keep them. 2. End cards say "Full colour" while copy says hand-painted (T3, T4): owner decides rebuild + swap. 3. T3 / T4: check Meta review passed; judge on settled days from 2026-12-31. 4. Product Lab Meta changes (via login) wait for the owner's yes in the product-lab window; second ad account PhotoFigure - 01 needs the pixel shared and its spend cap lifted (hub `ads/README.md`). `SUPABASE_SERVICE_ROLE_KEY` missing: daily sync likely failing (owner). 5. Remake naming/registry "project wise" proposal unanswered. 6. **NEXT SESSION (owner 2026-12-30): remake pass2 #12, a figure-making process video with our figure in place of theirs.** Source hub `ads/research/downloads/pass2/12_TikTok_dasaqi.studio_7609362449673882897.mp4` (23.4 s, 1080x1920, 488K views, source code TT73882897, next remake code `PF-RM-TT73882897-1` via `ref_videos.py next`). What it shows (12-frame sample): white unpainted print lifted off a Creality 3D printer, sanding/priming, hand-painting a father-and-son figure at a paint desk, small detail painting, spray can, the printed source photo held up, then the finished painted figure on the printer bed, camera pulling back. Hands only, no reaction. STYLE (owner 2026-12-30): "energetic, very quick and short scene", like YouTube short NBfewnDyN54 (Viva_la_vika_art DIY rose box, 38 s, 39M views; hub `ads/research/downloads/style-refs/`); brief `ads/research/STYLE-REF-NBfewnDyN54-rosebox.md` (rea-video breakdown: 56 hard cuts, median 0.57 s). Owner: "Build new rule. This is new test new style new audience": set shotlist `"style": "quick-cut"` (rules in `scripts/pipeline/CARD.md`, checked at plan); own test, own audience (ask the owner which store and audience at the upload plan). NEW KIND for `keyframe-swap-generic` (no Open/React; figure at several stages: white print, half-painted, finished): set shotlist `"new_kind"`, propose the beat list and one proof shot to the owner first. OWNER RULING 2026-12-30: "Since we do not have real process creating figure. we need to base on video I send you to build the manufacturing process": the remake keeps the source video's process (print off the 3D printer, priming, hand-painting, photo held up, finished figure on the bed) as our process, with our figure at every stage; the white and half-painted stages are generated from our figure (answers questions b and c below; still ask about the Creality logo). Before any spend: (a) our figure + its source photo (make a pair with shopify-live-previewer, Realistic, as PF-RM-TT08190477 did); (b) the unpainted and half-painted stages of OUR figure are generated, not real: ask the owner if that is OK under "no real product reference, no paid generation"; (c) ask whether showing an FDM printer and hand-painting matches how PhotoFigure figures are really made (claims: "hand-painted", resin). Method for both: hub `ads/research/QUICK-CUT-METHOD-2026-12.md` (owner 2026-12-30: "We need to test first. no pipeline change to official current yet": prove the method on one test first; its suggested pipeline changes stay unapplied until the owner approves the test). Second quick-cut ad drafted for owner approval: hub `ads/research/SCRIPT-QC2-photo-to-doorstep.md` (take photo, upload on web, preview + order, door, unbox, reveal; uses the approved preview mock). Then pass2 #07, #15, #17 (one session each).
Detail: `sessions/2026-12-30-preview-mock-reactions-accordions.md`. New tools: reaction library `scripts/reactions/reactions.py` (`research/reference/reactions/REACTION-LIBRARY.md`); preview mock hub `photofigure-io/preview-mock/`.
**Suggested skills:** `keyframe-swap` or `keyframe-swap-generic` before any remake; `claude-in-chrome` for FireTasks / live-store checks; `session-handoff` at the end.

### Earlier resume block (2026-12-27 late)
1. Owner review of PFN-C02 finals (DONE 2026-12-28, approved). Earlier detail: `sessions/2026-12-27-grandma-rebuild-keyframe-lock-t2.md`.

### Earlier resume block
#### (2026-12-27 earlier) PhotoFigure live; T1 test built paused

**PhotoFigure work is in its own hub:** read `~/Desktop/projects-restored/photofigure/ads/history/2026-12-26-go-live-research-t1-test.md`.
**NEXT (PhotoFigure):** owner's go on test T1 (2 Meta campaigns, 8 ad sets, paused) → activate; check spend daily.
**MJ4U:** nothing in flight from this session. Valentine product leads (IDEA-0097 video sphere, video-product match) are in the product-research worktree.

## ⏸ (older) RESUME  (as of 2026-12-26: PhotoFigure ads built, not uploaded)

**Read first:** `sessions/2026-12-25-photofigure-ads-dashboard-model-tests.md`, then `products/photofigure-figurine/ads/ADS.md` and `CAMPAIGN-PLAN.md`.

**NEXT:** Meta + TikTok accounts, page and pixels are VERIFIED ready (see `CAMPAIGN-PLAN.md` end). Ask owner: countries, age, $50 daily vs total (FB and TikTok) → show full plan → upload PAUSED (FB: 1 CBO $50, 2 ad sets x 1 ad, Purchase; TikTok: advertiser 7721984006866354197, pixel 7721988328874704903, Complete Payment); engine reads lost `.env`: point it at `~/.global-keys.env`; remind owner to rotate TikTok secret + token; (3) optional 15 s grandma cut for TikTok; (4) media only on this Mac (backup only when owner asks).

_Previous:_ (2026-12-24 late: key-frame swap method, Desktop wipe + restore)

**Read first:** `sessions/2026-12-24b-keyframe-method-wipe-restore.md` (self-contained), then `scripts/pipeline/V2V-SWAP-PIPELINE.md` ("Key-frame method").

**Important:** a Desktop-wide wipe at 14:42 on 2026-12-24 lost all uncommitted work; the repo was restored from git to `~/Desktop/projects-restored/` and the new work was rewritten and pushed there (`video-ads` up to 25a54ad). Move it back to `~/Desktop/projects` (+ `git worktree repair`) or work in `projects-restored`.
**NEXT:** (1) decide whether to rebuild PFN-C01-V2V (grandma) and PFN-TT-V2V (laughing man) with the key-frame method (builds and media were lost); (2) send `exports/keyframe-swap.zip` to teammates (INSTALL.md inside); (3) still open from 2026-12-23: FS v09, couple cuts, rose lamp K04/K02.

_Previous:_

## ⏸ (older) RESUME  (as of 2026-12-23, photofigure)

**Read first:** `sessions/2026-12-23-photofigure-v2v-rules-couple-sample.md` (self-contained), then `scripts/pipeline/CARD.md` (RULE ZERO sample first, RULE ONE approved recipes).

**Approved:** PFN-DL-C0 v06 and PFN-FS-C0 v08 (openings = owner-run BOTSD web video edits). Not uploaded.
**NEXT:** (1) FIRST (owner 2026-12-23): fix the fake, over-acted reactions in BOTH old man + dog videos, using `research/reference/real-face-reactions-2026-12.md` (its section "What is fake in our current shots"): PFN-DL-C0 v06 (dad and daughter crying, 9-11.5 s, and the box opening 5-9 s) and PFN-FS-C0 v08 (the widow, 11-12.5 s). Low-intensity start frames, the build carried by the clip prompt, no sobbing or open mouth; one sample first, then the rest. (2) PFN-COUPLE-C0: sample CP-5 approved; build the other frames with the same one-pass 3-reference recipe, one at a time, then sheets to the owner. (3) Plain pipeline pages for the script and video-to-video paths. (4) DONE 2026-12-23: rules at the moment of use (STAGE_RULES per stage, refusals quote the rule; step 3 = short rule card, full read only with "new_kind"). Was: turn rules into guard checks where possible; `pipeline.py status` prints the 5-10 rules for the current stage; keep the full read only for a new product type or shot kind; every guard refusal quotes the exact rule and doc line. Why: rules read at the start were forgotten mid-build (never-composite, scale doc), while the guard caught every mistake it could test.

_Previous:_

## ⏸ (older) RESUME  (as of 2026-12-22, photofigure session)

**Read first:** `scripts/pipeline/README.md` (pipeline is mandatory, guard blocks generation outside the stage), `research/reference/PIPELINE-LESSONS.md`, CLAUDE.md rules added 2026-12-22.

**NEXT: build BOTH photofigure ads** (topic `topics/photofigure/README.md`):
1. PFN-DL-C0 v02, `Download.mp4` replication with owner changes: `products/photofigure-figurine/ads/PFN-DL-C0/OWNER-NOTES-2026-12-22.md`.
2. PFN-COUPLE-C0: redo all frames through the pipeline (empty box ref, `gpt-image-2.5-flare`, portraits every frame).

Done: PFN-FS-C0 v07 OWNER APPROVED (`products/photofigure-figurine/ads/PFN-FS-C0/cuts/`). Open: dashboard global needs owner OK. BOTSD balance shared; PlenxAI out of credits.

Full detail: `sessions/2026-12-22-photofigure-replications-pipeline.md`.

_Previous:_

## ⏸ (older) resume block  (as of 2026-12-22, rose lamp)


**2026-12-22: Rose dome lamp test MJ4U-ROSE-C0 in production.** K21 "Roses that never made it to Friday" is **finished, v07 passed QA** (`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/_CUTS/`). K04 and K02 are built but only as `*_v01-PREVIEW-PENDING` on PROVISIONAL generated lamps (owner was angry: built ahead of real product images, ~$5.60 spent on placeholders) — they wait on the owner dropping real personalizer previews into `designs/` per `designs/EXPORTS-NEEDED.md`, then need a shot-by-shot compare against the real lamp and a redo of any wrong shot (lamp must carry its real printed text). K01, K09, K10 not started, same block. Test total so far $14.15, 36% waste (`python3 scripts/waste_report.py MJ4U-ROSE-C0`). Full ruling log: `marketing/facebook-ads/MJ4U-ROSE-C0/BRIEF.md`. Topic: `topics/rose-dome-lamp/README.md`. Before any upload: owner phone check, `ad-content.json` + `upload_draft.py --validate-only`, full Meta plan confirmed with owner, Purchase optimization only.

**2026-12-22: photofigure.net @thefigurinestudio replication BUILT (v01)** (the owner's reference; an earlier build on Download.mp4 was the wrong reference). Cuts `products/photofigure-figurine/ads/PFN-FS-C0/cuts/PFN-FS-C0_FS1_{916,45}_v01.mp4`, 17.8 s: figure lifted gradually out of opaque water, brush painting, widow with the designed gift box, figure + framed photo + box with the logo. $0.84, 5% waste. Couple-figurine script (owner's teammate idea) being written in `products/photofigure-figurine/ads/PFN-COUPLE-C0/` (script only; figures come from the other agent). Detail: `products/photofigure-figurine/ads/BUILD-LOG.md`. Not committed.
**TikTok Ads automation (owner asked 2026-12-22):** mirror the FB setup with the official TikTok for Business MCP Server (https://business-api.tiktok.com/portal/docs/tiktok-ads-mcp-server/v1.3; ~400 Ads API tools; zero-code OAuth via the Claude Connector Directory, or a developer-app access token for the full tool set). Read its "How to connect Claude" and "Unavailable tools in the Claude Connector" pages first. From 2027-01-01 Sales campaigns must be Upgraded Smart+ (legacy manual flow create is removed). Owner CONNECTED the TikTok for Business connector on claude.ai (Settings → Plugins) 2026-12-22; it loads in a NEW Claude Code session (claude_ai_* tools). First: list its tools, check reporting + Smart+ create + video upload are present (some tools are unavailable in the Claude-directory version). Still needed from owner: ad account ID, TikTok pixel with Purchase on Shopify. Then: Smart+ draft uploader from ad-content.json, daily report sync to Supabase mj4u-ads, same kill/scale rules; all Meta rules apply (confirm every write, Purchase only, settled days).

**New rules this session (apply to every build):** video always BOTSD `sd25hd`; music always AI (Lyria) + owner licence pass; frame gate before any clip (cut waste 48%→25-27%); max 2 retakes then change approach; `scripts/waste_report.py <test-id>`; no paid generation without a real sharp product reference (stop and ask); log time+cost per stage; printed-text products keep real text via a real photo passed into prompts; BOTSD quirks noted (reframes start frame, completes cut-off bodies, adds unasked rings, "laugh"/"button" pitfalls); prompt guard now covers BOTSD job files too; NBP red-box warning added for 3D-printed products; personalizer skin scale Fair < Light < Tan < Deep. BOTSD balance ~4,400-4,500 P (check `python3 ~/.claude/skills/botsd/scripts/botsd.py balance`); PlenxAI NBP often returns 1K instead of 2K.

**Suggested skills next session:** `botsd` · `plenxai` · `rea-video` · `motion-prompt` · `short-form-video-captions` · `session-handoff` at wrap-up.

Full detail: `sessions/2026-12-22-rose-lamp-c0-and-suncatcher-reference.md`.

_Previous:_

## ⏸ (older) resume block  (as of 2026-12-17)

**2026-12-17: Nothing in flight here. NEXT session: build a video ad for the Valentine's Day product (confirm which MJ4U product with the owner first). Read `sessions/2026-12-17-meta-api-qa-final.md`. Also open: MJ4U-003 C0 final QA FAILED on all 24 files (`marketing/facebook-ads/MJ4U-003-C0/QA-FINAL-2026-12-09.md`), ads still PAUSED, owner to decide fixes + music licence. Meta token in `.env` is now the Employee system user (works for the Meta Ads MCP); Min ROAS is blocked until business verification.**

**Suggested skills (Valentine video):** `plenxai` before any image/video generation · `motion-prompt` when naming camera moves · `botsd` if a job routes to BOTSD · `short-form-video-captions` for captions · `video:new` if it runs through the video team · `session-handoff` at wrap-up.

_Previous:_

## ⏸ (older) resume block  (as of 2026-12-06)

**2026-12-06: BOTSD now has a global `botsd` skill (API key, no login; the BOTSD MCP is not used). Nothing in flight. Detail: `sessions/2026-12-06-botsd-skill.md`.**

**NEXT (2026-12-06): MJ4U-003 C0 is complete and uploaded PAUSED: 12 ads (6 concepts x 2 hooks) in campaign 120253958320800556 (Purchase, $14/day per ad set, short copy, 9:16 Stories/Reels + 4:5 Feed, Advantage+ creative off), all in Hook Lab and in Drive folder "Task 12107". Nothing in flight. Next: the owner sets it live in Ads Manager; then the daily sync fills Hook Lab; judge on settled days (C0 kill: hook rate <18% after ~800 impressions). Platform order changed (CLAUDE.md): images PlenxAI Nano Banana -> BOTSD Seedream; video PlenxAI nova until its credits are used up, BOTSD when nova fails (`research/reference/botsd-api.md`). Detail: `sessions/2026-12-05-c0-all-approved-captions-music.md` sections 9-11.**

**Suggested skills:** `plenxai` before any image/video generation · `botsd` when a job routes to BOTSD · `motion-prompt` when naming camera moves in clip prompts · `kie-models` only for a PlenxAI failure/refusal fallback · `short-form-video-captions` for the 4:5 caption re-placement · `session-handoff` at wrap-up.

_Older below:_


**2026-12-04: all MJ4U-003 C0 cuts rebuilt in the approved K09 cine look with owner-approved caption chains (therefore/but): K01-B, K03-A/B, K11-A/B, K21-A/B, K09-B (owner approved). Status + per-concept detail: `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md` (last update), captions `CAPTION-CHAIN-REVIEW-2026-12-04.md`. **Owner approved all 11 cuts incl. K06 (2026-12-05); one shared Lyria track (`_MUSIC/K09-lyria.mp3`) in every cut.** NEXT: 4:5 versions, then upload per the plan page. New rules: captions one causal chain; never paste real design over a generated panel; show cuts by opening the folder.**

_Before:_ **K09 Grandpa arm B rebuilt (2026-12-03 late), cut opened for the owner: `products/.../K09/gatec/cuts/K09-B-plenx-35s.mp4`; see `sessions/2026-12-03-c0-clips-and-35s-cuts.md` section 9. NEXT: owner verdict, then the same method for K01/K03/K11/K21.**

_Before:_ **NEXT: finish the K09 Grandpa rebuild (all clips made; fix 4 listed issues, build + check the 35 s cut, open it), then the same method for the other ads. Read `sessions/2026-12-03-c0-clips-and-35s-cuts.md` section 8 first (self-contained), then `research/reference/cinematography-for-ai-ads-2026-12.md`.** PlenxAI first, always. Show the owner finished video only. Demo product for the FB-ads screen recording: `products/DEMO-000-sample-suncatcher/`.

_Older (2026-12-02) below:_

**NEXT (2026-12-02): MJ4U-003 C0 frames for K01/K03/K09/K11/K21. Read `sessions/2026-12-02-plenx-k06-and-5-concept-frames.md` (full log: rulings, corrections, platform lessons) and `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md` first (self-contained: approved frames in `<K>/gatec/plenx-build/FINAL/`, open items, models, rules), then `research/reference/product-scale-consistency-2026-12.md`.** K06 is built (both arms, 35 s, PlenxAI). Ads now run 35 s (owner ruling, BRIEF/CRITERIA). New CLAUDE.md rule: lock the product (size anchored by an approved frame, natural hold, no chain when held, one hang spot).

_Older (2026-11-29/12-01) below:_

**NEXT TASK: build K06 arm A fully on PlenxAI per `marketing/facebook-ads/MJ4U-003-C0/K06/plenx-build/PLAN.md` (shot 5a already done).** **READ FIRST: `sessions/2026-12-01-video-route-tests-handoff.md`** (all of it, incl. the PlenxAI bullets at the end) — full, self-contained state of MJ4U-003 C0, the video-model tests (Muse dropped), the PlenxAI Seedance 2.5 Flash pricing and plenx MCP setup, and the next steps.

_Worktrees (2026-11-30): **ad production** (items 1–3 below, MJ4U-003 C0, MJ4U-133, Muse/H3 tests, FB-ads engine) lives in the `video-ads` worktree; **product research** (items 4–5) in `product-research`; support tickets in `customer-support`. Each worktree's INDEX carries on its own items._

1. **MJ4U-003 suncatcher C0: K06 built end to end, waiting for owner review (2026-11-30).** One-pass NBP frames, then H3 clips, worked on every K06 shot (5c needed take 2). Rough cuts A and B are at `products/.../K06/gatec/cuts/`. Open: the 5b caption covers the panel, H04 has no door swing, the music is a placeholder, no 4:5 cut yet, 07 not run. **Muse tested and DROPPED (owner, 2026-12-01)**, record in `topics/muse-test/README.md`. **NEXT:** owner verdict on the K06 rough cuts (NBP + H3), then the other 5 concepts on NBP + H3. Detail: the end of `GATE-C-STAGE1-BRIEF.md`. Spend ≈$29.79 of $80 (H04 API-route test $0.29 on 2026-11-30).
2. **Cost stack (owner, 2026-11-27):** H3 → Seedance Mini → Fast; kie.ai → Unifically → AtlasCloud; stills NBP on kie at 2K. Prompt guard covers kie CLI + Unifically.
3. **MJ4U-133 ornament: PAUSED** (Christmas cutoff passed). Rough cuts kept for next season.
4. **Product research flow: first batch done, 7 survivors open** (050, 080, 001, 038, 004, 014, 024). Next: Koala for 001/038/004, 30-day reviews + Ad Library in browser, supplier cost (owner input for local workshops), Gate 3a, then slate pick with owner. Flow `research/method/product-research-flow.md`; batch `research/sprints/2026-11-first-batch/README.md`. Log `sessions/2026-11-29-research-flow-first-batch-teeinblue.md`.
5. **Teeinblue build flow (team plugins) installed, dry run not started.** Needs a NEW session (tools load at start) + owner portal login. Map `research/reference/teeinblue-upload-flow-map.md`.
6. **Owner:** `~/.global-keys.env` line 103 is a bare value with no name; it leaked into one tool output. Fix the line, rotate if live.
Full detail: `sessions/2026-11-29-mj4u-003-c0-gate-b.md` (RESUME HERE); before that `sessions/2026-11-28-mj4u-003-c0-to-gate-a.md`; earlier `sessions/2026-11-27-video-cost-platform-tests.md`, guard fix `sessions/2026-11-27b-prompt-guard-kie-unifically.md`; earlier `sessions/2026-11-26b-mj4u-133-c0-rough-cuts-power-loss.md`.

## Current state by area

| Area | State (1–2 lines) |
|---|---|
| Suncatcher MJ4U-003 | C0: all 10 ads approved 2026-12-05 (cine look, caption chains, shared Lyria track); 12 ads uploaded PAUSED (campaign 120253958320800556), in Hook Lab + Drive Task 12107; next owner sets live. Reference analyses in ads/reference/ (Download.mp4 replication moved to the photofigure workspace) |
| Rose dome lamp MJ4U-ROSE | C0: K21 finished + QA passed; K04/K02 built on placeholder lamps, blocked on real previews; K01/K09/K10 not started; $14.15 spent, 36% waste |
| Blanket MJ4U-012 | D1–D5 passed; no scripts, no character sets; child/adult casting open |
| MJ4U-111 candle warmer | Ads live since 2026-08-09; checkout verified working + real orders (2026-10-08) |
| Platforms | 2026-11-27: AtlasCloud ~$21, kie.ai 1,682 cr ($8.41, official skill/CLI), Unifically ~$2.86 (MCP). See video-gen-cost-alternatives-2026-11.md |
| Prompt method | Seedance 2.0 two-shot recipe settled; prompt-guard enforces it on all routes incl. kie CLI + Unifically |
| Testing plan page | Live, approval pending; blanket row fix not redeployed |
| Ad-testing method | Deep plan (C0→H1+C1→C2+H2→B) built into the system 2026-11-23; first run = MJ4U-133 C0 (12 rough cuts built, captions on cuts) |
| Shopify catalog | All 43 products tagged MJ4U-NNN (2026-11-23); apps mj4u-catalog + mj4u-orders |
| Teeinblue / pajama | Team build plugins + Teeinblue MCP installed 2026-11-30; pajama campaign build + Route A/B open |
| Product research | Gated flow live; first batch: 7 pass Gate 2, 67 killed (tracker + Sheet) |
| Theme | Home rework live; 3 admin items open |

## Pending user decisions
- Child vs adult granddaughter · Approve testing-plan page
- Delete stale Workers `testing-plan`, `mj4u-test-protocol`? · Cancel TopView monthly plan?
- Teeinblue title render Route A vs B · Slate pick from the 7 research survivors (after Gate 3a)

## Topic map

| Topic | README |
|---|---|
| **Muse test (image + video)** | [topics/muse-test](topics/muse-test/README.md) |
| Video prompting (Seedance) | [topics/video-prompting](topics/video-prompting/README.md) |
| Image prompting | [topics/image-prompting](topics/image-prompting/README.md) |
| Product text fidelity | [topics/product-text-fidelity](topics/product-text-fidelity/README.md) |
| Platforms & cost | [topics/platforms-and-cost](topics/platforms-and-cost/README.md) |
| Script method | [topics/script-method](topics/script-method/README.md) |
| Character references | [topics/character-references](topics/character-references/README.md) |
| Prompt-guard hook | [topics/prompt-guard-hook](topics/prompt-guard-hook/README.md) |
| Suncatcher build | [topics/suncatcher-build](topics/suncatcher-build/README.md) |
| Rose dome lamp | [topics/rose-dome-lamp](topics/rose-dome-lamp/README.md) |
| Blanket build | [topics/blanket-build](topics/blanket-build/README.md) |
| Testing-plan page | [topics/testing-plan-page](topics/testing-plan-page/README.md) |
| Translation tooling | [topics/translation-tooling](topics/translation-tooling/README.md) |
| Ad-testing framework | [topics/ad-testing-framework](topics/ad-testing-framework/README.md) |
| FB-ads automation + MJ4U-111 | [topics/fb-ads-mj4u-111](topics/fb-ads-mj4u-111/README.md) |
| AI film studio (demoted) | [topics/ai-film-studio](topics/ai-film-studio/README.md) |
| Competitor research | [topics/competitor-research](topics/competitor-research/README.md) |
| Product/idea research flow + GPD | [topics/idea-research-gpd](topics/idea-research-gpd/README.md) |
| Teeinblue + pajama | [topics/teeinblue-and-pajama](topics/teeinblue-and-pajama/README.md) |
| Shopify theme | [topics/shopify-theme](topics/shopify-theme/README.md) |

## Session map (newest first)

| Date | Log | Topics |
|---|---|---|
| 2026-12-22 | [rose-lamp-c0-and-suncatcher-reference](sessions/2026-12-22-rose-lamp-c0-and-suncatcher-reference.md) | rose-dome-lamp, suncatcher, platforms |
| 2026-12-05 | [c0-all-approved-captions-music](sessions/2026-12-05-c0-all-approved-captions-music.md) | suncatcher, video-prompting, platforms |
| 2026-12-03 | [c0-clips-and-35s-cuts](sessions/2026-12-03-c0-clips-and-35s-cuts.md) | suncatcher, video-prompting |
| 2026-12-02 | [plenx-k06-and-5-concept-frames](sessions/2026-12-02-plenx-k06-and-5-concept-frames.md) | suncatcher, platforms, video-prompting |
| 2026-12-01 | [video-route-tests-handoff](sessions/2026-12-01-video-route-tests-handoff.md) | suncatcher, platforms, muse-test |
| 2026-11-30 | [k06-end-to-end-muse-split](sessions/2026-11-30b-k06-end-to-end-muse-split.md) | suncatcher, video-prompting, platforms |
| 2026-11-30 | [mj4u-003-c0-gate-c-method](sessions/2026-11-30-mj4u-003-c0-gate-c-method.md) | suncatcher, video-prompting |
| 2026-11-29 | [research-flow-first-batch-teeinblue](sessions/2026-11-29-research-flow-first-batch-teeinblue.md) | idea-research, competitor-research, teeinblue |
| 2026-11-29 | [mj4u-003-c0-gate-b](sessions/2026-11-29-mj4u-003-c0-gate-b.md) | suncatcher, platforms, video-prompting |
| 2026-11-28 | [mj4u-003-c0-to-gate-a](sessions/2026-11-28-mj4u-003-c0-to-gate-a.md) | suncatcher, ad-testing-framework |
| 2026-11-27 | [prompt-guard-kie-unifically](sessions/2026-11-27b-prompt-guard-kie-unifically.md) | prompt-guard |
| 2026-11-27 | [video-cost-platform-tests](sessions/2026-11-27-video-cost-platform-tests.md) | platforms, ad-testing-framework |
| 2026-11-26 | [mj4u-133-c0-rough-cuts-power-loss](sessions/2026-11-26b-mj4u-133-c0-rough-cuts-power-loss.md) | ad-testing-framework |
| 2026-11-25 | [mj4u-133-c0-gates-a-b](sessions/2026-11-25-mj4u-133-c0-gates-a-b.md) | ad-testing-framework, video-prompting, platforms |
| 2026-10-08 | [suncatcher-ads-built](sessions/2026-10-08b-suncatcher-ads-built.md) | suncatcher, character-refs, script-method |
| 2026-10-08 | [research-consolidated-handoff](sessions/2026-10-08-research-consolidated-handoff.md) | platforms, character-refs, script-method |
| 2026-09-26 | [testing-complete-both-products](sessions/2026-09-26-testing-complete-both-products.md) | suncatcher, blanket, text-fidelity, prompt-guard |
| 2026-09-25 | [topview-evaluated-seedance-method](sessions/2026-09-25-topview-evaluated-seedance-method.md) | video-prompting, platforms |
| 2026-09-23 | [phase1-testing-plan-page](sessions/2026-09-23-phase1-testing-plan-page.md) | testing-plan-page, translation |
| 2026-09-13 | [video-ad-decomposition-and-pod-tailoring](sessions/2026-09-13-video-ad-decomposition-and-pod-tailoring.md) | ad-testing-framework |
| 2026-09-07 | [ads-testing-framework](sessions/2026-09-07-ads-testing-framework.md) | ad-testing-framework |
| 2026-08-14 | [cro-diagnosis-speed-ruled-out-efficiency-kill](sessions/2026-08-14-cro-diagnosis-speed-ruled-out-efficiency-kill.md) | fb-ads-mj4u-111 |
| 2026-08-09 | [fb-ads-automation-and-mj4u111-launch](sessions/2026-08-09-fb-ads-automation-and-mj4u111-launch.md) | fb-ads-mj4u-111 |
| 2026-08-08 | [ai-film-studio-and-mjp111](sessions/2026-08-08-ai-film-studio-and-mjp111.md) | ai-film-studio |
| 2026-08-06 | [video-ad-pipeline-and-repo-restructure](sessions/2026-08-06-video-ad-pipeline-and-repo-restructure.md) | competitor-research, platforms |
| 2026-08-02 | [competitor-ad-links-csv-PROBLEMS-and-data](sessions/2026-08-02-competitor-ad-links-csv-PROBLEMS-and-data.md) | competitor-research |
| 2026-07-31 | [research-competitor-ad-scoring-gpd](sessions/2026-07-31-research-competitor-ad-scoring-gpd.md) | competitor-research, idea-research-gpd |
| 2026-07-31 | [theme-home-design-handoff](sessions/2026-07-31-theme-home-design-handoff.md) | shopify-theme |
| 2026-07-28 | [winninghunter-ad-scoring-handoff](sessions/2026-07-28-winninghunter-ad-scoring-handoff.md) | competitor-research, teeinblue |
| 2026-07-26 | [teeinblue-asset-system-handoff](sessions/2026-07-26-teeinblue-asset-system-handoff.md) | teeinblue-and-pajama |
| 2026-07-20 | [pajama-clone-handoff](sessions/2026-07-20-pajama-clone-handoff.md) | teeinblue-and-pajama |
| 2026-07-10 | [session-01-handoff](sessions/2026-07-10-session-01-handoff.md) | idea-research-gpd |

## Handoff rule (every session)
1. Write the full detailed log to `sessions/<YYYY-MM-DD-slug>.md`.
2. Update/create the touched `topics/<topic>/README.md` (≤ ~60 lines, pointers to detail).
3. Update this INDEX: resume block, state table, decisions, both maps. **Never pile detail in here.**
