# Role 05 brief: MJ4U-003 C0 (2026-11-29, Producer)

Gate A was approved on 2026-11-28, and all six real designs are in (BRIEF.md, 2026-11-29). Each role-05 agent takes ONE concept folder `<K>/` (K01, K03, K06, K09, K11, K21) and produces its visual plan.

**This is a planning pass only. Do not call any generation tool** (images or video, on any platform). The Producer runs the reference builds after reviewing all six plans and the combined cost. The reference lock is GATE B: 07 checks in shot mode, then the owner approves. No scene asset is made before that.

## Read first
- `<K>/script.md`: the locked script. Its beat table is the authority for words and timing.
- `BRIEF.md`: every ruling, including Gate 0, Gate A, the owner's 2026-11-29 photo and breed rulings, and the design notes.
- `CRITERIA.md`, especially:
  - shot rules: E30–E38
  - product rules: E39–E47
  - dog, casting, identity and story rules: E48–E55
  - peak timing: E57
  - captions and safe zones: E60–E65
- `council/chairman.md`: the 05-relevant shot rules (K01 2b, K03 6a/6c as stills, K06 5c collar action, K09 photo placement, K11 breed legible by 3 s).
- `research/reference/video-team/role-research/05-visual-director.md`: §2 spec, §2.5 source rules, §2.7 acceptance and §4 brief template.
- The adapters: `research/reference/video-team/adapters/README.md`, which points to `seedance-prompt-method.md`, `image-prompt-method.md`, `image-to-video-prompt-method.md` and `research/reference/ai-product-review-consistency-method.md` (the lamp method).
- Lessons from the last round: `marketing/facebook-ads/MJ4U-133-C0/LESSONS-lamp-vs-ornament.md`, `HAND-AUDIT-2026-11-26.md`, `SCALE-AUDIT-2026-11-26.md`, `first-frames-07-SUMMARY.md`. These cover rings, oversized products, hands and a free-hanging product that spins.

## Product truth (from the real exports; use these and not older wording)
- **Real designs** are in `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/designs/<K>.png`, 2048×2048. Each export is a **product mockup hanging in a window**: the real artwork, real shape and real chain. It is the hero product reference.
- **Shape:**
  - a **landscape rectangle**, wider than tall
  - a **black frame** with spiral corner motifs and a thin inner border
  - two hang holes at the top corners on a **black chain**
  - the stained-glass scene inside the frame
  - the dog is a solid black silhouette with a small heart, white florals at its base, and the name in white script inside the silhouette

  Wherever a script line says the panel is "cut to the dog's shape", it means the artwork's outline. The product is never a dog-shaped cut-out.
- **Size and hanging:**
  - a chain means **6 in or 8 in** (F6); the 4 in size hangs on a string
  - pick 6 in or 8 in per ad, with a reason, and hold that size in every shot of the ad (E45)
  - the panel faces the camera; never plan a shot that relies on a free-hanging panel staying still (it spins and shows an invented back)
- **Flag, don't resolve:** F2 says "3 mm ash plywood frame", but the exports show a black frame. Plan to the export, and list this as an open question for the owner in your summary.
- **Light:**
  - product.json does **not** claim that the panel projects coloured light or the name onto a wall
  - any coloured light in a scene must be physically plausible under E43, and is never the claim
  - **a projected or glowing name is never shown** (E41: no generated lettering)
  - the Phase-1 beat "name glowing in the shadow" is retired
- **Rendering (owner rule, E39/E40, memory `no-flat-render-over-generated-product`):**
  - scene shots use the panel as the generator draws it from the references, and leave it alone when it is on-model
  - never plan a flat render pasted over a generated panel
  - the real artwork appears only in (a) the dedicated name close-up, a still of the real export with a camera move added in the edit (crop inside the frame; the 2048² export is the source, so state the crop and scale and check that the name stays ≥100 px at 1080 width), and (b) the end card, which shows this ad's own design
  - K11's name close-up is in its hook, and it gets no second close-up (Gate A ruling 3)
  - K03's camera pushes to each of the four names in turn, each ≥100 px (Gate 0 ruling 2)
