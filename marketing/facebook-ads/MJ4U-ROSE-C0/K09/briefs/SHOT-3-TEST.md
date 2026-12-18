# K09-3 · first + last frame switch-on · **K09 TEST SHOT** and the round's switch-on method test (PRODUCT-LOCK §9.5)

Run first, alone, after Gate B. What it proves: (1) first + last frame mode on nova holds the dome identical at both ends;
(2) a light change from inside the dome reads as a switch-on (a test row in cinematography §1.7); (3) a fingertip at
the base. Its result decides K04-5b, K09-5a, K10-5d and the other director's switch-on shots. Fallback chain, one
variable per try: (a) a second clip with "the lights fade up slowly" wording; (b) BOTSD sd25hd with both frames; (c) no
generated light change: two locked clips (unlit, lit) joined by an 8-frame cross-fade in the edit (06), the press on
the unlit side of the cut.

```
BRIEF  K09-FF-3  v1                              output: still   regime: energy
PURPOSE      "so the lamp says goodnight for them," (unlit start)
START STATE  [LOC-BR9 (morning dim)] [SIZE-REF-K09 → scale] [C1-V5 → character Kim asleep] [C2-V4 → character Rae]
             [P-UNLIT-K09 → product]
FRAMING      MS from the bed's left side, slightly high, 9:16; Kim asleep on her pillow at lower-centre, face to
             camera, y 900-1200; the nightstand and dome at frame-left, ≥ 1/6 width; Rae bending in from frame-left
             behind the nightstand, head y 560-800
ACTION       Rae, dressed for work with glasses, her right fingertip at the back of the base, a folded blank note
             in her left hand; Kim asleep
LIGHT        curtains drawn: dim, a thin cool blue edge from camera-right
MUST NOT CHANGE   CORE ("a holographic") + STANDING ("nightstand") + UNLIT + PRINT · ten bare fingers
TEXT         none
DRAFT/FINAL  2 takes · 2K · words ≈ 190
ACCEPTANCE   fingertip on the base, not the dome
```

```
BRIEF  K09-FF-3-LIT  v1                          output: still (edit of FF-3)   regime: energy
START STATE  [FF-3 → the image to edit, only reference]
ACTION       the LEDs on; a warm pool on Kim's sleeping face and the nightstand top; Rae's right hand lifted off the
             base; the note now standing against the base front
MUST NOT CHANGE   everything else exactly as FF-3; CORE + STANDING + LIT + PRINT
DRAFT/FINAL  2 takes · NBP · words ≈ 70
ACCEPTANCE   2× compare: only the light, Rae's hands and the note move
```

```
BRIEF  K09-CLIP-3  v1                            output: video (first + last frame)   regime: energy
START STATE  [FF-3 → first frame] [FF-3-LIT → last frame]
CAMERA       Shot 1: locked camera (both ends pinned). Edit push-in 1.00 → 1.06
ACTION       Rae presses the switch with one fingertip; the lights come up softly inside the dome and the glow rises
             on Kim's sleeping face; Rae stands the note against the base
LIGHT        "The warm glow rises inside the dome and settles as a small pool on Kim's face."
SHOTS        Shot 1 only
MUST NOT CHANGE   CORE + STANDING + LIT + PRINT + faces stay the same
DURATION     generate 5 s; window 3.40 s
DRAFT/FINAL  up to 3 tries (fallback chain above) · 1080p
ACCEPTANCE   the light comes only from inside the dome and rises smoothly (no flicker, no room light); the dome
             identical at both ends (2× compare with FF-3); Kim stays asleep
WORDS / ACK  ≈ 123 → ACK-LENGTH (lock 83) · ACK-OPENMOVE (first + last frame, camera locked by method)
```
