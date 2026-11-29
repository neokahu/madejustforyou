# Gate B fix pass 2 (after the 07 re-checks, 2026-11-29)

The 07 verdicts are in `<K>/qa/GATE-B-07.md`, under "Re-check 2026-11-29". The scale method works: rebuilt plates now measure inside the band except K03 window, K21 window and K09 hands. What remains is mostly chains, hair and clothing.

**Accepted so far:**
- door plates: K01 SP1-door, K06 SP2-door (ghost cup removed after the re-check: only the pane region is pasted back into L1)
- window and sill plates: K09 SCALE-window-sd, K11 SCALE-SILL-sd
- angle views: K03 P-34R (grey-start orbit 1.2 s)
- people fixes: K11 C1-V3-studs, K11 C2-V3b
- K21 D1-B (buckle colour note)

## Open defects → fix

| # | Concept · file | Defect | Fix |
|---|---|---|---|
| 1 | K01 C1-V1-ear | the edit changed her right side; her left ear is still covered | re-edit, naming the **viewer-right side of the image** ("the ear on the right side of the picture") |
| 2 | K01 SP2-hands | mock-neck sweater; left ear covered; chain round the neck | new empty-hands scene from C1-V2/V3 (crewneck, ear tucked) + box; chain wording below |
| 3 | K01 SP3-bowl | chain fixed at the bottom corners | re-place with the chain wording below (or no chain visible) |
| 4 | K03 P-SP2-window | the generated window is tiny next to the mug; the panel is 60% of the sash | new empty window scene where a 30 in window and a 9.5 cm mug agree, then tight-crop placement |
| 5 | K03 P-SP1 (hands) | missing; blocks both hooks | build from K03 Mom (C1) empty hands + box |
| 6 | K06 SP1-hands | chain taut past his beard (reads as a necklace) | re-place with the chain wording below |
| 7 | K09 SCALE-hands-sd | ~7.9 in (Seedream overshot the box ×1.3) | re-place with the box drawn ×0.8 to offset |
| 8 | K09 P-34L | screws and metal rim are in the whole orbit clip | new orbit from a plain grey front (K03 method) |
| 9 | K11 P-34R | pinholes are in the whole test clip | new orbit from a plain grey front |
| 10 | K11 C1-V2-studs | beaded stud, not V1's smooth dome | edit again: "smooth polished plain gold dome stud, no texture" |
| 11 | K21 PS2-window-sd | ~12.5 in (the 311 px box was ignored) | tight-crop placement (box ≈50% of the crop width) |
| 12 | K21 PS1-hands-sd | 4 chain ends; a grey strand on the hand | re-place with the chain wording below |

**Chain wording for held or standing panels (owner rule 2026-11-29, replaces the old "loop above the edge" wording):** when a person holds the panel, or it stands on a surface, the chain **falls down under its own weight**. It never stands up or forms a loop above the panel, as if the panel were hanging. Use: "its black chain hangs loose from its two top corner holes and falls down behind the panel under its own weight, out of sight; no part of the chain rises above the panel's top edge". A chain that rises to a cup or hook belongs only in a hanging (window or door) shot.

Then 07 re-checks only these files, and Gate B goes to the owner.

## Progress (2026-11-29, late)
Done, waiting for the 07 re-check (new files in `<K>/refs/`):
- #1 K01 `C1-V1-ear2.png`: the ear on the image's right is tucked
- #3 K01 `SP3-bowl-v2.png`: chain loop at the top; the panel may now be small next to the bowl
- #6 K06 `SP1-hands-v2.png`: chain loop
- #10 K11 `C1-V2b.png`: a fresh ¾-left view with small plain studs (the stud edit `C1-V2-studs2` was rejected: it turned her to face front)
- #11 K21 `PS2-window-sd2.png`: tight crop, ≈30% of the pane
- #12 K21 `PS1-hands-v2.png`: chain loop

Still open:
- #2 K01 hands plate: a new empty-hands scene from C1-V2/V3 (crewneck, ear tucked)
- #4 K03 window: a new empty scene where the window and the mug agree
- #5 K03 hands plate: new
- #7 K09 hands: needs a **clean** empty-hands scene (`SCALE-hands-sd2` rejected: the ghost of the old panel became a clear sheet)
- #8 K09 left orbit and #9 K11 right orbit: new orbits from plain grey fronts (K03 method: an NBP grey front, then a Mini orbit)

**Lesson:** an empty scene made by removing a product can leave a ghost, and Seedream then turns the ghost into an object. Check every empty scene at full resolution for ghosts before placing.

