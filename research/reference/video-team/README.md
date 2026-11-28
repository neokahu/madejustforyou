# Video Team: methodology for MadeJustForYou paid video ads

> **Status:** adopted 2026-11-18. It **supersedes** the AI Film Studio (`research/reference/ai-film-studio.md`, `.claude/agents/film-*`, `/film:new`). That studio was demoted on 2026-09-26.
> **Scope:** Meta (FB/IG) paid video ads for personalized gifts, 15–25s, 9:16 + 4:5, usually AI-made, tested as concepts × hooks.
> **Tool-agnostic by rule** (user, 2026-11-18): *"focus on methodology, not specific tools. Our method must work using whatever AI tool to generate videos."*
> Roles define decisions, inputs and outputs, rubrics and gates. Prompt craft for a specific tool lives in `adapters/`.
> **Origin:** adapted from a 7-assistant AI-reel pipeline (hook ideator → hook critic → hook selector → script → visual director → reel builder → QA). That pipeline makes organic 60s talking reels. Every change from it is listed and justified in §5.
> **Evidence:** each role's graded research (STRONG / MODERATE / WEAK, with URLs) is in `role-research/`. This file is the operating summary. The research files hold the detail and the reasons.

---

## 1. The pipeline at a glance

```
 PRODUCT ──► 00A CONCEPTS ──► 00B CRITIQUE ──► 00C SELECT ──► GATE 0: user approves the slate (→ plan page + cells)
                                                   │
 PLAN CELL ──► 01 IDEATE ──► 02 CRITIQUE ──► 03 SELECT ──► 04 SCRIPT ──► 05 DIRECT ──► 06 ASSEMBLE ──► 07 QA ──► UPLOAD
 (concept ×      15+ hook      gates + blind    1 hook per     timed beat     shot list,      control first,    PASS/FAIL,
  hook arms)     cards         3-judge score    test arm       table + copy   refs, assets    variants derived  timestamped
                                                                    │              │                                  │
                                    GATE A: user approves ─────────┘   GATE B: refs │   GATE C: shots pass 07          │
                                    hooks + script                    approved      │   (shot mode) before assembly    │
                                                                                     └──────────── GATE D: final 07 PASS ┘
```

**Two frameworks are the team's shared rulebook.** Concepts and hooks are *built* from closed codes, never invented free-form,
so every test result can say which choice won (user, 2026-11-18: "not just create out of thin air then we never know why this concept works").
- `concept-framework.md`: a concept = **core** (angle AN · buyer role BY · recipient×occasion RC×OC = the reason to buy) built as an **execution**
  (structure ST · point of view PV · proof PF · production format PX · reveal timing RV · register EM); validity rules; the testing ladder (§6: rounds C0 → H1+C1 → C2+H2 → B, grid layouts, stops).
- `hook-framework.md`: a hook = **format** F × **trigger** T, plus nine **element** tags (concept-framework §4: frame-1 subject, shot size, onset,
  caption type/length/timing, audio, product visibility, people).
- `../../../marketing/facebook-ads/_ledgers/codebook.csv`: every valid code (137). The database rejects any code not in it.

| # | Role | One-line mission | Main output |
|---|---|---|---|
| 00 | **Producer** (the run command / main session) | Runs the pipeline. Holds the budget, enforces the gates and takes structural questions to the user. | run log |
| 00A | **Concept Ideator** | ≥12 concept cards built from the concept codes with coverage rules | `concepts/00A-candidates.md` |
| 00B | **Concept Critic** | Blind 3-judge panel: gates CG1–CG8 + /100 rubric. Filter, not picker | `concepts/00B-scores.md` |
| 00C | **Concept Selector** | Recommends the round's slate: declares the axis, varies only it, one pick + reserve per level, declared bundles, budget check. The user approves at Gate 0 | `concepts/00C-slate.md` |
| 01 | **Hook Ideator** | A wide pool of producible hooks across many mechanisms, built as *cards* (frame-1 visual + caption) | `hooks/01-candidates.md` |
| 02 | **Hook Critic** | Removes defective hooks and scores the rest on an anchored rubric. It is a **filter**, not a fortune-teller | `hooks/02-scores.md` |
| 03 | **Hook Selector** | **One hook per pre-registered test arm** (≥2 arms per concept). Arms must be visibly distinct; each has one reserve | `hooks/03-selection.md` |
| 04 | **Script Editor** | A timed, word-budgeted beat script. It pays off the hook, keeps the product present and reads with sound off. Plus the ad copy | `script.md` |
| 05 | **Visual Director** | Every second shows what its words say. Product truthful from frame 1. References locked before any shot | `shotlist.md`, `refs/`, briefs, assets |
| 06 | **Editor / Assembler** | Locked inputs → reproducible deliverables: 9:16 + 4:5 per ad, control first, variants derived | renders + `recipe.md` + log row |
| 07 | **QA / Gatekeeper** | Independent PASS/FAIL against the locked criteria. Defects are timestamped and each has a fix owner | `qa/<file>.md` |

