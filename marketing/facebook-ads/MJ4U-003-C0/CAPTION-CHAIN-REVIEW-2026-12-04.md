# Caption chain review, MJ4U-003 C0 (2026-12-04)

Role 04 (script editor). Trigger: owner feedback on K01 (2026-12-04): "Their boy Sam still walks around Maple spot, then So they hung a suncatcher right above it. I dont see any connection there. Like he miss it or sad or whatever. The caption need to connected to each other, and connected to whole storyline." Rule applied: `research/reference/script-method.md` **R7b** (captions are one causal chain; every link is "therefore" or "but", never "and then"; early cards name the feeling or want and its reason; the ending pays it off).

Scope: K01 rewrite; audit of K03, K11, K21 (both arms). K09 untouched (owner-approved). No recipe edited, nothing built.

Constraints held on every proposed card:
- **Picture locked.** Words change; card on/off times move only inside the shots they already sit on. Each card plays over the shot that shows what it says (checked against fresh frame sheets cut from `products/.../gatec/cuts/*-plenx-35s.mp4`).
- **Hooks verbatim** (H1: the hook card is the tested variable of each arm; changing it voids the pre-registration). The body has to connect to the hook as it is.
- **Pace and layout** (README §2a): ≤2.5 w/s, ≤17 chars/s, on screen ≥0.5 s + 0.33 s per word and ≥1.5 s, ≤8 words, ≤2 lines. Line widths measured with Arial Bold 76 px + 20 px outline against the 950 px safe width (same method as `capcheck.py`). Every proposed card passes; numbers in the tables.
- **Facts:** only the closed list (F1 suncatcher, F7-F9 breed and name per dog). No projected light, no glass, no price. "Caught the sun" / "lit up" describe sun coming through the panel (F3), not a projection.
- **Characters, never the viewer.** Pronouns checked against who is on screen.

How to read the chains: each card is in quotes; the hidden link to the next card is in brackets. `[therefore]` = consequence, `[but]` = obstacle or turn, `[and then]` / `[because]` = a broken link under R7b. A colon or comma that carries one sentence across two cards is marked `[same sentence]`.

---

## 1. K01 "Maple's patch of sun" (arm B only; arm A dropped)

Shots (from `K01/camera-plan.md` and the cut): HB 0-4.0 Mom's hands hold the panel up in the sun · 2a 4.0-8.6 dim kitchen, Sam walks toward the sun patch, stops short over Maple's memory and the bowl, looks down, turns away; Mom watches, hand at her chin · 2b 8.6-10.6 the bowl in the sun, Maple's photo on the shelf · 3 10.6-15.2 they hang it together on the door glass · 4 15.2-20.4 real artwork, Golden Retriever + "Maple" · 5a 20.4-25.25 next morning, Sam sits on the floor in the sun under the panel, looking up; Mom at the counter · 5b 25.25-32.5 both sit in the sun with mugs, smiling up at the panel · end card.

### Current chain (recipe `K01/plenx-build/plenx-recipe-35s.json`)

"Mom held it up in Maple's sun." **[and then]** "Their boy Sam still walks around Maple's spot." **[and then]** "So they hung a suncatcher right above it." **[and then]** "Mom chose the breed and added Maple's name." **[and then]** "Next morning, Sam sat where Maple slept." **[and then]** "Mom sat down beside him in Maple's sun."

**Verdict: FAIL.** The owner's break is real: card 2 states a behavior with no feeling (why does he walk around it?), and card 3 says "So" but nothing before it gives a reason to hang a suncatcher: no one wants anything. Card 4 is backstory ("and"), and card 5 has no cause (why does Sam sit there now?). Card 6 reads as "and then" because the want it should pay was never stated.

### What the chain has to carry

Feeling + reason: Sam misses Maple, so he cannot step into her spot (2a shows exactly this: he stops short, looks down, turns away). Want: Mom wants him back in Maple's sun (2a, Mom watching; 2b, the sun spot). Therefore they hang it above the spot (3). Therefore Maple is "back" in her sun, breed and name (4). Therefore Sam finally sits there (5a). Therefore Mom joins him: the want is paid in the same words it was asked in (5b).

### Recommended set (R)

