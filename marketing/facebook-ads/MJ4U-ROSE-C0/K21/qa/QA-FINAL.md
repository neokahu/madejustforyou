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
