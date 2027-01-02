# Tool adapters

Role 05 writes **tool-agnostic generation briefs** (`../role-research/05-visual-director.md` §4.1). An adapter
turns a brief into a prompt for one specific tool. When a tool changes, write a new adapter; the roles stay the same.

Each adapter must define:
- field order and syntax the tool prefers
- how it takes references (count limit, indexing, roles)
- camera-move vocabulary and how reliably the tool follows it
- word cap and negative-prompt support
- structured parameters vs prose (aspect, duration, resolution, seed)
- minimum and billable duration, and cost
- known failure modes with tested fixes

Every adapter must keep the principles in §4.2 of the role-05 research: positive framing, one move per shot, never re-describing what a reference carries, limbs located in space, no generated text, the product's printed face never generated in a shipped frame, draft low and select from N.

**Product body vs printed face (2026-11-24, MJ4U-133 E37 amendment):** a generator may draw the product's physical body (shape, edge, scale, light, hands, hanging) from a per-product **turntable** (flat real artwork → ¾-left / ¾-right views via an image-edit model), so holds and hanging look physical. Its generated face/print is a placeholder: the real artwork is composited and tracked over it in post. Method and test evidence: `../../ai-product-review-consistency-method.md` (lamp) and `marketing/facebook-ads/MJ4U-133-C0/RENDERS.md` (ornament: single-flat-sheet prompt wording; a free-hanging flat object spins in video, so keep it facing camera and add sway in post).

## Model routing by task (owner rule, 2026-11-29): use this table, don't re-test

**Platform override (owner 2026-12-05, video 2026-12-18, images 2026-12-25):** images: Nano Banana Pro on PlenxAI (server `business`, then `vip-01`; `plenx.py run`), fallback BOTSD `nano-banana-pro` (fixed 2K, 6 P), then kie.ai (owner 2026-12-25: "use plenx for images, botsd as fallback"; before that kie.ai, 2026-12-22). Never Seedream, Nano Banana 3 or GPT Image for frames with a person and a product (2026-12-25 tests below). Video: **always BOTSD Seedance 2.5 1080p (`sd25hd`)** (owner 2026-12-18). BOTSD treats the input image as a strong reference, not a pixel-exact first frame. Run BOTSD jobs with the global `botsd` skill (`~/.claude/skills/botsd/`); API notes in `research/reference/botsd-api.md`.


**Storyboard master job (owner 2027-01-02, evidence `photofigure/ads/builds/PF-RM-TT73882897-1sb_storyboard-test/`):** one Seedance job animating a list of approved story images (`Shot N @imageN`) runs on BOTSD `sd25` (720p, up to 30 images); `sd25hd` caps at 10 images and `sd25server2` stalled at 30% for 20-30 min. One image per shot, never a grid sheet; look-alike shots and reactions are made separately. Method: hub `ads/research/QUICK-CUT-METHOD-2026-12.md` section 4b.
Each job type goes to the model that has already passed it. Pick the row, run it, and spend nothing on a fresh comparison. Retest only when a row's model fails on a new product type, then update the row with the evidence. Platform order stays kie.ai → Unifically → AtlasCloud, with AtlasCloud as the last backup only.

