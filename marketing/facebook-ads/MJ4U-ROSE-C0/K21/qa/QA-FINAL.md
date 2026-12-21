# MJ4U-ROSE-C0 · K21 · Final QA (role 07, final mode) · 2026-12-18

Judged against `marketing/facebook-ads/MJ4U-003-C0/CRITERIA.md` (E1-E77b; this round copies MJ4U-003 C0), with `MJ4U-ROSE-C0/BRIEF.md` round standards and rulings overriding where they differ, plus the CLAUDE.md hard rules. Music licence (E70 / P3): **owner manual pass** (owner ruling 2026-12-18); I checked only that the recipe records service, model and job id.
I did not build this cell. I measured first and read `recipe.md` and `edit/selfcheck-*.json` afterwards. No media, recipe or registry row was changed.

Evidence (scratch, not kept): every frame of all four files decoded (840 each); contact sheets every 0.5 s, every cut ±1 frame, every caption on/off; full-res crops at the caption/face/dome checks named below.

## Verdict

| File | sha256 (12) | Verdict | S1 | S2 | S3 |
|---|---|---|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_916_v01.mp4` | fceef9baded8 | **FAIL** | 0 | 4 | 12 |
| `MJ4U-ROSE_C0_K21X1-H17_E0_45_v01.mp4` | 2f6fec646cc0 | **FAIL** | 0 | 4 | 12 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_916_v01.mp4` | 09d79066f138 | **FAIL** | 0 | 4 | 12 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_45_v01.mp4` | 2dfaedbe45e6 | **FAIL** | 0 | 4 | 12 |

PASS = zero S1 and zero S2. All four S2 sit in the shared body, so they hit every file; the cell waits as a whole (E20). Only the owner can waive an S2.

## What passed (measured)

- **T1/T2 (E21, E22):** 1080x1920 and 1080x1350, H.264 High, yuv420p, progressive, square pixels, r_frame_rate 24/1, 840 frames, no `elst` box, moov before mdat. 24 fps equals the recipe fps; one cadence detail under S3.
- **T3 (E23):** AAC LC stereo 48 kHz 192 kb/s.
- **T4 (E1):** 840 frames; container 35.021 s (within ±1 frame); equal across all four files.
- **T5 (E24):** −15.9 LUFS integrated, true peak −3.6 dBTP, LRA 6.3, identical in all four files (ebur128 on the delivered files).
- **T6 (E25):** no black (blackdetect), no freeze ≥0.5 s (freezedetect), no silence ≥0.3 s at −50 dB.
- **T7 (E26):** frame-mean luminance jumps >8 levels occur only at the 9 cuts (≥2.2 s apart); no flashes.
- **T8 (E33):** detected cuts = planned, 9 of 9, at frames 67, 168, 240, 293, 432, 490, 566, 706, 768 (scdet; selfcheck lists +1 because it reads the 21 ms PTS offset). No dissolves.
- **I1/I2 (E13, E14):** arms differ on frames 0-76 only (0.00-3.208 s = hook window 3.20 s + the hook card's last frame), contiguous, identical from frame 77 in both formats. Decoded audio identical between arms and between formats (0 of 1642 packets differ).
- **I3:** same length, end card and formats for both arms. **I4 (E19):** names follow the plan code; v01, no overwrite. Registry rows present, `qa_status` PENDING (E76).
- **E5 / E28:** hook card on at 0.208 s in both arms; onset by 0.5 s (A: push + falling petals; B: Sophia switches the lamp on at ~0.4 s). **E15:** frame 1 differs between arms (vase time-lapse vs bedside switch-on).
- **Captions (E4, E56, E60, E61 gaps):** on/off measured from pixels: H 0.208-3.208 · C1 3.208-6.708 · C2 7.208-10.40 · C3 10.40-13.625 · C4 14.417-17.625 · C5 18.208-21.583 · C6 24.208-27.417 · end card 32.000-35.0. Text verbatim with the script caption sheet. Every card ≤2.5 w/s, ≤13.4 cps, ≥ its minimum (8 words: 3.14 s; C6 3.21 s), 2 lines, ≤8 words; gaps 0.50/0.78/0.58/2.6 s (0 or ≥0.5). 55 words per ad (cap 55). House style Arial Bold 76 white, outline + shadow, hard on/off.
- **C4 (E64):** white text with 10 px black outline stays readable on every sampled frame, incl. the lit plate and lit glass.
- **V3/V4 (E39-E41):** real artwork only in 4b (12.21-18.00) and the end card; no overlay on any generated dome; no readable generator-written lettering on any generated dome. Names "William & Sophia" exact, ≈150-185 px wide in 9:16 and ≈170 px in 4:5, legible on all 139 4b frames and all 72 end-card frames. Hook A's card text is edit-built on a generated blank card (owner-approved at hook selection).
- **Scale (Gate B rule):** dome ≈0.2-0.3 of the nightstand top in HA, HB, 5b, 5d; just under head height in two-shots; 5c's large dome is a near-camera foreground in a pull-back, consistent with distance.
- **V1/casting (E49, E52):** he/him = William, her = Sophia; only the two of them on screen; connection in every body beat after 3b. No grief framing.
- **V5 (E72):** 4:5 keeps both faces in 2 and 5c and the dome in 3a, 3b, 5a, 5d on all sampled frames.
- **V6 (E37):** every still moves (4b, 5d, end card: no consecutive pair below 0.05 mean diff except the S3 frames below); the last frame moves (f838→f839).
- **B (E9, E69, B3):** "Personalize yours" + MadeJustForYou lockup 32.00-35.00 s (3.0 s), the only CTA, over a moving real-photo plate of this ad's own design; wordmark cap ≈42 px; spelling correct.
- **P1, P2, P4, P6 (E10, E47, E67, E68):** no offer, no viewer-attribute line, no invented fact, no testimonial framing, no shock imagery. "Happy Valentine's" is allowed (BRIEF ruling 4).
- **P3 (E70):** owner manual pass. Recipe records AtlasCloud, `google/lyria-3.5/text-to-music`, prediction `219b4d2eb89f477ca06de7535d081d4c`; ledger row 1278 matches; raw file sha256 97dfd14b... matches the recipe.
- **P5 (E71):** no AI disclosure anywhere: PASS by the 2026-11-18 ruling.
- **E17 / E74:** one route (BOTSD sd25hd) for every clip; recipe has hashes, in/out points, per-format transforms; spot-check CLIP-5c-t1 sha256 cdc2ea8c4f6b matches.

## S2 defects (all four files unless stated)

```
[S2] all 4 · 00:26.50–00:27.40 (f636–f657) · E65 + CLAUDE.md "captions never cover a face" · C6 "This time, Friday came / and the rose stayed." (TOP, box y 269–458 on 9:16; TOP box from y 80 on 4:5) sits on William's forehead and brow as the 5c pull-back lifts his head into the strip; at f650/f657 the first line's "This" and the second line's start overlap his forehead to the brow line, eye just below. Also touches the dome's glass top 00:24.21–~00:24.55 (9:16). LOWER covers the lit dome on every frame. · 05 shot (5c retake keeping both heads below y ≈ 500) or 04 script (move or re-time C6) · re-check T, I, C2, C3, C5, S2
[S2] all 4 · 00:12.21 (f293) · E61 "no caption changes band while up" (also CLAUDE.md: zone chosen across the frames a card covers) · C3 "What he found held / more than a rose:" jumps LOWER → TOP at the 3b→4b cut while up (same text, gap 0); measured: LOWER band white-pixel mass to TOP band at f293. · 04 script / Editor (C3 cannot end at 12.20: 1.80 s < 3.14 s minimum), or User waiver · re-check T, I, C2, C3, C5
[S2] all 4 · 00:20.42 (f490) · E61 · C5 "Sophia switched it on / and pulled him close." jumps TOP → LOWER at the 5a→5b cut while up. · 04 script / Editor, or User waiver · re-check T, I, C2, C3, C5
[S2] all 4 · 00:12.21–00:18.00 (4b, 5.79 s) and 00:23.58–00:29.42 (5c, 5.83 s) · E34 "non-hook shots 2–5 s" · cut list from scdet: 139 and 140 frames. Both lengths come from the owner-approved Gate A script (5c 5.80 s; 4b via the script's own 4a fallback), but E34 is not amended for 35 s; MJ4U-003 QA graded the same as S2. · User (waive or amend E34 for 35 s) / 04 script · re-check T, I, S1
```

## S3 (reported; never blocks)

1. **C2 over the gift in 3a/3b** · 00:07.21–00:10.21 · E65: the LOWER card covers the white gift box and William's hands; the dome's base sits ≈y 1293, 26 px above the card box (1319), touching its outline at 00:10.00–00:10.21 when he lifts the dome in 3b. 4:5: the C3 card top touches the dome base in 3b around 00:11.6–00:12.0, and the H19 hook card top touches the dome base 00:00.4–00:02.8. TOP would cover his face. Owner: Editor / 05 (note only).
2. **Sophia's look in 5a** · 00:18.00–00:20.42: the extreme close-up reads freckled, darker strawberry-blonde, curlier and older than the bright platinum Sophia of 5b across the hard cut at 20.42 (3b also shows the freckles). I read it as the same woman under warm lamp light, not an identity break (E50), but it is the most likely "who is that?" point for a cold reader. Owner: 05 shot (only if the cold read flags it).
3. **Lit before switch-on** · 00:12.21–00:18.00 and end card: the real photo shows the lamp lit before Sophia's first switch-on at 18.0 s (05-NOTES N4). Reads as a product insert. Only fix: an unlit real photo from the owner.
4. **Plate width 889 px (9:16) / 734 px (4:5)** vs BRIEF producer ruling 6 "photo full width below y≈560". The ruling's purpose (no caption over the note or names) is met, and full width would put the names at y≈1650 inside the bottom UI zone; the 1.36x upscale of the 654 px photo is soft but legible. Proposed: owner confirms the narrower plate.
5. **Promise at 12.21 s** (names legible) · E30: between the ~10 s target and the 15 s backstop: report.
6. **Hook shots 2.79 s** · E29 (1.0-2.5 s): set by the round standard "hook picture 0-2.80 s".
7. **Motion gate (E36, report-only):** recipe values hook3 3.97-4.61, motion 5.02-5.54, static 22-31% miss hook3 ≥8, motion ≥6, static ≤10%. I did not re-run `motion_qa.py`; my per-frame diffs agree that the 11.4 s of stills with slow pushes (4b, 5d, end card) carry the static share.
8. **First-frame duration:** frame 0 is held 63.07 ms, all others 41.667 ms (the 21.3 ms AAC priming absorbed into the first video sample, no edit list); avg_frame_rate 23.9855, format duration 35.021 s. Not visible; Meta transcodes. Proposed: note it in the 06 render settings.
9. **End-card push steps unevenly:** near-zero steps at f837→f838 (mean diff 0.05 vs median ≈1.0) in 9:16, and f769→f770, f774→f775 in 4:5. A stutter of one frame at most at playback; the last frame still moves.
10. **C6 re-timed** 24.20-27.40 vs the sheet's 24.20-27.80 (text verbatim, budget met). An editor timing change against the locked caption sheet; recorded in the recipe.
11. **Lower zone vs Meta bottom 35%:** LOWER cards at y 1319-1508 sit inside Meta's bottom 35% (y >1248) but inside the BRIEF/CLAUDE.md lower third (1300-1520); BRIEF wins. Widest LOWER line (C1, 855 px) ends at x≈967, near the Reels action rail. Proposed: update E62 to the owner's zones.
12. **Not done in this pass (must run before any PASS):** an independent muted cold read (C6 / E27 / E59: names the gift by 3 s and retells the story) by someone who has not read the script, and real-time playback on a phone-sized screen, muted then unmuted (V7 flicker / shimmer at speed, C7 n/a, no VO). My judgement is from all decoded frames, not real-time playback. Ad copy `ad-content.json` (E77/E77b) does not exist yet: upload-time check.

## Disagreements with the builder's self-check

- Selfcheck lists detected cuts one frame late (68, 169, ...) against planned (67, 168, ...) and still reports "0 missing, 0 extra". The cuts are correct; the +1 comes from the 21 ms first-frame PTS offset (S3 item 8).
- `selfcheck-916.json` marks `pace_ok: false` for C1 and C2, while `recipe.md` reports all cards within budget. My measurement: all cards pass E60.
- Recipe "Open" item 1 understates C6: the overlap is on William's forehead and brow, not only "touching" it (S2 above). Items 2 (zone change at a cut) and the >5 s shots are graded S2 here; the recipe does not mention E34.
- New items the recipe does not list: S3 items 1, 2, 8 and 9.

## Re-check

A fix reruns all T and I items plus the failed ones (C2/C3/C5 for captions, S1 for shot lengths), and the not-done items in S3 item 12.

---

# v02 re-check · 2026-12-18

Same criteria and owner rulings as v01. I measured all four v02 files first, then read the recipe's v01→v02 change table. Every frame was decoded (840 per file). Sheets cover every 0.5 s, every cut ±1 frame and every caption on/off, with full-res crops at each caption/dome/face check.

## Verdict

| File | sha256 (12) | Verdict | S1 | S2 | S3 |
|---|---|---|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_916_v02.mp4` | 40b5d0536544 | **PASS** | 0 | 0 | 7 |
| `MJ4U-ROSE_C0_K21X1-H17_E0_45_v02.mp4` | e956319f9dd2 | **PASS** | 0 | 0 | 8 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_916_v02.mp4` | 315b80cc8353 | **PASS** | 0 | 0 | 7 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_45_v02.mp4` | d8b43f0dfa66 | **PASS** | 0 | 0 | 8 |

The hashes match the recipe. One check is still open: **real-time playback on a phone-sized screen, muted then unmuted** (V7 flicker at speed). I cannot run it in this environment. The owner or Producer should watch the cut once on a phone before upload. Anything they find reopens this verdict.

## The four v01 S2 defects: closed

- **E65 / C6 on William's face: closed.** C6 now runs 27.833-31.042 s (77 frames, 3.21 s) in LOWER over 5d. It clears the dome base, the petal and both faces in 9:16 and 4:5 (crops f672, f720, f740).
  - **"Each card over the shot that shows it": PASS.** 5d shows the lit dome alone where the vase stood, with the couple asleep in other sleepwear. That is "Friday came" (a later night) and "the rose stayed".
  - **Chain: PASS.** The text is unchanged. C5 →[therefore] C6 still reads as one chain.
  - The body is now wordless from 21.583 to 27.833 s (6.25 s, including the 5c peak). No criterion caps wordless time. The cold reader followed the time jump (below).
- **E61 / C3 band change: closed.** C3 stays LOWER 10.40-13.625 s over 3b and 4b1. The 4b1 plate sits above the band, so the card clears the dome base and the names.
- **E61 / C5 band change: closed.** C5 stays LOWER 18.208-21.583 s over 5a and 5b, clear of the dome base in both.
- **E34 / shots over 5 s: closed.** Cuts are measured with scdet at threshold 6: 10 of 10 at frames 67, 168, 240, 293, 341, 432, 490, 566, 663, 768.
  - Shot lengths: 2.79 (hook) · 4.21 · 3.00 · 2.21 · 2.00 · 3.79 · 2.42 · 3.17 · 4.04 · 4.38 · 3.00. All body shots are 2-5 s and no two neighbours are equal.
  - The 4b1→4b2 cut (f341) is a clean hard cut by eye. The kit's threshold-12 detector misses it, as the recipe says.

## Re-measured: still PASS

- **Spec, duration, audio:**
  - 1080x1920 / 1080x1350, H.264 High, 24/1, 840 frames, progressive, no `elst`.
  - AAC 2 ch 48 kHz 192 kb/s. −15.9 LUFS, −3.6 dBTP in all four files.
  - No black, no freeze and no silence. Frame-mean luminance jumps happen only at cuts (T7).
- **I1/I2:** the arms differ only on f0-f76 (contiguous) in both formats. Decoded audio is identical across arms and across formats.
- **Captions:**
  - Measured on/off: H 0.208-3.208 · C1 3.208-6.708 · C2 7.208-10.40 · C3 10.40-13.625 · C4 14.417-17.625 · C5 18.208-21.583 · C6 27.833-31.042 · end card 32.0.
  - Every card holds one band for its whole time on screen. Text is verbatim. Every card meets its minimum time; gaps are 0 or at least 0.5 s.
  - 9:16 crops: no card covers a face or the dome, including the new hook-A LOWER card and C1 over shot 2. The wilted rose heads sit above the card.
- **Stills move:**
  - Smallest frame-to-frame step (mean abs luma, 270 px wide): 4b1 0.11/0.13, 4b2 0.15/0.09, 5d 0.29/0.31, end card 0.48/0.38 (9:16 / 4:5).
  - No step falls below 0.05, so the v01 end-card stepping is fixed.
- **Product truth:**
  - Real artwork appears only in 4b1, 4b2 and the end card. No overlay on any generated dome, and no generated lettering.
  - Names are exact and legible in 4b2 and the end card.
  - Dome scale is unchanged from v01 (the new shot 2 has no dome; the new 5a dome sits beside her head on the nightstand, just under head height).
- **Hook pushes (HA, 3b, bottom-anchored):** smooth, no edge reveal. HA card LOWER is clear of the dome base (f12, f60).

## Identity check: 5a vs 3b / 5b

The new 5a (medium shot, f450-f489) is a good match to 3b: same freckles, honey-blonde wavy hair and red knit top. 5b, like shot 2 and HB, shows a brighter platinum Sophia with smoother skin. So the hair tone shifts honey → platinum across the 5a→5b cut at 20.42 s, with the same wardrobe and bed.

I judge her the same woman. The cold reader came to the same view on her own (below), so this is **S3, not E50**.

## Muted cold read (C6 / E27 / E59)

**Method.** A separate agent read the cuts with no script, no repo docs and no notes. It saw only 9:16 contact sheets: the first 3 s of each arm at 0.25 s steps, then each whole ad at 0.5 s steps, read in time order and muted. It wrote its 0-3 s answers before seeing the rest.

**Limits.** This is a model reading frames, not a person watching video. Its timestamps were imprecise, and I mapped its remarks to shots below.

**Results:**
- **By 3 s, arm A (H17):** "a preserved/eternal rose under a glass dome… a Valentine's Day gift from 'W.' to a woman named Sophia… romantic-partner gift." **PASS.**
- **By 3 s, arm B (H19):** "same glass-dome preserved rose… William is the gift-giver, to his partner." **PASS.**
- **Retell (E59):**
  - It said: "William always buys his partner roses, but they die by Friday… one year he gets her a preserved one in a glass dome with fairy lights… with their names… she switches on its light… when Friday comes, the rose is still there."
  - It named William and Sophia as a couple.
  - It took the personalization from the names on the product and the "Personalize yours" end card.
  - **PASS.**
- **Identity:** "Man: consistent throughout." "Woman: appears to be the same actress throughout… hair reads noticeably different… I don't think this is a different person." This matches my S3 below.

## S3 (v02; reported, never blocks)

1. **Sophia's hair tone shifts honey → platinum** at the 5a→5b cut (20.42 s), and between 3b/5a and shot 2 / HB / 5b. The cold reader noticed it but read one woman. Owner: 05 (only if the owner objects).
2. **Arm A seam at 2.79 s:** the cold reader read the cut from the dome hook to William holding dead roses over the bin as "the gift itself is being thrown away" until C1 lands at 3.21 s. It is a 0.4 s window, and the hook card is still up over it. Owner: 04 / Editor (watch item; no change asked).
3. **Cold-read flow notes:**
   - 3a (7.0-10.0 s, William at the door hiding the box) did not register as a doorway, and read as an unplaced cutaway.
   - The 4b2 → 5a move (18.0 s) from the warm product insert to the bedroom reads as a location jump until the switch-on.
   - Arm B never names the occasion (by design: H19 is evergreen).
   - Report only.
4. **4:5 only:** the C1 card top (and the hook card's 2.80-3.20 tail) touches the lowest wilted rose heads in shot 2. Most of the bunch stays visible (f74-f150). 4:5 cannot hold both faces, the bunch and a card (recipe open item 2).
5. **C6 timing (27.83-31.04 s) departs from the locked caption sheet** (24.20-27.80 s over 5c). The text and the chain are unchanged, and the picture under it matches. 04 should confirm the sheet change (recipe open item 1).
6. **Carried from v01:**
   - The real photo is lit before the switch-on (4b1/4b2).
   - The plate is narrower than BRIEF ruling 6.
   - Promise (names legible) lands at 12.21 s, inside the 10-15 s band.
   - Hook shot is 2.79 s.
   - Motion gate misses its targets: hook3 4.20-5.04, motion 5.01-5.69, static 26-27%. Report only, from the recipe; I did not re-run motion_qa.py.
   - Frame 0 is held 63 ms.
   - The LOWER zone sits inside Meta's bottom 35%, by the owner rule.
7. **Still to do before upload:**
   - Real-time phone playback, muted then unmuted.
   - `ad-content.json` and `--validate-only` (E77/E77b) at upload time.
   - Registry rows for v02 with `qa_status` set from this report (E76).

## Re-check scope

T and I re-ran in full; C2, C3, C5, S1, S2 and V1 re-ran for the changed shots.

---

# v05 final QA · 2026-12-21

**Judged against:**
- the same criteria and owner rulings as v01/v02;
- the owner rulings since v02:
  - PRODUCT-LOCK §9.11: the lamp carries its real text. Note lines and "FOREVER YOURS" must be spelled right at 2x. The names line may be soft but must never read as other words at 1x.
  - William has a full beard matching `refs/C1-William-V1..V3`.
  - The real-photo shots (4a, 4b, end card) come from the full-res `designs/K21.png`.

**Method:**
- I measured all four v05 files first and read the v05 recipe afterwards.
- Every frame was decoded (840 per file). Sheets cover every 0.5 s and every 0.25 s in the hooks.
- I took 2x crops of every lamp at its sampled frames, face crops against the refs, and caption-glyph boxes measured in pixels.
- The muted cold read was done by a separate agent that saw no script.

## Verdict

| File | sha256 (12) | Verdict | S1 | S2 | S3 |
|---|---|---|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_916_v05.mp4` | dd50732535ab | **FAIL** | 0 | 2 | 11 |
| `MJ4U-ROSE_C0_K21X1-H17_E0_45_v05.mp4` | 9bb0590e7116 | **FAIL** | 0 | 3 | 12 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_916_v05.mp4` | e1216a2db125 | **FAIL** | 0 | 2 | 12 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_45_v05.mp4` | 03d13b67eeff | **FAIL** | 0 | 4 | 13 |

The hashes match the recipe. The cell waits as a whole (E20). Only the owner can waive an S2.

## Passed (measured)

- **Spec and audio:**
  - 1080x1920 / 1080x1350, H.264 High, 24/1, 840 frames, progressive, no `elst`.
  - AAC 2 ch 48 kHz 192 kb/s. −15.9 LUFS, −3.6 dBTP.
  - No black, freeze, silence or flash: luminance jumps happen only at cuts.
- **Cuts:** scdet at threshold 6 finds them all.
  - Arm A: 2.80 (HA→2h), 7.00, 10.00, 12.21, 14.21, 17.625, 20.83, 23.58, 27.625, 32.0.
  - Arm A's 2h→2 join at 3.20 is continuous source and not a cut (checked by eye).
  - Arm B: 3.21 (HB→2), then the same cuts.
  - All body shots are 2-5 s and no two neighbours are equal.
- **I1/I2:** the arms differ on f0-f76 only (contiguous) in both formats. Decoded audio is identical across arms and formats.
- **Captions:**
  - Measured on/off: hook 0.208-3.208 · C1 3.208-6.708 · C2 7.208-10.40 · C3 10.40-13.625 · C4 14.417-17.625 · C5 17.625-20.833 · C6 27.833-31.042 · end card 32.0.
  - One band per card. Text verbatim. Reading budget, minimum times and gaps pass.
  - In 9:16, TOP glyphs sit at y 285-432 (inside the top 14% line, y 269) and LOWER at y 1335-1482 (the owner's lower third).
  - 9:16: no card covers a face or a lamp.
- **Real photo (4a, 4b, end card):** from `K21.png`, sharp. Note lines, "FOREVER YOURS" and "William & Sophia" are exact and legible in 4b (82 frames) and the end card (72 frames).
- **Generated lamps, owner pass rule §9.11:** spelled right at 2x on the sampled frames of HA, 3a, 3b, 5a, 5d and the early part of 5c (to ≈24.9 s). Names soft but never other words. 5b and late 5c fail (S2 below).
- **William, owner ruling 2:** a full beard in every shot (shot 2, 3a, 3b, HB, 5b, 5c, 5d), matching `C1-William-V1..V3` in beard length and shape and in hairline. The beard reads redder under warm light in 3a, 5b and 5c (S3). PASS.
- **Stills move:**
  - Smallest frame-to-frame step: 4a 1.42/1.90, 4b 0.35/0.60, 5d 0.33/0.35, end card 0.33/0.51 (9:16 / 4:5). No stepping.
  - The last frame moves.
- **Music (E70):** owner manual pass. Prediction 219b4d2e… is recorded and unchanged.
- **P5:** none.

## Muted cold read (C6 / E27 / E59)

A separate agent saw only contact sheets, sound off. It answered for the first 3 s before seeing the rest.

**By 3 s:**
- **X (H17, 9:16):** the dome rose lamp and a Valentine's gift to Sophia were identified. PASS.
- **Y (H19, 9:16):** "couple in bed, dome on the nightstand… William finally found a rose that stays." PASS.
- **Z (H19, 4:5):** "the crop cuts off most of the product (the dome), so in-feed it's barely visible" (S2 3 below).

**Retell (E59), PASS:** "William's roses always die by Friday; this year he gives a personalized forever-rose dome… she turns it on, they embrace, and the rose stays." It read the note lines on the lamp. It called the names "too small to read" in the scene shots.

**Identity:** the same two actors throughout.

**It flagged on its own:**
- "'pulled him close' plays over a solo shot; the embrace only appears at 21 s" (S2 1 below).
- The caption leads the rose wilting in HA.
- The man's shirt changes between 5b and 5c, read as no clear time-jump cue for "Friday came".
- The dead petal beside the lamp in 5d undercuts "stayed".
- The real-photo insert at ~13.5 s is a jarring style jump.

## S2 defects

```
[S2] all 4 · 00:17.62–00:20.83 (C5) then 00:20.83–00:23.60 (5b) · E55 + CLAUDE.md "each card plays over the shot that shows what it says" · C5 "Sophia switched it on / and pulled him close." now plays over 5a only (her alone, the switch-on); the pull-close happens in 5b after the card is off. The owner's own example of this defect ("he laughed" over the close-up before the laugh shot, 2026-12-03). The cold reader found it independently. · 04 script (split or reword the beat) / Editor (one card over 5a+5b needs a band clear over both shots) / User · re-check T, I, C2, C3, C5, S2
[S2] all 4 · 00:20.83–00:23.60 (5b, every sampled frame f501–f565) and ≈00:25.0–00:27.62 (late 5c, f600–f660) · PRODUCT-LOCK §9.11 owner pass rule (note lines spelled right at 2x) · 5b: "I LOVE YOU" and "I'M KEEPING YOU" are garbled at 2x on every sampled frame (letters melt and change frame to frame). Late 5c: as the dome shrinks in the pull-back, "I LOVE YOU" and "KEEPING" melt (crops f615–f660; f570–f585 are clean). At 1x the lines are ≈10–12 px tall and don't read as other words, so I grade this S2, not S1. The gate-C manifest calls 5c "correct as it shrinks"; I disagree for f600 on. · 05 shot (regenerate 5b; 5c: regenerate, or end the pull-back before ≈25.0 s and re-time) · re-check T, I, V3, S1
[S2] B 4:5 · 00:00.00–00:03.20 (HB, window y0 200) · E72 (product / payoff light past the crop edge) + E27 · only the top of the dome (rose and note lines) shows at the bottom edge, cut through the middle; her switch-on hand and the lamp base are out of frame for the whole hook. The cold reader on the 4:5 opening: "the crop cuts off most of the product… barely visible". The 9:16 is fine. · Editor (window) / 05 shot (a 4:5-safe hook staging) · re-check T, I, V5, C3, C5, C6
[S2] A 4:5, B 4:5 · 00:07.21–00:13.62 (C2, C3 low card) · E62 (4:5 keeps ≥10% bottom) · glyph box measured y 1115–1262 (outline to ≈1272) vs the 10% line at y 1215: 47–57 px into the bottom 10%. C1, C6 and the hook LOWER cards end at y 1176–1188 (inside). E62's 4:5 evidence is [WEAK] (Feed has no overlay there), but the sheet grades it S2, so the owner must waive it or the Editor fixes it. · Editor / User · re-check T, I, C3
```

## The editor's open items: rulings

- **Hook B card over her hair and forehead:** S3. Glyphs at y 285-432; the second line sits on her hair and hairline, with brows and eyes ≥100 px below on every sampled frame (crops f5, f40, f76; 4:5 f5, f76). This is the same class as v01's hook-A hairline, which passed. A cold read did not flag it.
- **Arm B hook stillness:** report only (E36). Frame 1 is not static (the push plus her hand reaching; she switches the lamp on at ≈0.75-1.0 s), so E28 passes. The recipe's hook3 values are 2.19 / 1.85.
- **HB 4:5 showing only the dome top:** S2 (above).
- **C5 on 5a only, 5b wordless:** S2 (above).
- **4:5 low cards ≈90 px past the bottom-10% line:** measured 47-57 px for the glyphs (the editor's ≈90 px includes the box). S2 under E62 (above).
- **3a 4:5 crown trim:** S3. The top of William's crown touches the frame top; his face and beard are fully in frame.

## S3 (reported; never blocks)

1. Hook B card over her hair and hairline (above).
2. Arm B hook motion low (hook3 2.19 / 1.85).
3. 3a 4:5 crown trim.
4. **HB lamp:** a light flare hides the "P" of "KEEPING" on some frames (f60-f70); the letters it shows are right.
5. **4a real-photo macro (12.21-14.21 s):** a sharp rectangle over a blurred enlargement of itself, with visible hard edges in 9:16. The cold reader felt a "jarring realistic-to-illustrated style jump".
6. **Hook A:** the card says "only one rose still stood" from 0.21 s while the bouquet is still fresh until ≈1 s (cold read).
7. **5c→5d "Friday came":** the time jump rests on the wardrobe change and the card alone. The cold reader saw no clear cue (v02's reader did follow it). The dead petal beside the lamp in 5d (a planned rhyme with H17) read to this reader as undercutting "stayed".
8. **Sophia's look:** honey-blonde and freckled in HB, 3b and 5a vs platinum in shot 2, 5b and 5c. Read as one woman.
9. **William's beard** reads redder under warm light (3a, 5b, 5c); same man.
10. **Promise (names legible) at 14.21 s:** between 10 and 15 s.
11. **Caption-sheet timing changes for 04 to confirm:** C5 17.625-20.833 (on 5a only) and C6 27.84-31.04.
12. **Carried:**
    - The lamp is lit in the real photo before the switch-on.
    - Frame 0 is held 63 ms.
    - Motion gate misses (report).
13. **Not done:** real-time playback on a phone-sized screen, muted and unmuted. It must be done before any PASS.

## Re-check

A fix reruns all T and I items, plus C2/C3/C5 (captions), V3 (lamp text at 2x on every generated shot), V5 (4:5 edges) and S1/S2, and a fresh muted cold read.

---

# v06 final QA · 2026-12-21

Same criteria and owner rulings as v05. I measured all four v06 files first, then read the v06 change table.

**Re-run:**
- all T and I items;
- C2/C3/C5 (captions);
- V3 (lamp text at 2x on every generated shot);
- V5 (4:5 edges);
- S1/S2;
- a fresh muted cold read by a separate agent with no script.

## Verdict

| File | sha256 (12) | Verdict | S1 | S2 | S3 |
|---|---|---|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_916_v06.mp4` | 3fddf588709d | **FAIL** | 0 | 1 | 9 |
| `MJ4U-ROSE_C0_K21X1-H17_E0_45_v06.mp4` | 77207f322751 | **FAIL** | 0 | 1 | 10 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_916_v06.mp4` | 6dc9e4b65a51 | **FAIL** | 0 | 1 | 10 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_45_v06.mp4` | feaf5d09dcae | **FAIL** | 0 | 1 + owner item | 10 |

The hashes match the recipe. One new S2 sits in the shared body (C5 "and smiled"), so every file fails. The H19 4:5 mid-frame hook card is recorded as the owner-decision item below.

## The v05 S2 defects

1. **C5 over the wrong shot: not closed** (now S2 #1 below).
   - The new text "So Sophia switched it on / and smiled." still plays over 5a only. The picture under it does not show a smile.
   - Crops f425-f499: her cheek is on her arm with her mouth closed and a neutral to soft face (f425-f470). Then her mouth opens into an awe "O" as the lamp lights (f475-f499) and holds open to the cut.
   - The smile arrives in 5b, after the card is off.
2. **Lamp text at 2x: closed.**
   - 5b (`CLIP-5b-close-t1`, 20.833-24.417, crops f501-f575): "I MET YOU / I LIKED YOU / I LOVE YOU / I'M KEEPING YOU" is spelled right on every crop; a light bloom sits on "LOVE" but the word reads. "FOREVER YOURS" is right, and the names are soft script that reads "William & Sophia".
   - 5c (24.417-27.00, crops f590-f647): every line spelled right to the last frame. The cut ends before the melt.
3. **H19 4:5 product past the edge: closed.** Window 520 keeps the whole lamp (base, note lines, "FOREVER YOURS") and her switch-on hand in frame from 0.00 s. The cold reader named the product from the 4:5 opening. The card position this needed is the owner item below.
4. **4:5 C2/C3 in the bottom 10%: closed.** Glyphs measure y 1055-1202 on f175-f320, so the outline ends at about 1212, at or above the 1215 line. In 3a 4:5, William's eyes stay in frame (y 23-96) and his crown is trimmed (S3).

## Passed (measured)

- **Spec and audio:**
  - 1080x1920 / 1080x1350, H.264 High, 24/1, 840 frames, progressive, no `elst`.
  - AAC 2 ch 48 kHz 192 kb/s. −15.9 LUFS, −3.6 dBTP.
  - No black, freeze, silence or flash.
- **Cuts:** all found by scdet at threshold 6.
  - Arm A: 2.80, 7.00, 10.00, 12.21, 14.21, 17.625, 20.83, 24.42, 27.00, 32.0. Arm B's first cut is 3.21.
  - Shot lengths: 2.80/3.21 · 4.20/3.79 · 3.00 · 2.20 · 2.00 · 3.42 · 3.21 · 3.58 · 2.58 · 5.00 · 3.00. 5d is exactly 120 frames (5.000 s). All within 2-5 s, and no two neighbours are equal.
- **I1/I2:** the arms differ on f0-f76 only in both formats. Audio is identical across arms and formats.
- **Captions:**
  - One band per card. 9:16 TOP glyphs at y 285-431 and LOWER at y 1335-1482. In 4:5, C5 TOP is at y 94-240 and C6 LOWER at y 1029-1176.
  - Reading budget and gaps pass. 54 words per ad.
  - In 9:16, no card covers a face or a lamp.
- **Lamp text, owner rule §9.11:** passes at 2x on every generated shot (HA, HB, 3a, 3b, 5a, 5b, 5c, 5d). The real photo in 4a, 4b and the end card is exact.
- **William's full beard** in every shot, matching the refs. Sophia is unchanged from v05.
- **Stills move:** smallest frame-to-frame step is 4a 1.42/1.90, 4b 0.35/0.60, 5d 0.27/0.29, end card 0.33/0.51 (9:16 / 4:5).
- **Music:** owner pass, prediction id recorded.

## Muted cold read (fresh agent, contact sheets only, sound off)

**By 3 s:**
- **X (H17):** it identified a Valentine's gift from W. to Sophia, but read the dome as a "separate keepsake" next to dying roses and was unsure which object is sold.
- **Y (H19, 9:16):** "a personalized light-up keepsake dome… a gift from William to his partner". PASS.
- **Z (H19, 4:5):** same as Y. PASS (v05's "barely visible" is fixed).

**Retell (E59), PASS:** roses die by Friday every year; this year he gives a personalized light-up dome with the two of them and "William & Sophia"; she switches it on; they fall asleep with it glowing; "the rose stayed". It read every line of the lamp text.

**Unprompted, on the 18-21 s card:** "the picture does NOT clearly show a smile… her mouth gradually opens wider — reading as a yawn, grimace, or an odd open-mouthed expression… the smile is paid off by a different shot." This matches my crops. Its timestamps around 21-24 s are muddled (it says the card "repeats"; the files show one card only).

## S2

```
[S2] all 4 · 00:17.62–00:20.83 (C5 over 5a) · E55 + CLAUDE.md "each card plays over the shot that shows what it says" · "So Sophia switched it on / and smiled." The switch-on shows; the smile does not. Under the card her mouth is closed and her face neutral (f425–f470), then opens into an awe "O" (f475–f499) held to the cut. The smile is in 5b (20.83 s on), after the card is off. The cold reader independently read it as "a yawn, grimace, or odd open-mouthed expression". · 04 script (a C5 that says only what 5a shows, e.g. her surprise or the switch-on alone, re-checked against README §2a and the chain) / Editor (only with a band clear over 5a+5b) / User · re-check T, I, C2, C5, S2, cold read
```

**Owner-decision item (CLAUDE.md "never mid-frame"; counts as S2 until the owner rules):**

```
[S2·owner] H19 4:5 · 00:00.21–00:03.21 · CLAUDE.md "captions… top strip or lower third… never mid-frame" + E63 · the hook-B card sits mid-frame, glyphs y 615–762 of 1350, between William's chin (face box bottom ≈523) and the dome top. It is clear of both faces and the lamp. No TOP/LOWER band is clear with the lamp in frame. · User (allow mid-frame for this hook, or choose a different trade-off) · re-check C3, C5, V5
```

If the owner allows it, H19 4:5 carries only S2 #1, like the other three files.

## S3 (reported; never blocks)

1. 3a 4:5: William's crown is trimmed at the frame top; his eyes and face are in frame.
2. Hook B card (9:16) over her hair and hairline; eyes at least 100 px clear.
3. Arm B hook motion low (report only).
4. **H17 opening (cold read):** the reader was unsure whether the roses or the dome is the product until the body. Both v02 and v05 readers named the dome by 3 s; watch item.
5. **Cold reader:** "a rose that stays" did not read as the rose inside the dome; it saw a "cartoon-couple ornament". Earlier readers called it "a preserved rose under a glass dome"; watch item for the copy, 04.
6. 4a real-photo box with hard edges in 9:16 (carried).
7. Hook A card leads the wilt by about 0.8 s (carried).
8. **"Friday came":** the time jump rests on the card and the wardrobe change. The 5d petal is a planned rhyme (carried).
9. Promise (names legible) at 14.21 s; the real photo is lit before the switch-on; frame 0 held 63 ms (carried).
10. **The script's C5 zone says "LOW (as built)", but the cut is TOP.** TOP is the measured-clear zone, so 04 should correct the sheet. The C5/C6 timing changes also need 04's confirmation.
11. **Not done:** real-time playback on a phone-sized screen, muted then unmuted. It must be done before any PASS.

---

# v07 final QA · 2026-12-21

**What changed from v06:** one change, the C5 text, now "So Sophia switched it on, / and it glowed." over 5a, TOP, f423-f499.
**Owner ruling (BRIEF.md 2026-12-21):** the H19 4:5 mid-frame hook card is allowed, for that one shot only.
**Method:** I measured first and read the recipe afterwards.

## Verdict

| File | sha256 (12) | Verdict | S1 | S2 | S3 |
|---|---|---|---|---|---|
| `MJ4U-ROSE_C0_K21X1-H17_E0_916_v07.mp4` | c73f987a4350 | **PASS** | 0 | 0 | 9 |
| `MJ4U-ROSE_C0_K21X1-H17_E0_45_v07.mp4` | c3a2e4843930 | **PASS** | 0 | 0 | 10 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_916_v07.mp4` | 0a4a67c843e7 | **PASS** | 0 | 0 | 10 |
| `MJ4U-ROSE_C0_K21X1-H19_E0_45_v07.mp4` | a1c2ca424e7f | **PASS** | 0 | 0 | 10 |

The hashes match the recipe.

One condition remains open from v02 on: real-time playback on a phone-sized screen, muted then unmuted. I cannot run it here, so the owner or Producer watches each cut once before upload. Anything found there reopens this verdict.

## Identical to v06 except C5 (measured)

- **Decoded frames (framemd5):** v06 vs v07 differ only on f423-f499 in all four files (77 frames = C5's span). Audio is bit-identical to v06 in all four.
- **Changed pixels sit only inside the caption band:** rows y 274-457 in 9:16 and y 83-273 in 4:5. No picture pixel outside the card changed.
- So every v06 measurement outside C5 carries over unchanged:
  - spec, loudness, cuts, shot lengths;
  - the arms identical outside the hook;
  - the other captions;
  - lamp text at 2x, the real photo, identity, stills motion;
  - the cold read of everything but C5.

## C5 (new text)

- **Picture under it, PASS** (E55 and CLAUDE.md "card over the shot that shows it").
  - 5a shows exactly the line: her hand at the base pressing the switch (f423-f460), then the lamp lighting up (first glow ≈f462, fully lit by f470-f499, the glow on her face).
  - "Switched it on" and "it glowed" both happen inside this one shot, while the card is up. No action is left to the next shot.
- **Chain, PASS:** "the two of them, with both their names." →[therefore] "So Sophia switched it on, and it glowed." →[therefore] "This time, Friday came and the rose stayed." No pronoun ambiguity: "it" = the lamp she switched on.
- **Budget, PASS:**
  - 8 words, 40 characters, 3.21 s on screen (minimum 3.14), 2.49 w/s, 12.5 cps, 2 lines.
  - 55 words per ad, at the 55 cap.
  - Glyphs measured x 86-990, inside the 6% side zones (65-1015).
- **Zone, PASS:**
  - 9:16 TOP glyphs at y 285-444 (inside the top-14% line at 269). 4:5 glyphs at y 102-260.
  - On every sampled frame (f423, f450, f470, f499; 4:5 f423, f475, f499) the card sits over the vase roses and the wall, clear of her face and the lamp. In 4:5 at f499 the card bottom meets the top of her hair, with her eyes well below.
  - Hard on at the 4b→5a cut, hard off at the 5a→5b cut (gap 0 at both cuts, as in v06).

## Owner item closed

**H19 4:5 hook card mid-frame** (glyphs y 615-762): **owner pass** by the BRIEF ruling of 2026-12-21. It is clear of both faces and the lamp, as measured in v06.

## S3 (carried from v06; reported, never blocks)

1. 3a 4:5: William's crown is trimmed; his face is in frame.
2. The hook B 9:16 card is over her hair and hairline; her eyes are clear.
3. Arm B hook motion is low.
4. **Cold read:** the H17 reader was unsure about roses vs dome by 3 s, and "a rose that stays" was read as an ornament (watch items for copy, 04).
5. The 4a real-photo box has hard edges.
6. The hook A card leads the wilt by about 0.8 s.
7. "Friday came" rests on the card and the wardrobe change, and the 5d petal is a planned rhyme.
8. Promise at 14.21 s; the real photo is lit before the switch-on; frame 0 is held 63 ms; the motion gate misses its targets.
9. Caption-sheet zone and timing notes for 04 to confirm (C5 TOP, C5/C6 timings). The script now lists C5 as TOP.
10. H19 4:5 only: the mid-frame card is an owner-ruled exception (recorded here for traceability).

**Before upload:**
- Real-time phone playback (above).
- `ad-content.json` + `--validate-only` (E77/E77b).
- Registry `qa_status` for the v07 rows from this report (E76).
