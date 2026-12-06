# BOTSD (botsd.pro) API: our reference

Source: `~/Downloads/BOTSD_PRO_API_Huong_dan_Tieng_Viet_2026-12-06_Final.docx` (Vietnamese; replaces the 12-01 version). This file is the short version plus what we learnt testing it on 2026-12-05.

**To run jobs, use the global `botsd` skill** (`python3 ~/.claude/skills/botsd/scripts/botsd.py run job.json out.mp4`, see `~/.claude/skills/botsd/SKILL.md`). It reads live prices, checks maintenance and balance, and never pays twice for one job. The BOTSD MCP (`https://botsd.pro/mcp`) is not used: every video needs a human to confirm it in a browser, and it can't make images. Routing (who goes first) lives in CLAUDE.md and `video-team/adapters/README.md`.

## Account and auth
- Base URL `https://botsd.pro`. Since 2026-12-06: send `Authorization: Bearer $BOTSDPRO_TOKEN` (account API key in `~/.global-keys.env`, mode `account`) on every call, GET included, with no `clientToken` and no login.
- Old way, still works: `POST /api/web/account/login` with `BOTSDPRO_USERNAME` / `BOTSDPRO_PASSWORD` → `clientToken` in the body or `?clientToken=`.
- `POST /api/web/session` (free): balance, live prices (`videoPricing[model][seconds].current`), `globalMaintenance`, `durationModelMaintenance[model][seconds]`.
- Python's default User-Agent may be blocked: send `User-Agent: Mozilla/5.0`.
- **Trap:** `GET /api/web/video/{id}?download=1` redirects to a pre-signed storage URL. Following it with the Bearer header gives 400 "Only one auth mechanism allowed": drop the header on the redirect.

## Points (P)
50,000 VND = 100 P (500 VND/P); bigger packs add bonus points (200,000 VND = 440 P, 1,000,000 VND = 2,300 P). USDT: $1 = 50 P.

## Video: `POST /api/web/create` → HTTP 202 with `job.id`, `job.cost`, `balance`
| Field | Notes |
|---|---|
| `model` | `sd25` (720p), `sd25hd` (1080p), `sd25server2_720` (720p), `sd25server2` (1080p, 17 P per 5 s), `sd25flash` (480p), `sd25budget` (1080p, 15/30 s only), `sd20fast(hd)`, `sd20mini(hd)`, `sd20`, `muse` |
| `seconds` | **Trap: the field is `seconds`, not `duration`** (the wrong name gives 400 "Thời lượng hoặc model không được hỗ trợ"). sd25 family takes any whole number 4–30 |
| `ratio` | `9:16`, `16:9`, `1:1`, `3:4`, `4:3`, `21:9` |
| `resolution` | `original` (model default) or `4k` (then `selfLikeness:false`) |
| `prompt` | up to 15,000 chars for the 2.5 family |
| `images` | list of `{name, type, durationMs:0, data:<base64, no data-URL prefix>, clientId}`; images are free, reference video adds billed seconds |

Poll `GET /api/web/job/{id}?clientToken=…` every 10–20 s (never resubmit on a poll error); download `GET /api/web/video/{id}?clientToken=…&download=1`. Cancel: `POST /api/web/cancel-video/{id}`.

Prices per 5 s (2026-12-06, live): sd25 9 P · sd25hd 12 P (~$0.21) · sd25server2_720 10 P · sd25server2 17 P · sd25flash 7 P · sd20minihd 6 P. Always check `botsd.py prices`.

## Images: `POST /api/web/image/create`
`seedream-5.5` (1.5K = 1 P, 2K = 2 P, up to 10 refs) or `gpt-image-2.5-flare` (1K/2K, 2–5 P, up to 16 refs); `ratio` incl. `9:16`, `4:5`; `resolution` `2k`. One image per task. Poll `GET /api/web/image/job/{id}`, download `GET /api/web/image/file/{id}/0?…&download=1`.

## Tested 2026-12-05 (K09 H33 shot; files in `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/gatec/plenx-build/_BOTSD-TEST/`)
- Video sd25 720p 5 s: 9 P, **144 s** (PlenxAI plenex 1080p: 279–376 s, ~$0.36). It used our image as a **strong reference, not a pixel-exact first frame**: pose, room and panel matched, a detail at the frame edge (the granddaughter's sleeve) dropped. Locked camera respected.
- Seedream 2K: 2 P, 190 s and 89 s. Try 1 painted a realistic Boxer face on the panel because the prompt said "the Boxer's head and ears"; try 2 was on-model once the prompt described the panel as flat artwork (black silhouette seen from behind, colours, frame) plus a product-lock line. **Rule: describe the product as artwork, never as an animal.**
- Not yet tested: sd25hd (1080p) quality, refunds on failed jobs (the guide does not say).
- Client: the global `botsd` skill (replaces the 12-05 scratch test script).
