# MJ4U-003-K21 · asset plan and budget (O4) · role 05, 2026-11-29

Planning pass: nothing below has been generated. Prices are the owner stack in `05-BRIEF-FOR-VISUAL-DIRECTORS.md`: stills $0.09/image · main video route $0.04/s at 768p · second route $0.038/s · last resort $0.156/s. Every K21 clip is planned on the **main route** (route lock: one route per ad).

## 1 · Per shot: reuse vs new, source, takes

| shot | source_type | reuse / new | image first frames (takes) | video (generate s × takes) | notes |
|---|---|---|---|---|---|
| A1 (arm A) | GEN-VIDEO from first frame + product refs | new | 3 | 4 s × 3 | frame 1; 03 holds (outline by 1.0 s, hedge only, her window) |
| A2 (arm A) | GEN-VIDEO | new | 2 | 4 s × 3 | |
| B1 (arm B) | GEN-VIDEO | new | 3 | 4 s × 3 | frame 1 |
| B2 (arm B) | GEN-VIDEO | new | 2 | 4 s × 3 | |
| S2 | GEN-VIDEO | new | 3 | 5 s × 3 | shared body |
| S3 | GEN-VIDEO | new | 3 | 4 s × 3 | two faces + a hand to the mouth |
| S4 | STILL+MOVE, real artwork | **reuse** `designs/K21.png` | 0 | 0 | move built by 06 at native resolution (shotlist §S4) |
| S5a | STILL+MOVE, generated still | new | 3 (the still itself) | 0 | memory, past grade, move in the edit |
| S5b | GEN-VIDEO | new | 3 | 5 s × 3 | product motion kept small (panel pressed to the glass) |
| S6 | GEN-VIDEO | new | 3 | 6 s × 3 | peak |
| S7 end card | STILL+MOVE, real artwork | **reuse** `designs/K21.png` + the round's shared end-card build | 0 | 0 | 06, round asset |
| Thumbnail | frame of S4 + caption K3 | reuse | 0 | 0 | 06 exports |

Phase-1 assets reused: **none** (logged in `refs/REFS-PLAN.md` §1). Byte-identical reuse inside the test: the whole body S2–S7 is the same file in both ads (E13), and S4/S7 use the same export (E9).
Video generated per full take set: 4+4+4+4+5+4+5+6 = **36 s**. Edit seconds used from generated video: 2.4+2.6+2.4+2.6+2.8+2.1+2.9+3.7 = 21.5 s.

## 2 · Cost (USD)

| Line | Count | Unit | Planned (max, with reserves) | Expected (fewer retakes) |
|---|---|---|---|---|
| **GATE B references** (C1 v1–3, C2 v1–3, Bailey ×2, product ¾L/¾R, scale plates PS1/PS2 = 11) + 4 reserve | 15 images | $0.09 | **$1.35** | $0.99 |
| Post-Gate-B refs: C1 v4–8, C2 v4–8, locations L1–L3 (13) + 3 reserve | 16 images | $0.09 | $1.44 | $1.17 |
| Image first frames (8 video shots) | 22 images | $0.09 | $1.98 | $1.44 (16) |
| Memory still S5a | 3 images | $0.09 | $0.27 | $0.18 (2) |
| Video, main route, 768p | 36 s × 3 takes = 108 s | $0.04/s | $4.32 | $3.02 (≈2.1 takes avg) |
| Name-free product ref REF-P0nf (made locally) | 1 | $0 | $0 | $0 |
| Extra-reference surcharge | each video call ≤5 inputs (first frame + ≤4 refs) | — | $0 | $0 |
| **K21 production total** | | | **$9.36** | **$6.80** |
| of which Gate B (separate line) | | | $1.35 | $0.99 |
| of which after Gate B | | | $8.01 | $5.81 |

**Share of the $80 production cap: $9.36 max = 11.7 % ($6.80 expected = 8.5 %).** Inside the ≈$10-per-concept target, retakes included. Six concepts at this level plus two route pairs (below) fit under $80 with ≈$10 to spare, but only if the other concepts land near $10 too (Producer sums the six plans).

**If K21 is picked for a route pair** (re-render one ad on Seedance 2.0 Fast, last-resort price $0.156/s): one arm's 6 clips = 4+4+5+4+5+6 = 28 s → **$4.37 per take set**; with one retake on the two riskiest clips (S3, S6) ≈ $5.93. Higher than the Gate 0 estimate of ≈$4 per pair. The same first frames are reused, so no extra image cost.

**Fallback costs if a shot fails its takes:** one more first frame + one more take ≈ $0.09 + $0.16–0.24. A whole-ad move to the second route (if the main route cannot hold A1/A2/S5b) costs about the same per second ($0.038/s) but means re-running all 8 clips: ≈$1.37 per take set.

## 3 · Order of work (after this plan is approved)
1. **Gate B build:** make REF-P0nf locally (name letters filled black, $0) → C1 v1–3 (white man ≈70) and C2 v1–3 (Black woman ≈40) → Bailey (a)(b) → product ¾L/¾R → PS2 (window) → PS1 (needs C1's hands) → contact sheet → **07 shot mode → owner sign-off.**
2. Views 4–8 for C1 and C2, then L1 → L2 → L3 (each taking L1 as the location reference).
3. First frames, **A1, A2 and S5b first** (the hardest product-motion shots; Producer Q2), then S2, S3, S6, B1, B2, each to 07 with the scale measured against its anchor **before** any video.
4. S5a memory still → 07.
5. Video drafts on the main route, **A1, A2, S5b first**: if they fail there, stop and move the whole ad to the second route (route lock, Producer 2026-11-29) before drafting the rest. Then 3 takes per shot at 768p, each judged on ≥5 full-res frames (§2.7) with the usable in/out window marked; scale measured across the window (LESSONS 2).
6. 07 shot mode (Gate C) → handoff to 06: accepted clips named by shot_id, verified windows, S4 move parameters, thumbnail spec, known risks.
7. **Show the owner the first full K21 rough cut before any other concept fans out on the same method** (LESSONS 5; Producer's call across the six).
