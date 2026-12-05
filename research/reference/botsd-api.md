# BOTSD (botsd.pro) API: our reference

Source: `~/Downloads/BOTSD_PRO_API_Huong_dan_Tieng_Viet_2026-12-01_Final.docx` (Vietnamese). This file is the short version plus what we learnt testing it on 2026-12-05. Routing (who goes first) lives in CLAUDE.md and `video-team/adapters/README.md`.

## Account and auth
- Base URL `https://botsd.pro`. Every call sends a `clientToken` (in the JSON body for POST, `?clientToken=` for GET).
- Get the token by logging in: `POST /api/web/account/login` with `{"language":"vi","username":…,"password":…}`. Credentials: `BOTSDPRO_USERNAME` / `BOTSDPRO_PASSWORD` in `~/.global-keys.env`.
- **Trap:** `BOTSDPRO_API_KEY` in the env file is a *guest* token: balance 0, mode `guest`. Top-ups land on the logged-in account, so always log in first. A create call on the guest token returns 401.
- `POST /api/web/session` (free): balance, live prices (`videoPricing[model][seconds].current`), maintenance flags.
- Python's default User-Agent may be blocked: send `User-Agent: Mozilla/5.0`.

## Points (P)
50,000 VND = 100 P (500 VND/P); bigger packs add bonus points (200,000 VND = 440 P, 1,000,000 VND = 2,300 P). USDT: $1 = 50 P.

## Video: `POST /api/web/create` → HTTP 202 with `job.id`, `job.cost`, `balance`
| Field | Notes |
|---|---|
| `model` | `sd25` (720p), `sd25hd` (1080p), `sd25server2`, `sd25flash` (480p), `sd25budget` (1080p, 15/30 s only), `sd20fast(hd)`, `sd20mini(hd)`, `sd20`, `muse` |
| `seconds` | **Trap: the field is `seconds`, not `duration`** (the wrong name gives 400 "Thời lượng hoặc model không được hỗ trợ"). sd25 family takes any whole number 4–30 |
| `ratio` | `9:16`, `16:9`, `1:1`, `3:4`, `4:3`, `21:9` |
| `resolution` | `original` (model default) or `4k` (then `selfLikeness:false`) |
| `prompt` | up to 15,000 chars for the 2.5 family |
| `images` | list of `{name, type, durationMs:0, data:<base64, no data-URL prefix>, clientId}`; images are free, reference video adds billed seconds |

Poll `GET /api/web/job/{id}?clientToken=…` every 10–20 s (never resubmit on a poll error); download `GET /api/web/video/{id}?clientToken=…&download=1`. Cancel: `POST /api/web/cancel-video/{id}`.

Prices per 5 s (2026-12-05): sd25 9 P · sd25hd 12 P (~$0.21) · sd25flash 7 P · sd20minihd 6 P.

## Images: `POST /api/web/image/create`
`seedream-5.5` (1.5K = 1 P, 2K = 2 P, up to 10 refs) or `gpt-image-2.5-flare` (1K/2K, 2–5 P, up to 16 refs); `ratio` incl. `9:16`, `4:5`; `resolution` `2k`. One image per task. Poll `GET /api/web/image/job/{id}`, download `GET /api/web/image/file/{id}/0?…&download=1`.

## Tested 2026-12-05 (K09 H33 shot; files in `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/gatec/plenx-build/_BOTSD-TEST/`)
- Video sd25 720p 5 s: 9 P, **144 s** (PlenxAI plenex 1080p: 279–376 s, ~$0.36). It used our image as a **strong reference, not a pixel-exact first frame**: pose, room and panel matched, a detail at the frame edge (the granddaughter's sleeve) dropped. Locked camera respected.
- Seedream 2K: 2 P, 190 s and 89 s. Try 1 painted a realistic Boxer face on the panel because the prompt said "the Boxer's head and ears"; try 2 was on-model once the prompt described the panel as flat artwork (black silhouette seen from behind, colours, frame) plus a product-lock line. **Rule: describe the product as artwork, never as an animal.**
- Not yet tested: sd25hd (1080p) quality, refunds on failed jobs (the guide does not say).
- Test script pattern: scratch `botsd/test2.py` (login, create, poll, download, timing).
