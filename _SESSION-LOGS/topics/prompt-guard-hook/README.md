# Topic — Generation prompt-guard hook

**Status:** live. A `PreToolUse` hook BLOCKS generation prompts that break the documented method.

## Why
The documented prompt method was ignored three times in one session (Tests C, E, D4), each costing a failed generation and a wrong conclusion. Documentation did not change behaviour → enforce mechanically.

## Current state
- Script: `research/scripts/generation-prompt-guard.py` (the one that runs), registered in `.claude/settings.json`; `~/.claude/hooks/` keeps an unregistered mirror.
- Covers TopView, AtlasCloud, old kie-ai MCP, **Unifically MCP** and **kie CLI via Bash** (`kie-cli.mjs run`, curl `createTask`). The last two were added 2026-11-27; before that both were unguarded.
- `UNREADABLE` blocks a kie call whose prompt comes from a variable/heredoc/loop.
- Per-model rules: `GPTTERSE`, `NANOREL`, `SEEDQUOTE`. `motion_control` exempt from shot-structure rules.
- Word caps: image 250 · structured video 220 · freeform 100. Warns on 4K first passes.
- Override: `ACK-<RULE>` in `commandId` or the Bash command; for Unifically a one-shot `.claude/guard-ack` file.
- Verified: passes testE3/testC3 (worked), denies testC/testC2/testD4 (failed). 2026-11-27: 24 route cases pass; live bad-prompt calls on kie CLI and Unifically were blocked in-session; `verify.sh` covers both routes.

## Detail
- `research/reference/generation-prompt-guard.md`
- Sessions: [2026-11-27b](../../sessions/2026-11-27b-prompt-guard-kie-unifically.md) · [2026-09-26](../../sessions/2026-09-26-testing-complete-both-products.md) · [2026-10-08](../../sessions/2026-10-08-research-consolidated-handoff.md)
