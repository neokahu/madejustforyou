# 2026-12-18 to 2026-12-22 — Rose dome lamp C0 build + suncatcher reference research

## ⏸ IN PROGRESS — RESUME HERE

K21 is finished and approved (v07). K04 and K02 are built as PREVIEW-PENDING on provisional
(fake) lamp renders and are blocked on the owner's real personalizer exports. K01, K09, K10
have not started, also blocked on the same exports. Suncatcher has a new reference target
(Download.mp4) with two open owner decisions before any generation starts.

**Next session, in order:**
1. Check whether the owner dropped files into `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/designs/`
   per `designs/EXPORTS-NEEDED.md`. If yes, compare K04 and K02 PREVIEW-PENDING cuts shot by shot
   against the real lamp and redo any shot where the lamp is wrong (real text must show, PRODUCT-LOCK §9.11).
2. If exports are in, start K01, K09, K10 the same way K21 was done.
3. Before upload of any rose ad: owner phone check, `ad-content.json` + `upload_draft.py --validate-only`,
   full Meta plan confirmed with the owner (objective, budget, audience, placements, copy), Purchase
   optimization only.
4. Suncatcher: get the owner's decision on the two open points below, then plan the Download.mp4
   replication shot-for-shot with the dog memorial suncatcher swapped in for the figurine.

## Summary

Built the MJ4U-ROSE-C0 rose dome lamp test from concept pool through Gate A and into production:
one ad (K21) finished and QA-passed, two ads (K04, K02) built on placeholder lamp renders pending
real previews, three ads not started. Added several cross-cutting production rules (video platform,
music licensing, frame gate, retake cap, waste tracking, text-fidelity for printed products). Also
researched a new suncatcher reference video the owner wants replicated exactly with the product swapped.

## What was done

### Rose dome lamp (MJ4U-ROSE, test MJ4U-ROSE-C0)

Full pipeline run: 00A (concept ideation) → 00B (3-judge critic panel) → 00C (concept selection) →
Gate 0 (owner picks slate A: K02 control, K21, K01, K04, K09, K10) → hooks 01 (ideation) → 02 (critic) →
03 (selection) → Gate A (hooks + scripts approved) → 05 (visual director plans). Everything is recorded
in `marketing/facebook-ads/MJ4U-ROSE-C0/BRIEF.md`, which holds every ruling made along the way — read
that before touching this test again.

**K21 "Roses that never made it to Friday" — FINISHED.**
v07 passes final QA. Four deliverable files in
`products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/_CUTS/` (two hooks, H17 and H19, each as 9:16 and 4:5).
- William was recast with a full beard, matched to the owner's own `K21.png` reference (earlier passes
  had the wrong facial hair).
- The lamp carries its real printed text using the candle method (a real product photo passed into the
  frame/clip prompt as reference, not a flat render pasted on top — see "No flat render" rule below).
- Caption C5 rewritten to "So Sophia switched it on, and it glowed." to close the causal chain.
- Owner explicitly allowed the H19 4:5 hook card to sit mid-frame for this one ad (a one-off exception
  to the usual caption safe-zone rule, not a new default).
- Cost: $8.34 for K21, 44% waste (56 of 171 jobs rejected). Breakdown: clips $7.23 (46% waste, 18 of 39
  rejected), images $1.12 (31% waste, 38 of 132 rejected). Source: `python3 scripts/waste_report.py MJ4U-ROSE-C0`.

