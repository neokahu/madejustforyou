# Build dashboard: moved to the global install

The live dashboard now covers every Claude session on this Mac, not only this repo, and runs by itself.

- Page: http://localhost:8787 (starts at login, LaunchAgent `com.neovh34.claude-dashboard`, restarts if it stops)
- Code and docs: `~/.claude/dashboard/` (read `~/.claude/dashboard/README.md`)
- Hook: global `~/.claude/settings.json` runs `~/.claude/dashboard/log_event.py`; this repo's
  `.claude/settings.json` no longer logs dashboard events.
- This repo's panels (builds from PROGRESS.json, cost ledger, GATE.md files, newest media) are set in
  `~/.claude/dashboard/config.json` under `project_panels`.

The files in this folder are the old project-only version, kept for reference. Do not start them:
they would fight the global server for port 8787.
