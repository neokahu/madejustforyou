# Video pipeline

Every video build runs through `pipeline.py`. It keeps the build's state in `<build>/PIPELINE.json` and
lets a stage end only when its exit checks pass. The checks are run by the script, never ticked by hand.
The generation guard (`research/scripts/generation-prompt-guard.py`) asks the pipeline before every paid
image or video job, so a step cannot be skipped.

Why: owner 2026-12-22: "Build a rigid pipeline, enforce all the steps, update it while doing if anything goes
wrong; when doing anything follow it; stop making up your own stuff." It replaces the `GATE.md` tick boxes of
`research/reference/VIDEO-BUILD-GATE.md`, which were ticked without the work behind them.

## Use

    python3 scripts/pipeline/pipeline.py init <build> --ref <reference video>      # replicate a reference
    python3 scripts/pipeline/pipeline.py init <build> --original <approved script> # build an approved script
    python3 scripts/pipeline/pipeline.py status [<build>]   # stage, what is done, what blocks the next stage
    python3 scripts/pipeline/pipeline.py advance <build>    # runs the exit checks; refuses with exact reasons
    python3 scripts/pipeline/pipeline.py owner-go <build> "<owner's words>"   # only way past frames-go and review
    python3 scripts/pipeline/pipeline.py back <build> <stage> "<why>"         # go back (clears later owner go)
    python3 scripts/pipeline/pipeline.py issue <build> "<what went wrong>" --rule "<rule that prevents it>"
    python3 scripts/pipeline/pipeline.py rules <stage>      # the rules that apply at that stage, with their sources
    python3 scripts/pipeline/pipeline.py card               # the session card (SessionStart hook prints it)
    python3 scripts/pipeline/pipeline.py selftest -v        # run by scripts/verify.sh

`<build>` is the build folder, for example `products/photofigure-figurine/ads/PFN-COUPLE-C0`.
`advance` re-checks every earlier stage too, so an edit that breaks an earlier stage blocks the build again.
Stage changes are mirrored to the nearest `PROGRESS.json` board above the build (entry `pipe-<build>`).

`issue` appends a dated line to `research/reference/PIPELINE-LESSONS.md` and to the build's `PIPELINE.json`.
If the rule can be checked by a script, add the check to `pipeline.py` in the same change.

## Rules at the moment of use

`STAGE_RULES` in `pipeline.py` holds, per stage, the 5-10 rules that apply there: one short line, the source doc and
the exact line from it (selftest checks each line is in its doc word for word). `status` prints them under
"Rules for this stage", `advance` prints the new stage's rules, and `rules <stage>` prints them on demand. Read them
before each job of the stage. Every guard refusal ends with `Rule: <rule> (source: <doc>: "<line>")` (`GUARD_RULES`).
The upfront read is now short: Check the short rule card (about 5 min); the full read only for a new kind of product or shot; the rules for each step show up at that step. Why: owner 2026-12-23 on the old 30-min read: "what the point of reading it but forget it and not following it?" Why: owner 2026-12-23: "is rulebook a waste of time, since you read it in
beginning, then during the work you never read it back and also forget it?"

## Stages and exit checks

