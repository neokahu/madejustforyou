# Image prompt method — GPT Image 2/2.5 · Nano Banana 2/Pro · Seedream 5.0

> Sources: **OpenAI** *Image prompting* guide (developers.openai.com/api/docs/guides/image-prompting) +
> openai-cookbook `image-gen-models-prompting-guide` · **Google Cloud** *The ultimate Nano Banana
> prompting guide* (2026-03-05) + blog.google Nano Banana Pro tips · **ByteDance Seed** Seedream 5.0 Pro
> launch + **BytePlus ModelArk** image-generation tutorial + Replicate *How to prompt Seedream 5.0*.
> Written 2026-09-26 after the user rejected a render: *"the hand looks like it's punching a hole
> through the blanket, not natural. Do research on the best way to prompt for these models."*
>
> Companion to [[image-to-video-prompt-method]] (i2v) and [[seedance-prompt-method]] (video).
> **This doc covers the IMAGE models. It did not exist before, which is why image prompting was guesswork.**

## Why this doc exists — the failure it explains

Two of my renders failed on the same thing, and the cause was documented all along.

`testD5a` prompt contained: *"Only her face and one hand show."* Result: a hand at an arbitrary position
that reads as coming **through** the fabric.

**Google's best-practice #2, verbatim:** *"Use positive framing: describe what you want, not what you
don't want (e.g. 'empty street' instead of 'no cars')."*

*"Only her face and one hand show"* is an exclusion. It never says **where the hand is** or **what it is
touching**. This is the image-side twin of the video-side rule I added after Test E — *locate the action
in space* — and it generalises:

> **THE LIMB RULE: never describe a body part by what is hidden. Say where it is and what it touches.**
> ❌ "Only her face and one hand show"
> ✅ "Her right hand rests on top of the blanket at her collarbone, fingers relaxed and visible"

---

## Per-model prompt structure — they are NOT the same

### GPT Image 2 / 2.5 — the "Golden Order"

```
Background / Environment → Subject → Specific details → Constraints
```

*"Always move from wide context to narrow specifics. This mirrors how the model's reasoning engine parses
intent."*

**OpenAI's six rules:**
1. Structure consistently — background → subject → details → constraints
2. Be specific about **materials and textures** — *"brushed aluminium"*, not *"shiny metal"*
3. Use **explicit constraints** — state what to preserve **and** what to change
4. Put literal text in **quotes or ALL CAPS**, with font, size, placement
5. **Iterate with small changes** — do not overload one prompt
6. Reference multi-image inputs **by index and role**

**Editing style is different from generating — direct commands, terse:**

> ❌ *"Transform this beautiful image by artistically changing the background to create a more dramatic atmosphere"*
> ✅ *"Change background to sunset beach. Keep subject unchanged."*

No flowery language, no justifications. **This is the opposite of how I have been writing prompts.**

**Multi-reference format — assign every reference a role:**

```
Use Image 1 (man in suit) as character reference.
Use Image 2 (neon city) as background/style reference.
Place character in scene with cinematic rim lighting.
```
Role types: `style · character · pose · composition · background`.
Also: `input_fidelity="high"` on edits when detail must survive.

### Nano Banana 2 / Pro (Gemini 3) — a *thinking* model

> *"It doesn't just match keywords; it understands intent, physics, and composition. Stop using 'tag
> soups' and start acting like a Creative Director."*

**Text-to-image, no references:**
```
[Subject] + [Action] + [Location/context] + [Composition] + [Style]
```

**With references — the one we use:**
```
[Reference images] + [Relationship instruction] + [New scenario]
```
Google's own example: *"Using the attached napkin sketch as the **structure** and the attached fabric
sample as the **texture**, transform this into a high-fidelity 3D armchair render. Place it in a
sun-drenched, minimalist living room."*

Note the shape: **each reference is given a job** ("structure", "texture"), then the relationship, then
the new scene. My prompts named no relationship at all.

**Four best practices:** be specific · **positive framing** · control the camera with photographic terms ·
iterate conversationally.
**Start the prompt with a strong verb** naming the primary operation.