| Job | Model (kie.ai) | Settings and cost | Not this | Evidence |
|---|---|---|---|---|
| Person reference views 1–8, scene plates, scale plates, first frames | Nano Banana Pro (`nano-banana-pro`) | 2K always (kie defaults to 1K), $0.09/image | | `MJ4U-133-C0/NBP-KIE-TEST-2026-11-27.md`; MJ4U-003 K11 Gate B |
| **Product angle views** (¾ left/right of a flat product: panel, ornament, sign) | **Seedance 2.0 Mini** (`bytedance/seedance-2-mini`), one slow orbit clip per direction, then extract a still | 720p, 5 s, no audio, $0.205/clip. Start frame: the name-free product on a plain background. Orbit speed varies by start frame (the test reached 25° at 2.6 s; K21 reached 30° at 1.8 s), so sample the clip every 0.3 s and take the **first clean frame at ≈20–30°**, before details degrade (florals fading, invented dots on the edge, the panel stretching tall). A plain-background start frame orbits more slowly and evenly than the window mockup. One clip per direction; never mirror, because it flips the artwork. Add `ACK-SHOTS` (a one-move utility clip, not an ad shot) | NBP still edit (turns only 10–30°, can invent a second panel); H3 (barely orbits) | `MJ4U-003-C0/_ANGLE-TEST/ANGLE-TEST-2026-11-29.md` |
| **Scale plate** (the product at its true size in a scene: window, door, hands, beside an object) | **Seedream 5 Pro image-to-image** (`seedream/5-pro-image-to-image`) with a **red box drawn at the measured size**. Generate the scene empty first (Nano Banana Pro, or remove the product from an existing plate), measure an anchor in px (mug height 9.5 cm, bowl rim, palm), draw the box at true size (shrink ~10% when the product sits behind the anchor), then: "place the product from Image 2 exactly inside the red rectangle … remove the red rectangle". **Small boxes are ignored:** when the box is under ~30% of the image width (a 6 in panel in a door pane), Seedream draws the panel ~2× too big. Crop the region so the box is ~50% of the crop's width, upscale the crop ×3, place, scale back and paste with a soft 40 px feathered edge (`scripts/scale_plate.py` steps; K01 and K06 door plates). Seedream aspect ratios: 1:1, 4:3, 3:4, 16:9, 9:16, 2:3 (no 4:5) | quality high, $0.07; empty scene $0.09 | Nano Banana Pro generating the product in place: it always drew the panel ~8–11 in whatever the cue (mug, bowl, doorknob, postcard, pane fraction); 07 failed every one | `MJ4U-003-C0/_SCALE-TEST/` (2026-11-29): 1.85 × mug, the exact target, on-model |
| **Scale plate, 3D product with a printed figure** (rose dome lamp, 2026-12-18) | **Nano Banana Pro red-box edit** (PlenxAI): same red-box method as above, product reference = the unlit text-free plate; then remove leftover red outline pixels only (product untouched) and one NBP blend pass; re-measure after the blend | $0.0085 per pass | **Seedream 5.5 (BOTSD) failed twice**: ignored the product reference, drew a wedding couple, green leaves and fake text; PlenxAI Seedream servers were down | `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/refs/SC-STAND-K21.png`: dome/mug 2.12 (band 1.9-2.5), on-model at 2x |
| Video shot, default: people, emotion, hugs, small push-ins, products held still | **MiniMax H3** (`minimax-h3/image-to-video`) | 768P always, $0.04/s | | `MJ4U-133-C0/H3-KIE-TEST-2026-11-27.md` (7/10 usable) |
| Video shot with a **big camera move** (orbit, arc, pull-back, dolly-out, crane) or **product motion** | **Seedance 2.0 Mini** | 720p, $0.041/s on kie ($0.038/s on Unifically: omit `aspect_ratio`, reject landscape takes) | H3: pull-backs, dolly-outs and orbits come out weak or barely move | H3-KIE-TEST rows 1, 8, 9; ANGLE-TEST |
| **Any shot H3 renders weakly** | Re-run the same shot on **Seedance 2.0 Mini** and compare (owner: "whatever H3 weak, use Seedance to compare") | Under the route lock an ad is built from one route, so if Mini wins, that whole ad moves to Mini | | owner 2026-11-29 |
| Last resort, when both fail | Seedance 2.0 Fast | $0.156/s (AtlasCloud) | | owner 2026-11-27 |
| Name close-up, end card | **No generator:** real design export, still plus a camera move in the edit | $0 | any generator (it drifts the letters) | CRITERIA E40/E41 |
| Name-free product reference (so no generator sees lettering) | **No generator:** `scripts/name_free_ref.py` (`--mirror` for a back view) | $0 | | owner 2026-11-29 |

Run each paid call with the forms in `MJ4U-003-C0/05-BRIEF-FOR-VISUAL-DIRECTORS.md` ("Pass 2: Method"): `scripts/kie_upload.sh` for references, one CLI call per Bash command with the prompt in a JSON file (absolute path), and `scripts/media_ledger.py log-kie` straight after.

## Current adapters (tool-specific docs written before this team existed)
| Tool / class | Adapter |
|---|---|
| Seedance 2.x video (text/image/reference-to-video) | `../../seedance-prompt-method.md` |
| Image-to-video, any model (cheat sheet) | `../../image-to-video-prompt-method.md` |
| Image models: GPT Image, Nano Banana, Seedream | `../../image-prompt-method.md` |
| Camera / transition move names | Motion Prompt skill (`~/.claude/skills/motion-prompt`), see seedance-prompt-method § "Naming the move" |

Enforcement: `../../generation-prompt-guard.md` (a PreToolUse hook). Extend it whenever a new adapter is added.


## Known model behaviour (learnt on MJ4U-ROSE-C0, 2026-12-18; design around it from the first prompt)

Evidence: `marketing/facebook-ads/MJ4U-ROSE-C0/K21/05-NOTES.md`, `K04/05-NOTES.md`, `PRODUCT-LOCK.md` §9.

**BOTSD sd25hd (image-to-video)**
- Treats the start frame as a strong reference, not pixel-exact: it crops, zooms or widens it, and a generated push can overshoot the faces. Lock the generated camera and add pushes in the edit; add "keep the starting framing with the whole <product> in view" when framing matters. Measure scale on the clip, not the frame.
- No true last frame: a second image is only a loose reference. Describe the end state in the prompt.
- Completes a body above any forearm that enters from a frame edge (a half head in the corner). Keep whole people in frame with headroom; never "only his hands and forearms".
- Adds wedding rings to couples. Treat a small ring as S3 continuity; fail only a prominent or flickering one.
- Some submits fail "audio moderation" and are refunded: re-run unchanged.
- A lamp with real text needs the dome ≥ ~20% of frame width in the clip; plan text shots tighter. At ~12% (K21 HB, dome ≈ 130 px of 1080) the note lines mushed into other words at 2x on both takes, and "keep the starting framing" did not help; the same lamp at ≥ ~20% (3a, 5a, 5b, HA) held every line. A tighter start frame (local crop of the approved frame + one NBP pass that re-renders the lamp from the real product photo) is the fix. Evidence: `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/gatec/qa/CLIP-HB-rb-*-dome-strip.jpg` (2026-12-21).
- 5 active jobs per account.
- A product at the frame edge in a close-up gets redrawn (round globe, no print) unless the product plate goes in as a second image (K02 4a).
- "Laugh" in a silent close-up prompt tripped the audio moderation twice; "a wide, delighted grin, silent" passed (K02 4a).
- A hand moving over a clear dome can erase the glass: describe a cloth falling from above with the hand off the product (K02 2b).
- A painted figurine in a generated close-up (a "Shot 2: close-up" after a wide) turns photoreal: a real tiny man and dog, no resin finish. Keep one wide shot with the whole figure in view and pin "a small hand-painted resin statue with a matte painted finish ... never turning into real people" (PFN-DL-C0 S1 t1 vs r2, 2026-12-22).