| Stage | Leaves when |
|---|---|
| brief | the reference video (or approved script) exists; `shotlist.json` exists; with `--ref`, the shots with `"source": "reference"` equal `"reference_shots"`; every other shot is `"owner-request: <owner's words>"` (with `--original`: `"script"` or `"script: <beat>"`) |
| read | `READ.md` has a `## <doc path>` section for each of `SHORT_READ_DOCS` (CLAUDE.md, research/reference/PIPELINE-LESSONS.md, scripts/pipeline/CARD.md), each with 2+ quoted lines (`> exact text`, 25+ characters) found verbatim in that doc, and one `applies: ...` line. If `shotlist.json` has `"new_kind": "<new product type or shot kind>"`, every doc in `READ_DOCS` is required instead (CLAUDE.md, video-team README, camera-and-transitions, cinematography, seedance and image-to-video methods, adapters README, VIDEO-BUILD-GATE, PIPELINE-LESSONS, short-form-caption-design, product-scale-consistency). A READ.md that passed the full read before 2026-12-23 still passes |
| plan | per shot in `shotlist.json`: `time` [start, end] back to back, `what`, `camera` (`#NNN` motion-prompt id or `locked: <reason>`), `light`, `join_in`/`join_out` (each join_in equals the previous join_out); the join into the last shot is a dissolve or cut-on-action; at most one dissolve in the whole ad; the last shot is `"kind": "clip"` with a `#NNN` move; captions pass §2a (<= 8 words, <= 2.5 w/s, >= 0.5 + 0.33 s per word, >= 1.5 s; whole ad <= 2.2 words per second of runtime); `refs` lists every reference image as `{file, shows, product}` and each file exists; every shot has `staging` (how a real person handles the product, where it lies, where they look), and staging that poses anything toward the camera is refused (owner 2026-12-22) |
| frames | every shot's `frame` file exists; `qa/FRAMES-FOR-OWNER.jpg` exists. Image jobs are allowed only here |
| frames-go | `owner-go` with the owner's words |
| clips | every shot's `clip` file exists. Video jobs are allowed only here |
| edit | a 9:16 and a 4:5 cut exist (`cuts/*9x16*.mp4`, `cuts/*4x5*.mp4`, or `shotlist.json` `"cuts"`) |
| review | `owner-go` with the owner's words |

## shotlist.json

    {
      "reference_shots": 5,
      "new_kind": "(only for a new product type or shot kind: brings back the full read)",
      "refs": [{"file": "cast/HER-portrait.png", "shows": "her face and hair, nothing else"}],
      "shots": [
        {"id": "S1", "source": "reference", "time": [0.0, 3.4], "what": "...", "camera": "#012 slow push-in",
         "light": "#L03 window key", "join_in": "open", "join_out": "cut-on-action",
         "caption": {"text": "He was nervous to give it", "start": 0.3, "end": 2.9},
         "kind": "clip", "frame": "frames/S1.png", "clip": "clips/S1.mp4"}
      ],
      "cuts": {"9x16": "cuts/x_9x16_v1.mp4", "4x5": "cuts/x_4x5_v1.mp4"}
    }

Paths resolve from the build folder, then the repo root. `caption` may be a list for two cards in one shot.

## What the guard refuses (no override)

- An image job that passes the product only as image 2+ (Image 1 must be a ref with `"product": true`), or any reference over 1.5 MB (BOTSD ignores them).
- Clip prompts with a sigh or breath ("sighs", "exhales", "deep breath"), and any prompt with over-acting words
  ("deeply", "tears streaming", "sobbing", "devastated"); negative boundaries such as "no sobbing" pass.
- Image jobs unless the build is at `frames`; video jobs unless at `clips`; references not in `refs`;
  Seedream with references.
- Any job file not under a build with `PIPELINE.json` ("init the pipeline first").
- MCP generation tools (ChatCut submit_image / submit_video / submit_video_remake / submit_avatar_video,
  AtlasCloud generate, PlenxAI MCP, Unifically, TopView, kie MCP): they cannot be tied to a stage.
- Raw API use in Bash: a model host or key name with curl, python, node and the like, unless it is
  read-only (balance, prices, status, history, models) and sends nothing.
- `plenx.py run`, `botsd.py run`, `plenx_run.py`, `kie_run.py run` or the kie CLI without a job file under a pipeline build.
- kie.ai runs only through `python3 scripts/kie_run.py run <job.json> <out>`: the guard maps input.prompt and the input refs to the same checks as a BOTSD job.
- Running a script in the repo or a temp folder whose content calls a model host, key or wrapper and
  generates: run one job file per command instead.