## Progress (2026-11-29, session 2): all 12 built, waiting for the 07 re-check
New files in `<K>/refs/` (older takes moved to `_rejected/`; sheets rebuilt):
- #2 K01 `SP2-hands-v3.png`: new pose, the panel stands on her **cupped palms** (crewneck, ear tucked, bare fingers). Box 515 px wide (8 in: midpoint of 1.45 face widths and 2.4 palm widths), crop method, pasted back with a feather.
- #4 K03 `P-SP2-window-v3.png`: a new empty window (NBP), suction cup cloned out locally and the box set low in the lower pane; Seedream adds the cup at the chain's apex. Mug 169 px = 9.5 cm → 17.8 px/cm; panel box 347 × 292 px (8 in, −4 % for glass depth). **Flag:** by the mug, the sash is ≈24 in and the outer frame ≈27 in, not 30 in. The panel is ≈33 % of the sash (plan band 21–32 % on a 30 in sash) and ≈28 % of the outer frame. It is right against the mug and the chain.
- #5 K03 `P-SP1-hands.png`: cupped palms, gold band on the left ring finger visible below the panel. Box 640 px wide. **Note:** the chain rises as two short legs, not a loop.
- #7 K09 `SCALE-hands-v3.png`: the old empty-hands scene with the ghost **repainted locally** (plain wall fit, $0), then 300 px of wall cut from between the hands so the hands agree with a 6 in panel, true-size box 864 px (no ×0.8 offset). My estimate ≈6.7 in.
- #8 K09 `P-34L.png` (from `P-34L-orbit-grey.mp4` at 1.5 s) and #9 K11 `P-34R.png` (from `P-34R-orbit-grey.mp4` at 2.4 s): grey fronts `P-FRONT-grey.png`, then Mini orbits. No screws, rim or pinholes. Run with `ACK-SHOTS` (one-move utility clip, per the routing table).

Rejected this pass: `K01/_rejected/K01-SP2-misrouted.png` (my shell bug sent the K03 wording to the K01 scene, and it added a ring). Board-in-hands scenes `_build/*-hands-board*.png` were not used (see lesson 2).

**Lessons:**
1. A ghost on a **plain wall** can be repainted locally for free (fit the wall gradient, repaint the space between the hands). On a busy background, generate a fresh scene instead.
2. **In-hand plates: use cupped palms, not a two-sided grip.** With a grip on the left and right edges, the hand spacing sets the panel width, and NBP always spaces the hands for an oversized object (a blank board came out ≈2.4 face widths). An NBP edit shortened the board but did not move the hands. With cupped palms the hands span ≈17 cm, which fits a 6 or 8 in panel whatever NBP prefers.
3. In zsh arrays start at 1: `${U[0]}` is empty. Write URLs into the JSON with Python, never via shell arrays.

Spend this pass: ≈$1.58 (MJ4U-003 total today $14.03).


## Fix pass 3 (2026-11-29, after the 07 re-check 2 and the owner's chain rule)
**Owner:** "when people hold it, the chain should fall down, not be held up like it is hanging; it looks unnatural." Every held or standing plate was redone with the falling-chain wording (re-placed on the same measured boxes, so scale is unchanged):
- K01 `SP2-hands-v4.png`, K01 `SP3-bowl-v3.png` (chain falls down the panel's side onto the floor), K03 `P-SP1-hands-v2.png`, K21 `PS1-hands-v3.png`
- K06 `SP1-hands-v6.png`: new **cupped-palms** scene. The old pose, with one hand on the top edge, put the chain round his neck twice, then on his hand.
- K09 `SCALE-hands-v3.png`: the floating chain V was repainted off the plain wall ($0). A short link shows in each hole.

**Still open:**
- K01 ear: three Nano Banana Pro edits failed to tuck the ear on the right of the picture while her head is lowered. A crop edit tucked it, but restyled the hair and left seams. Needs an owner decision.
- K03 window: the owner's ruling on the anchor (07 S2: the panel is 34 % of a ≈24 in sash, but right by the mug and the chain).

**Lesson:** a hand resting on the panel's top edge invites the generator to route the chain upward (to the neck or the hand). Cupped palms put the chain behind the panel every time (3 of 3).

## After 07 re-check 3 (2026-11-29)
- K01 `SP2-hands-v4.png`: removed a silver arc on her left ring finger that read as a ring (local, $0).
- K01 `SP3-bowl-v4.png`: re-placed. The chain now falls straight down behind the panel (v3's chain ran across the floor, ≈2× its real length).
- K09 `SCALE-hands-v4.png`: re-placed on the same box with the falling-chain wording. The chain hangs loose below the panel behind his hands. Hand-painting the cut chain stubs off the tabs failed: the tab outline is not a simple circle. A $0.07 re-place is cheaper than repairing it by hand.

## Owner rulings and Gate B result (2026-11-29)
Rulings, after 07 re-check 4:
1. **K01 ear:** accept `SP2-hands-v4` as is. It is a scale reference, and the tucked ear shows in her views 1–3.
2. **K03 window:** accept the mug and chain anchor for `P-SP2-window-v3` (7.7 in by the mug, 11.3 in by the chain). The drawn window is ≈24 in wide; the sash band is waived.
3. **Chain length:** a chain that falls naturally passes, even if its visible strands add up to more than 11.8 in (K01 `SP3-bowl-v4`, K09 `SCALE-hands-v4`).
4. **Tab ring:** a jump ring or a few links resting on or draped over a tab is fine. Only chain standing up or looping in mid-air above the panel fails. K09 v4's rings arc over the edge and drop behind it, so they pass.

**Gate B: all six concepts pass** (K01, K03, K06, K09, K11, K21), with these rulings applied to 07's open S2s. Current sheets: `products/.../MJ4U-003-C0/<K>/refs/GATE-B-sheet.jpg`.
**Next:** Gate C prep (views 4–8 and first frames). Every held or standing product prompt uses the falling-chain wording, and in-hand shots use cupped palms or a grip with no hand on the top edge.