| # | Shot under it | On-off (s) | Card (`/` = line break) | Words | On screen | w/s | cps | Min | Widest line px |
|---|---|---|---|---|---|---|---|---|---|
| H | HB | 0.2-4.0 | Mom held it up / in Maple's sun. (verbatim) | 7 | 3.8 | 1.84 | 7.9 | 2.81 | 558 |
| 1 | 2a (walk, stop, turn away) | 4.2-7.5 | Missing Maple, Sam still / avoided the sunny spot. | 8 | 3.3 | 2.42 | 14.5 | 3.14 | 890 |
| 2 | 2a end (Mom watching) + 2b (the spot) | 7.5-10.4 | Mom wanted him back / in Maple's sun. | 7 | 2.9 | 2.41 | 12.1 | 2.81 | 827 |
| 3 | 3 (hanging) | 10.8-15.1 | So they hung the / suncatcher right above it. | 8 | 4.3 | 1.86 | 10.0 | 3.14 | 939 |
| 4 | 4 (artwork, name) | 15.4-20.2 | Maple's breed and name / caught the sun again. | 8 | 4.8 | 1.67 | 9.2 | 3.14 | 895 |
| 5 | 5a (Sam on the floor, morning) | 20.7-25.1 | By morning, Sam finally / sat where Maple slept. | 8 | 4.4 | 1.82 | 10.5 | 3.14 | 883 |
| 6 | 5b (both in the sun) | 26.5-31.8 | So Mom joined him / in Maple's sun. | 7 | 5.3 | 1.32 | 6.2 | 2.81 | 714 |

53 caption words (cap 77 at 35 s; guide 49-63). Card 6 keeps its forced LOWER zone and 26.5 s start.

Chain: "Mom held it up in Maple's sun." **[but]** "Missing Maple, Sam still avoided the sunny spot." **[therefore]** "Mom wanted him back in Maple's sun." **[therefore]** "So they hung the suncatcher right above it." **[therefore]** "Maple's breed and name caught the sun again." **[therefore]** "By morning, Sam finally sat where Maple slept." **[therefore]** "So Mom joined him in Maple's sun."

Read as one paragraph, no "why?" is left open: the feeling (missing Maple) and its sign (avoiding the spot) come first, the want is stated, every action answers the card before it, and the last card pays the want in its own words ("in Maple's sun" appears in the hook, the want and the payoff).

Pronouns: "him" (2) = Sam, named in 1 · "they" (3) = Mom + Sam, both hanging it on screen · "it" (3) = Maple's sun, from 2 · "him" (6) = Sam. No pronoun points at Maple; no she/her for Mom (K01 cast rule). Facts: "suncatcher" F1, "breed and name" F7-F9.

### Alternative 1 (keeps "Mom chose", Mom-led)

| # | On-off | Card | Words | On screen | Widest px |
|---|---|---|---|---|---|
| H | 0.2-4.0 | Mom held it up / in Maple's sun. | 7 | 3.8 | 558 |
| 1 | 4.2-7.4 | Since losing Maple, Sam / avoided Maple's spot. | 7 | 3.2 | 903 |
| 2 | 7.4-10.4 | Mom wanted Maple close / to him again. | 7 | 3.0 | 927 |
| 3 | 10.8-15.1 | So they hung it / right above the spot, | 8 | 4.3 | 762 |
| 4 | 15.4-20.2 | with the breed Mom / chose and Maple's name. | 8 | 4.8 | 928 |
| 5 | 20.7-25.1 | Next morning, Sam sat / where Maple slept. | 7 | 4.4 | 841 |
| 6 | 26.5-31.8 | So Mom sat beside him / in Maple's sun. | 8 | 5.3 | 861 |

52 words. Chain: hook **[but]** 1 **[therefore]** 2 **[therefore]** 3 **[same sentence]** 4 **[therefore]** 5 **[therefore]** 6. All cards pass pace and width.

### Alternative 2 (closest to the current words, Sam-led)

| # | On-off | Card | Words | On screen | Widest px |
|---|---|---|---|---|---|
| H | 0.2-4.0 | Mom held it up / in Maple's sun. | 7 | 3.8 | 558 |
| 1 | 4.2-7.0 | Their boy Sam still / missed Maple. | 6 | 2.8 | 693 |
| 2 | 7.0-10.4 | He couldn't even step / into Maple's sun. | 7 | 3.4 | 797 |
| 3 | 10.8-15.1 | So they gave Maple's sun / back to Maple: | 8 | 4.3 | 936 |
| 4 | 15.4-20.2 | the breed Mom chose / and Maple's own name. | 8 | 4.8 | 861 |
| 5 | 20.7-25.1 | Next morning, Sam sat / where Maple slept. | 7 | 4.4 | 841 |
| 6 | 26.5-31.8 | So Mom sat beside him / in Maple's sun. | 8 | 5.3 | 861 |