- **The dog (E48, E53):**
  - any dog in photos, memories or a collar tag is the printed breed: K06 black Labrador "Bear", K01 Golden Retriever "Maple", K21 Beagle "Bailey", K09 Boxer "Duke", K11 Cavalier King Charles Spaniel "Daisy", K03 Lady (German Shepherd), Buster (Labrador, not black), Rosie (Cocker Spaniel), Finn (Border Collie)
  - it is the same dog in every shot
  - a dog that has died is never shown moving in the present
  - a photo and the panel are **never in the same shot**; they may sit in adjacent shots only when a nearby caption says the breed and name were chosen (owner 2026-11-29)

## Gate B reference set to plan (`refs/REFS-PLAN.md`)
Copy the MJ4U-133 pattern: Gate B locks **views 1–3** per person and **the product's scale plates**. Views 4–8 and the first frames come after Gate B.
- **Each recurring person:**
  - views 1–3: front, ¾ left, ¾ right
  - 2–3 stable features
  - a must-not-change list that covers rings and jewellery, hair, clothes and age
  - casting checked against every caption pronoun, role word and name
  - cast varies across concepts; check the other folders' scripts for overlap and avoid it
- **Each dog that appears** (photos, memory shots): one breed reference sheet that matches the silhouette's ears, muzzle and build.
- **The product:**
  - hero: the design export
  - planned ¾ views (image edit from the export) if any shot shows the panel at an angle
  - a **scale-anchored plate**: the panel at the chosen size against a hand, a window sash or a sill, with the anchor named
- **Reuse:** the Phase-1 assets under `products/suncatcher-dog-memorial/assets/` (German Shepherd "Alex", the "owner" turntable) may be reused only if they fit a concept's casting. Log any reuse.

## Deliver in `<K>/`
- **O1 `shotlist.md`:** the full spec columns, with `serves` written first. Follow E32–E37, the hook windows, and the end card at 22.50–25.00 s. Include a frame-1 interrupt plan for **each** hook arm; the two arms differ in mechanism and frame-1 picture.
- **O2 `refs/REFS-PLAN.md`:** as above. State which refs exist and which must be made.
- **O3 `briefs/`:** one tool-agnostic brief per generated asset (template §4.1), with every field filled or "n/a". Reference briefs come first, then the first-frame and clip briefs. Briefs name no tool.
- **O4 `asset-plan.md`:** reuse vs new, image first frames, video clips, takes and source type per shot. Give the cost at the current owner stack:
  - stills: $0.09 per image
  - video, main route: $0.04/s at 768p
  - video, second route (big camera moves or product motion): $0.038/s
  - last-resort video route: $0.156/s

  Show this concept's share of the **$80 production cap**. The six concepts plus 2 route pairs must fit, so the target is ≈ $10 or less per concept including retakes. Put Gate B reference costs on a separate line.
- **O5:** the thumbnail still plan, in the shot list or a short file.
- **`05-NOTES.md`:** anything that changes *what* a beat shows, its duration or its words. Send those back to 04 or the owner; do not change them yourself. Add open questions and known risks.

Do not commit. Do not edit other concepts' folders. Do not write media anywhere except `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/` (and this pass makes no media).

---

# Pass 2: build the Gate B references (Producer, 2026-11-29)

The owner's rulings are in `BRIEF.md`, section "Owner rulings 2026-11-29: role 05 planning pass" (recast, black frame, name-free reference, K06 mirrored back). Build **only your Gate B set** from `refs/REFS-PLAN.md`: views 1–3 per person, the dog sheets, the product angle views and the scale plates. No first frames, no views 4–8 and no video.

## Credit cap (hard)
The kie.ai balance is about 1,574 credits, and the owner has not topped it up yet. Each concept gets its **one-take count only**, at 18 credits ($0.09) per image:

| | K01 | K03 | K06 | K09 | K11 | K21 |
|---|---|---|---|---|---|---|
| Images | 13 | 24 | 13 | 13 | 8 | 11 |

