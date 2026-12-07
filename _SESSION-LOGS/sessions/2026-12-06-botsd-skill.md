# 2026-12-06: BOTSD API guide check, global `botsd` skill

## What happened
- Owner asked whether the new BOTSD guide (`~/Downloads/BOTSD_PRO_API_Huong_dan_Tieng_Viet_2026-12-06_Final.docx`) needs a skill or the MCP. Diffed against the 12-01 version.
- New in the guide: account API key (`Authorization: Bearer`, no login), an MCP at `https://botsd.pro/mcp`, models `sd25server2_720` (720p) and `sd25server2` (now 1080p, 17 P per 5 s), higher reference limits (50 images on Server 2).
- `BOTSDPRO_TOKEN` in `~/.global-keys.env` is a working account key (account neokahu, balance 427 P on 2026-12-06). The old note that the env key is a guest token is obsolete.

## Decision: skill yes, MCP no
- MCP rejected: video-only, and `botsd_create_video` returns a quote plus a `confirmation_url` a human must open and confirm for every clip; reference files go base64 through the tool call. Unusable for unattended batches.
- Built global skill `~/.claude/skills/botsd/` (SKILL.md + `scripts/botsd.py`: run, resume, status, balance, prices, cancel, history). Pre-checks live price, maintenance and balance; retries create only on 429/503; never resends a create after a network error (checks history); journals job ids in `~/.cache/botsd/jobs.jsonl`; last stdout line is a cost JSON for the ledger.
- Bug found and fixed while testing: `GET /api/web/video/{id}?download=1` redirects to pre-signed storage that rejects a second auth header (400 "Only one auth mechanism allowed"); the script drops the Bearer header on the redirect.

## Tested (all free, 0 P spent)
balance, prices, history (video + image), status, dry run with a K09 frame ref (sd25 5 s = 9 P), validation errors (`duration` field, unsupported seconds), resume + download of an old video (720x1282, 5 s) and image.

## Changed in repo (commit 114522f)
`research/reference/botsd-api.md` (auth, models, download trap, skill pointer), CLAUDE.md generation-platforms rule and `research/reference/video-team/adapters/README.md` point to the skill. Memory `video-gen-routes.md` notes the client.

## Open
- First paid run through the skill not done yet (owner can approve a 9 P sd25 5 s proof, or it happens on the next job routed to BOTSD).
- Unknown: whether failed jobs are refunded; the script prints the balance on failure, record the answer in the skill's "Learnt in use".
- `source ~/.global-keys.env` errors on a line near the top of the file (the global load method); the owner should check it.

Nothing in flight.
