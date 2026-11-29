# MJ4U-003-K09 · Gate B reference status (Pass 2)

> 2026-11-29 · role 05. **Status: BLOCKED before the first paid call.** Credits spent: **0** (cap 13 images / 234 credits).

## What happened
- **P-SCENE (name-free reference): done, $0.** `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/refs/P-SCENE.png`, made with `scripts/name_free_ref.py` using box `1005,1138,1183,1225`. 2,863 px filled. I checked `P-SCENE-check.png` and a crop of the full silhouette: no letter ghost is left, and the heart and white florals are intact. It was uploaded at 2026-11-29 and the URL is in the prompts; it expires after 24 h. The real export was not uploaded.
- **Prompts: all 13 written** in `K09/prompts/*.json` (format from Pass 2 step 4, with role words on every reference). The guard has not run on them yet.
- **First paid call (GR-1) was denied by the Claude Code permission system** (auto-mode classifier, "destructive or unwanted action"). I did not retry it or try another route. The coordinator's message does not override that permission. **The owner has to allow the kie CLI call** (for example with a Bash permission rule for `kie-cli.mjs run`), or run the calls himself.

## Placeholders to fill before running
The view-2/3 and child prompts reference earlier outputs: `<GR-1 url>`, `<GR-2 url>`, `<LI-1 url>`, `<LI-2 url>`, `<MX-1 url>`, `<MX-2 url>`. Upload each output with `scripts/kie_upload.sh` and replace its placeholder before the next call. Run order: GR-1 → GR-2 → GR-3 → LI-1 → LI-2 → LI-3 → MX-1 → MX-2 → MX-3 → P-34L → P-34R → SCALE-hands (needs GR-1) → SCALE-window.

## Assets

| asset | file | taskId | credits | self-check | retake |
|---|---|---|---|---|---|
| P-SCENE | `refs/P-SCENE.png` | local | 0 | PASS (no ghost; heart and florals intact) | no |
| GR-1 | — | — | 0 | not made (call denied) | — |
| GR-2, GR-3 | — | — | 0 | not made | — |
| LI-1…3 | — | — | 0 | not made | — |
| MX-1…3 | — | — | 0 | not made | — |
| P-34L, P-34R | — | — | 0 | not made | — |
| SCALE-hands, SCALE-window | — | — | 0 | not made | — |

**Contact sheet:** `refs/GATE-B-sheet.jpg` was not made, because there are no images yet.
