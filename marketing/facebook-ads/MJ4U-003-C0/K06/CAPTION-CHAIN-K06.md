# K06 caption chain (2026-12-04)

Role 04 audit of K06 "Bear's collar on the hook" against `research/reference/script-method.md` R7b (one causal chain; every link is "therefore" or "but"; early cards name the feeling or want; the ending pays it) and the caption-over-shot rule (each card plays over the shot that shows it, never over a face or the panel). Model: `CAPTION-CHAIN-REVIEW-2026-12-04.md` (K01, K03, K11, K21) and K09.

Status: **proposed, built into the cut for the owner to judge.** Hooks verbatim (tested variable, H1).

## Old set (recipe `plenx-build/plenx-recipe-35s.json` before 2026-12-04)

Arm A "He noticed Mom never took / Bear's collar off its hook." / Arm B "Mom always kept Bear's / collar on its hook." (0.2-6.6) **[and then]** (S2b Bear's photo, no card) **[and then]** "Her son picked Bear's / breed from over 100," (S3) **[same sentence]** "and added Bear's / name for Mom." (S4) **[and then]** "Mom finally took / the collar down," (S5a) **[same sentence]** "and held it up / to Bear's suncatcher." (S5b) **[and then]** "They hung Bear's / suncatcher by the collar." (S5c) -> wordless S5d.

**Verdict: FAIL.**
- No card names the feeling: why she never takes the collar down (she cannot let Bear go) is only implied by the hook, so "Her son picked..." has no reason (a cold reader asks "why?").
- "Mom finally took the collar down" has no cause: nothing says it is seeing Bear's breed and name that lets her.
- The last card is "and then": hanging the panel pays nothing, because nothing was wanted in words.

## Proposed set (built into the cut)

Times are on the new 35 s timeline (`camera-plan.md`). Pace rules (README §2a): ≤2.5 w/s, on screen ≥0.5 s + 0.33 s/word and ≥1.5 s, ≤8 words, ≤2 lines, gaps 0 or ≥0.5 s. Widths checked by the builder at 76 px against 950 px.

| # | Shot under it (what it shows) | On-off (s) | Card (`/` = line break) | Words | On screen | Min |
|---|---|---|---|---|---|---|
| H-A | Hook + S2a (son by the collar; Mom's fingers on it) | 0.2-6.6 | He noticed Mom never took / Bear's collar off its hook. (verbatim, 70 px) | 10 | 6.4 | 3.8 |
| H-B | Hook + S2a | 0.2-6.6 | Mom always kept Bear's / collar on its hook. (verbatim) | 8 | 6.4 | 3.1 |
| 1 | S2b (Bear's photo on the fridge) | 6.6-9.4 | She still couldn't / let Bear go. | 6 | 2.8 | 2.5 |
| 2 | S3 (son holds the panel he chose) | 9.4-13.6 | So her son picked Bear's / breed from over 100, | 8 | 4.2 | 3.1 |
| 3 | S4 (real artwork, "Bear") | 13.6-17.4 | and added Bear's name / just for Mom. | 7 | 3.8 | 2.8 |
| 4 | S5a (Mom lifts the collar off the hook) | 17.4-21.4 | Seeing Bear, Mom finally / took the collar down, | 8 | 4.0 | 3.1 |
| 5 | S5b (collar held up beside the panel) | 21.4-25.0 | and held it up / to Bear's suncatcher. | 7 | 3.6 | 2.8 |
| 6 | S5c (he hangs it on the door glass, collar beside) | 25.0-28.6 | So they hung it / right by Bear's collar, | 8 | 3.6 | 3.1 |
| 7 | S5d (she leans on him under the hung panel) | 29.1-32.3 | where Mom sees Bear / every single day. | 7 | 3.2 | 2.8 |

Body 51 words + hook (A 61, B 59 total; cap 77 at 35 s). Gap 28.6-29.1 = 0.5 s (E61).

Chain, with connectors:
Arm A "He noticed Mom never took Bear's collar off its hook." / Arm B "Mom always kept Bear's collar on its hook."
**[because -> written as the feeling, read as therefore]** "She still couldn't let Bear go."
**[therefore]** "So her son picked Bear's breed from over 100,"
**[same sentence]** "and added Bear's name just for Mom."
**[therefore]** "Seeing Bear, Mom finally took the collar down,"
**[same sentence]** "and held it up to Bear's suncatcher."
**[therefore]** "So they hung it right by Bear's collar,"
**[same sentence]** "where Mom sees Bear every single day." -> end card.

Why: card 1 names the feeling behind the hook (she can't let go); card 2's "So" gives the son's act a reason; card 4's "Seeing Bear" is the cause of her finally taking it down (the turn); the last sentence pays card 1: she keeps Bear, now beside the collar, every day. "Finally" marks the change.

Pronouns: "She" (1) = Mom, named in both hooks · "her son" (2) = C2, on screen · "it" (5) = the collar, named in 4 · "they" (6) = Mom and son, both on screen hanging it · "it" (6) = the suncatcher, named in 5 · Bear by name only, never "he/him" (the son is "he" in arm A). Facts: F1 suncatcher, F7-F9 breed and name, "from over 100" kept from the approved script (F8).

## Options for the owner
- **Wordless peak** (old script flag 10): drop card 7 and end card 6 with a full stop ("So they hung it / right by Bear's collar."). The want is then paid by picture only.
- Card 1 alternative if "let Bear go" reads too heavy: "She still missed Bear / every single day." (then card 7 becomes "so Bear is back / beside his collar.").