51 words. Chain: hook **[but]** 1 **[therefore]** 2 **[therefore]** 3 **[same sentence]** 4 **[therefore]** 5 **[therefore]** 6.

### Why R

1. **It is the only set that states the want in words and pays it back in the same words** ("Mom wanted him back in Maple's sun" -> "So Mom joined him in Maple's sun"). That is the exact gap the owner named: card 3 now has a reason.
2. **Card 4 does story work, not just proof.** "Maple's breed and name caught the sun again" is why Sam can sit there next morning (Maple is back in her sun). In Alt 1 and Alt 2 the personalization card is a relative clause, so the step from it to "Sam sat" is weaker.
3. **"Finally"** marks the change Sam goes through; without it, card 5 can read as "and then".
4. Costs: it drops who chose the breed (Alt 1 keeps "the breed Mom chose") and drops "Their boy" (Alt 2 keeps it; the old script used it so Sam could not read as a second dog; here the boy is on screen when his name appears, so the risk is low). Alt 2's "So they gave Maple's sun back to Maple" is the most poetic line but the least literal; a cold reader may not decode it at 2.4 w/s.

---

## 2. K03 "Every dog they ever had" (arms A and B)

Shots: 1A unwrap with the son / 1B Mom laughs through tears with the panel · S2 Mom and Dad on the sofa with it · B3 the couple from behind at the old back window, the old yard, Mom holding the panel · B4 Mom and Dad with the panel, the kids behind · B4b four old snapshots · B5 the four names (real artwork) · B6a Dad hangs it in the new window, family below · B6b hung panel, taped boxes below · B6c peak, all four under it, wordless.

### Current chain

Arm A: "Mom and Dad's new window holds every family dog." **[and then]** "All four dogs they lost grew up there." ... Arm B: "She's holding every dog they ever had." **[and then]** "All four dogs they lost grew up there." **[and then]** "Their kids picked each breed and name:" **[same sentence]** "Lady, Buster, Rosie and Finn." **[therefore, implied]** "Dad hung it in the new window first," **[same sentence]** "before a single box was unpacked."

**Verdict: FAIL** (both arms), at the first body card and the link after it.
- Card 1 states a fact, not a feeling: no one is sad to leave, so the reader asks "why does it matter that they grew up there?". In arm A, "there" follows "new window", so it points at the wrong place until the picture corrects it.
- Card 1 -> card 2 is "and then": nothing says why the kids picked anything.
- The end works: hanging it first, before a single box, pays a feeling, but only once the feeling exists.

### Fixed set (body, shared by both arms; hooks verbatim)

| # | Shot | On-off | Card | Words | On screen | w/s | cps | Widest px |
|---|---|---|---|---|---|---|---|---|
| 1 | B3 (the old yard) | 5.4-9.2 | Leaving their dogs' yard / was the hardest part. | 8 | 3.8 | 2.11 | 12.1 | 890 |
| 2 | B4 + B4b (kids, snapshots) | 9.2-14.8 | So their kids picked / each breed and name: | 8 | 5.6 | 1.43 | 7.3 | 818 |
| 3 | B5 (names) | 14.8-19.0 | Lady, Buster, / Rosie and Finn. (unchanged) | 5 | 4.2 | 1.19 | 6.9 | 582 |
| 4 | B6a (Dad hangs it) | 19.0-23.2 | Dad hung them in / the new window first, | 8 | 4.2 | 1.90 | 9.0 | 784 |
| 5 | B6b (hung, boxes) | 23.2-27.6 | before a single box / was unpacked. (unchanged) | 6 | 4.4 | 1.36 | 7.5 | 708 |

Body 35 words (+ hook). Times unchanged.

Chain: Arm A "Mom and Dad's new window holds every family dog." / Arm B "She's holding every dog they ever had." **[but]** "Leaving their dogs' yard was the hardest part." **[therefore]** "So their kids picked each breed and name:" **[same sentence]** "Lady, Buster, Rosie and Finn." **[therefore]** "Dad hung them in the new window first," **[same sentence]** "before a single box was unpacked." -> wordless peak.

