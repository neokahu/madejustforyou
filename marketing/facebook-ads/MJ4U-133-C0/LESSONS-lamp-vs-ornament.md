# Lamp (MJ4U-111) vs ornament (MJ4U-133 C0): why the lamp's product looked right (2026-11-26)

The owner asked this after the C0 rough cuts showed a second layer of design and a ~2× oversized ornament.

| | MJ4U-111 lamp (worked) | MJ4U-133 C0 (failed) |
|---|---|---|
| Video mode | Seedance 2.0 Fast **Reference-to-Video**, all refs passed every call | Seedance 2.0 Fast **image-to-video**: first frame only, no refs (`<K>/clips/CLIPS.md` header) |
| Refs per scene | real product photo + ¾-L + ¾-R + **scale-anchored ref** (lamp beside a mug) + cast | none at video time; product size and design carried only by the still |
| Scale | the scale ref is in every call, and the product is kept close/medium | scale plates were made at Gate B but never fed to the video; the first frame was "passed" at 1.1× face width (≈6.5 in, not 5 in); the clip then grew it to 1.65× (≈10 in) |
| Design | the generated lamp is the product; only the small names were composited | E37 treated the generated face as a placeholder, so nobody guarded it; the edit then pasted a flat render on top, giving a double layer |
| Pipeline | one scene = one Ref-to-Video call | still → 07 → i2v → 07 → composite → track: more steps, each one able to drift |

## Lessons
1. **Use Ref-to-Video with the scale-anchored ref in every product shot.** i2v has no product refs, so size and design drift during the clip.
2. **Measure scale on the clip across the used window**, not only on the first frame. The target and the method go in the 07 check: ornament px ÷ head or palm px at the same depth → inches; reject anything more than 20 % over.
3. **The generated product is the product** (owner ruling 2026-11-26). Never paste a flat render over it. Use the real render only for a dedicated names close-up and the per-concept end card.
4. **Don't size the product up for legibility.** The shotlist's 42 % width (≈13 in) for B6 was a design error. Legibility comes from the close-up beat, not from a giant ornament in a wide shot.
5. **Show the first full rough cut to the owner before fanning out.** Five editors were started on a method the owner hadn't seen.
6. The prompt guard missed Atlas prompts nested in `params`; this was fixed in `research/scripts/generation-prompt-guard.py` the same day.

## Applied
- The K10 re-takes (B1B, B5, B6, B7) are made with Ref-to-Video, render + ¾ turntable + scale plate + cast, measured on the clip.
- The scale audit of K01/K02/K04/K06/K13 is in `SCALE-AUDIT-2026-11-26.md`. K01, K02 and K04 clips are confirmed i2v (CLIPS.md headers); K06 and K13 are not stated.
