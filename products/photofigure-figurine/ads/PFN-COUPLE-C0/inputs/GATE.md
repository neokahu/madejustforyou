# GATE: PFN-COUPLE-C0 inputs (source photo + couple figure only)

Covers only the input images in this folder (`../INPUTS-NEEDED.md` items 1 and 2). The ad build itself needs its own GATE.md in `PFN-COUPLE-C0/`.

## 1. Reference and scope
- [x] No reference video: these are inputs per `../INPUTS-NEEDED.md` (items 1 and 2 only); owner approved the script 2026-12-22.
- [x] Method copied from the dad + German Shepherd build (`../../inputs/INPUTS-FROM-PFN.md`, `../../inputs/figure-prompt.txt`): photo with Seedream 5.5 on PlenxAI, figure with gpt-image-2.6-flare on PlenxAI from photofigure.net's live Realistic prompt plus store catalogue Realistic images as finish references. One take each, no self-QA retakes (owner 2026-12-22).

## 2. Read before writing any prompt (what applies to making a product image)
- [x] video-team/README.md §2a: captions only; does not apply to these stills (no text in either image).
- [x] camera-and-transitions-2026-12.md: video moves only; does not apply. The figure is a front view, camera at mid-figure height.
- [x] cinematography-for-ai-ads-2026-12.md 1.1-1.6: one named light per image (photo: warm dusk sun from behind the camera side; figure: soft diffused studio light), no gimmick.
- [x] seedance + image-to-video prompt methods: image side only: one plain description of the subject, pose and sides stated once, a constraint line (no text, no watermark, no logos, no jewellery).
- [x] adapters/README.md (routing + known behaviour): stills via PlenxAI; held-product oversizing does not apply (nobody holds the figure here). Figure model = the store's own model (gpt-image-2.6-flare), as in the dad build.
- [x] Skills: plenxai (models checked: seedream-5-5 mye 2k 3 cr; gpt-image-2.6-flare wirouter 4k 20 cr). motion-prompt and botsd not needed for stills.

## 3. Plan (one row per image)
| Image | What | Model / server / size | Refs | Out |
|---|---|---|---|---|
| 1 | Couple on a wooden pier at dusk, phone photo, him left / her right, his left arm round her shoulders, her right hand on his chest, three-quarter length, both laughing to camera | seedream-5-5 / mye / 2k, 2:3 | none (text only, as the dad photo) | `couple-photo-pier.png` |
| 2 | The couple figure made from image 1: standing, same sides and pose, photo clothes, one plain white round base, ~12 cm, cream #EFE6DA backdrop | gpt-image-2.6-flare / wirouter / 4k, 1:1 | image 1 + PFN catalogue `finish-couple.jpg` + `realistic-personal-figurine.png` (style only) | `couple-figure-front.png` |

- [x] Product lock: one plain smooth white round base, nothing else on it; ~12 cm (1:12); faces, clothes, pose and sides from image 1; no text or logos.
- [x] No real-product rule: the store's own catalogue Realistic figures are the finish reference (real store images, 1024 px; the store publishes no larger).

## 4. Owner
- [ ] [OWNER-GO] not needed for input images (guard ignores it for image jobs).
