# Video pipeline card (owner 2026-12-22: "enforce all the steps ... stop making up your own stuff")

Every video build runs through scripts/pipeline/pipeline.py. Run status first:
`python3 scripts/pipeline/pipeline.py status <build>`. Never generate outside the allowed stage.

Stages, in order (advance runs the exit checks; owner-go is the only way past frames-go and review):
brief -> read -> plan -> frames -> frames-go -> clips -> edit -> review -> done

- Image jobs run only at "frames", video jobs only at "clips". Everything else is refused by the guard.
- Only plenx_run.py / botsd.py run / kie_run.py run <job.json> under a build with PIPELINE.json. MCP generation, raw curl or
  python calls to a model API, scripts that generate, and builds without PIPELINE.json are refused. No override.
- kie.ai jobs: `python3 scripts/kie_run.py run <job.json> <out>` (prompt and refs inside "input", refs as "@file:<path>").
- Something went wrong? `pipeline.py issue <build> "<what>" --rule "<rule>"`, and add the check to pipeline.py.
- Need to redo frames during clips? `pipeline.py back <build> frames "<why>"` (the owner go is cleared).
- Swapping a real video (new person, figure size or room): scripts/pipeline/V2V-SWAP-PIPELINE.md. Key-frame method:
  motion read every 0.5 s (motion_sheet.py), fig_head on every figure frame, ordinary home, match_quality.py, then
  sd25hd start-to-end frame per beat, assemble_beats.py. The guard checks the motion read, sizes, sharpness and room.
- No source video to read (a new scene, an independent build)? Write the clip's motion from the reaction library:
  `python3 scripts/reactions/reactions.py find --emotion <tag> [--action <tag>]` (real 0.5 s beats + the prompt each
  approved clip used; REACTION-LIBRARY.md by emotion). It rebuilds itself when a build reaches done. Owner 2026-12-29.

## New style: quick-cut (owner 2026-12-30: "Build new rule. This is new test new style new audience")
Energetic hands-only process ads in the style of YouTube short NBfewnDyN54 (hub `ads/research/STYLE-REF-NBfewnDyN54-rosebox.md`).
Set shotlist `"style": "quick-cut"`; the plan stage then checks: each shot's `"cut_lengths"` (jump cuts in the edit, each
0.3-1.0 s, median 0.7 s or less; `"reveal": true` shots up to 2.0 s, the reveal in the last 20%), hard cuts only, ONE
`"title"` (2-4 words + emoji, top centre, from frame 1) instead of captions per shot, `"end_card_s"` 1.0 s or less, and
`"handheld: ..."` allowed as the reveal camera. Everything else (size, staging, light, refs, frames gate) stays. It is its
own test with its own audience: never mix it into a slow-ad test.

## Step 3 (read): the short rule card
Check the short rule card (about 5 min); the full read only for a new kind of product or shot; the rules for each step show up at that step. READ.md quotes 2 exact lines each from CLAUDE.md,
research/reference/PIPELINE-LESSONS.md and this card. For a new kind of product or shot, set
"new_kind": "<what is new>" in shotlist.json and the full read (READ_DOCS in pipeline.py) is required. Why: owner 2026-12-23 on the old 30-min read: "what the point of reading it but forget it and not following it?"

## Read the stage rules at every stage
`status`, `advance` and `pipeline.py rules <stage>` print the 5-10 rules that apply at the current stage, each with
the doc line it comes from. Read them before each job of that stage, not only at the start. Every guard refusal ends
with "Rule: ... (source: ...)". Why: owner 2026-12-23: "is rulebook a waste of time, since you read it in beginning,
then during the work you never read it back and also forget it?"

## RULE ZERO: one sample first
Each build names one "sample_shot" in shotlist.json. The guard generates only that shot until the owner approves it (pipeline.py owner-go <build> "<owner words>" --key sample). Why: owner 2026-12-22: "doing some sample first. stop generate all waste of money".

## RULE ONE: copy an approved recipe
Every image job names "recipe" from research/reference/approved-recipes.json (owner-approved jobs) and copies its model, resolution and method. The guard refuses anything else. New recipes are added only after the owner approves the frame. Why: owner 2026-12-22, figures kept looking pasted because new methods were invented instead of copying the FS widow frame that already passed.

## Top repeated mistakes and the check that now blocks each
| Mistake | Blocked by |
|---|---|
| Built on the wrong reference, invented or dropped shots | brief: reference file exists; "reference" shots = reference_shots; extra shots need "owner-request: <words>" |
| Skipped the docs, then broke rules they already had | read: READ.md quotes 2 lines each from CLAUDE.md, PIPELINE-LESSONS.md and this card, verified verbatim; shotlist.json "new_kind" brings back the full READ_DOCS read; every later stage prints its own rules |
| Unreadable captions (too many words, too fast) | plan: every card <= 8 words, <= 2.5 w/s, >= 0.5 + 0.33 s/word, >= 1.5 s; ad <= 2.2 words/s |
| Hard cut into the last scene | plan: last shot join_in is a dissolve or cut-on-action; joins match shot to shot |
| Dead-still end card | plan: last shot is a generated clip with a #NNN camera move |
| Static shots with no named move | plan: camera is "#NNN" or "locked: <reason>" |
| Wrong reference image in a frame (box with the old figure) | guard: every reference must be in shotlist.json refs with what it shows |
| Seedream with references (cast and product drift) | guard: refused |
| Product posed toward the camera (box standing up facing the lens) | plan: every shot needs "staging" (how a real person handles it); "facing/toward the camera" refused |
| Box drawn huge; figure facing the viewer | plan: "size" = cm + an anchor in frame; staging says which way it faces; frames gate MEASURES product_box / anchor_box against "size_ratio" |
| Rules in docs never reached the prompt | guard: job names its "shot"; image prompt must contain that shot's size, staging and light lines word for word |
| Figure grew / moved during a clip | guard: every product video prompt contains the exact stillness line (STILL_LINE); no edit push or end-frame image on held/peeled shots |
| Held figure drawn too big (NBP, product-on-white ref) | read: product-scale-consistency doc required; guard: held frames only on GPT Image with an owner-approved size card ("size_card": true) as Image 1 |
| Held figure looked pasted (red-box placement) | guard: red-box refused on held shots; held prompts must carry HELD_LINE (hand contact, same light, contact shadows) |
| AI-perfect people, flat light | plan: light names an L1-L7 setup; guard: people shots carry the skin realism line; "flawless/8k/airbrushed..." refused |
| Generation pass over an approved product frame redrew it | reuse approved frames unchanged; frames gate needs qa/PRODUCT-COMPARE.jpg (compare_sheet.py) |
| Product drifted to a different figure (passed only as image 2+) | guard: Image 1 must be a ref with "product": true; refs over 1.5 MB refused |
| Clips before the owner saw the frames | guard: video jobs only at "clips", which needs owner-go at frames-go |
| Generating outside the pipeline (MCP, curl, batch scripts) | guard: refused |
