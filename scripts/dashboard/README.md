# Live build dashboard

A local page that shows what the video builds are doing right now. It replaces the static
`products/photofigure-figurine/ads/progress_board.py` page; that script still edits `PROGRESS.json`,
which stays the manual step list.

## Start

    python3 scripts/dashboard/server.py          # then open http://localhost:8787

Python stdlib only. `--port N` picks another port. The page polls `/api/state` every 5 s.

## How events get in

`.claude/settings.json` runs `scripts/dashboard/log_event.py` on every PostToolUse (all tools) and on
SubagentStop. It appends one JSON line per event to `scripts/dashboard/events.jsonl` (git-ignored):
time, session id, agent id, tool, a short summary (Bash: its description or the first 80 characters;
Write/Edit: the file path; Agent: its description). For `plenx_run.py` and `botsd.py run` commands it
also records the job file and output path. Read, Grep, Glob, ToolSearch and TodoWrite are skipped.
It takes about 20 ms, swallows every error and always exits 0, so it never blocks a tool.
The existing PreToolUse generation guard is unchanged.

## What each panel reads

| Panel | Source |
|---|---|
| Builds (steps, %, start/end) | `products/photofigure-figurine/ads/PROGRESS.json`; cost from the ledger and gate pills from GATE.md |
| Running now | `events.jsonl`: per session and agent, the last event of the last 10 min |
| Rendering | `~/.cache/botsd/jobs.jsonl` rows whose output file does not exist yet (under 6 h old), plus generation commands seen by the hook in the last hour whose output is missing (covers PlenxAI, which has no journal) |
| Cost per test | `marketing/facebook-ads/media-cost-ledger.csv`: PFN-FS-C0, PFN-COUPLE-C0 and every MJ4U-* test (rows without a test id are matched by the test folder in their output path); cost, jobs, keeper and rejected counts, newest output |
| Gates | every `products/**/GATE.md`: ticked and open boxes, and the `[OWNER-GO]` box |
| Newest frames and clips | the 8 newest images and mp4s under `products/**/frames`, `clips`, `cuts` (served at `/media/<path>`, products/ only; videos play muted) |
| Recent activity | the last 25 events |

To show a new build card, add it to `PROGRESS.json` and map its id to its test id in `testFor` in `index.html`.

## Session tabs

The tab bar has **Overview** (the panels above) and one tab per Claude session seen in `events.jsonl`
(newest first). `/api/state` returns `sessions`: per session its repo folder, its first typed user message
(read from the session transcript in `~/.claude/projects/`), time span, status (active = an event in the
last 5 min), event count and current action; inside it one entry per agent (main session and each subagent)
with its label (the Agent call's description from `<session>/subagents/agent-<id>.meta.json`, else the most
common Bash description), status and its last 40 actions. Chips inside a tab filter to one agent. The
selected tab is kept in localStorage. All times show as one column: duration, then the range,
e.g. `12 min (14:33 - 14:45)`; running items end in `now`.