**K04 "We said no gifts this year" and K02 "He got her glasses right" — built, PREVIEW-PENDING.**
Cuts exist at `_CUTS/K04-PREVIEW-PENDING/` and `_CUTS/K02-PREVIEW-PENDING/` but were built on PROVISIONAL
generated lamp images, not the owner's real personalizer output. The owner was angry about this: building
ahead of real product images wastes money (~$5.60 combined) if the real lamp looks different. These cuts
wait for the owner to drop real previews into `designs/` per `designs/EXPORTS-NEEDED.md` (exact traits
specified per couple, including the personalizer's four skin tones: Fair, Light, Tan, Deep). Once real
previews land, compare the provisional cuts shot by shot against the real lamp and redo any shot where
the lamp doesn't match; the lamp must carry its real printed text (PRODUCT-LOCK.md §9.11), same rule as K21.
- Cost: K04 $2.76 (27% waste, 41 of 79 jobs rejected). K02 $2.82 (25% waste, 27 of 62 jobs rejected).

**K01 "Four lines, four years", K09 "Opposite shifts", K10 "Her dads still slow-dance" — not started.**
Blocked on the same real-preview exports as K04/K02.

**Rose test total so far: $14.15** (314 jobs, 124 rejected, 36% overall waste). Source:
`python3 scripts/waste_report.py MJ4U-ROSE-C0`.

### Suncatcher (MJ4U-003) — reference research

Added to `products/suncatcher-dog-memorial/ads/reference/`:
- `ANALYSIS-figurinestudio.md` — breakdown of a TikTok from @thefigurinestudio (751k views), mapped onto
  our concept/hook codes; proposed a new POV code, PV5 (maker/seller point of view), for the concept
  framework.
- `ANALYSIS-Download-figurine-memories3d.md` — **this is the next task.** The owner wants `Download.mp4`
  (from @figurine.memories3d, 16 seconds) replicated exactly, with the product swapped from the figurine
  to the dog memorial suncatcher. The reference's beat structure: gel-block break-out hook, dad opens the
  box and cries, daughter hugs him, the figurine sits beside a photo, then the CTA. The suncatcher's
  equivalent hook is a film-peel reveal in place of the gel-block break-out.
  Two owner decisions are open before any generation starts on this: (1) caption 2 in the reference says
  "photo" — ours must not, since the suncatcher is not a photo product; (2) the reference uses first-person
  "my dad" phrasing, which conflicts with our no-fake-customer-testimonial rule, so we need a ruling on
  how to phrase it instead.
- Must keep a `BUILD-LOG.md` for this build with time per stage and cost, per the new owner rule below.

### New rules and workflow decisions added this session

All recorded in `CLAUDE.md`, `research/reference/video-team/adapters/README.md`, `PRODUCT-LOCK.md`, or
memory, so they apply to every future build, not just this one:

- **Video generation is now always BOTSD `sd25hd`** (no more routing to PlenxAI/nova first for video;
  PlenxAI is still checked for images first per the existing rule).
- **Ad music is always AI-generated (Lyria)**, with the owner doing a manual licence pass on every track
  before it ships in an ad.
- **Frame gate before any clip generation.** Check and approve the still frame before spending on a clip
  from it. This cut waste from 48% to 25-27% on this test (compare K21's old numbers before the gate was
  added against K04/K02's 25-27%).
- **Max 2 retakes, then change approach** instead of retrying the same prompt a third time.
- **`scripts/waste_report.py <test-id>`** is now the standard way to read cost and waste for a test; used
  throughout this session (see numbers above).
- **No paid generation without a real, sharp product reference image.** If one isn't available, stop and
  tell the owner — this is exactly what went wrong with K04/K02 above.
- **Log time per stage plus cost** for every build (this was already added as the most recent commit
  before this session: `193d924 Rule: log time per stage with cost for every build`). Carried forward into
  the suncatcher Download.mp4 build-log requirement above.
- **Products with printed text keep their real text.** Pass the real product photo into both the frame
  and the clip prompt as reference; the dome/panel needs to occupy at least 20-25% of frame width for the
  text to stay legible. This is the "candle method" used on K21's lamp text.
- **Documented BOTSD behaviours to watch for:** it tends to reframe the start frame, completes bodies that
  are cut off at the frame edge, sometimes adds rings that weren't asked for, and has known pitfalls
  around the words "laugh" and "button" in prompts.
- **The prompt guard now covers BOTSD job files too** (verified by `scripts/verify.sh`), closing a gap
  where only kie.ai/Unifically/PlenxAI jobs were checked before.
- **New routing table row:** NBP (Nano Banana Pro) gets a red-box warning for 3D-printed products — it
  tends to misrender them.
- **Owner's personalizer skin scale is Fair < Light < Tan < Deep** — now the reference scale for any
  casting tied to a personalizer preview (used directly in `designs/EXPORTS-NEEDED.md` above).

## Operational state

- **BOTSD balance:** roughly 4,400-4,500 P after the K21 rebuild. Check with
  `python3 ~/.claude/skills/botsd/scripts/botsd.py balance` before planning a batch.
- **PlenxAI NBP:** frequently returns a 1K image instead of the requested 2K — check output resolution
  before accepting a frame as final.
- **Rose dome lamp brief and ruling log:** `marketing/facebook-ads/MJ4U-ROSE-C0/BRIEF.md` — read this
  first for any rose work, it is the single source of truth for every decision made on this test.
- **Rose product lock:** `marketing/facebook-ads/MJ4U-ROSE-C0/PRODUCT-LOCK.md`.
- **Rose exports needed from owner:** `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/designs/EXPORTS-NEEDED.md`.
- **Suncatcher reference analysis:** `products/suncatcher-dog-memorial/ads/reference/ANALYSIS-Download-figurine-memories3d.md`
  (next task) and `ANALYSIS-figurinestudio.md`.

## Suggested skills next session

`botsd` (video generation, balance checks), `plenxai` (image generation), `rea-video` (reference video
breakdown, already used for the two suncatcher analyses), `motion-prompt` (naming camera moves), `short-form-video-captions`
(caption placement/timing), `session-handoff` (next wrap-up).

## Files changed this session (docs only, see commit for exact list)

- `marketing/facebook-ads/MJ4U-003-C0/GATE-C-STAGE1-BRIEF.md` — modified
- `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/gatec/CLIPS-MANIFEST.md` — modified
- `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K03/gatec/plenx-build/FINAL/SOURCES.txt` — modified
- `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/gatec/muse-test/RESULTS.md` — modified
- `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K11/gatec/plenx-build/FINAL/SOURCES.txt` — modified
- New reference docs under `products/suncatcher-dog-memorial/ads/reference/` (analyses above)
- New rose-lamp build docs/structure under `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/`
- Media (images/video/mp4/json sidecars) in both products' ad folders — **not committed**, per the
  "media stays out of git" rule; backup was not run this session (owner did not ask for it).