## 2. Rules that hold across all roles

1. **The plan page is the test authority.** No role restructures a test (concepts, arms, length, CTA, offer). Structural questions go to the user. A council may fix craft *inside* a cell (memory `follow-plan-page-scripts-via-agent`).
2. **Criteria before building.** Before any render, the Producer compiles the criteria sheet from every relevant doc (template: `marketing/facebook-ads/suncatcher-phase1/EDIT-CRITERIA.md`; timing and caption numbers from §2a) and locks it. 06 builds to that sheet and 07 judges against it.
3. **Separation of making and judging.** Whoever made something never gives it the final grade:
   - 02 is never 01, and 03 never wrote the hooks.
   - 05 self-checks, but 07 accepts its references and shots.
   - 06 self-checks, but 07 gives the final pass.

   A model rating its own output is biased toward it (self-preference: Panickssery et al., NeurIPS 2024 [STRONG]).
4. **Describe the character, never the viewer.** Meta's Personal Attributes policy applies to every text surface (`script-method.md` R6, HARD).
5. **The product is never invented.** Its shape, artwork and printed names come from the real product. A generator never draws the product's text, and when the name *is* the proof, the shot is a real high-res still with a camera move added in the edit (`role-research/05` c7–c8, c13).
6. **Show connection, not a lonely giftee.** Casting matches the printed artwork and every caption pronoun.
7. **No invented facts:** no stats, counts, reviews or testimonials unless they are in the product fact sheet and true (FTC rule 2024).
8. **Test integrity:** variants of a cell differ *only* on the tested axis, with zero frame or audio difference outside the tested window.
9. **Everything is logged:**
   - Hooks go to the **hook ledger** and visual attributes to the **scene ledger**.
   - Builds get a **recipe** with hashes.
   - QA verdicts are recorded verbatim.
   - Media is backed up to Drive and never committed to git.
10. **Tool-agnostic:** roles name no generator, editor or voice engine. The tool used is recorded as free text in the recipe.

## 2a. Timing and caption rules (all ads; owner 2026-11-28)

The owner ruled on 2026-11-28 that these rules apply to **every** video ad the team makes, not one product. This section is the single authority for timing and caption numbers. Every role file, agent and criteria sheet points here. If another doc gives a different number, this section wins.

Evidence and sources: `role-research/ad-timing-25s-2026-11.md`. Grades: STRONG, MODERATE, WEAK as defined there.

**Opening (0–3 s)**
- The product and the ad's meaning are clear by **3 s**: a muted viewer can say what is sold and who it is for. **STRONG** (Meta/Nielsen: about 47% of a video ad's value lands in the first 3 s).
- An onset (visible motion or change) by **0.5 s**. Frame 1 is never static.
- Aim for a small surprise or unexpected beat in the first 3 s, then let the feeling rise. **STRONG** (Teixeira et al. 2012). This is reported, not a gate.

**Promise (payoff of the hook)**
- In a 20–30 s ad, pay the core promise **by about 10 s**: the personalization is legible on the real product and the viewer knows what it is.
- In a 15 s ad, scale it to about 40% of runtime, so **about 6 s**. This scaling is our own judgement, not a tested number.
- Backstop only: 15 s in a 25 s ad, or 60% of runtime at other lengths (12 s at 20 s, 9 s at 15 s). Paid after the backstop is a defect. Paid between the target and the backstop is reported.
- A late emotional payoff is fine. A late reveal of what the product is or what it means is not (Kantar/IAB: long ads with late reveals underperform).
- Grade: early product and meaning **STRONG**. The exact second **MODERATE**: no study tests it.