Changes: card 1 names the hurt and its reason; card 2 gains "So"; card 4 "it" -> "them" (the four dogs just named), so the ending reads as the dogs moving in first, which pays card 1. Cost: "four dogs they lost" goes; the hook ("every dog they ever had") plus the names carry it.

---

## 3. K11 "Daisy's spot" (arms A and B)

Shots: HA1 the real artwork, name first (A) / HB1 the window at dawn, cushion, the first sun, + HB2 the name (B) · B2 pre-dawn, Ruth sets Daisy's empty bowl by the cushion, her husband at the table looks up · B3 Ruth's hand on the cushion, the sun arrives through the panel, she looks up and smiles · B4 the panel in the sunlit window, Ruth looking up at it · B5a her husband beside her, hand on her shoulder, then his arm round her · B6 from behind, they stand at the window together, he kisses her head.

### Current chain

Arm A "Only one Daisy ever slept on this windowsill." / Arm B "Daisy's spot caught the sun again this morning." **[and then]** "Ruth and her husband kept Daisy's cushion." **[and then]** "The sun came through Daisy's suncatcher." **[and then / because]** "They had chosen Daisy's breed and name." **[and then]** "Her husband stood beside her," **[same sentence]** "and now they share Daisy's sunny spot."

**Verdict: FAIL.** No card names a feeling (keeping a cushion is a fact; the grief in B2 is only in the picture). Every link is "and then", and card 3 is backstory (why the panel has her name), which runs time backwards. The last card "now they share Daisy's sunny spot" has nothing to pay because nothing was wanted or missing in the words.

### Fixed set (body, shared; hooks verbatim)

| # | Shot | On-off | Card | Words | On screen | w/s | cps | Widest px |
|---|---|---|---|---|---|---|---|---|
| 1 | B2 (bowl set out, he looks up) | 3.4-8.6 | Ruth and her husband / still missed Daisy. | 7 | 5.2 | 1.35 | 7.7 | 821 |
| 2 | B3 (the sun arrives) | 9.3-14.1 | But then the sun lit up / Daisy's suncatcher. | 8 | 4.8 | 1.67 | 9.0 | 816 |
| 3 | B4 (she looks up at the panel) | 14.8-19.6 | Ruth looked up at / Daisy's breed and name. | 8 | 4.8 | 1.67 | 8.5 | 904 |
| 4 | B5a (he holds her; TOP zone kept) | 20.3-24.5 | Her husband saw / Ruth smile and held her, | 8 | 4.2 | 1.90 | 9.5 | 897 |
| 5 | B6 (together at the window) | 24.7-31.9 | so now they share / Daisy's sunny spot. | 7 | 7.2 | 0.97 | 5.1 | 726 |

Body 38 words. Times unchanged.

Chain: Arm A "Only one Daisy ever slept on this windowsill." **[therefore]** / Arm B "Daisy's spot caught the sun again this morning." **[but]** "Ruth and her husband still missed Daisy." **[but]** "But then the sun lit up Daisy's suncatcher." **[therefore]** "Ruth looked up at Daisy's breed and name." **[therefore]** "Her husband saw Ruth smile and held her," **[therefore]** "so now they share Daisy's sunny spot."

Notes: "Ruth" stays named (never a bare "she", K11 cast rule); no pronoun for Daisy. "lit up" = the sun coming through the panel (F3), a natural-light verb, not a lamp. "The sun came through / Daisy's suncatcher" with a "But" in front fails the 950 px width at 76 px, hence "lit up". Ruth's smile is clearest in B3; in B5a she is softer, so "saw Ruth smile" leans on the cut before it (acceptable; flag if 07 disagrees).

---

## 4. K21 "Bailey, next door" (arms A and B)

Shots: A1 he holds the panel, she watches the empty porch from her window / A2 he walks toward her house · B1 he lifts his eyes at the gate with the panel / B2 he walks up her path · S2 the empty bowl by her door, him below the steps · S3 she opens the door, sees the panel, hand to her mouth · S4 real artwork, Beagle + "Bailey" · dissolve · S5a memory: Bailey greets him at the fence, she laughs on her steps · S5b they hang it together in her window · S6 she turns and smiles at him.

### Current chain

