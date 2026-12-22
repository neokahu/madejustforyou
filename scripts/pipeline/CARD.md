# Video pipeline card (owner 2026-12-22: "enforce all the steps ... stop making up your own stuff")

Every video build runs through scripts/pipeline/pipeline.py. Run status first:
`python3 scripts/pipeline/pipeline.py status <build>`. Never generate outside the allowed stage.

Stages, in order (advance runs the exit checks; owner-go is the only way past frames-go and review):
brief -> read -> plan -> frames -> frames-go -> clips -> edit -> review -> done

- Image jobs run only at "frames", video jobs only at "clips". Everything else is refused by the guard.
- Only plenx_run.py / botsd.py run <job.json> under a build with PIPELINE.json. MCP generation, raw curl or
  python calls to a model API, scripts that generate, and builds without PIPELINE.json are refused. No override.
- Something went wrong? `pipeline.py issue <build> "<what>" --rule "<rule>"`, and add the check to pipeline.py.
- Need to redo frames during clips? `pipeline.py back <build> frames "<why>"` (the owner go is cleared).

## Top repeated mistakes and the check that now blocks each
| Mistake | Blocked by |
|---|---|
| Built on the wrong reference, invented or dropped shots | brief: reference file exists; "reference" shots = reference_shots; extra shots need "owner-request: <words>" |
| Skipped the docs, then broke rules they already had | read: READ.md quotes 2+ lines per doc, verified verbatim |
| Unreadable captions (too many words, too fast) | plan: every card <= 8 words, <= 2.5 w/s, >= 0.5 + 0.33 s/word, >= 1.5 s; ad <= 2.2 words/s |
| Hard cut into the last scene | plan: last shot join_in is a dissolve or cut-on-action; joins match shot to shot |
| Dead-still end card | plan: last shot is a generated clip with a #NNN camera move |
| Static shots with no named move | plan: camera is "#NNN" or "locked: <reason>" |
| Wrong reference image in a frame (box with the old figure) | guard: every reference must be in shotlist.json refs with what it shows |
| Seedream with references (cast and product drift) | guard: refused |
| Clips before the owner saw the frames | guard: video jobs only at "clips", which needs owner-go at frames-go |
| Generating outside the pipeline (MCP, curl, batch scripts) | guard: refused |