**Emotional peak**
- The main peak lands late, with the product in frame, and the ad ends on the peak or just after it. No long flat tail; an end card is at most about 3 s and stays warm.
- Window: about the last quarter to the last third of the runtime. That is about **17–23 s of 25**, about 14–18 s of 20, about 10–14 s of 15.
- A turn in the middle of the story is fine, but it is not the peak.
- The old pivot rule (55–65% of runtime) is dropped. No source supports any percentage.
- Grade: the rule (peak late, end on the peak) **STRONG** (Baumgartner et al. 1997; Unruly/Affectiva). The exact window **WEAK**: it is our translation.

**Captions**
- Speed: **≤2.5 words/s and ≤17 characters/s** on every caption card.
- Time on screen: at least **0.5 s + 0.33 s per word, never under 1.5 s**. So 3 words need 1.5 s, 5 words 2.2 s, 8 words 3.2 s.
- Layout: **≤2 lines, ≤25–30 characters per line on 9:16, ≤8 words per caption card.**
- Words per ad: hard cap about **2.2 words per second of runtime**: 55 at 25 s, 45 at 20 s, 33 at 15 s. Guide: about 1.4–1.8 words/s (35–45 at 25 s, 28–36 at 20 s, 21–27 at 15 s). The guide is not a limit.
- **Owner rule:** captions tell the storyline in connected, complete phrases, never curt fragments. A sentence may run across two caption cards. Use the words the story needs, without padding. **A hook sentence too long for one card inside the hook (owner ruling 2026-11-28)** runs onto a second card that ends by about 5 s; the concept's hook window is then declared to that length in both of its ads, so the body still starts on the same frame.
- Grade: reading speed **STRONG** (Netflix and BBC guidelines; Szarkowska et al.). Per-card limits **MODERATE**.

**Sound**
- Reels are mostly watched with sound on (Meta: over 75%). Feed is mostly muted. So captions must carry the whole story muted, and the music is a real emotional tool, not filler. **MODERATE** (first-party, no published method).

**How we settle the open numbers for our niche**
- No public source gives the payoff second for gift ads. We settle it with our own A/B: two cuts of one concept, payoff at about 8–10 s vs about 15 s, same hook and same end, compared on Meta retention (`video_p25/p50/p75/p100`, ThruPlay).

## 3. Roles

Each role's agent is `.claude/agents/vt-0N-*.md`. The full spec (procedure, rubric, failure modes) is in `role-research/`.

### 01 · Hook Ideator → `role-research/01-03-hooks.md` §2
- **A hook is a card, not a line.** Its fields: `id · arm · mechanism · cep (relationship × occasion) · frame1_visual · onset_0_5s · caption (≤10 words) · audio_cue (never needed to understand) · promise · paid_by (second) · asset_source · policy · rationale`. A caption with no frame is not a hook.
- **Built on the hook framework** (`hook-framework.md`): every card is tagged with one **FORMAT** (F1–F15: onset/interrupt, text-led, question, fake reality, reveal, transformation, comparison, POV, in-medias-res, reaction, hands/process, sound-led, talking head, native-UI mimic, social-proof opener) and one **TRIGGER** (T1–T10: curiosity, surprise, recognition, joy/tenderness, nostalgia, social proof, desire, urgency, humor, contrarian), plus attention primitives (onset, face, animal, legible text). The gift recipes M1–M11 are ready-made format × trigger combinations. Separate tags are what let results show *which part* of a hook won.
- At least 15 cards: ≥6 formats and ≥5 triggers, caps per format and trigger, ≥8 in gift-core cells, ≥3 exploration cards. Fake reality: ≤2 cards, under rules FR1–FR11 (a surreal *setting* is fine; a surreal *product capability* is not).
- **Self-reject:** clichés, lines about the viewer's attributes, a gift not identifiable muted by 3s, promises the body can't pay, near-duplicates (same frame + mechanism). Keep 8–10, at least 2 per arm.
- If a model ideates, run ≥2 independent passes and merge (this guards against monoculture).