- **Video-to-video edit is not available on the BOTSD API** (2026-12-22, PFN-DL-C0): sd26hd with a reference video as @image1 and an edit prompt returned the source clip almost unchanged, billed 38 P (19 P output + 19 P for the 5 s reference video). The API guide and /api/web/session show no edit-mode field; the web app's "sửa video" mode may differ.

**Nano Banana Pro (frames)**
- Draws a held product 1.2-1.6x too big, and grows small red boxes (<~18% of frame width) 1.5-2.75x. Draw the box at ~0.36 of the visible top surface; stand the product at the depth of the nearest face (0.85-1.15 of head height as seen). For held shots write a smaller size ("about half her head height") and check; if a size-right frame loses the print, restore the print with a tight crop-region edit of the product only.
- The word "button" makes it draw a separate puck: write "fingertip on the rear rim of the base".
- Copies a blurred text area literally (smeary blobs on the product): never blur text on a reference.
- **Products with printed text (owner 2026-12-20): pass the REAL product photo, text included, as the product reference** for the first frame AND as a second image (@image2) to the BOTSD clip, with a line that the printed lettering stays sharp and unchanged (the MJ4U-111 candle-warmer method). Large text (titles, note lines) holds; tiny script names come out soft, which is acceptable at phone size if they never read as other words; the sharp real names show in the edit-built close-up and end card. Check the frame's text at 2x before clipping (NBP at 1K spelled it right ~1 in 3 tries). Do NOT strip the text (a text-free lamp no longer looks like the product: owner rejected it on K21). Evidence: `products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/gatec/qa/K21-TEXT-TEST-3.jpg`.
- One generative pass for the first frame; never composite a separately generated product back in (it reads pasted: flat light, no contact shadow).

**BOTSD Nano Banana 3 (`nano-banana-3`, images; test 2026-12-25, `research/model-tests/2026-12-25-nano-banana-3/`)**
- Price 1K 2 P / 2K 3 P / 4K 6 P / 8K 18 P (~$0.05 for 2K), up to 10 refs, one image per job. Send with `"kind": "image"` (botsd.py does not list the model). "2k" returns 1530x2720 at 9:16, "4k" 3060x5440.
- Stable: 4 of 4 jobs done in parallel, 65-94 s each, charged exactly the listed price.
- Product (Image 1, real suncatcher photo) stayed on-model: design, spiral corners, name, about head width. It turned the panel toward the camera in 2 of 4 despite "turned at a side angle with its front toward his face", and drew the frame squarer than the real landscape panel in 3 of 4.
- **The person in Image 2 was ignored in 4 of 4**: a different, younger man (no glasses, no beard, other clothes), the same as the gpt-image-2.5-flare drift. Not usable for cast shots from a portrait reference until a fix is proven (next to try: the person as Image 1 and the product as Image 2, or an edit of a frame that already has the person in it).
- Look: ordinary home, natural skin, phone-photo feel held without a grade.
- Same job on BOTSD `seedream-5.5` 2K (2 P, 48-65 s, 3 of 3 done, 1440x2560): worse on every point. The person was wrong in 3 of 3 (a young Asian man in 2), the panel faced the camera in 3 of 3, and it came out smaller with a simpler design. Confirms the existing rule: no Seedream with references. Sheet: `sheet-nb3-vs-seedream.jpg`.
- Round 2 (sheet `sheet-round2.jpg`): Nano Banana 3 with the person as Image 1 kept the man, but **invented the product** (a hummingbird panel named "SARAH"). It follows only Image 1 closely, so it cannot hold a person and a product in one pass.
- **Same job on PlenxAI Nano Banana Pro 2K (servers `business` and `vip-01`), product first:** right man (glasses, white beard, plaid shirt) and the product on-model at about head width in 2 of 2. 3 credits (~$0.0085), 69-70 s, 1530x2720, no people refusal this time. The panel front still leans toward the camera: the side-angle line needs work on every model.
- PlenxAI allows 8 concurrent jobs; some come back at 1K (partial refund).

**Seedream 5.5 (BOTSD)** fails 3D products with a printed figure (ignores the product reference, invents couples, text, white bases) and ignores cast references: don't route those to it.