**Editing:** *"Be explicit about what to keep exactly the same."* Semantic masking works — you can define
a mask in words. **If an image is 80% right, refine it; do not regenerate from scratch.**

**Creative-Director controls** (all four are levers I have never used):
- **Lighting** — *"three-point softbox setup"*, *"chiaroscuro, harsh high contrast"*, *"golden-hour backlighting creating long shadows"*
- **Camera / lens** — name the body and the lens: *GoPro* for distorted action, *Fujifilm* for colour science, *disposable camera* for nostalgic flash; *"low angle, shallow depth of field (f/1.8)"*, *"wide-angle"*, *"macro"*
- **Colour grade / film stock** — *"as if on 1980s colour film, slightly grainy"*, *"muted teal"*
- **Materiality** — *"navy blue tweed"*, not *"a suit jacket"*

**Text rendering:** quotes around the words, **name the font** (*"bold white sans-serif"*, *"Century
Gothic"*), and the **text-first trick** — settle the wording in conversation, then ask for the image.
Up to **14 reference images**; 1K/2K/4K.

### Seedream 5.0 — quotes and visual markers

- **Double quotation marks around any text to be rendered.** Quote it, place it, keep it short — long
  fine print falls apart (ByteDance admits this).
- **Visual markers beat description for placement:** draw arrows, boxes or coloured regions **on the input
  image**, then reference them — *"Place a large painting where the red rectangle is on the wall."*
  ⚠️ **We should be doing this.** It is deterministic placement without TopView's AnyShoot, and it is the
  answer to "prompt exactly what appears where".
- **Keep prompts under ~600 words** — *"very long prompts may scatter the information, causing the model to
  overlook details."*
- Realism comes from **imperfection**: sensor noise, handheld softness, "no beauty filters" — not from "8K".
- Resolution words in the prompt do nothing; **set size in parameters**. Pro caps at 2048×2048 total pixels.
- Has **automatic prompt optimisation** — terse prompts get rewritten before generation, so a short prompt
  is not necessarily the prompt that ran. `optimize_prompt_options.mode` controls it.
- Multi-image by index: *"Combine the people from Images 2 to 6 referencing the positioning in Image 1."*

---

## Our unified checklist

1. **Positive framing, always.** Never "only X shows", "no Y", "without Z".
2. **THE LIMB RULE** — every hand, arm and gaze gets a position and a contact point.
3. **Assign a role to every reference** — character / style / pose / composition / background / texture.
4. **State the relationship** between references, then the new scenario.
5. **Never re-describe what the reference carries** (also THE ONE RULE in [[image-to-video-prompt-method]]).
6. **Text:** double quotes + font + placement. Keep it short.
7. **Editing = terse commands.** What changes, what stays. No prose.
8. **Use the director levers** — lighting, camera/lens, grade, materiality.
9. **Refine, don't regenerate,** when it is 80% right.
10. **Draft low-res, batch 3–4, select.**

## Model routing for our work

| Need | Model | Why |
|---|---|---|
| Product artwork / printed text must be exact | **Nano Banana Pro** | measured best text fidelity — carried the whole blanket result |
| Deterministic placement of an element | **Seedream 5.0** + visual markers on the input | replaces AnyShoot's coordinate control |
| Identity-preserving edit with several references | **GPT Image 2.5** + `input_fidelity="high"` + role-labelled refs | strongest documented multi-ref role system |
| Avoid | GPT Image at 4K/max for artwork | 4× the cost of Nano Banana Pro and it rendered the **wrong typeface** |

## Rewrite of the prompt that failed

**Before** (produced the punched-through hand):
> Wide shot, soft window light. A young Black woman with curly golden-brown hair in two puffs sits on a
> sofa completely wrapped in the blanket from @Image 1 — it covers both shoulders, falls past her knees
> and pools on the floor. **Only her face and one hand show.** She looks down, calm.

**After** — reference given a role, limb located, positive framing throughout:
> Use Image 1 as the blanket's **pattern and texture** reference.
> A warm living room, soft window light from the left. A young Black woman in her twenties with curly
> golden-brown hair in two puffs sits on a sofa, the blanket drawn around both shoulders and falling
> across her knees to pool on the floor. **Her right hand rests on the blanket's top edge near her
> collarbone, fingers relaxed and fully visible; her left arm stays inside the blanket.** She looks down
> at the fabric, calm.
> Keep the blanket's printed design exactly as in Image 1. Photographic, shallow depth of field.


---

## ✅ Verified 2026-09-26 — the rewrite fixed it

Ran the "After" prompt above on Nano Banana Pro, 2K, same reference.
Evidence: `products/blanket-granddaughter/tests/compare-D5a-vs-D6.png`.

| | Before (`kieai-nbpro-D5a.png`) | After (`D6-limb-rule.png`) |
|---|---|---|
| Hand | ❌ no real hand; an ambiguous shape at the blanket's top edge | ✅ right hand resting flat near the collarbone, five fingers, clearly on top of the fabric |
| Printed text | legible | legible |
| Casting | matches NICOLE | matches NICOLE |
| Headline occlusion | less | ⚠️ slightly more — hand and forearm sit higher |

**The limb fix is real. The cost is a little more occlusion of "My Sweetie Pie"** — acceptable for the
emotional beat, since the poem is read in the flat D1/D5b framings, but it is a trade not a free win.

Also added `Shot on a Fujifilm camera, 50mm lens, shallow depth of field` — the director levers from the
Google guide. Warmer, more filmic than the earlier renders.

## ⚠️ The hook had a hole, found only by testing it

`nano_banana`, `gpt_image`, `seedream`, `flux2_image`, `imagen4`, `ideogram_v3` and `wan_image` were
**never in the guard's tool list**. Every kie.ai image call went through **unguarded** — including the one
that produced the bad hand. Fixed in the tool list and in `.claude/settings.json`'s matcher.

Two further guard corrections, both surfaced by it blocking correct work:
- **Image word cap was 100**, inherited from the i2v doc which is about *animating* an existing image.
  Image *generation* formulas are structurally longer; Seedream's own limit is ~600. Image cap is now 250.
- **REFROLE regex** missed `as the blanket's pattern and texture reference` because of the possessive.

New image checks the guard now enforces: `NEGFRAME` (exclusionary framing), `LIMB` (a limb named but
never located), `REFROLE` (a reference with no assigned role).

## Character reference set — template (8 separate images, not one sheet)

**Rule: build a character reference as 8 separate full-resolution images, never as one multi-panel sheet.**

Why not a sheet:
- **Resolution per face collapses.** A ~50-panel "character sheet" in one 2K–4K frame gives each face roughly
  200–300px, too small to carry identity into a video model.
- **The video model takes separate images anyway.** Seedance `reference_to_video` accepts up to **9 separate
  reference images**, so 8 full-frame views fit with one slot to spare (for example, a scene plate).
- **Sheets fight themselves.** A sheet needs text labels ("FRONT", "3/4 LEFT"...) to be readable, and that
  clashes with the "no text" instruction every reference prompt carries.
- **Negative-prompt blocks do nothing on Nano Banana.** It has no negative-prompt field, so a pasted
  `Negative: ...` block is just more positive text. State what you want in positive terms.

### The 8 slots

| # | Slot | File (suncatcher owner example) |
|---|---|---|
| 1 | Front | `owner-front.png` |
| 2 | 3/4 left | `owner-34left.png` |
| 3 | 3/4 right | `owner-34right.png` |
| 4 | Full body, standing | `owner-fullbody-standing.png` |
| 5 | Full body, seated | `owner-fullbody-seated.png` |
| 6 | Hands close-up | `owner-hands.png` |
| 7 | Expression: quiet relief | `owner-expr-relief.png` |
| 8 | Expression: gentle closed-mouth smile | `owner-expr-smile.png` |

All in `products/suncatcher-dog-memorial/assets/turntable-owner/`. Contact sheet: `reference-set-qa.png`.

### How it is generated

Views 1–3 come first (the existing turntable). **Views 4–8 each take views 1–3 as their reference images**,
so every new view is anchored to the same face, not to the previous new view (no drift chaining).

Prompt pattern for views 4–8 (Nano Banana Pro, 2K, one view per call):

> Use Images 1, 2 and 3 as the character reference for this man. Keep **[identity features: wire-rimmed
> glasses, short grey beard shape, heavy brows, thinning grey hair swept back] + [clothing: grey-green plaid
> flannel shirt over a white tee, blue jeans, brown leather shoes]** identical. **[View]**, e.g. full body,
> standing, facing camera. **[Pose with every limb located]**, e.g. arms relaxed at his sides, hands open near
> his thighs, weight on both feet. **[Light]**, e.g. soft window light from camera left. **[Lens]**, e.g.
> shot on a 50mm lens, shallow depth of field.

Name every limb and say where it is (see the LIMB check above). An unplaced hand is where the model invents.

### QA result — 2026-09-29 (owner set)

| View | Verdict | Notes |
|---|---|---|
| 1–3 front / 3/4 L / 3/4 R | ✅ | Unchanged baseline. |
| 4 full body standing | ✅ | Same face, glasses, beard, brows, hair; flannel over white tee; jeans + brown loafers. |
| 5 full body seated | ✅ | Identity holds at small face size; jeans + brown loafers match view 4. Both hands on knees, natural. |
| 6 hands | ⚠️ usable, flag | No extra or fused fingers, and the aged skin looks natural. But the two hands overlap on one knee, so you can't tell which fingers belong to which hand: one pinky/index is hidden and **you can't count five per hand**. Also adds a **gold wedding band** (left hand) that the other views never establish. Decide whether the band belongs to the character or should be dropped. The sleeve plaid reads a little greener than view 1. |
| 7 expression: relief | ⚠️ drift | Identity is right, but it reads as a **soft smile, nearly the same as view 8**. The "quiet relief" note (eyes easing, breath out, mouth neutral) isn't clearly there. |
| 8 expression: smile | ✅ | Gentle closed-mouth smile with slight eye crinkle; identity matches. |

Identity (face, glasses, beard, brows, hair, clothing) is consistent across all 8. Nothing drifts in who he is.
The weak spots are expression differentiation (7 ≈ 8) and hand legibility (6). Neither was regenerated.

### Fix pass — 2026-10-08 (owner set)

Views 1–3 were re-uploaded as references (old URLs had expired). Nano Banana Pro via kie.ai, 2K, 2 variants per
view, pick the best. Superseded files are in `turntable-owner/_superseded-2026-09-29/`.

| View | Result | What fixed it |
|---|---|---|
| 6 hands | ✅ v1 kept | Each hand located on its own thigh with "a clear gap of denim between them", fingers "slightly spread so all five fingers of each hand are visible", "bare fingers". 5+5 countable, no ring. |
| 7 relief | ✅ v2 kept (subtle) | Each face part described in positive terms: "lips closed… flat neutral line, mouth corners level", "eyelids lowered halfway", "brows eased", "shoulders dropped low". No longer reads as a smile. v1 copied the front view. Relief is still quiet next to view 1. |
| 5 seated | ✏️ edited | **The 2026-09-29 QA missed it:** view 5 also had the gold band. Fixed with a short edit ("make the ring finger of his left hand bare skin… keep everything else exactly the same"). |

**Lessons:**
- The prompt-guard hook blocked "arms hang relaxed at his sides" because the arms had no contact point. Fixed with "palms resting against the sides of his thighs".
- **QA every hand in every view at full resolution.** A ring is invisible on a contact sheet.

## Product as artwork, not as an animal (2026-12-05)
Describe a printed product by what is printed on it ("a flat, solid black silhouette of a dog seen from behind, purple and orange sky, pines, black frame with spiral corners"), never as the animal ("the Boxer's head and ears"): Seedream drew a realistic painted Boxer face from the second wording and the exact design from the first (BOTSD test, `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/gatec/plenx-build/_BOTSD-TEST/`). Add a product-lock line naming that failure. Design exports include the chain and the name: give generators a name-free (`scripts/name_free_ref.py`), chain-cropped reference.