### 02 · Hook Critic → `role-research/01-03-hooks.md` §2
- **Blind panel of 3 judges.** Different model families where possible, or include a human. Each judge sees a fresh random order, scores one card at a time, and quotes its evidence before scoring. The panel takes the median and flags any ≥2-point spread. Rationale and author stay hidden.
- **Stage A, binary gates (any fail = cut):**
  - G1: gift and recipient identifiable muted in 3s
  - G2: policy
  - G3: the body pays the promise within 3s of the hook
  - G4: producible from the real product
  - G5: casting matches the caption
  - G6: fits its test arm
- **Stage B, anchored scores 1–5, total /100:**
  - Stop power 25
  - Right-buyer relevance 20
  - Concrete open loop 15
  - Body pays it 25
  - Caption/cover legibility 15
- **Kill rules:** total below 70, any criterion at 1, or body-pays ≤2.
- **Calibration:** blind 4 past hooks with known hook rates into every batch. If the panel can't rank them correctly, its scores become advisory.
- The critic never rewrites a hook and never names a winner. Unaided pre-launch judgment is right only ~55% of the time; a principle checklist with several raters reaches ~75% (Armstrong 2016 [STRONG]).

### 03 · Hook Selector → `role-research/01-03-hooks.md` §2
- Within each arm, compare the top 2–3 head to head, **in both orders**. A flip counts as a tie, broken on payability.
- **Muted 2-second outsider cold read:** what is sold, for whom, what happens next. If "for whom" comes back wrong, use the reserve.
- **Body-pays re-test:** watch the hook together with seconds 2–6.
- **Distinctness:** arm winners must differ in **mechanism and frame-1 picture**, not just caption. Meta groups ads with the same visuals and different text as one creative [STRONG].
- **Output:** 1 winner + 1 reserve per arm, ≥2 arms per concept, and a frozen pre-registration line (hypothesis, primary metric = hook rate, gate, control).
- After launch, measured hook and hold rates go into the **hook ledger**, which becomes the critic's calibration set.

