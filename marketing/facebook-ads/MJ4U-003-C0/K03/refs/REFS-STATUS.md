# K03 · Gate B reference status (Pass 2, 2026-11-29)

**Status: BLOCKED before the first paid call. 0 images made, 0 credits spent.**
The first kie call (`C1-V1`, Mom front) passed the prompt guard after a LIMB fix. The Claude Code permission system then denied the paid generation command. No image was generated and nothing was logged to the media ledger. The run needs the owner to allow the kie generation command and then a re-run.

## Done (free)
- **Name-free reference:** `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K03/refs/P-SCENE.png`.
  - Made with `scripts/name_free_ref.py`, one padded box per name. Lady needs 2 boxes, one for the "y" descender, so the floral bird below stays intact.
  - The script's fill left the dark-grey glow behind each name, so the letters still showed as ghosts. I flattened that glow to the silhouette black (sampled 0,0,0) in four boxes, touching only dark, low-chroma pixels.
  - Checked at 3× zoom and at 10× gain: no letter ghost, no visible patch, and the hearts and florals are intact. The real export was not uploaded anywhere.
- **Uploads** (24 h URLs): P-SCENE, and REF-ALEX-PHOTO as the breed reference for D1.
- **Prompt JSONs** in `marketing/facebook-ads/MJ4U-003-C0/K03/prompts/`:
  - written: C1-V1, C2-V1, C3-V1, C4-V1, P-34L, P-34R, P-SP2, D1-SNAP to D4-SNAP
  - not yet written: the ¾ views for each person and P-SP1, because they need the chosen view-1 URL

## Planned set (24 images, 432 credits cap)
| asset | takes | status |
|---|---|---|
| C1/C2/C3/C4 V1 front | 2 each (8) | prompt ready; not run |
| C1/C2/C3/C4 V2, V3 (¾ L/R) | 1 each (8) | wait for V1 pick |
| D1–D4 snapshots | 1 each (4) | prompt ready; not run |
| P-34L, P-34R, P-SP2 | 1 each (3) | prompt ready; not run |
| P-SP1 (in Mom's hands) | 1 | waits for C1-V1 |

No contact sheet yet (`GATE-B-sheet.jpg`), because there are no images.
