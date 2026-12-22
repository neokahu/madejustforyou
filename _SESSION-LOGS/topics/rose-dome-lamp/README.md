# Topic — Rose dome lamp (couples gift, placeholder code MJ4U-ROSE)

**Status (2026-12-22):** test MJ4U-ROSE-C0 in production. K21 finished and QA-passed. K04 and K02 built
on placeholder lamp renders, blocked on real personalizer previews. K01, K09, K10 not started, same block.

## Product

A rose inside a glass dome, lit, with a printed love note that reads through four stages:
"I met you / I liked you / I love you / I'm keeping you". Rose colour and the note text are real
printed product details that must show correctly in every ad — see "Text fidelity" below.

## Pipeline run

00A concept ideation → 00B (3-judge critic panel) → 00C concept selection → Gate 0 (owner picked slate A:
K02 control, K21, K01, K04, K09, K10) → 01 hook ideation → 02 hook critic → 03 hook selection → Gate A
(hooks + scripts approved) → 05 visual-director plans → per-concept build.

Every ruling made along this pipeline is logged in `marketing/facebook-ads/MJ4U-ROSE-C0/BRIEF.md`.
**Read that file first** before doing any rose-lamp work; this README only points to it and summarizes
current state.

## Current decisions

- Product lock (casting, pose, lamp handling): `marketing/facebook-ads/MJ4U-ROSE-C0/PRODUCT-LOCK.md`.
  §9.11 requires the lamp to carry its real printed text in every shot (see Text fidelity below).
- Personalizer skin scale for casting: Fair < Light < Tan < Deep.
- Never build a cut on a placeholder/generated lamp render past the preview stage — wait for the owner's
  real personalizer export. K04/K02 broke this (see below) and it cost ~$5.60 combined; do not repeat it.

## Per-concept state

| Concept | Story | Status | Cost | Waste |
|---|---|---|---|---|
| K21 | Roses that never made it to Friday | **Finished, v07 passed QA** | $8.34 | 44% |
| K04 | We said no gifts this year | Built, PREVIEW-PENDING (placeholder lamp) | $2.76 | 27% |
| K02 | He got her glasses right (control) | Built, PREVIEW-PENDING (placeholder lamp) | $2.82 | 25% |
| K01 | Four lines, four years | Not started | — | — |
| K09 | Opposite shifts | Not started | — | — |
| K10 | Her dads still slow-dance | Not started | — | — |

Test total so far: $14.15 (314 jobs, 36% overall waste). Source: `python3 scripts/waste_report.py MJ4U-ROSE-C0`.

K21 deliverables: `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/_CUTS/` (hooks H17 and H19, each
9:16 and 4:5). K04/K02 preview cuts: `_CUTS/K04-PREVIEW-PENDING/`, `_CUTS/K02-PREVIEW-PENDING/`.

## Text fidelity (printed lamp text)

Same method as the suncatcher's printed panel: pass the real product photo into the frame and clip
generation prompts as reference (the "candle method"), never paste a flat render over a generated lamp.
The lamp/dome needs to occupy at least 20-25% of frame width for the printed text to stay legible.
K21's lamp text passed this way after William was recast with a full beard to match the owner's reference.

## Open items

1. Waiting on the owner to drop real personalizer previews into
   `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/designs/` per `designs/EXPORTS-NEEDED.md` (exact
   traits per couple listed there). Once in: compare K04/K02 provisional cuts shot by shot against the
   real lamp, redo any shot where the lamp is wrong, then start K01/K09/K10.
2. Before any upload: owner phone check, `ad-content.json` + `engine/upload_draft.py --validate-only`,
   full Meta plan confirmed with the owner (objective, budget, audience, placements, copy), Purchase
   optimization only — never ATC.

## Detail

Session log: [2026-12-22](../../sessions/2026-12-22-rose-lamp-c0-and-suncatcher-reference.md).
