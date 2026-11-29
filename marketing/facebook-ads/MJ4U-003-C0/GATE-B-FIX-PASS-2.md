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

**Chain wording for held or standing panels (lesson):** every free-text chain description went wrong (necklace, bottom corners, four ends). Use: "its short black chain hangs from its two top corner holes in one small loose loop just above the panel's top edge; nothing else touches the hands or the neck."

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
