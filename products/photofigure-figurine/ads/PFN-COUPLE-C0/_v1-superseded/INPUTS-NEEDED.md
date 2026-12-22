# PFN-COUPLE-C0: inputs needed from the shopify-live-previewer session

For: the couple figurine ad (a man gives his girlfriend a figurine of the two of them, made from their first-date photo, for Valentine's Day). Script, shot list and briefs are done in this folder; nothing can be built until these files arrive.
Owner rule (2026-12-22): the figure and the images are made by your session, not here. Same convention as the dad-and-dog build (`../inputs/INPUTS-FROM-PFN.md`).

**Drop everything in:** `products/photofigure-figurine/ads/PFN-COUPLE-C0/inputs/` and add a short `INPUTS-FROM-PFN.md` there (file list, model used, prompt, anything that differs from this request).
**Every image:** at least 1500 px on the short side (2048 px or more preferred), PNG, plain light even background (cream #EFE6DA or light grey) unless stated, no props, no text, no watermark, no date stamp, sharp everywhere.

## The two people (identical in the photo, the figure and the portraits)

| | Him (the giver) | Her (the receiver) |
|---|---|---|
| Age | about 28 | about 27 |
| Height | about 1.82 m | about 1.65 m (top of her head at his chin) |
| Face and hair | short dark brown hair, neat short beard, brown eyes, easy wide smile | shoulder-length wavy auburn hair, light freckles, green eyes |
| Skin and build | warm olive skin, medium build | fair skin, slim |
| Clothes in the photo and the figure | navy overshirt open over a plain white tee, dark jeans, brown shoes | cream cable-knit sweater, light blue jeans, white sneakers |
| Never | glasses, jewellery, rings (ring fingers bare), logos | jewellery, rings, logos |

## 1. The source couple photo (the photo the figure is made from) · REQUIRED

- `couple-photo-pier.png`, **portrait 2:3, at least 1600x2400 px.**
- Their first date: a wooden pier at dusk, warm golden light, the sea and the pier rail behind.
- Standing, three-quarter length (head to mid-thigh). **Him on the viewer's left, her on the viewer's right. His left arm around her shoulders; her right hand flat on his chest.** Both laughing toward the camera, heads tilted together, both faces front-on and fully visible (no hair or hand over a face).
- A real-looking phone photo, natural, not a studio shot. No other people.
- This image is used twice: as a printed 4x6 photo in the story, and as the end-card proof beside the figure. It must match the figure at a 2x crop.

## 2. The couple figure, front view · REQUIRED

- `couple-figure-front.png`, **square, at least 2048x2048 px**, plain soft warm cream backdrop (#EFE6DA), like `../inputs/figure-front-2048.png`.
- Made from `couple-photo-pier.png` with photofigure.net's live Realistic prompt (the same recipe as the dad-and-dog figure): the same two people, same pose, same sides (him left, her right, his arm around her shoulders, her hand on his chest), same photo clothes.
- Both standing on **one plain smooth white round base**; nothing else on the base (no pier, no bench, no text).
- About 1:12 scale, **about 12 cm tall**; cold-cast resin, hand-painted, satin-matte finish; reads at once as a small painted figurine, not as real people.
- Whole figure and base in frame, front-on, camera at mid-figure height, filling about 75% of the image height.

## 3. The couple figure, three-quarter views · OPTIONAL (strongly wanted)

- `couple-figure-34-left.png` and `couple-figure-34-right.png`: the same figure turned about 20-25 degrees left and right, same backdrop, light and size, at least 2048 px.
- Without them every figure shot stays front-on (the shot list already works that way). A back view is not needed.

## 4. Facts in text · REQUIRED

- Figure height and base diameter in cm (or "not stated by the store").
- The exact prompt and model used for item 2 (save as `couple-figure-prompt.txt`, like `../inputs/figure-prompt.txt`).
- Is a couple (two people, standing, on one base) a product photofigure.net actually sells? If any detail of the request is not possible on the store (pose, size, base), say so: the ad must show only what a customer can order.
- Does photofigure.net ship the figure in a gift box? (The ad shows a designed box; captions never claim it ships with the order unless you confirm.)

## 5. Portraits of the two people · REQUESTED (owner: images come from your session)

Needed so the live scenes (her opening the gift on the sofa) show the same two people as the photo and the figure. Made from the faces in `couple-photo-pier.png`, **in their at-home clothes**: him in a charcoal crew-neck knit sweater and dark jeans; her in a dusty-pink cardigan over a white top and light blue jeans. Plain light-grey background, soft even light, at least 2048 px, each view a separate image:
- Him: front head-and-shoulders, three-quarter left, three-quarter right, full-length standing (`him-front.png`, `him-34l.png`, `him-34r.png`, `him-full.png`).
- Her: front head-and-shoulders, three-quarter left, three-quarter right, full-length standing (`her-front.png`, `her-34l.png`, `her-34r.png`, `her-full.png`).
- Both side by side, full length, to lock the height difference (`couple-height.png`).
If your session cannot make these, say so: we will then build them here from the photo after the owner approves the script.

## Already here (no need to send)
- Gift box design reference (text-free): `../PFN-FS-C0/frames/BOX-REF-*.png`.
- Photo Figure wordmark: `../inputs/photofigure-italianno-red.svg` and `-small-red.svg` (composited in the edit, never generated).

## What happens on arrival
We check, at a 2x crop: the figure's faces, clothes, pose and sides match the photo; the figure reads as painted resin; ring fingers bare; the portraits match the photo's faces. If the figure or the photo is off, it goes back to your session; we never fix the product generatively here.
