# K21-HA (arm A, H17) · first + last frame + clip · after Gate B

Lock lines (PRODUCT-LOCK §2, word for word): CORE ({ROSE} = "a ruby red") + STANDING ("on the nightstand") + UNLIT + PRINT.

```
BRIEF  K21-FF-HA-A  v1                            output: still   regime: energy
PURPOSE      Frame 1 of arm A: fresh Valentine's roses with a card to Sophia, the unlit dome beside them.
START STATE  [SC-STAND → scale] [P-UNLIT → product] [PROP-vase → prop] [LOC-BED → location]
SUBJECTS     <Lamp>, <Vase> (labels from the references)
FRAMING      CU still life at nightstand-top height, square-on, 9:16; vase frame-left, lamp frame-right, both on the
             oak top at y ≈ 1560; lamp ≈ 0.29 of frame width; rose heads' top ≈ y 560; blank card facing camera
             ≈ y 1000-1150
CAMERA       n/a (still)
ACTION       n/a
SECONDARY    n/a
LIGHT        soft morning daylight from the window off-screen at camera-right, long gentle shadows toward
             camera-left, 2:1; cool-neutral
SHOTS        n/a
MUST NOT CHANGE   lock lines · card blank · roses fresh and upright
TEXT         no legible text in frame (card text composited in the edit)
DURATION     n/a
DRAFT/FINAL  2 takes · 2K
WORDS        ≈ 150 (75 lock + 75 scene)
ACCEPTANCE   lamp vs SC-STAND within 12 %; nothing above y 520 but soft wall and rose tips
```

```
BRIEF  K21-FF-HA-B  v1 (end frame)                output: still   regime: energy
PURPOSE      The same frame a week later: the roses wilted and dropping petals, the lamp unchanged.
START STATE  [FF-HA-A → composition, edit base] [P-UNLIT → product]
SUBJECTS     as FF-HA-A
FRAMING      identical to FF-HA-A (same crop, same positions)
CAMERA       n/a
ACTION       the vase roses droop over the rim, heads hanging, six or seven fallen petals on the oak around the vase
SECONDARY    n/a
LIGHT        late-afternoon light from camera-left, warmer and lower (the light has swung across)
SHOTS        n/a
MUST NOT CHANGE   lamp, its position and print exactly as FF-HA-A · card still upright and blank
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  2 takes · 2K
WORDS        ≈ 70 (edit prompt; lock lines included ≈ 145)
ACCEPTANCE   lamp pixel-aligned with FF-HA-A at 2× (position ±2 %, size ±3 %); no petal on or in the dome
```

```
BRIEF  K21-CLIP-HA  v1                            output: video   regime: energy
PURPOSE      "By Friday, only one rose still stood.": a week passes; the vase dies, the dome's rose does not.
START STATE  [FF-HA-A → first frame] [FF-HA-B → last frame]
SUBJECTS     <Lamp>, <Vase> (not re-described beyond the lock)
FRAMING      as the frames
CAMERA       locked in generation; slow push-in 1.00 → 1.05 added in the edit (reason: a generated move resizes the
             dome; the time-lapse is the motion from 0.2 s)
ACTION       time-lapse: daylight sweeps slowly across the nightstand from right to left; the roses in the vase
             droop and drop petals onto the wood
SECONDARY    the card stays upright on its pick
LIGHT        moves right to left (the shot's change)
SHOTS        Shot 1 only (a 2.8 s hook shot cut in the edit → ACK-SHOTS)
MUST NOT CHANGE   the lamp stays exactly as in the first frame: same size, place, print and rose · lock lines
TEXT         card text composited in the edit ("Sophia, Happy Valentine's, W.", handwritten, ≥ 230 px wide,
             legible from 0.0 s); no generated text
DURATION     generate 4 s; edit window 2.80 s (0.0-2.7 change, 2.7-2.8 hold on the end state)
DRAFT/FINAL  2 takes · 1080p 9:16 · retry order: (1) re-roll, (2) drop the light sweep and keep only the wilting,
             (3) edit-built fallback: FF-HA-A → mid still → FF-HA-B with 0.5 s dissolves and a graded light sweep
WORDS        ≈ 95 (guard: OPENMOVE needs ACK with the reason above; LENGTH under 100)
ACCEPTANCE   2 fps scale check vs SC-STAND (drift ≤ 15 %); dome never flickers or relights; card pick still
             (else planar-track the card text); lettering never readable
```