### 04 · Script Editor → `role-research/04-script.md`
- **Inputs** (missing = stop): plan cell, 12-field brief, chosen hooks (verbatim), a **closed product fact sheet** (F-IDs), cast sheet, policy pack, locked reused assets.
- **Beats** (the creator's 6 blocks adapted to story): **HOOK → STAKES** (the character's situation, never the viewer's) **→ TURN → PROOF** (the personalization legible on the real product, which pays the hook) **→ CONNECTION** (the relationship payoff and the emotional peak, late, product in frame) **→ CTA**.
- **Product early, payoff late:** the product is identifiable by 1s and pulsed across beats; no logo card at the start. Meaning clear by 3s, **promise paid by about 10s** (about 6s in a 15s ad), peak late and end on it: all per §2a.
- **Budgets:** caption speed, time on screen, lines and words per ad per §2a.
  - 20s ad: ≤45 caption words (guide 28–36), VO ≤40.
  - 15s ad: ≤33 caption words (guide 21–27).
- **Output:** a beat table (timecode · purpose · visual intent · product presence · caption · dialogue/VO · other text · sound · words vs budget · traces-to), a header (one message ≤15 words, thesis, promise-paid line), ad copy as line-broken arrays, and a 15-item check report.
- **Anti-generic guards:**
  - every factual line cites an F-ID
  - a banned-cliché list
  - a swap test (would this line fit any other product?)
  - variants come from different angles and ≥2 independent passes
- The visual director may change *how* a beat is shown. Any change to *what* it shows comes back to 04.

### 05 · Visual Director → `role-research/05-visual-director.md`
- **Shot list, one row per shot:** `shot_id · tc · serves (the exact words on screen) · regime (energy/stability) · size/angle · camera_move (ONE, required; shot 1 must move) · subject+action located in space · source_type · refs_required · text_to_composite · continuity · takes · acceptance · cut in/out`.
- **Rhythm:** hook shots 1.0–2.5s, others 2–5s, never uniform, at least one scale jump per beat, hard cuts by default. Cut-rate target ≈0.4 cuts/s, provisional (based on n=1).
- **Reference lock (GATE B):** before any scene asset, build a reference sheet:
  - each recurring person: 8 views, 2–3 stable features, a must-not-change list
  - the product: a real hero photo plus a **scale-anchored plate**
  - the real lettering, cut out

  07 and the user approve it, never 05. Art and continuity stay inside 05 as a gated sub-function. Split them into a librarian role only once a cross-ad reference library exists.
- **Source choice, first match wins:**
  1. Product as proof → REAL-PHOTO / still + move added in the edit
  2. Product in a wide scene → generated from a start frame containing the real product
  3. Personal proof → CUSTOMER-PHOTO (permissioned)
  4. Human emotion → generated video from locked references
  5. Hands manipulating the product → imply the action, or best-of-N
  6. Metaphor → generated
  7. Generic motion → STOCK
  8. Text, name reveal, CTA → MOTION-GFX
  9. Still → still + move, never a frozen frame
- **Generation brief** (tool-agnostic template, §4 of the research file). An adapter turns it into a prompt, and the prompt guard checks it before any spend.
- **Draft cheaply, select from N.** Accept a shot on ≥5 full-res frames across the clip, and only within its **verified in/out window**.
- **Scene ledger:** keyed on setting · cast · framing · story. Block repeats across *different* concepts (30-day default). Allow logged reuse *inside* a controlled test. Frame 1 must differ from every running ad's frame 1 on at least 2 of setting, cast, framing and colour.
- **Covers:** frame 1 *is* the cover in paid autoplay, so frame-1 variants belong to the hook test. Deliver one deliberate thumbnail still. No "3 backgrounds" variants.

### 06 · Editor / Assembler → `role-research/06-07-edit-qa.md` §2
- **Inputs, all locked** (otherwise stop): cell map, script, accepted shots with in/out windows, caption sheet, **criteria sheet**, music + **licence evidence**, brand assets.
- **Control first; each variant = the control recipe with only the tested segment swapped.** Never time-stretch a performance; re-cut the picture instead.
- **Deliverables per ad:**
  - 9:16: target 1440×2560, floor 1080×1920
  - 4:5: target 1440×1800, **re-framed per shot**
  - Both: H.264, constant fps, stereo AAC ≥128 kbps
  - Loudness −16 LUFS (−18 when VO leads), true peak ≤ −1 dBTP measured after encoding
- **Captions:** phrase captions with an outline or box, one fixed band per ad and format. Word-highlight only with VO, inside a stable phrase.
- **Safe zones:** 9:16 keeps the top 14%, bottom 35% and 6% each side clear. 4:5 keeps ≥10% bottom and ≥6% sides clear.
- **Naming:** `{PRODUCT}_{CONCEPT}-{HOOK}_{VAR}_{RATIO}_v{NN}`. Versions are immutable. Each ad gets a **recipe** (hashes, in/out points, transforms, licence ID, the tool named as free text) that rebuilds the same frames, plus a measured self-check.
- The editor never marks its own work PASS and never chooses anything at random.

### 07 · QA / Gatekeeper → `role-research/06-07-edit-qa.md` §3 (+ `05` §2.7 for shot mode)
- **Two modes:**
  - **Shot mode (GATE B/C):** references and each generated shot, judged on identity, product truth, text, anatomy, physics, casting and the usable window.
  - **Final mode (GATE D):** the deliverables.
- It is a **different agent from the builder**. It measures first and reads the builder's self-check only afterwards. It judges only against the **locked** sheet; anything new becomes an S3 proposal.
- **Frame sampling:**
  - frame 1, 0.5s, 1s, 3s
  - every cut ±1 frame (planned vs detected)
  - every caption on/off
  - each shot's midpoint and the last frame
  - name beats on ≥5 frames
  - each variant's window against the control
  - then **real-time playback on a phone-sized screen, muted and then unmuted**
- **Checklist groups:** T technical · V visual · C captions · S story/brief · B brand · P policy/legal (personal attributes, product truth, **music licence**, FTC dramatization, **AI-performer disclosure**, flashing) · I test integrity (zero diff outside the window, same length/end card/formats, Advantage+ creative enhancements OFF for test cells).
- **Severity:** S1 blocker / S2 major / S3 minor. **PASS = zero S1 and zero S2.** Only the user waives an S2; S1 policy and rights items are never waived. A partial cell does not ship.
- **Defect line:** `[S#] file · timestamp · criterion · evidence · fix owner · re-check items`.

## 4. Artifacts and where they live

| Artifact | Path (docs in git; media gitignored → Drive) |
|---|---|
| Test cell docs | `marketing/facebook-ads/<test-id>/<cell>/` → `hooks/01-candidates.md`, `hooks/02-scores.md`, `hooks/03-selection.md`, `script.md`, `shotlist.md`, `briefs/`, `recipe.md`, `qa/` |
| Criteria sheet (locked per batch) | `marketing/facebook-ads/<test-id>/CRITERIA.md` |
| Media (refs, takes, renders) | `products/<product>/ads/<test-id>/…` (gitignored; Drive backup via `scripts/backup-media.sh` only when the owner asks) |
| Registries (git, canonical) | `marketing/facebook-ads/_ledgers/`: `codebook.csv`, `concepts.csv`, `executions.csv`, `tests.csv`, `cells.csv` (concept, execution, round type, axis), `hooks.csv` (format/trigger + 9 element tags), `ads-legacy.csv`, `scene-ledger.csv` |
| Ads database | Supabase `mj4u-ads` (ref `bjplojqovxetmbchzzms`): the CSVs + daily Meta metrics per ad; view `ad_performance` carries every concept, execution and hook code per ad; `ad_dimension_long` groups by any code; `code_cooccurrence` flags codes that always appear together. Sync: `marketing/facebook-ads/engine/db_sync.py` |
| Scene ledger | `marketing/facebook-ads/_ledgers/scene-ledger.csv`: one row per shipped shot (§3 05) |
| Ad-creative log | `products/_registry/ad-creatives.csv` + Sheet `1gUb0PNN_My3vPlXJI2uR1cCJf6vBC79CMV4ulsZHFw0` (one row per ad × format) |
| Tool adapters | `research/reference/video-team/adapters/` |

## 4a. Naming convention (adopted 2026-11-19; every part maps to a registry row)

| Thing | Pattern | Example |
|---|---|---|
| Test | `{PRODUCT}-{ROUND}` (+ `-n` if repeated) | `MJ4U-003-C0` |
| Concept | `{PRODUCT}-K{nn}` | `MJ4U-003-K01` |
| Execution | `{CONCEPT}-X{n}` | `MJ4U-003-K01-X1` |
| Hook card | `{PRODUCT}-H{nn}` (numbered across the product, never reused) | `MJ4U-003-H07` |
| **Ad key** (in the Meta ad name) | `{PRODUCT}_{ROUND}_K{nn}X{n}-H{nn}_{VAR}_v{NN}` | `MJ4U-003_C0_K01X1-H07_E0_v01` |
| File / creative | ad key + ratio before the version | `MJ4U-003_C0_K01X1-H07_E0_916_v01`, `…_45_v01` |

`ROUND` = C0 concept discovery · H1 hook opening · C1 concept core · C2 concept execution · H2 hook type · B break-even check · S scaling refreshes
(concept-framework §6; the database rejects any other value). `VAR` = level of the tested edit change; **E0 = control**, E1, E2… = variants. `vNN` = re-render
counter (never overwrite a delivered version). **A live ad's name never changes**: the daily sync matches Meta ads by the ad key in the name,
and `db_sync.py` rejects creative IDs that don't follow this pattern.

## 5. What changed from the source pipeline (and why)

| Source pipeline | Ours | Why |
|---|---|---|
| Hooks are spoken/text lines | Hook **cards** with the frame-1 visual first | Feeds are watched sound-off. First-party guidance from all three platforms centres the opening visual |
| 15 → 6 → 3 → **1** winner | 15+ → 8–10 → survivors → **1 per arm, ≥2 arms per concept**, + reserves | In a paid test the market picks. Pre-launch picks are ~55–75% accurate, and a hook-rate test costs ~$21–88 |
| Critic scores its own team's hooks | Blind, independent 3-judge panel, gates first, calibrated against past hooks | Judge biases (self-preference, position, verbosity) |
| "Warning" mechanism | Dropped or rewritten in the third person | Addressing the viewer's loss breaks Meta's personal-attributes rule |
| 60s argument: hook-problem-reframe-proof-result-CTA | 15–25s story: hook-stakes-turn-proof-connection-CTA | Gift buyers buy the recipient's smile, and proof is the visible personalization, not statistics |
| "Pay the hook within 15s" | Paid by about 10s in a 20–30s ad (about 6s at 15s); 60% of runtime is a backstop only (§2a) | Most of an ad's value lands in the first 10s, and late reveals underperform (timing research 2026-11-28) |
| 3–6s per scene | Hook shots 1–2.5s, varied, hard cuts | Value is front-loaded (TikTok, Meta/Nielsen, eye square). Our film that cut every 36s failed |
| 4 visual sources | 9 source types by first-match rule, with real product mandatory as proof | FTC and Meta rules on misleading representation; generators draw the product wrong |
| Anti-repeat scene log | Scene ledger keyed on Meta's grouping attributes | Meta groups look-alike ads and counts fatigue per creative across campaigns |
| Characters 25–50, local | Casting by story role and printed artwork | Our hard rules (artwork, pronouns, connection, policy) come before demographics |
| 3 covers, one picked at random | Frame-1 variants belong to the hook test, plus one deliberate thumbnail | Randomness breaks a paid test; autoplay makes frame 1 the cover |
| Word-by-word karaoke captions | Phrase captions; highlight only with VO | No lift evidence, an accessibility cost, and the user found fast text unreadable |
| Fixed AI male voice | Voice is a per-concept variable; music-only by default | `script-method.md` R13; VO vs none is still open test T4 |
| QA: specs + frames + captions + visuals | Adds loudness and peaks, flashes, policy, **rights**, **test integrity**, severities, independence | A broken test cell wastes the spend even when the craft is perfect |

## 6. Open decisions (user)

1. ~~**AI-performer disclosure, New York.**~~ **Ruled 2026-11-18: no disclosure.** User decision, made knowing NY GBL §396-b (in effect 2026-06-09; $1k/$5k penalties) applies to AI-generated people in ads reaching NY. QA P5 = PASS by this ruling. Revisit if Meta starts requiring it or a complaint arrives.
2. ~~**Music licence.**~~ **Resolved 2026-11-18:** user says the suncatcher bed is AI-generated ("voicelabs"), no third-party IP. Licence evidence for AI music = service + plan tier (must be a paid/commercial plan) + generation date + terms URL, recorded in the build recipe. Still to confirm: generated on a paid plan.
3. ~~**Ad-creative log.**~~ **Done 2026-11-18:** `products/_registry/ad-creatives.csv` (canonical, git) mirrored to its own Google Sheet **`1gUb0PNN_My3vPlXJI2uR1cCJf6vBC79CMV4ulsZHFw0`** ("MJ4U Ad Creatives Log"). It is a separate spreadsheet because re-pushing the product tracker replaces that whole Sheet and would wipe an extra tab. Same sync rule: Claude is the only writer; update the CSV, then `update_drive_file` from `~/.workspace-mcp/attachments/ad-creatives.csv`.
4. ~~**"Your granddaughter…" hooks.**~~ **Ruled 2026-11-18: keep as is.** `script-method.md` R3 stands; second-person *relationship* hooks are allowed. Viewer-attribute rule still bans age, health, grief, money and the other listed attributes.
5. **Open tests** carried from the research (not decided by argument): VO vs captions-only (T4), story vs product-hero (T1), the cut-rate target (n=1), the 30-day ledger window.

## 7. Supersedes

- `research/reference/ai-film-studio.md` and `.claude/agents/film-producer|screenwriter|art-continuity|director|editor|qa.md` and `/film:new`. Kept for history; do not use for new builds. Their surviving ideas (the reference/turntable gate, scale anchoring, composited text, connection rule) are carried into 05 and 07.
- `research/reference/script-method.md` **stays the authority** for script rules. 04 applies it, and the conflicts are listed in `role-research/04-script.md` §4.
