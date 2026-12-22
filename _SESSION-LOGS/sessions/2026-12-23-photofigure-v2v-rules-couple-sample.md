# 2026-12-22/23: photofigure ads, video-to-video, guard rules, couple held-figure sample

Self-contained handoff. Read this file, then scripts/pipeline/CARD.md, then `python3 scripts/pipeline/pipeline.py status`.

## Done and approved by the owner
- **PFN-DL-C0 v06 APPROVED** ("jelly peeling and water lifting both ok"): `products/photofigure-figurine/ads/PFN-DL-C0/cuts/PFN-DL-C0_DL1_{916,45}_v06.mp4`, 16.2 s. Opening = owner-run BOTSD web video edit of the Download.mp4 peel (clips/CLIP-S1-web-edit.mp4). Pipeline stage: done.
- **PFN-FS-C0 v08 APPROVED**: `products/photofigure-figurine/ads/PFN-FS-C0/cuts/PFN-FS-C0_FS1_{916,45}_v08.mp4`, 20.5 s. Opening = owner-run BOTSD web edit of the water lift (clips/CLIP-S1-web-edit.mp4). Recipe _build/recipe-v08.json.
- Neither is uploaded to Meta (confirm the full upload plan with the owner first; Purchase only).

## Video-to-video (what works)
- BOTSD **web app** edit mode ("sửa video") works: about 20 P and about 5 min per 5 s clip (owner). Assets folder: `~/Desktop/BOTSD-WEB-V2V/` (source clip as @image1 with text/audio removed by ffmpeg delogo, figure as @image2, PROMPT.txt from the owner's edit template).
- BOTSD **API** has no edit mode: sd26hd with a reference video returned the source unchanged and billed 38 P (two tests, 76 P wasted). kie Muse Video 2.0 timed out on create (no charge). PlenxAI Omni Flash has a real V2V mode (`reference_videos`, about $0.08 per 5 s) but our plenx.py cannot upload video yet: untested.

## PFN-COUPLE-C0 (in progress, stage frames)
- **Sample APPROVED** ("good much better", owner-go --key sample): `frames/SAMPLE-CP-5-3ref-r2.png`. Method = one pass, kie Nano Banana Pro 4K via scripts/kie_run.py, refs: couple figure full-res (Image 1) + CAST-HER-front + CAST-HIM-front, short scene prompt (job `_build/SAMPLE-CP-5-3ref-r2.json`). Size line that worked: "a small 12 cm figure: about as tall as the flat of her palm, about half the height of her face, standing upright on her lap in both hands" (hands side by side = too small; wrist to fingertip and 2/3 face = too big).
- NEXT: build the remaining couple frames the same way (recipe "held-figure-in-scene" for held shots: the size-card rule exempts it), one at a time, then frame sheet + PRODUCT-COMPARE sheet to the owner, then clips. Earlier v3 frames (CP-3b, CP-4, CP-6, CP-7, CPA-1a etc.) looked pasted or wrong size: rebuild with the approved method. No red-box placement for held figures.
- Cost so far about $3.9 (ledger, test PFN-COUPLE-C0).

## Rules added (enforced by scripts/pipeline/pipeline.py guard, self-test passes)
- RULE ZERO one sample first (`"sample_shot"`, owner-go --key sample). RULE ONE every image job names a recipe in `research/reference/approved-recipes.json` and matches its model/resolution/method.
- Product must be Image 1; locked size/staging/light lines word for word in image prompts; staging says which way the product faces, nothing posed to camera; light names L1-L7; measured size gate (product_box / anchor_box vs size_ratio); PRODUCT-COMPARE sheet required; stillness line in product clips; held figures: no red-box placement, HELD_LINE, GPT Image + size card unless an approved recipe; REFSIZE 1.5 MB only for BOTSD models; product-scale-consistency doc on the read list.
- kie.ai images run only through `scripts/kie_run.py` (reads the key itself; guard-checked). CLAUDE.md: images on kie.ai Nano Banana Pro (owner 2026-12-22).
- The owner's own shell command loosened the size-card Image-1 check for approved recipes (2026-12-23).

## Research and pages
- Face reactions: `research/reference/real-face-reactions-2026-12.md` (real reactions are small and slow; gift = moved, not grief; holding back tears reads real; what is fake in DL v06 9-11.5 s and FS v08 11-12.5 s). NEXT (owner asked): redo those emotion shots with it, one sample first.
- Pipeline pages: `scripts/pipeline/PIPELINE-GRAPH.html` (+ .png, durations, tools, waste) and the plain page `scripts/pipeline/HOW-WE-BUILD-AN-AD-FROM-A-REFERENCE.html` (steps, tools, time: fastest about 1.5 h, usual about 3 h, longest 5 h+). NEXT: plain pages for the other two paths (from a script; video-to-video). rea-video breakdown time not measured yet: time it on the next new reference (ask before any paid run).
- Global dashboard: http://localhost:8787 (LaunchAgent com.neovh34.claude-dashboard, `~/.claude/dashboard/`), build cards, pipeline builds, per-session step lists.

## Waste (ledger, 2026-12-23)
FS $4.00 / 40% · DL $5.80 / 22% · COUPLE $3.41+ / 40% · all tests $209.91 / 10.3%. Main causes: invented methods instead of copying approved recipes, placement passes, BOTSD API v2v tests, oversized held figures.

## NEXT 4: rules at the moment of use (owner 2026-12-23)
Owner: "is rulebook a waste of time, since you read it in beginning, then during the work you never read it back and also forget it?" Agreed. Change:
1. Turn each rule a script can test into a guard check (most of today's are).
2. `pipeline.py status` prints the 5-10 rules for the current stage (frames rules at frames, clip rules at clips).
3. Replace the 30-min upfront READ_DOCS read with the session card; full read only for a new product type or shot kind.
4. Every guard refusal quotes the exact rule and the doc line it comes from.
Why: the never-composite rule (adapters README) and the held-size method (product-scale-consistency) were read at the start and broken hours later; the guard caught every mistake it could test.

## Not committed
All of the above is uncommitted in the video-ads worktree.