Arm A: "His neighbor still watches the empty porch." **[therefore]** "He hopes she'll smile today." (hook pair PASS) **[and then]** "Bailey's bowl was still by her door." Arm B: "He knew her Beagle's name long before he learned hers." **[and then]** "Bailey's bowl was still by her door." Both: **[and then]** "She knew Bailey at once." **[because]** "He'd chosen her Beagle and added Bailey's name." **[because]** "Bailey greeted him every morning." **[and then]** "They hung it together in her window." **[therefore]** "That morning, she smiled at him again."

**Verdict: FAIL.** The arm A hook pair is the best-built chain in the round (feeling, then want). The body breaks it: "She knew Bailey at once" leaves "knew Bailey where?" open; the next two cards each explain the card before (time runs backwards twice); "they hung it" follows the memory with no cause. The last card pays arm A's want well.

### Fixed set (body, shared; hooks verbatim)

| # | Shot | On-off | Card | Words | On screen | w/s | cps | Widest px |
|---|---|---|---|---|---|---|---|---|
| 1 | S2 (the bowl) | 5.8-10.2 | But Bailey's bowl / was still by her door. | 8 | 4.4 | 1.82 | 9.1 | 771 |
| 2 | S3 (door opens, she sees it) | 10.2-14.0 | She opened the door, / and there was Bailey: | 8 | 3.8 | 2.11 | 11.1 | 793 |
| 3 | S4 (the name) | 14.0-19.0 | the Beagle and name / he'd picked just right. | 8 | 5.0 | 1.60 | 8.6 | 797 |
| 4 | S5a (memory) | 19.0-23.2 | She remembered Bailey / greeting him each day. | 7 | 4.2 | 1.67 | 10.5 | 880 |
| 5 | S5b (hanging) | 23.4-28.0 | So they hung it together / in her window. | 8 | 4.6 | 1.74 | 8.5 | 888 |
| 6 | S6 (her smile) | 28.0-32.3 | That morning, she smiled / at him again. (unchanged) | 7 | 4.3 | 1.63 | 8.8 | 936 |

Body 46 words. Times unchanged; card sizes may stay at the recipe's 72-76 px (widths above are at 76).

Chain: Arm A "...He hopes she'll smile today." / Arm B "He knew her Beagle's name long before he learned hers." **[but]** "But Bailey's bowl was still by her door." **[but]** "She opened the door, and there was Bailey:" **[same sentence]** "the Beagle and name he'd picked just right." **[therefore]** "She remembered Bailey greeting him each day." **[therefore]** "So they hung it together in her window." **[therefore]** "That morning, she smiled at him again."

Notes: the absence (bowl) turns into presence ("there was Bailey"), which is the ad's turn in four words. The memory is now hers, caused by seeing Bailey, which also earns "again" in the last card. "he'd picked just right" keeps the concept's one message (the man next door got Bailey exactly right) without a new fact. Arm B never states his want in words (its single hook card spans B1+B2); the picture of him carrying it to her door carries it. Acceptable; flag if the owner wants the want in words for B too (that would mean changing the hook).

---

## 5. Conflicts and notes for the owner and the builder

1. **Hooks kept verbatim** (H1, test integrity). In K01 R, K03 and K21 the hook links to the body by "but"; the hook is a flash-forward or a statement, and the body opens with the obstacle. If the owner wants a strictly chronological chain from frame 1, that is a hook change and a re-test, not a caption fix.
2. **Gaps of 0.2-0.3 s between cards** (K01, K11, K21 recipes) predate this review and break CRITERIA E61 (gaps 0 or ≥0.5 s). I kept the existing on/off times except K01 cards 1-2 (new split at 7.5 s, inside shot 2a). The builder should decide whether to close those gaps to 0 or open them to 0.5 s.
3. **Caption zones must be re-run** (`caption_zones.py`) after any adoption: K01 now has two cards over 2a/2b where it had one, and several cards change length. Keep K01 card 6's forced LOWER (starts 26.5 s) and K11 card 4's forced TOP.
4. **Scripts follow the recipes.** If adopted, `script.md` caption sheets and the 05 caption maps in each `camera-plan.md` need the same words (role 04 owns the words; 06 sets them verbatim).
5. **K01 R drops "Mom chose the breed".** Personalization is still named ("Maple's breed and name") and the end card says "Personalize yours". Alt 1 keeps the giver's choice if the owner wants it.
6. K09 is untouched; its chain ("He'd gone quiet since his Boxer died. So his grandkids chose...") was the model for these fixes.
