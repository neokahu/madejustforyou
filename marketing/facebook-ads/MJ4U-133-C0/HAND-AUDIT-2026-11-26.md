# MJ4U-133 C0 · hand audit of the 12 rough cuts (role 07, SHOT-mode checks on the assembled cuts)

Date 2026-11-26. Auditor: role 07 QA, read-only. I made no edits to media or recipes.
Trigger: the owner flagged K13 B3 (Mom's palms pressed flat, ornament glued upright between them). **K13 B3 (ad 4.95–9.95) is out of scope because it is being re-taken.**

## Method

- **Inputs:** `ROUGH-CUTS/*_rough.mp4` (1080×1920, 24 fps). The body was checked once per concept (arm A) and both hooks per concept from 0 to 3.2 s. Shot boundaries come from `<K>/edit/rough-recipe.json`.
- **Coverage:** a 2 fps contact sheet of every cut, then for each hand moment at least 4 full-res frames across the shot plus 1:1 crops of the hands. Source clips were opened where needed to separate generation defects from edit defects.
- **Checks:** 5 fingers, thumb side, wrist and arm continuity, a plausible grip on a thin 5–7 in wooden ornament, no pass-through, no fingers over printed faces or names, rings, and anything uncanny.
- **Frames and crops:** `/private/tmp/claude-501/-Users-neovh34-Desktop-projects-worktree-madejustforyou-product-research/f9d7b8f5-b373-4f30-a3ab-1311f35fb4c6/scratchpad/hand-audit/` (`sheets/`, `frames/`, `crops/*_SHEET.jpg`).
- **Severity:** S1 = uncanny, a viewer would notice. S2 = noticeable on a second look. S3 = minor.

### Systemic finding (edit, not generation)

`edit-kit/rough.py` slows clips (speed < 1.0) by **blending neighbouring source frames** (line ~393, `interp` defaults to `"blend"`). Wherever a hand moves fast, this produces a double exposure: a translucent or "smoky" hand with a dark halo.

I confirmed that the source frames are clean at the same moments (K04 B5a source 2.5–2.8 s, K13 B5 source 1.5–1.8 s), so this comes from the edit.

The fix costs $0. Set `"interp"` to any value other than `"blend"` (frame repeat) on the affected segments, or run them at 1.0x. Re-check each one after the change for repeat-frame stutter.

---

## K01 (Grandma, 7 faces): 5 OK, 1 S3

| Ad time | Shot | Source clip | Finding | Sev | Fix |
|---|---|---|---|---|---|
| H76 0.0–2.0 | H76 | K01-H76-r2v-v1 0.8–2.8 | One hand lifts the lid by its edge; the other steadies the box. 5 fingers, thumbs correct, ornament untouched in the box. | OK | — |
| H79 0.0–2.0 | H79 | K01-H79-r2v-v2 0.0–2.0 | Grandma's hand is over her mouth and her other hand rests on the box. The granddaughter's arms wrap her and the hands clasp on her chest; natural. The ornament stands in tissue, not held. | OK | — |
| 2.0–4.4 | B2 | K01-B2-r2v-v1 | Grandma's fingers rest on the ornament's left edge in the box and the boy points. Plausible. | OK | — |
| 6.45–10.2 | B4 | K01-B4-r2v-v2 | Grandma lifts the ornament with both hands by the lower edges, thumbs in front over the snow base, not over faces or names. Ring accepted by the owner. | OK | — |
| 14.65–17.9 | B6a | 03_K01-B6a-v2 @0.8x | Over-the-shoulder shot: left hand grips the left edge, thumb in front of the tab area; right hand pinches the lower-right corner. 5 fingers each, natural. | OK | — |
| 17.9–21.6 | B6b | K01-B6b-r2v-v1 @0.87x | Grandma's fingertip steadies the bottom edge of the hanging ornament and Grandpa's hand covers her wrist. Anatomy OK; the "pinch" pose is slightly odd but reads as letting go. | OK | — |
| 21.7–22.5 | B6b tail | same | While the hands withdraw, the blend retime makes the two hands overlap as a translucent mass (22.0 s); fingers are ambiguous for about 0.3 s. | S3 | $0: set `interp` to a non-blend value on B6b, or cut B6b at ~21.6 and hold. |

## K02 (Dad, "asked for nothing"): 4 OK, 2 S3

| Ad time | Shot | Source clip | Finding | Sev | Fix |
|---|---|---|---|---|---|
| H61 0.0–2.0 | H61 | 01_H61-v2 0.9–2.9 | Mug held in one hand; the other waves "no" with an open palm. 5 fingers, thumb correct at 1.0, 1.5 and 1.95. The child's hand at the box (0–0.6) is OK. | OK | — |
| H63 0.0–2.0 | H63 | 02_K02-H63-v2 | A child's hand slides the box by its side; 5 fingers. | OK | — |
| 2.0–5.25 | B2 | 03_B2-v1 @0.8x | Dad reaches for the box and a child holds its far edge. Anatomy OK, but the blend retime makes Dad's right hand translucent over the box flap at ~4.6 s. | S3 | $0: non-blend `interp` on B2. |
| 5.25–10.0 | B3 | 04_K02-B3-v4 @0.88x | Both hands hold the box sides; thumbs on the rim. OK. | OK | — |
| 14.25–17.5 | B5a | 05_K02-B5a-v2 @0.8x | Dad holds the ornament upright on his knee by its right edge. The grip is plausible, but his four fingers wrap the front and cover the "6" of 2026 (and the edge of the Luna name area) for the whole shot. No faces are covered. | S3 | Accept, or $0: crop/re-frame. A re-take is not warranted. |
| 17.5–20.4 | B5bW | K02-B5b-r2v-v3 @0.8x | Dad hangs it by the cord and the daughter points. Natural. | OK | — |

## K04 (Grandpa's glasses): 3 OK, 1 S1, 2 S2 (H35 has no hands)

| Ad time | Shot | Source clip | Finding | Sev | Fix |
|---|---|---|---|---|---|
| H33 0.0–~0.9 | 1A | K04-1A-r2v-v3 1.5–3.5 | The right hand pinches the ornament at the tab, but at the **hook's first frames** the fingers sit over **Olivia's face** and hide Rosie. Olivia's face clears from ~1.0 s (source ~2.2 s). Anatomy OK: 5 fingers, and the left hand on the box rim is fine. | S2 | $0: source window 2.2–4.0 at 0.9x (2.0 s, above the 0.80x floor) with non-blend `interp`. Rosie stays partly behind the tab hand, which is natural. |
| H35 | 1B | K04-1B-r2v-v1 | No hands. | — | — |
| 2.0–7.0 | B2 | K04-B2-r2v-v1 (screen-keyed) | An index finger taps the phone personalizer and the other fingers are curled. 2.1, 3.5, 4.8, 6.0 and 6.9 checked. OK. | OK | — |
| 11.6–16.6 | B4 | K04-B4-r2v-v2 | A hand rests flat on the table below the ornament. OK. | OK | — |
| 16.6–18.2 | B5a | 02_K04-B5a-v2 @0.94x | Grandpa holds the ornament up **by its cord**, which is the ideal grip, and touches his glasses with the other hand. OK. | OK | — |
| 18.2–18.7 | B5a | same | The blend retime turns his gesturing hand **semi-transparent**, with the sweater pattern visible through it (18.3–18.5). The source is clean. | S2 | $0: non-blend `interp` on B5a, or 1.0x. |
| **18.95–22.5** | **B5b** | **03_K04-B5b-v1 @0.93x** | **The ornament floats upright above Grandpa's open, flat palm**, with a visible gap between the fingers and the base. Nothing holds it (19.0, 20.0, 21.0, 22.0). It is the same "stuck upright on a flat palm" defect class as K13 B3 and runs for 3.5 s as the closing shot before the end card. | **S1** | **Re-take ≈ $0.80.** Have Grandpa hold it by the cord or tab (as in B5a), or rest it on his cupped palms with the thumb on the front edge. Alternative at $0: end the body on B5a. |

## K06 (First Christmas as four): 2 OK. Hooks and S2–S4 have no hands.

| Ad time | Shot | Source clip | Finding | Sev | Fix |
|---|---|---|---|---|---|
| 15.2–18.4 | S5a | K06-5a-r2v-v1 @0.8x | Sofia hangs it by the cord and Mom supports the baby with an open hand. Natural. Mom wears a ring; no ring rule exists for K06. | OK | — |
| 18.4–22.5 | S5b | K06-S5b-i2v-v1 | Sofia points and touches the bottom edge of the hanging ornament. 5 fingers, natural. | OK | — |

## K10 (Daniel, Grace and Mochi): 6 OK, 1 S3 (H15 has no hands)

| Ad time | Shot | Source clip | Finding | Sev | Fix |
|---|---|---|---|---|---|
| H01 0.0–2.0 | B1A | 01_K10-B1A-v1 | Two hands hold the small gift box by its sides, thumbs on top. OK. | OK | — |
| 2.0–4.85 | B2 | 02_K10-B2-t3-v1 @0.81x | Wide shot; hands open the box flaps. OK. | OK | — |
| 4.85–7.45 | B3 | 03_K10-B3-t4-v1 @0.8x | Back of the hand flat on the box flap, gold band on the ring finger. Anatomy OK. No ring rule exists for K10 (info only). | OK | — |
| 7.45–10.7 | B4 | 04_K10-B4-t4-v1 @0.8x | Grace holds the box by its edge. OK. | OK | — |
| 10.7–15.25 | B5 | K10-B5-r2v-v1 | The ornament **lies flat** on an open, palm-up hand in a top-down shot. 4 fingers and a thumb are visible around it, the thumb is on the correct side, and no fingers cover the faces or names. This is the acceptable "resting on the palm" grip, not the K13 pose. | OK | — |
| 15.25–18.5 | B6 | K10-B6-r2v-v2 @0.8x | Grace releases the cord. OK, but the blend retime ghosts her hand as it withdraws (15.8–16.2). | S3 | $0: non-blend `interp` on B6. |
| 18.5–22.5 | B7 | K10-B7-r2v-v1 @0.8x | Embrace: her arm wraps his back and his hands rest on her waist and back. Arm count and continuity plausible. | OK | — |

## K13 (Biscuit). B3 is excluded (being re-taken). 4 OK, 1 S2; H17 has no hands.

| Ad time | Shot | Source clip | Finding | Sev | Fix |
|---|---|---|---|---|---|
| H16 0.0–2.0 | 1A | 01_1A-v1 | Mom dangles the ornament pinched by the tab, bare-handed (no ring). Lily cups the collar in both hands. Natural. | OK | — |
| 2.0–4.95 | B2 | K13-B2-r2v-v3 | Lily holds the collar and Mom's hands rest on her shoulder and knee. Mom is bare-handed. OK. | OK | — |
| 14.65–15.8 | B5 | K13-B5-r2v-v2 @0.8x | The kids' two hands release the ornament at the cord. OK. | OK | — |
| 15.9–16.6 | B5 | same | As the hands pull back, the blend retime gives both hands **dark "smoky" double-exposure halos** around the fingers (16.0, 16.4). The source frames are clean. | S2 | $0: non-blend `interp` on B5, or 1.0x. |
| 18.15–22.5 | B6 | K13-B6-r2v-v3 | The kids kneel at the bed and Mom hugs both, bare-handed. The ornament hangs on the tree. OK. | OK | — |

---

## Totals

- **Hand moments checked:** 32 (excludes K13 B3 and the hookless arms K04 H35, K06 H46/H50 and K13 H17).
- **OK:** 24.
- **S1:** 1. K04 B5b, ad 18.95–22.5: the ornament floats upright above Grandpa's flat palm.
- **S2:** 3. K04 H33 (0.0–0.9, fingers over Olivia's face in the hook), K04 B5a (18.2–18.7, translucent hand from the blend retime), K13 B5 (15.9–16.6, smoky hand halos from the blend retime).
- **S3:** 4. K01 B6b tail ghost, K02 B2 ghost, K02 B5a fingers over the "6", K10 B6 ghost.
- **Re-take cost to clear every S1 and S2:** ≈ **$0.80** (K04 B5b only). Every S2 is a $0 edit fix (window shift or `interp`), or $0 if the owner instead accepts ending K04 on B5a.
- **Re-check after the fixes:** rerun this hand check on K04 B5b (new take) and on every segment whose `interp` changed (repeat-frame stutter). Under the 07 rule, also rerun all T and I items on the rebuilt files.
