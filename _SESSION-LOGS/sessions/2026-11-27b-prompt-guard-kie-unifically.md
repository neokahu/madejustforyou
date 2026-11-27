# 2026-11-27b: prompt-guard now covers the kie CLI and Unifically

## Why
The owner's platform order is kie.ai → Unifically → AtlasCloud, but the guard only matched MCP tool names.
kie now runs through the official CLI in Bash and Unifically is a new MCP, so both went out unchecked.

## What changed
- `research/scripts/generation-prompt-guard.py`:
  - Unifically `generate_video` / `generate_image` / `edit_video` / `extend_video` guarded. `generate_image` with no model = Nano Banana Pro (its default), so `NANOREL` applies. Edit/extend skip shot rules, keep `CONSTRAINT`.
  - Bash: reads the prompt from `kie-cli.mjs run <model> --input '<json>'`, `--input "$(cat f.json)"`, `--prompt`, or curl `createTask -d '<json>'|@file`. Video vs image from the model id; music/TTS/chat pass.
  - New blocking rule `UNREADABLE`: a kie generation call whose prompt the guard cannot read (variable, heredoc, loop). Override `ACK-UNREADABLE`.
  - `MULTI` (added the same day, found while planning a batch): blocks a Bash command with more than one kie generation call, since only one would have been checked. Override `ACK-MULTI`.
  - ACK routes: `commandId`, anywhere in the Bash command, or one-shot `.claude/guard-ack` (gitignored).
- `.claude/settings.json` matcher: adds `^Bash$` and the four Unifically tools.
- `scripts/verify.sh`: blocks bad Unifically and kie CLI prompts, catches `UNREADABLE`, ignores plain Bash.
- Mirror `~/.claude/hooks/generation-prompt-guard.py` synced (it is not registered anywhere; only the repo copy runs).
- Docs: `research/reference/generation-prompt-guard.md`, topic README.

## Evidence
- 24 cases (good/bad on each route, ACK, one-shot ack file, music/list/status/grep ignored): all pass.
- Live in-session: a bad prompt via `kie-cli.mjs run minimax-h3/image-to-video` (fake key) and via `mcp__unifically__generate_video` (fake model) were both denied by the hook. $0 spent.
- The new verify inputs pass through the old guard (0 denies), so the tests catch the gap.

## Not covered (out of scope)
- ChatCut `submit_video`/`submit_image`, TopView `topview_generate_video/image`: not on the owner's route list.
- Direct curl submits to AtlasCloud or Unifically are not parsed (no repo script does this today; `atlas_poll.sh` only polls).

## Next
Image A/B on kie.ai Nano Banana Pro (3–5 images, ~$0.40), then the rest of the 2026-11-27 list.
