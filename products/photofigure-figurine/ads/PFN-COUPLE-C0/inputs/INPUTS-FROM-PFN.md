# Inputs for PFN-COUPLE-C0 (made in the video-ads session, 2026-12-22)

Same recipe as the dad + German Shepherd build (`../../inputs/INPUTS-FROM-PFN.md`). One take each, no self-QA retakes (owner rule 2026-12-22). Gate: `GATE.md` here. Job files: `_jobs/`.

| File | Status | Model | Size | Cost |
|---|---|---|---|---|
| `couple-photo-pier.png` | made (1 take, not reviewed) | Seedream 5.5, PlenxAI server mye, 2k, 2:3, text only; job cf710792-4f32-4e4e-b1b7-dd6c40414463 | 1664x2496 | 3 credits, ~$0.0085 |
| `couple-figure-front.png` | NOT made: PlenxAI replied `insufficient_credits` (nothing charged). Waiting for the owner to top up. | gpt-image-2.6-flare (the store's model), PlenxAI wirouter, 4k, 1:1 | (2048x2048 expected) | 20 credits (~$0.057) when run |

- Photo prompt: in `_jobs/couple-photo-pier.json`.
- Figure prompt: `couple-figure-prompt.txt` = photofigure.net's live Realistic prompt (`../../inputs/figure-prompt.txt` as used for figure-5), with only the SUBJECTS block rewritten for the couple and the dad build's SEAT line replaced by a STANCE line (him left with his left arm round her shoulders, her right; her right hand flat on his chest; standing; bare hands). The PETS section is dropped (no animal). Images: 1 = `couple-photo-pier.png`, 2 = `_refs/finish-couple.jpg`, 3 = `_refs/realistic-personal-figurine.png` (store catalogue Realistic images, style only; the dad build used the beagle pet image as image 3, swapped for a people-only one here).
- To run the figure once credits are back: `/usr/local/bin/python3 scripts/plenx_run.py <abs path>/PFN-COUPLE-C0/inputs/_jobs/couple-figure-front.json products/photofigure-figurine/ads/PFN-COUPLE-C0/inputs/couple-figure-front.png --purpose stills` (job path must be absolute for the guard; add ACK-LENGTH ACK-REDESCRIBE: the store prompt is long by design and is the product recipe).
- Size: not stated by the store. The store's Realistic prompt says "about 1:12 scale (12 cm tall)"; base diameter not stated.
- Do couple figures sell? The store catalogue has a "Realistic couple figurine" image (`_refs/finish-couple.jpg`, from photofigure.net), so two people on one base is a store product. Whether a standing pose with this exact embrace is offered as an option: unknown, not verified.
- Gift box: photofigure.net gives no box or packaging details (checked 2026-12-22 in the dad build): unknown.