- **K11:** the Producer already made `P-SCENE.png` and one `P-34R-t1.png`. That take is faithful but turned only about 10°, so retake it inside the 8.
- **No retakes past the cap.** List every image that needs a retake in `refs/REFS-STATUS.md`. Retakes wait for the owner's top-up.
- **Never use another platform.**

## Which model for which asset (owner rule, 2026-11-29)
Use the **"Model routing by task"** table in `research/reference/video-team/adapters/README.md`:
- People views and plates: Nano Banana Pro.
- **Panel ¾ views:** one Seedance 2.0 Mini orbit clip per direction, then the first clean ≈20–30° frame (sample every 0.3 s). Never an image edit. Each orbit clip counts as 2.3 images of your cap (41 credits).

## Method (tested by the Producer; follow exactly)
1. **Name-free product reference (free, local):**
   - Command: `/usr/local/bin/python3 scripts/name_free_ref.py <designs/K.png> <K/refs/P-SCENE.png> x0,y0,x1,y1 [...] --preview` (add `--mirror` for K06's back view).
   - Give one padded box per name.
   - **Look at the `-check.png`** before you use the output. No letter ghost may remain, and the heart and florals must be intact.
   - The real export (with the name) is **never** sent to a generator.
2. **Upload each reference:** `bash scripts/kie_upload.sh <file> [...]`. It prints a public URL per file, and the URLs last 24 h. Uploads are free.
3. **Read** `research/reference/image-prompt-method.md` before your first prompt. Use the views 1–3 pattern: views 2–3 take view 1 as their character reference.
4. **Write one prompt per image** as JSON in `marketing/facebook-ads/MJ4U-003-C0/<K>/prompts/<asset>.json`:
   - format: `{"prompt": "...", "image_input": [urls], "aspect_ratio": "...", "resolution": "2K", "output_format": "png"}`
   - give every reference a role **using the guard's role words** (character / style / pose / composition / background / texture); "product reference" alone triggers a REFROLE warning
   - positive framing, the limb rule, and never re-describe the printed artwork
5. **Run one call per Bash command, exactly in this form** (other forms are blocked as UNREADABLE or MULTI):
   `KIE_API_KEY=$(grep '^KIE_AI_API_KEY=' ~/.global-keys.env | cut -d= -f2-) node ~/.agents/skills/kie-models/scripts/kie-cli.mjs run nano-banana-pro --max-credits 18 --input "$(cat marketing/facebook-ads/MJ4U-003-C0/<K>/prompts/<asset>.json)"`
   Never print the key. If the guard blocks a call, fix the prompt. Add an ACK token only for a real reason, and report it if you do.
6. **Download** the returned URL with `curl -s -o products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/refs/<asset>.png <url>`.
7. **Log every image the same minute:**
   `python3 scripts/media_ledger.py log-kie <taskId> <file> --credits <creditsConsumed> --prompt-file <json> --purpose gate-b-ref --status kept|rejected --notes "<one line>"`
   Then run `python3 scripts/media_ledger.py set <taskId> product_id=MJ4U-003`.
8. **Self-check each image at full resolution** (§2.7) before moving on:
   - identity
   - **rings and jewellery** against the must-not-change list
   - hands
   - no lettering on the panel
   - frame black, the panel flat and the correct shape
   - scale against the named anchor
   - casting against the caption pronouns

   You do not grade final; 07 does.
9. **Write `refs/REFS-STATUS.md`:**
   - one row per asset: file, taskId, credits, your self-check result, and whether it needs a retake
   - one contact sheet `refs/GATE-B-sheet.jpg` made with ffmpeg xstack or `/usr/local/bin/python3`, so the owner can see the set
   - the credits you spent

Do not commit. Do not touch other concepts' folders.


## Chain rule (owner, 2026-11-29)
When a person holds the panel, or it stands on a surface, its chain falls down under its own weight, behind the panel. It never stands up in a loop, as if the panel were hanging. A chain rising to a cup or hook belongs only in a hanging shot. For in-hand plates, use cupped palms (the panel standing on them), not a hand on the top edge. Wording: `GATE-B-FIX-PASS-2.md`.
