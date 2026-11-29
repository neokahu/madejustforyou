# Panel angle views: H3 vs Seedance 2.0 Mini on kie.ai (2026-11-29)

**Why:** still image edits could not turn the suncatcher panel. 5 takes on Nano Banana Pro (K06, K11, K21) gave 10–30° of the 30–40° asked, and one take drew a second, hinged panel. The owner asked for the angle to be tried with Seedance on kie.ai, compared against H3.

**Set-up:**
- **Start frame:** `K11/refs/P-34R-t1.png`, the K11 name-free panel on a plain grey background, almost facing the camera.
- **Prompt:** the same for both, in `h3-orbit.json` and `seedance-mini-orbit.json`. One slow orbit to the right, ending about 45° to the side, with a constraint that the panel keeps its flat rigid shape.
- **Guard:** `ACK-SHOTS`, because this is a one-move utility clip used to pull a still, not an ad shot.

**Cost:** 81 credits ($0.405), logged under purpose `angle-test`.

| | H3 768P, 5 s | Seedance 2.0 Mini 720p, 5 s |
|---|---|---|
| Cost | 40 cr ($0.20) | 41 cr ($0.205) |
| Output | 768×768 | 960×960 |
| Turn | ~5–10°, mostly a push-in | ~25° at 2.6 s, ~40° at 3.5 s, ~55° at 4.9 s |
| Panel | rigid, faithful | rigid, faithful; thin black edge; chain and suction cup hold |
| Defects | none, but it doesn't do the job | white florals at the dog's base fade from ~3.5 s; small invented dots on the edge from ~3.2 s; the edge reads slightly deeper than 5 mm |

Contact sheet: `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/_ANGLE-TEST/ANGLE-TEST-compare.jpg` (gitignored).

## Result
- **Seedance 2.0 Mini wins clearly for angle views.** H3 doesn't orbit a product.
- **Take the reference still at about 2.4–2.8 s (≈20–30°).** Before ~3.2 s the florals and edge are clean.
- The K11 candidate is `K11/refs/P-34R-seedance-2.6s.png`, for 07 to accept or reject.

## Method from now on (Gate B angle views, every concept)
1. Start frame: the concept's name-free panel on a plain background (an NBP still, or the name-free export itself).
2. Run one Seedance 2.0 Mini orbit clip per direction needed: 720p, 5 s, about $0.205. Each direction needs its own clip, because mirroring the frame would flip the artwork.
3. Extract the frame at the angle needed (stay before the florals fade) and log the clip.
4. 07 checks each extracted frame: florals present, edge thin, no invented detail, no lettering.

## Owner rule (2026-11-29)
"Whatever H3 is weak at, use Seedance to compare." When H3 handles a shot weakly, run the same shot on Seedance 2.0 Mini on kie.ai and compare the takes. Under the route lock, an ad is still built from one route, so if Mini wins a shot, that whole ad moves to Mini.
